# P2B

Status: PARTIAL SOURCE-LEVEL RECONSTRUCTION; full control-flow coverage and runtime verification pending.

## Provenance
Source commit: 5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d
Source ZIP SHA256: d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86
Global fingerprint: 9fe850b617324e1c45a9a997f1acaff553c0acfee077e0494468344452582607
Candidate fingerprint: dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f

## Candidate evidence

### Codeunit 50100
Candidate: candidates/Codeunit_50100.md
Source object: codeunit/Codeunit50100.txt
Candidate SHA256: 856537b56ec3cf321a23cd7eff9547668d354bcd0bc262de31e282bdc7316997
Trace excerpts (not yet source-line verified):
- > transaction commit, or actual business outcome.
- - Maximum call depth: `5`
- - CALL edges: `164`
- - Procedures with condition analysis: `144`
- | Call edges | 164 |
- | Unresolved call targets | 0 |
- | Source effect commit | 8 |
- | Source effect error | 56 |
- ## 3. Procedure call paths
- - Call path: Codeunit 50100.AppendDimension
- - Condition analysis: analyzed
- - Call path: Codeunit 50100.Approved

### Codeunit 50051
Candidate: candidates/Codeunit_50051.md
Source object: codeunit/Codeunit50051.txt
Candidate SHA256: 0f1c619bf08fd5bdf6feaf0481641ada2831d242fd7686574c1a110396660ee1
Trace excerpts (not yet source-line verified):
- > transaction commit, or actual business outcome.
- - Maximum call depth: `5`
- - CALL edges: `12`
- - Procedures with condition analysis: `25`
- | Call edges | 12 |
- | Unresolved call targets | 0 |
- | Source effect error | 17 |
- ## 3. Procedure call paths
- - Call path: Codeunit 50051.AddWmsLog
- - Condition analysis: analyzed
- **Source-level effects by branch**
- - Evidence: `Codeunit50051.txt:648` — `AllPurpTbl.INSERT;`

### Page 50062
Candidate: candidates/Page_50062.md
Source object: page/Page50062.txt
Candidate SHA256: 53fef3b77383fe5507f8d3e26829afa86c3f951f99782b59ba639e07feb077e8
Trace excerpts (not yet source-line verified):
- > transaction commit, or actual business outcome.
- - Maximum call depth: `5`
- - CALL edges: `168`
- - Procedures with condition analysis: `110`
- | Call edges | 168 |
- | Unresolved call targets | 0 |
- | Source effect commit | 8 |
- | Source effect error | 46 |
- ## 3. Procedure call paths
- - Call path: Page 50062.CheckFilterAfterGetRecord
- - Condition analysis: analyzed
- - Call path: Page 50062.GetPermissionApprove

## Gaps
Missing candidates: none
Branch semantics, ledger effects, document state changes, COMMIT and error paths require original C/AL source-line review.
Static traces do not prove runtime execution.

## Source-level reconstruction
Every statement below is anchored to the original C/AL export. Reachability is static, not runtime execution.

### Codeunit 50100 / object scope
Source: codeunit/Codeunit50100.txt

### Codeunit 50051 / object scope
Source: codeunit/Codeunit50051.txt

### Page 50062 / object scope
Source: page/Page50062.txt
- page/Page50062.txt:27 [branch] `IF Rec.COUNT = 0 THEN`
- page/Page50062.txt:35 [data_or_transaction] `CALCFIELDS(Comment);`
- page/Page50062.txt:39 [branch] `IF PermissionPosting THEN`
- page/Page50062.txt:92 [data_or_transaction] `P2BLine.SETRANGE("Document No.","No.");`
- page/Page50062.txt:93 [data_or_transaction] `P2BLine.SETRANGE("Item No.",'');`
- page/Page50062.txt:94 [branch] `IF P2BLine.FINDFIRST THEN`
- page/Page50062.txt:95 [data_or_transaction] `ERROR('Please insert Item No.');`
- page/Page50062.txt:97 [branch] `IF P2BHeader.GET("No.") THEN`
- page/Page50062.txt:99 [branch] `IF ((PermissionPosting) AND (P2BHeader.Status = P2BHeader.Status::Approve)) = FALSE THEN`
- page/Page50062.txt:102 [branch] `IF P2BHeader.Status = P2BHeader.Status::Approve THEN`
- page/Page50062.txt:104 [state_assignment] `Status := P2BHeader.Status::Approve;`
- page/Page50062.txt:117 [branch] `IF NOT CONFIRM('This process will cancel the transaction, continue?') THEN`
- page/Page50062.txt:120 [branch] `IF P2BHeader.GET("No.") THEN`
- page/Page50062.txt:122 [branch] `IF ((PermissionPosting) AND (P2BHeader.Status = P2BHeader.Status::Cancel)) = FALSE THEN`
- page/Page50062.txt:149 [data_or_transaction] `P2BLine.SETRANGE("Document No.","No.");`
- page/Page50062.txt:150 [data_or_transaction] `P2BLine.SETRANGE("Item No.",'');`
- page/Page50062.txt:151 [branch] `IF P2BLine.FINDFIRST THEN`
- page/Page50062.txt:152 [data_or_transaction] `ERROR('Please insert Item No.');`
- page/Page50062.txt:156 [data_or_transaction] `P2BLine.SETRANGE("Document No.","No.");`
- page/Page50062.txt:157 [branch] `IF P2BLine.FINDFIRST THEN`
- page/Page50062.txt:158 [branch] `REPEAT`
- page/Page50062.txt:159 [branch] `IF Item.GET(P2BLine."Item No.") THEN`
- page/Page50062.txt:160 [branch] `IF Item.Blocked THEN`
- page/Page50062.txt:161 [data_or_transaction] `ERROR('Item '+ P2BLine."Item No." + ' blocked.');`
- page/Page50062.txt:162 [branch] `UNTIL P2BLine.NEXT = 0;`
- page/Page50062.txt:165 [branch] `IF P2BHeader.GET("No.") THEN`
- page/Page50062.txt:176 [branch] `IF NOT CONFIRM('This process will cancel the transaction, continue?') THEN`
- page/Page50062.txt:179 [branch] `IF P2BHeader.GET("No.") THEN`
- page/Page50062.txt:181 [branch] `IF ((PermissionPosting) AND (P2BHeader.Status = P2BHeader.Status::Cancel)) = FALSE THEN`
- page/Page50062.txt:258 [branch] `IF gBol_Filter THEN`
- page/Page50062.txt:259 [data_or_transaction] `SETFILTER("View Font Color",'>0')`
- page/Page50062.txt:260 [branch] `ELSE`
- page/Page50062.txt:261 [data_or_transaction] `SETFILTER("View Font Color",'<0');`
- page/Page50062.txt:263 [data_or_transaction, branch] `IF NOT FIND('-') THEN`

### Codeunit 50100 / OnRun
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:20 [branch] `IF (STRPOS(StrGetServerName,'dtsnavision5')=0)AND(SMTPMailSetup."SMTP Server"='Venus') THEN`
- codeunit/Codeunit50100.txt:21 [data_or_transaction] `ERROR('Server Mail ke Live..');`

### Codeunit 50100 / InitializeRespHasNoLocation
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / IsRespCenterHasNoLocation
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:162 [branch] `IF RespCenterHasNoLocation[LVi_Counter] <> '' THEN`
- codeunit/Codeunit50100.txt:166 [branch] `IF (PRespCenter = LRespCode) AND (LVariantCode = PVariant) THEN`
- codeunit/Codeunit50100.txt:175 [branch] `IF PRangeLocationCode = '' THEN`
- codeunit/Codeunit50100.txt:178 [branch] `ELSE`
- codeunit/Codeunit50100.txt:188 [branch] `IF PRangeLocationCode<>'' THEN`
- codeunit/Codeunit50100.txt:190 [branch] `ELSE  //END FDR 2 May 2011 {2}`

### Codeunit 50100 / ExistLocationCode
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:202 [branch] `IF PVariant THEN`
- codeunit/Codeunit50100.txt:207 [branch] `IF PLocationCode = SELECTSTR(LVi_Counter,PVariantLocationCode) THEN`
- codeunit/Codeunit50100.txt:211 [branch] `ELSE`
- codeunit/Codeunit50100.txt:212 [branch] `IF LRespCenter.GET(PRespCenter) THEN`
- codeunit/Codeunit50100.txt:217 [branch] `IF PLocationCode = SELECTSTR(LVi_Counter,LRespCenter."P2B Location Code") THEN`

### Codeunit 50100 / GetCountSeparator
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:230 [branch] `IF Ps_VarString[LVi_Counter] = Ps_VarSeparator THEN`

### Codeunit 50100 / InitializeRespCenterOwner
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / GetDeptCodeByRespCenter
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:254 [branch] `IF PRespCenter='DIVISI IV' THEN EXIT('104');`
- codeunit/Codeunit50100.txt:255 [branch] `IF PRespCenter='DIVISI IX' THEN EXIT('109-A|109-B'); // BNY 26.10.07`
- codeunit/Codeunit50100.txt:258 [data_or_transaction] `LRespCenter.SETFILTER(Code,PRespCenter);`
- codeunit/Codeunit50100.txt:259 [branch] `IF LRespCenter.FINDFIRST THEN`

### Codeunit 50100 / CheckingHeader
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:270 [branch] `CASE "Posting To" OF`
- codeunit/Codeunit50100.txt:273 [data_or_transaction] `TESTFIELD("Journal Template Name");`
- codeunit/Codeunit50100.txt:274 [data_or_transaction] `TESTFIELD("Journal Batch Name");`
- codeunit/Codeunit50100.txt:275 [data_or_transaction] `TESTFIELD("Gen. Bus. Posting Group");`
- codeunit/Codeunit50100.txt:279 [data_or_transaction] `TESTFIELD("From Location");`
- codeunit/Codeunit50100.txt:280 [branch] `IF (LLocation.GET("From Location"))AND(LLocation.Ownership) THEN`
- codeunit/Codeunit50100.txt:281 [data_or_transaction] `TESTFIELD("From Location Ownership");`
- codeunit/Codeunit50100.txt:282 [data_or_transaction] `TESTFIELD("To Location");`
- codeunit/Codeunit50100.txt:283 [branch] `IF (LLocation.GET("To Location"))AND(LLocation.Ownership) THEN`
- codeunit/Codeunit50100.txt:284 [data_or_transaction] `TESTFIELD("To Location Ownership");`
- codeunit/Codeunit50100.txt:285 [data_or_transaction] `TESTFIELD("Transit Location");`
- codeunit/Codeunit50100.txt:289 [data_or_transaction] `TESTFIELD("From Location");`
- codeunit/Codeunit50100.txt:290 [branch] `IF (LLocation.GET("From Location"))AND(LLocation.Ownership) THEN`
- codeunit/Codeunit50100.txt:291 [data_or_transaction] `TESTFIELD("From Location Ownership");`
- codeunit/Codeunit50100.txt:292 [data_or_transaction] `TESTFIELD("To Location");`
- codeunit/Codeunit50100.txt:293 [branch] `IF (LLocation.GET("To Location"))AND(LLocation.Ownership) THEN`
- codeunit/Codeunit50100.txt:294 [data_or_transaction] `TESTFIELD("To Location Ownership");`
- codeunit/Codeunit50100.txt:295 [data_or_transaction] `TESTFIELD("Transit Location");`
- codeunit/Codeunit50100.txt:296 [data_or_transaction] `TESTFIELD("Loan Type");`
- codeunit/Codeunit50100.txt:297 [data_or_transaction] `TESTFIELD("Department Code");`
- codeunit/Codeunit50100.txt:298 [data_or_transaction] `TESTFIELD("Salesperson Code");`
- codeunit/Codeunit50100.txt:299 [data_or_transaction] `TESTFIELD("Loan Due Date");`
- codeunit/Codeunit50100.txt:300 [branch] `IF "Loan Type"="Loan Type"::Customer THEN`
- codeunit/Codeunit50100.txt:301 [data_or_transaction] `TESTFIELD("Loan-to Customer No.")`

### Codeunit 50100 / IsRespCenterOwner
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:312 [branch] `IF LRespCenter.GET(PRespCenter) THEN`
- codeunit/Codeunit50100.txt:313 [branch] `IF LRespCenter."P2B Resp. Owner" THEN`
- codeunit/Codeunit50100.txt:319 [branch] `IF PRespCenter = RespCenterOwner[LVi_Counter] THEN`
- codeunit/Codeunit50100.txt:321 [branch] `IF LRespCenter.GET(PRespCenter) THEN`

### Codeunit 50100 / GetTextStatusOpen
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / GetTextStatusRelease
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / GetTextStatusCancel
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / GetTextStatusApprove
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / GetTextStatusClose
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / GetUserLevel
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / IsCrossDivisi
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:368 [branch] `IF P2BHeader.Owner='' THEN EXIT(FALSE);`
- codeunit/Codeunit50100.txt:369 [branch] `IF P2BHeader.Owner= P2BHeader.Requester THEN`
- codeunit/Codeunit50100.txt:372 [branch] `IF IsDivisi(P2BHeader.Owner) OR IsDivisi(P2BHeader.Requester) THEN`
- codeunit/Codeunit50100.txt:374 [branch] `ELSE`

### Codeunit 50100 / IsDivisi
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:383 [branch] `IF LRespCtr."P2B Resp. Owner" THEN`
- codeunit/Codeunit50100.txt:385 [branch] `ELSE`

### Codeunit 50100 / IsOwner
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:391 [branch] `IF PRespCenterOwner = GetUserP2BRespCenter(PUserID) THEN`
- codeunit/Codeunit50100.txt:393 [branch] `ELSE`

### Codeunit 50100 / IsSalesAdmin
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:403 [branch] `IF (LevelUserID IN ['SALES ADMIN CIKARANG','SALES ADMIN PLG','SALES ADMIN 18BD','SALES ADMIN STR']) THEN`
- codeunit/Codeunit50100.txt:405 [branch] `ELSE`

### Codeunit 50100 / IsBackOffice
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:415 [branch] `IF LRespCtr.GET(RespCtrCode) THEN`
- codeunit/Codeunit50100.txt:418 [branch] `IF LRespCtr."P2B Job Title" = LRespCtr."P2B Job Title"::"Back Office" THEN`
- codeunit/Codeunit50100.txt:420 [branch] `ELSE`
- codeunit/Codeunit50100.txt:423 [branch] `ELSE`

### Codeunit 50100 / IsKPC
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:437 [branch] `IF LRespCtr.GET(RespCtrCode) THEN`
- codeunit/Codeunit50100.txt:442 [branch] `IF (LRespCtr."P2B Job Title" = LRespCtr."P2B Job Title"::KPC) AND (Rec_UserSetup."P2B Sub Dept. Filter" <> '') THEN`
- codeunit/Codeunit50100.txt:444 [branch] `ELSE`
- codeunit/Codeunit50100.txt:447 [branch] `ELSE`

### Codeunit 50100 / IsSpesialPerson
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:463 [branch] `ELSE`

### Codeunit 50100 / GetUserP2BRespCenter
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:472 [data_or_transaction] `LUserSetup.SETFILTER("User ID",PUserID);`
- codeunit/Codeunit50100.txt:473 [branch] `IF LUserSetup.FINDFIRST THEN`

### Codeunit 50100 / GetUserLevelP2B
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:482 [data_or_transaction] `LUserSetup.SETRANGE("User ID",PUserID);`
- codeunit/Codeunit50100.txt:483 [branch] `IF LUserSetup.FINDFIRST THEN`

### Codeunit 50100 / ExistOwnershipCode
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:493 [branch] `IF PVariant THEN`
- codeunit/Codeunit50100.txt:498 [branch] `IF POwnershipCode = SELECTSTR(LVi_Counter,PVariantOwnershipCode) THEN`
- codeunit/Codeunit50100.txt:502 [branch] `ELSE`
- codeunit/Codeunit50100.txt:503 [branch] `IF LRespCenter.GET(PRespCenter) THEN`
- codeunit/Codeunit50100.txt:508 [branch] `IF POwnershipCode = SELECTSTR(LVi_Counter,LRespCenter."P2B Ownership Code") THEN`

### Codeunit 50100 / GetTextDefaultFirstStep
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / CreateLog
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:530 [data_or_transaction] `LP2BLog.SETFILTER("Document No.","No.");`
- codeunit/Codeunit50100.txt:531 [data_or_transaction] `LP2BLog.SETFILTER(Type,'STEP');`
- codeunit/Codeunit50100.txt:532 [data_or_transaction, branch] `IF LP2BLog.FIND('+') THEN`
- codeunit/Codeunit50100.txt:534 [branch] `ELSE`
- codeunit/Codeunit50100.txt:542 [state_assignment] `LP2BLog.Status := Status;`
- codeunit/Codeunit50100.txt:552 [data_or_transaction] `LP2BLog.SETRANGE("P2B No.", "No.");`
- codeunit/Codeunit50100.txt:553 [data_or_transaction] `LP2BLog.SETFILTER(Reason,'STEP');`
- codeunit/Codeunit50100.txt:554 [branch] `IF LP2BLog.FINDLAST THEN`
- codeunit/Codeunit50100.txt:556 [branch] `ELSE`
- codeunit/Codeunit50100.txt:565 [state_assignment] `LP2BLog.Status := Status;`

### Codeunit 50100 / InitializeFirstStepMandatory
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / InitializeUserLevel
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / InitializeGlobalLevel
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / InitializeSubGroupLevel
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / InitializeSupervisorLevel
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / InitializeStepSubstitution
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / InitializeUserID
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:745 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:747 [branch] `IF PUserLevel = GlobalLevel[LVi_Counter] THEN`
- codeunit/Codeunit50100.txt:750 [data_or_transaction] `UserSetup.SETFILTER("P2B Resp. Ctr. Filter",PRespCenter);`
- codeunit/Codeunit50100.txt:751 [data_or_transaction] `UserSetup.SETFILTER("P2B User Level",'<>%1',GlobalLevel[LVi_Counter]);`
- codeunit/Codeunit50100.txt:752 [branch] `IF UserSetup.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:755 [branch] `IF PAGE.RUNMODAL(119,UserSetup) = ACTION::LookupOK THEN`
- codeunit/Codeunit50100.txt:761 [branch] `ELSE`
- codeunit/Codeunit50100.txt:763 [data_or_transaction] `ERROR('User ID P2B not defined for Global Level ' + GlobalLevel[LVi_Counter]);`
- codeunit/Codeunit50100.txt:765 [branch] `ELSE`
- codeunit/Codeunit50100.txt:766 [data_or_transaction] `ERROR('User ID P2B not defined for Responsibility Center ' + PRespCenter);`
- codeunit/Codeunit50100.txt:768 [branch] `UNTIL (LVi_Counter = ARRAYLEN(GlobalLevel)) OR (LVb_Found);`
- codeunit/Codeunit50100.txt:769 [branch] `IF LVb_Found = FALSE THEN`

### Codeunit 50100 / IsSupervisorLevel
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:779 [branch] `IF PLevel = SupervisorLevel[LVi_Counter] THEN`

### Codeunit 50100 / ExistCurrentApproval
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:792 [branch] `IF SELECTSTR(LVi_Counter,PCurrentApprovals) = PUserID THEN`

### Codeunit 50100 / SetViewWorkflow
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:808 [data_or_transaction] `WorkflowP2B.SETFILTER(Requester,PRespCenterCode);`
- codeunit/Codeunit50100.txt:809 [data_or_transaction] `WorkflowP2B.SETFILTER("Sub Dept. Requester",PUserVariant);`
- codeunit/Codeunit50100.txt:810 [branch] `IF WorkflowP2B.FINDSET THEN`
- codeunit/Codeunit50100.txt:811 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:813 [branch] `IF LAppendData THEN`
- codeunit/Codeunit50100.txt:816 [data_or_transaction] `TRANSFERFIELDS(WorkflowP2B);`
- codeunit/Codeunit50100.txt:819 [branch] `UNTIL WorkflowP2B.NEXT = 0;`

### Codeunit 50100 / InitializeWorkflow
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:827 [data_or_transaction] `TESTFIELD(Status,Status::Open);`
- codeunit/Codeunit50100.txt:828 [data_or_transaction] `TESTFIELD("Document Type");`
- codeunit/Codeunit50100.txt:829 [data_or_transaction] `TESTFIELD("Warehouse Code");`
- codeunit/Codeunit50100.txt:830 [data_or_transaction] `TESTFIELD(Requester);`
- codeunit/Codeunit50100.txt:831 [data_or_transaction] `TESTFIELD(Owner);`
- codeunit/Codeunit50100.txt:832 [data_or_transaction] `TESTFIELD("User ID Requester");`

### Codeunit 50100 / InitializeWorkflowStep
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:847 [data_or_transaction] `Rec_P2BWorkflowSetupLine.SETRANGE("P2B Workflow ID", Rec."P2B Workflow ID");`
- codeunit/Codeunit50100.txt:848 [branch] `IF Rec_P2BWorkflowSetupLine.FINDSET THEN`
- codeunit/Codeunit50100.txt:849 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:850 [branch] `IF Rec_P2BWorkflowSetupLine."User Level" <> '' THEN BEGIN`
- codeunit/Codeunit50100.txt:861 [branch] `UNTIL Rec_P2BWorkflowSetupLine.NEXT = 0;`
- codeunit/Codeunit50100.txt:867 [branch] `IF "Step 01" <> '' THEN`
- codeunit/Codeunit50100.txt:872 [branch] `IF "Step 02" <> '' THEN`
- codeunit/Codeunit50100.txt:877 [branch] `IF "Step 03" <> '' THEN`
- codeunit/Codeunit50100.txt:882 [branch] `IF "Step 04" <> '' THEN`
- codeunit/Codeunit50100.txt:887 [branch] `IF "Step 05" <> '' THEN`
- codeunit/Codeunit50100.txt:892 [branch] `IF "Step 06" <> '' THEN`
- codeunit/Codeunit50100.txt:897 [branch] `IF "Step 07" <> '' THEN`
- codeunit/Codeunit50100.txt:902 [branch] `IF "Step 08" <> '' THEN`
- codeunit/Codeunit50100.txt:907 [branch] `IF "Step 09" <> '' THEN`
- codeunit/Codeunit50100.txt:912 [branch] `IF "Step 10" <> '' THEN`
- codeunit/Codeunit50100.txt:918 [branch] `IF "Step 11" <> '' THEN`
- codeunit/Codeunit50100.txt:923 [branch] `IF "Step 12" <> '' THEN`
- codeunit/Codeunit50100.txt:928 [branch] `IF "Step 13" <> '' THEN`
- codeunit/Codeunit50100.txt:933 [branch] `IF "Step 14" <> '' THEN`
- codeunit/Codeunit50100.txt:938 [branch] `IF "Step 15" <> '' THEN`
- codeunit/Codeunit50100.txt:943 [branch] `IF "Step 16" <> '' THEN`
- codeunit/Codeunit50100.txt:948 [branch] `IF "Step 17" <> '' THEN`
- codeunit/Codeunit50100.txt:953 [branch] `IF "Step 18" <> '' THEN`
- codeunit/Codeunit50100.txt:958 [branch] `IF "Step 19" <> '' THEN`
- codeunit/Codeunit50100.txt:963 [branch] `IF "Step 20" <> '' THEN`

### Codeunit 50100 / ProcessWorkflow
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:985 [data_or_transaction] `TESTFIELD("Document Type");`
- codeunit/Codeunit50100.txt:986 [data_or_transaction] `TESTFIELD("Warehouse Code");`
- codeunit/Codeunit50100.txt:987 [data_or_transaction] `TESTFIELD(Requester);`
- codeunit/Codeunit50100.txt:988 [data_or_transaction] `TESTFIELD(Owner);`
- codeunit/Codeunit50100.txt:989 [data_or_transaction] `TESTFIELD("User ID Requester");`
- codeunit/Codeunit50100.txt:991 [data_or_transaction] `WorkflowP2B.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit50100.txt:992 [data_or_transaction] `WorkflowP2B.SETRANGE(Requester,Requester);`
- codeunit/Codeunit50100.txt:993 [data_or_transaction] `WorkflowP2B.SETRANGE("Sub Dept. Requester",Variant);`
- codeunit/Codeunit50100.txt:994 [data_or_transaction] `WorkflowP2B.SETRANGE(Owner,Owner);`
- codeunit/Codeunit50100.txt:995 [data_or_transaction] `WorkflowP2B.SETRANGE("Sub Dept. Owner","Variant Owner");`
- codeunit/Codeunit50100.txt:996 [data_or_transaction] `WorkflowP2B.SETRANGE(Confirmation, Confirmation);`
- codeunit/Codeunit50100.txt:997 [data_or_transaction] `WorkflowP2B.SETRANGE("Warehouse Code","Warehouse Code");`
- codeunit/Codeunit50100.txt:998 [branch] `IF WorkflowP2B.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:1007 [data_or_transaction] `WorkflowP2BLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- codeunit/Codeunit50100.txt:1008 [branch] `IF WorkflowP2BLine.FINDFIRST THEN BEGIN`
- codeunit/Codeunit50100.txt:1009 [branch] `IF GVarOldStep = WorkflowP2BLine."User Level" THEN  //IF GVarOldStep = WorkflowP2B."Step 01" THEN`
- codeunit/Codeunit50100.txt:1011 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1013 [branch] `END ELSE`
- codeunit/Codeunit50100.txt:1014 [data_or_transaction] `ERROR('Cannot find P2B Workflow Setup Line.');`
- codeunit/Codeunit50100.txt:1016 [branch] `IF GVarStatus = GVarStatus::Open THEN`
- codeunit/Codeunit50100.txt:1029 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1030 [branch] `IF GVarStatus = GVarStatus::Release THEN`
- codeunit/Codeunit50100.txt:1042 [branch] `IF ("Current Step" = '') OR ("Current Step" = 'FINISH') THEN`
- codeunit/Codeunit50100.txt:1044 [state_assignment] `Status := Status::Approve;`
- codeunit/Codeunit50100.txt:1051 [branch] `END ELSE`
- codeunit/Codeunit50100.txt:1061 [branch] `IF GetNextStep("Current Step") <> '' THEN BEGIN`
- codeunit/Codeunit50100.txt:1071 [branch] `END ELSE`
- codeunit/Codeunit50100.txt:1081 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1082 [branch] `IF GVarStatus = GVarStatus::Cancel THEN`
- codeunit/Codeunit50100.txt:1094 [branch] `IF ("Posting To"="Posting To"::Loan)AND("Salesperson Code"<>'') THEN`
- codeunit/Codeunit50100.txt:1097 [branch] `END ELSE`
- codeunit/Codeunit50100.txt:1098 [data_or_transaction] `ERROR('Workflow P2B does not exist');`

### Codeunit 50100 / GetAllUserEmailInWorkflow
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:1119 [branch] `IF LVi_Counter = 1 THEN`
- codeunit/Codeunit50100.txt:1130 [branch] `IF Rec_UserSetup."Not Send P2B Notifikasi" THEN`
- codeunit/Codeunit50100.txt:1132 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1136 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1138 [branch] `IF LVi_Counter = 2 THEN`
- codeunit/Codeunit50100.txt:1141 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1152 [branch] `CASE LVi_Counter OF`
- codeunit/Codeunit50100.txt:1156 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1157 [branch] `IF GTempStep[LVi_Counter] = GTempStep[GTempCounter] THEN`
- codeunit/Codeunit50100.txt:1163 [branch] `ELSE`

### Codeunit 50100 / GetPriorStep
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:1181 [branch] `IF CurrentStep = '' THEN`
- codeunit/Codeunit50100.txt:1182 [data_or_transaction] `ERROR('The Current Step cannot be blank');`
- codeunit/Codeunit50100.txt:1185 [data_or_transaction] `Rec_P2BWorkflowLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- codeunit/Codeunit50100.txt:1186 [data_or_transaction] `Rec_P2BWorkflowLine.SETRANGE("User Level", CurrentStep);`
- codeunit/Codeunit50100.txt:1187 [branch] `IF Rec_P2BWorkflowLine.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:1191 [data_or_transaction] `Rec_P2BWorkflowLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- codeunit/Codeunit50100.txt:1192 [data_or_transaction] `Rec_P2BWorkflowLine.SETFILTER("Sequence No.", '<%1', Int_CurrentSeq);`
- codeunit/Codeunit50100.txt:1193 [branch] `IF Rec_P2BWorkflowLine.FINDFIRST THEN BEGIN`
- codeunit/Codeunit50100.txt:1196 [branch] `END ELSE`
- codeunit/Codeunit50100.txt:1197 [data_or_transaction] `ERROR('The Current Step is the first step, there is no prior step');`
- codeunit/Codeunit50100.txt:1201 [branch] `IF CurrentStep = WorkflowP2BLine."User Level" THEN`
- codeunit/Codeunit50100.txt:1202 [data_or_transaction] `ERROR('The Current Step is the first step, there is no prior step');`
- codeunit/Codeunit50100.txt:1203 [branch] `IF CurrentStep = WorkflowP2B."Step 01" THEN`
- codeunit/Codeunit50100.txt:1204 [data_or_transaction] `ERROR('The Current Step is the first step, there is no prior step');`
- codeunit/Codeunit50100.txt:1205 [branch] `IF CurrentStep = WorkflowP2B."Step 02" THEN`
- codeunit/Codeunit50100.txt:1207 [branch] `IF CurrentStep = WorkflowP2B."Step 03" THEN`
- codeunit/Codeunit50100.txt:1209 [branch] `IF CurrentStep = WorkflowP2B."Step 04" THEN`
- codeunit/Codeunit50100.txt:1211 [branch] `IF CurrentStep = WorkflowP2B."Step 05" THEN`
- codeunit/Codeunit50100.txt:1213 [branch] `IF CurrentStep = WorkflowP2B."Step 06" THEN`
- codeunit/Codeunit50100.txt:1215 [branch] `IF CurrentStep = WorkflowP2B."Step 07" THEN`
- codeunit/Codeunit50100.txt:1217 [branch] `IF CurrentStep = WorkflowP2B."Step 08" THEN`
- codeunit/Codeunit50100.txt:1219 [branch] `IF CurrentStep = WorkflowP2B."Step 09" THEN`
- codeunit/Codeunit50100.txt:1221 [branch] `IF CurrentStep = WorkflowP2B."Step 10" THEN`
- codeunit/Codeunit50100.txt:1223 [branch] `IF CurrentStep = WorkflowP2B."Step 11" THEN`
- codeunit/Codeunit50100.txt:1225 [branch] `IF CurrentStep = WorkflowP2B."Step 12" THEN`
- codeunit/Codeunit50100.txt:1227 [branch] `IF CurrentStep = WorkflowP2B."Step 13" THEN`
- codeunit/Codeunit50100.txt:1229 [branch] `IF CurrentStep = WorkflowP2B."Step 14" THEN`
- codeunit/Codeunit50100.txt:1231 [branch] `IF CurrentStep = WorkflowP2B."Step 15" THEN`
- codeunit/Codeunit50100.txt:1233 [branch] `IF CurrentStep = WorkflowP2B."Step 16" THEN`
- codeunit/Codeunit50100.txt:1235 [branch] `IF CurrentStep = WorkflowP2B."Step 17" THEN`
- codeunit/Codeunit50100.txt:1237 [branch] `IF CurrentStep = WorkflowP2B."Step 18" THEN`
- codeunit/Codeunit50100.txt:1239 [branch] `IF CurrentStep = WorkflowP2B."Step 19" THEN`
- codeunit/Codeunit50100.txt:1241 [branch] `IF CurrentStep = WorkflowP2B."Step 20" THEN`

### Codeunit 50100 / GetNextStep
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:1250 [branch] `IF CurrentStep = '' THEN BEGIN`
- codeunit/Codeunit50100.txt:1252 [data_or_transaction] `Rec_P2BWorkflowLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- codeunit/Codeunit50100.txt:1253 [branch] `IF Rec_P2BWorkflowLine.FINDFIRST THEN BEGIN`
- codeunit/Codeunit50100.txt:1256 [branch] `END ELSE BEGIN`
- codeunit/Codeunit50100.txt:1260 [branch] `END ELSE BEGIN`
- codeunit/Codeunit50100.txt:1262 [data_or_transaction] `Rec_P2BWorkflowLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- codeunit/Codeunit50100.txt:1265 [branch] `IF Rec_P2BWorkflowLine.FINDSET THEN BEGIN`
- codeunit/Codeunit50100.txt:1266 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:1268 [branch] `IF (Rec_P2BWorkflowLine."User Level" = CurrentStep) AND (Rec_P2BWorkflowLine."Sequence No." >= gInt_CurrentStepSeqNo) THEN BEGIN`
- codeunit/Codeunit50100.txt:1269 [branch] `IF Rec_P2BWorkflowLine.NEXT > 0 THEN BEGIN`
- codeunit/Codeunit50100.txt:1272 [branch] `IF Rec_P2BWorkflowLine."User Level 2" <> '' THEN`
- codeunit/Codeunit50100.txt:1274 [branch] `IF Rec_P2BWorkflowLine."User Level 3" <> '' THEN`
- codeunit/Codeunit50100.txt:1277 [branch] `END ELSE BEGIN`
- codeunit/Codeunit50100.txt:1283 [branch] `UNTIL Rec_P2BWorkflowLine.NEXT = 0;`
- codeunit/Codeunit50100.txt:1293 [branch] `IF CurrentStep = '' THEN`
- codeunit/Codeunit50100.txt:1295 [branch] `IF CurrentStep = WorkflowP2B."Step 01" THEN`
- codeunit/Codeunit50100.txt:1297 [branch] `IF CurrentStep = WorkflowP2B."Step 02" THEN`
- codeunit/Codeunit50100.txt:1299 [branch] `IF CurrentStep = WorkflowP2B."Step 03" THEN`
- codeunit/Codeunit50100.txt:1301 [branch] `IF CurrentStep = WorkflowP2B."Step 04" THEN`
- codeunit/Codeunit50100.txt:1303 [branch] `IF CurrentStep = WorkflowP2B."Step 05" THEN`
- codeunit/Codeunit50100.txt:1305 [branch] `IF CurrentStep = WorkflowP2B."Step 06" THEN`
- codeunit/Codeunit50100.txt:1307 [branch] `IF CurrentStep = WorkflowP2B."Step 07" THEN`
- codeunit/Codeunit50100.txt:1309 [branch] `IF CurrentStep = WorkflowP2B."Step 08" THEN`
- codeunit/Codeunit50100.txt:1311 [branch] `IF CurrentStep = WorkflowP2B."Step 09" THEN`
- codeunit/Codeunit50100.txt:1313 [branch] `IF CurrentStep = WorkflowP2B."Step 10" THEN`
- codeunit/Codeunit50100.txt:1315 [branch] `IF CurrentStep = WorkflowP2B."Step 11" THEN`
- codeunit/Codeunit50100.txt:1317 [branch] `IF CurrentStep = WorkflowP2B."Step 12" THEN`
- codeunit/Codeunit50100.txt:1319 [branch] `IF CurrentStep = WorkflowP2B."Step 13" THEN`
- codeunit/Codeunit50100.txt:1321 [branch] `IF CurrentStep = WorkflowP2B."Step 14" THEN`
- codeunit/Codeunit50100.txt:1323 [branch] `IF CurrentStep = WorkflowP2B."Step 15" THEN`
- codeunit/Codeunit50100.txt:1325 [branch] `IF CurrentStep = WorkflowP2B."Step 16" THEN`
- codeunit/Codeunit50100.txt:1327 [branch] `IF CurrentStep = WorkflowP2B."Step 17" THEN`
- codeunit/Codeunit50100.txt:1329 [branch] `IF CurrentStep = WorkflowP2B."Step 18" THEN`
- codeunit/Codeunit50100.txt:1331 [branch] `IF CurrentStep = WorkflowP2B."Step 19" THEN`
- codeunit/Codeunit50100.txt:1333 [branch] `IF CurrentStep = WorkflowP2B."Step 20" THEN`

### Codeunit 50100 / UpdateStatusP2BLine
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:1343 [data_or_transaction] `LP2BLine.SETRANGE("Document No.","Doc No.");`
- codeunit/Codeunit50100.txt:1344 [branch] `IF LP2BLine.FINDSET THEN`
- codeunit/Codeunit50100.txt:1345 [data_or_transaction] `LP2BLine.MODIFYALL(Status,Opt_Status);`

### Codeunit 50100 / GetUserApprovalFromList
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:1374 [branch] `IF CurrentStep <> '' THEN BEGIN`
- codeunit/Codeunit50100.txt:1377 [data_or_transaction] `Rec_P2BWorkflowSetupLine.SETRANGE("P2B Workflow ID", WorkflowP2B."P2B Workflow ID");`
- codeunit/Codeunit50100.txt:1378 [data_or_transaction] `Rec_P2BWorkflowSetupLine.SETRANGE("Sequence No.", gInt_NextStepSeqNo);`
- codeunit/Codeunit50100.txt:1379 [data_or_transaction] `Rec_P2BWorkflowSetupLine.SETRANGE("User Level", CurrentStep);`
- codeunit/Codeunit50100.txt:1382 [branch] `IF Rec_P2BWorkflowSetupLine."User Level 2" <> '' THEN`
- codeunit/Codeunit50100.txt:1384 [branch] `IF Rec_P2BWorkflowSetupLine."User Level 3" <> '' THEN`
- codeunit/Codeunit50100.txt:1394 [data_or_transaction] `LP2BLog.SETFILTER("P2B No.",PDocNo);`
- codeunit/Codeunit50100.txt:1395 [data_or_transaction] `LP2BLog.SETFILTER(Reason,'EMAIL');`
- codeunit/Codeunit50100.txt:1396 [data_or_transaction] `LP2BLog.SETFILTER(Status,'<>%1',LP2BLog.Status::Open);`
- codeunit/Codeunit50100.txt:1397 [data_or_transaction] `LP2BLog.SETFILTER("Next Step",'%1',Cod_StepSummary);`
- codeunit/Codeunit50100.txt:1398 [data_or_transaction] `LP2BLog.SETRANGE("Sequence No.", gInt_NextStepSeqNo);  //T24.12`
- codeunit/Codeunit50100.txt:1400 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:1401 [data_or_transaction] `LP2BLog.SETFILTER("User Email", '<>%1', '');`
- codeunit/Codeunit50100.txt:1403 [branch] `IF PCurrentOnly THEN`
- codeunit/Codeunit50100.txt:1405 [branch] `IF LP2BLog.FINDSET THEN`
- codeunit/Codeunit50100.txt:1406 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:1411 [branch] `IF (WorkflowP2B.Requester = GetUserP2BRespCenter(LP2BLog."User ID")) THEN`
- codeunit/Codeunit50100.txt:1416 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1417 [branch] `IF (WorkflowP2B.Owner = GetUserP2BRespCenter(LP2BLog."User ID")) THEN`
- codeunit/Codeunit50100.txt:1422 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1424 [branch] `IF LP2BNotificationBySubGroup = 1 THEN     //design awal untuk DIVISI4`
- codeunit/Codeunit50100.txt:1428 [branch] `IF HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution) THEN`
- codeunit/Codeunit50100.txt:1430 [branch] `IF IsMoreThanOneSubGroup(PDocNo) THEN`
- codeunit/Codeunit50100.txt:1435 [branch] `IF VOneSubDept AND (VSubDept='4B') THEN`
- codeunit/Codeunit50100.txt:1437 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1442 [branch] `IF PResult = 'USERNAME' THEN`
- codeunit/Codeunit50100.txt:1447 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:1452 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1457 [branch] `IF PResult = 'USERNAME' THEN`
- codeunit/Codeunit50100.txt:1462 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:1468 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1470 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1475 [branch] `IF PResult = 'USERNAME' THEN`
- codeunit/Codeunit50100.txt:1480 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:1485 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1490 [branch] `IF PResult = 'USERNAME' THEN`
- codeunit/Codeunit50100.txt:1495 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:1500 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1505 [branch] `IF PResult = 'USERNAME' THEN`
- codeunit/Codeunit50100.txt:1510 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:1524 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1525 [branch] `BEGIN //IF not IsMoreThanOneSubGroup(PDocNo) THEN`
- codeunit/Codeunit50100.txt:1527 [data_or_transaction] `LP2BLine.SETFILTER("Document No.",PDocNo);`
- codeunit/Codeunit50100.txt:1528 [data_or_transaction] `LP2BLine.SETFILTER("Item No.",'<>''''');`
- codeunit/Codeunit50100.txt:1530 [branch] `IF IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID")) THEN`
- codeunit/Codeunit50100.txt:1534 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:1535 [branch] `IF ExistUserID(LP2BLog."User ID",LP2BLine."User ID Responsibility") THEN`
- codeunit/Codeunit50100.txt:1538 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1540 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:1545 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:1551 [branch] `UNTIL (LP2BLine.NEXT=0)OR(LFound);`
- codeunit/Codeunit50100.txt:1553 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1554 [branch] `IF IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID")) THEN`
- codeunit/Codeunit50100.txt:1556 [branch] `IF LP2BLine.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:1558 [branch] `IF LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility") THEN`
- codeunit/Codeunit50100.txt:1560 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1562 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:1567 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:1572 [branch] `END ELSE`
- codeunit/Codeunit50100.txt:1573 [branch] `IF (GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0) THEN`
- codeunit/Codeunit50100.txt:1575 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1577 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:1582 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:1592 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1595 [branch] `IF (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0) THEN     //new codes`
- codeunit/Codeunit50100.txt:1599 [branch] `IF VOneSubDept AND (VSubDept='4B') THEN`
- codeunit/Codeunit50100.txt:1601 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1606 [branch] `IF PResult = 'USERNAME' THEN`
- codeunit/Codeunit50100.txt:1611 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:1616 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1621 [branch] `IF PResult = 'USERNAME' THEN`
- codeunit/Codeunit50100.txt:1626 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:1632 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1634 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1639 [branch] `IF PResult = 'USERNAME' THEN`
- codeunit/Codeunit50100.txt:1644 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:1649 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1654 [branch] `IF PResult = 'USERNAME' THEN`
- codeunit/Codeunit50100.txt:1659 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:1666 [branch] `END ELSE //END FDR 11 Feb 2011 Mod. Restrukturisasi Div 4`
- codeunit/Codeunit50100.txt:1670 [data_or_transaction] `LP2BLine.SETFILTER("Document No.",PDocNo);`
- codeunit/Codeunit50100.txt:1671 [data_or_transaction] `LP2BLine.SETFILTER("Item No.",'<>''''');`
- codeunit/Codeunit50100.txt:1673 [branch] `IF IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID")) THEN`
- codeunit/Codeunit50100.txt:1675 [data_or_transaction] `LP2BLine.SETFILTER("User ID Responsibility",LP2BLog."User ID");`
- codeunit/Codeunit50100.txt:1676 [branch] `IF LP2BLine.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:1678 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1680 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:1685 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:1692 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1693 [branch] `IF IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID")) THEN`
- codeunit/Codeunit50100.txt:1695 [branch] `IF LP2BLine.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:1697 [branch] `IF LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility") THEN`
- codeunit/Codeunit50100.txt:1699 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1701 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:1706 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:1711 [branch] `END ELSE`
- codeunit/Codeunit50100.txt:1712 [branch] `IF (GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0) THEN`
- codeunit/Codeunit50100.txt:1714 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1716 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:1721 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:1729 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1731 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1733 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:1738 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:1746 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1747 [branch] `BEGIN //IF LP2BNotificationBySubGroup = 0 THEN bukan divisi4`
- codeunit/Codeunit50100.txt:1749 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1751 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:1756 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:1763 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1770 [branch] `IF (GetNextStep(CurrentStep) = '') AND (PResult = 'EMAIL') AND (CurrentStep='SALES ADMIN') THEN`
- codeunit/Codeunit50100.txt:1771 [branch] `IF GetFlagBySystemFromDocNo(LP2BLog."P2B No.") THEN`
- codeunit/Codeunit50100.txt:1773 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1776 [branch] `IF STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0 THEN`
- codeunit/Codeunit50100.txt:1779 [branch] `IF  GetDeptCodeByP2BNo(PDocNo)='104-B' THEN`
- codeunit/Codeunit50100.txt:1781 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1786 [branch] `IF PResult = 'USERNAME' THEN`
- codeunit/Codeunit50100.txt:1791 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:1796 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1801 [branch] `IF PResult = 'USERNAME' THEN`
- codeunit/Codeunit50100.txt:1806 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:1811 [branch] `END ELSE BEGIN`
- codeunit/Codeunit50100.txt:1812 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1817 [branch] `IF PResult = 'USERNAME' THEN`
- codeunit/Codeunit50100.txt:1822 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:1827 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1832 [branch] `IF PResult = 'USERNAME' THEN`
- codeunit/Codeunit50100.txt:1837 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:1846 [branch] `IF LVb_AddDetail THEN`
- codeunit/Codeunit50100.txt:1848 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1850 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:1855 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:1862 [branch] `UNTIL (LP2BLog.NEXT = 0)`
- codeunit/Codeunit50100.txt:1863 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1864 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:1866 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1867 [data_or_transaction] `ERROR('Tidak ada user approval dalam list informasi document P2B');`
- codeunit/Codeunit50100.txt:1869 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1870 [branch] `IF LP2BLog.FINDLAST THEN`
- codeunit/Codeunit50100.txt:1878 [data_or_transaction] `LP2BLog.SETFILTER("P2B No.",PDocNo);`
- codeunit/Codeunit50100.txt:1879 [data_or_transaction] `LP2BLog.SETFILTER(Reason,'EMAIL');`
- codeunit/Codeunit50100.txt:1880 [data_or_transaction] `LP2BLog.SETFILTER(Status,'<>%1',LP2BLog.Status::Open);`
- codeunit/Codeunit50100.txt:1882 [data_or_transaction] `LP2BLog.SETRANGE("Line No.",0,MaxLineNo);`
- codeunit/Codeunit50100.txt:1883 [branch] `IF LP2BLog.FINDSET THEN`
- codeunit/Codeunit50100.txt:1884 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:1888 [branch] `IF (WorkflowP2B.Requester = GetUserP2BRespCenter(LP2BLog."User ID")) THEN`
- codeunit/Codeunit50100.txt:1893 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1894 [branch] `IF (WorkflowP2B.Owner = GetUserP2BRespCenter(LP2BLog."User ID")) THEN`
- codeunit/Codeunit50100.txt:1899 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1902 [branch] `IF LP2BNotificationBySubGroup = 1 THEN`
- codeunit/Codeunit50100.txt:1906 [branch] `IF HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution) THEN    //T24.07`
- codeunit/Codeunit50100.txt:1908 [branch] `IF IsMoreThanOneSubGroup(PDocNo) THEN`
- codeunit/Codeunit50100.txt:1912 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:1915 [branch] `IF LVs_SpvGlobalRespCenter <> '' THEN`
- codeunit/Codeunit50100.txt:1918 [branch] `IF LVb_Found THEN`
- codeunit/Codeunit50100.txt:1920 [branch] `IF LVs_SpvLevelRespCenter = SELECTSTR(LVi_Counter,LStepWorkflowSubstitution) THEN`
- codeunit/Codeunit50100.txt:1922 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1924 [branch] `IF PResult = 'USERNAME' THEN`
- codeunit/Codeunit50100.txt:1926 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:1929 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1931 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1936 [branch] `IF PResult = 'USERNAME' THEN`
- codeunit/Codeunit50100.txt:1941 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:1949 [branch] `UNTIL (LVi_Counter = LVi_CountUserLevel);`
- codeunit/Codeunit50100.txt:1952 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1955 [data_or_transaction] `LP2BLine.SETFILTER("Document No.",PDocNo);`
- codeunit/Codeunit50100.txt:1957 [branch] `IF IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID")) THEN`
- codeunit/Codeunit50100.txt:1959 [data_or_transaction] `LP2BLine.SETFILTER("User ID Responsibility",LP2BLog."User ID");`
- codeunit/Codeunit50100.txt:1960 [branch] `IF LP2BLine.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:1962 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1964 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:1969 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:1976 [branch] `ELSE`
- codeunit/Codeunit50100.txt:1977 [branch] `IF IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID")) THEN`
- codeunit/Codeunit50100.txt:1979 [branch] `IF LP2BLine.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:1981 [branch] `IF LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility") THEN`
- codeunit/Codeunit50100.txt:1983 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:1985 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:1990 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:1995 [branch] `END ELSE`
- codeunit/Codeunit50100.txt:1996 [branch] `IF (GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0) THEN`
- codeunit/Codeunit50100.txt:1998 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:2000 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:2005 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:2015 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2019 [data_or_transaction] `LP2BLine.SETFILTER("Document No.",PDocNo);`
- codeunit/Codeunit50100.txt:2021 [branch] `IF IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID")) THEN`
- codeunit/Codeunit50100.txt:2023 [data_or_transaction] `LP2BLine.SETFILTER("User ID Responsibility",LP2BLog."User ID");`
- codeunit/Codeunit50100.txt:2024 [branch] `IF LP2BLine.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:2026 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:2028 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:2033 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:2040 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2041 [branch] `IF IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID")) THEN`
- codeunit/Codeunit50100.txt:2043 [branch] `IF LP2BLine.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:2045 [branch] `IF LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility") THEN`
- codeunit/Codeunit50100.txt:2047 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:2049 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:2054 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:2059 [branch] `END ELSE`
- codeunit/Codeunit50100.txt:2060 [branch] `IF (GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0) THEN`
- codeunit/Codeunit50100.txt:2062 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:2064 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:2069 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:2077 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2079 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:2081 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:2086 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:2094 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2097 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:2099 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:2104 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:2111 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2114 [branch] `IF GetNextStep(CurrentStep) = '' THEN`
- codeunit/Codeunit50100.txt:2115 [branch] `IF GetFlagBySystemFromDocNo(LP2BLog."P2B No.") THEN`
- codeunit/Codeunit50100.txt:2117 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2120 [branch] `IF LVb_AddDetail THEN`
- codeunit/Codeunit50100.txt:2122 [branch] `IF PResult = 'USERID' THEN`
- codeunit/Codeunit50100.txt:2124 [branch] `IF PResult = 'USERNAME' THEN BEGIN`
- codeunit/Codeunit50100.txt:2129 [branch] `IF PResult = 'EMAIL' THEN BEGIN`
- codeunit/Codeunit50100.txt:2136 [branch] `UNTIL (LP2BLog.NEXT = 0)`
- codeunit/Codeunit50100.txt:2137 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2138 [branch] `IF PResult = 'EMAIL' THEN`
- codeunit/Codeunit50100.txt:2140 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2141 [data_or_transaction] `ERROR('Tidak ada user approval dalam list informasi document P2B');`

### Codeunit 50100 / SendEmail
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:2183 [branch] `IF (STRPOS(StrGetServerName,'dtsnavision5')=0)AND(SMTPMailSetup."SMTP Server"='Venus') THEN`
- codeunit/Codeunit50100.txt:2184 [data_or_transaction] `ERROR('Server Mail ke Live..');`
- codeunit/Codeunit50100.txt:2203 [branch] `IF UserAdministrator <> '' THEN`
- codeunit/Codeunit50100.txt:2213 [branch] `IF InvtSetup."P2B Send Email Previous Step" THEN`
- codeunit/Codeunit50100.txt:2215 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2218 [branch] `IF PCurrentStep = '' THEN BEGIN`
- codeunit/Codeunit50100.txt:2221 [branch] `END ELSE BEGIN`
- codeunit/Codeunit50100.txt:2227 [branch] `IF LRecipient <> '' THEN`
- codeunit/Codeunit50100.txt:2229 [branch] `IF LUserNameHasBeenApproval <> '' THEN`
- codeunit/Codeunit50100.txt:2234 [branch] `IF STRPOS(PCurrentApproval,',') > 0 THEN`
- codeunit/Codeunit50100.txt:2239 [branch] `IF (GetNextStep(PCurrentStep) = '') THEN`
- codeunit/Codeunit50100.txt:2245 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2248 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2253 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2259 [branch] `IF PCurrentStatus = PCurrentStatus::Approve THEN  //new codes`
- codeunit/Codeunit50100.txt:2269 [branch] `IF PVariant = '' THEN`
- codeunit/Codeunit50100.txt:2271 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2274 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2276 [branch] `IF PCurrentStatus = PCurrentStatus::Cancel THEN   //new codes`
- codeunit/Codeunit50100.txt:2285 [data_or_transaction] `LCommentLine.SETFILTER("Table Name",'P2B');`
- codeunit/Codeunit50100.txt:2286 [data_or_transaction] `LCommentLine.SETFILTER("No.",PDocNo);`
- codeunit/Codeunit50100.txt:2287 [data_or_transaction] `LCommentLine.SETFILTER("User ID",PSender);`
- codeunit/Codeunit50100.txt:2291 [branch] `IF PVariant = '' THEN`
- codeunit/Codeunit50100.txt:2293 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2296 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2301 [branch] `IF PVariant = '' THEN`
- codeunit/Codeunit50100.txt:2303 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2308 [data_or_transaction] `LP2BLine.SETFILTER("Document No.",PDocNo);`
- codeunit/Codeunit50100.txt:2309 [data_or_transaction, branch] `IF LP2BLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:2310 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:2312 [data_or_transaction] `LItemVariant.SETFILTER(Description,LP2BLine."Item Category Code");`
- codeunit/Codeunit50100.txt:2313 [data_or_transaction, branch] `IF NOT LItemVariant.FIND('-') THEN`
- codeunit/Codeunit50100.txt:2321 [branch] `UNTIL LP2BLine.NEXT = 0;`
- codeunit/Codeunit50100.txt:2322 [branch] `IF LItemVariant.COUNT >10 THEN`
- codeunit/Codeunit50100.txt:2326 [data_or_transaction, branch] `IF LItemVariant.FIND('-') THEN`
- codeunit/Codeunit50100.txt:2327 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:2329 [branch] `UNTIL LItemVariant.NEXT=0;`
- codeunit/Codeunit50100.txt:2331 [branch] `END ELSE`
- codeunit/Codeunit50100.txt:2335 [data_or_transaction, branch] `IF LItemVariant.FIND('-') THEN`
- codeunit/Codeunit50100.txt:2336 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:2338 [branch] `UNTIL LItemVariant.NEXT=0;`
- codeunit/Codeunit50100.txt:2343 [branch] `IF (LUserNameHasBeenApproval <> '') AND (PCurrentStatus <> PCurrentStatus::Cancel) AND (PCurrentStatus <> PCurrentStatus::Approve) THEN //new codes`
- codeunit/Codeunit50100.txt:2350 [branch] `IF PCurrentStatus <> PCurrentStatus::Cancel THEN  //new codes`
- codeunit/Codeunit50100.txt:2356 [data_or_transaction] `rDimVal.SETFILTER(Code,'%1', LP2BHeader."Department Code") ;`
- codeunit/Codeunit50100.txt:2357 [branch] `IF rDimVal.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:2360 [branch] `IF LP2BHeader."Posting To" =  LP2BHeader."Posting To"::"Item Journal" THEN BEGIN`
- codeunit/Codeunit50100.txt:2378 [data_or_transaction] `LP2BLine.SETFILTER("Document No.",PDocNo);`
- codeunit/Codeunit50100.txt:2379 [data_or_transaction, branch] `IF LP2BLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:2380 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:2386 [branch] `UNTIL LP2BLine.NEXT = 0;`
- codeunit/Codeunit50100.txt:2410 [branch] `IF Recipient <> '' THEN`
- codeunit/Codeunit50100.txt:2423 [branch] `IF InvtSetup."P2B Send Email Previous Step" THEN`
- codeunit/Codeunit50100.txt:2430 [branch] `IF LRecipient <> '' THEN`

### Codeunit 50100 / SendEmailToSalesperson
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:2456 [branch] `IF (STRPOS(StrGetServerName,'dtsnavision5')=0)AND(SMTPMailSetup."SMTP Server"='Venus') THEN`
- codeunit/Codeunit50100.txt:2457 [data_or_transaction] `ERROR('Server Mail ke Live..');`
- codeunit/Codeunit50100.txt:2472 [branch] `IF LP2BHeader."Loan-to Customer No." <> '' THEN`
- codeunit/Codeunit50100.txt:2477 [branch] `IF PCurrentStatus = PCurrentStatus::Cancel THEN`
- codeunit/Codeunit50100.txt:2484 [data_or_transaction] `LCommentLine.SETFILTER("Table Name",'P2B');`
- codeunit/Codeunit50100.txt:2485 [data_or_transaction] `LCommentLine.SETFILTER("No.",PDocNo);`
- codeunit/Codeunit50100.txt:2486 [data_or_transaction] `LCommentLine.SETFILTER("User ID",PSender);`
- codeunit/Codeunit50100.txt:2490 [branch] `IF PVariant = '' THEN`
- codeunit/Codeunit50100.txt:2492 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2495 [branch] `ELSE IF PCurrentStatus = PCurrentStatus::Approve THEN`
- codeunit/Codeunit50100.txt:2502 [branch] `IF PVariant = '' THEN`
- codeunit/Codeunit50100.txt:2504 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2507 [branch] `ELSE IF GVarOldStep=TextDefaultFirstStep THEN`
- codeunit/Codeunit50100.txt:2513 [branch] `IF PVariant = '' THEN`
- codeunit/Codeunit50100.txt:2515 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2520 [branch] `IF LP2BHeader."Loan-to Customer No." <> '' THEN`
- codeunit/Codeunit50100.txt:2536 [branch] `IF LSubject<>'' THEN`

### Codeunit 50100 / SetGlobalTempLogEmail
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / SetGlobalTempLogEmailNotif
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / SetGlobalTempLogSequence
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / GetUserEmail
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:2566 [branch] `IF PUserID <> '' THEN BEGIN`
- codeunit/Codeunit50100.txt:2567 [branch] `IF Rec_UserSetup.GET(PUserID) THEN BEGIN`
- codeunit/Codeunit50100.txt:2568 [branch] `IF Rec_UserSetup."P2B User Email" <> '' THEN`
- codeunit/Codeunit50100.txt:2570 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2571 [data_or_transaction] `ERROR(Text50000,PUserID);`
- codeunit/Codeunit50100.txt:2572 [branch] `END ELSE`
- codeunit/Codeunit50100.txt:2573 [data_or_transaction] `ERROR(Text50001,PUserID);`
- codeunit/Codeunit50100.txt:2592 [branch] `IF NOT LADORec.EOF THEN`
- codeunit/Codeunit50100.txt:2597 [branch] `IF Result='' THEN`
- codeunit/Codeunit50100.txt:2598 [data_or_transaction] `ERROR('Email %1 tidak terdaftar di V_UserEmailNavision..',PUserID);`

### Codeunit 50100 / GetUserName
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:2616 [data_or_transaction] `User.SETRANGE("User Name",PUserID);`
- codeunit/Codeunit50100.txt:2617 [branch] `IF User.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:2619 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2620 [branch] `IF Salesperson.GET(PUserID) THEN`

### Codeunit 50100 / GetUserApproval
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:2645 [branch] `IF CurrentStep = '' THEN`
- codeunit/Codeunit50100.txt:2652 [data_or_transaction] `gRec_TempP2BWFLine.SETRANGE("P2B Workflow ID", "P2B Workflow ID");`
- codeunit/Codeunit50100.txt:2653 [data_or_transaction] `gRec_TempP2BWFLine.SETRANGE("User Level", CurrentStep);`
- codeunit/Codeunit50100.txt:2654 [data_or_transaction] `gRec_TempP2BWFLine.SETRANGE("Step Ctr", gInt_GlobalCtr);`
- codeunit/Codeunit50100.txt:2658 [data_or_transaction] `Rec_P2BWorkflowLine.SETRANGE("P2B Workflow ID", "P2B Workflow ID");`
- codeunit/Codeunit50100.txt:2659 [data_or_transaction] `Rec_P2BWorkflowLine.SETRANGE("Sequence No.", gRec_TempP2BWFLine."Sequence No.");`
- codeunit/Codeunit50100.txt:2661 [branch] `IF Rec_P2BWorkflowLine.FINDFIRST THEN BEGIN`
- codeunit/Codeunit50100.txt:2662 [branch] `CASE Rec_P2BWorkflowLine."P2B Responsibility Type" OF`
- codeunit/Codeunit50100.txt:2665 [data_or_transaction] `UserSetup.SETRANGE("P2B Resp. Ctr. Filter",Requester);`
- codeunit/Codeunit50100.txt:2670 [data_or_transaction] `UserSetup.SETRANGE("P2B Resp. Ctr. Filter",Owner);`
- codeunit/Codeunit50100.txt:2675 [data_or_transaction] `UserSetup.SETRANGE("P2B Resp. Ctr. Filter",Confirmation);`
- codeunit/Codeunit50100.txt:2678 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2681 [branch] `END ELSE`
- codeunit/Codeunit50100.txt:2686 [branch] `IF STRPOS(CurrentStep,Constanta1) > 0 THEN BEGIN`
- codeunit/Codeunit50100.txt:2687 [data_or_transaction] `UserSetup.SETFILTER("P2B Resp. Ctr. Filter",Requester);`
- codeunit/Codeunit50100.txt:2689 [branch] `END ELSE IF STRPOS(CurrentStep,Constanta2) > 0 THEN BEGIN`
- codeunit/Codeunit50100.txt:2690 [data_or_transaction] `UserSetup.SETFILTER("P2B Resp. Ctr. Filter",Owner);`
- codeunit/Codeunit50100.txt:2692 [branch] `END ELSE IF STRPOS(CurrentStep,Constanta3) > 0 THEN BEGIN`
- codeunit/Codeunit50100.txt:2693 [data_or_transaction] `UserSetup.SETFILTER("P2B Resp. Ctr. Filter",Confirmation);`
- codeunit/Codeunit50100.txt:2695 [branch] `END ELSE`
- codeunit/Codeunit50100.txt:2700 [branch] `IF LVs_GroupLevel = '' THEN`
- codeunit/Codeunit50100.txt:2709 [branch] `IF Rec_P2BWorkflowLine."User Level 2" <> '' THEN BEGIN`
- codeunit/Codeunit50100.txt:2713 [branch] `IF Rec_P2BWorkflowLine."User Level 3" <> '' THEN BEGIN`
- codeunit/Codeunit50100.txt:2719 [data_or_transaction] `UserSetup.SETFILTER("P2B User Level",Cod_UserLvFilter);`
- codeunit/Codeunit50100.txt:2722 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2725 [data_or_transaction] `LRespCenter.SETRANGE(Code,LVs_GroupLevel);`
- codeunit/Codeunit50100.txt:2726 [branch] `IF LRespCenter.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:2734 [branch] `IF (LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."User Level")) THEN`
- codeunit/Codeunit50100.txt:2737 [branch] `IF Rec_P2BWorkflowLine."User Level 2" <> '' THEN BEGIN`
- codeunit/Codeunit50100.txt:2739 [branch] `IF (LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."User Level 2")) THEN`
- codeunit/Codeunit50100.txt:2743 [branch] `IF Rec_P2BWorkflowLine."User Level 3" <> '' THEN BEGIN`
- codeunit/Codeunit50100.txt:2745 [branch] `IF (LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."User Level 3")) THEN`
- codeunit/Codeunit50100.txt:2749 [branch] `IF STRPOS(LVs_UserLevel,',') > 0 THEN`
- codeunit/Codeunit50100.txt:2756 [branch] `IF LVi_CountUserLevel > 3 THEN`
- codeunit/Codeunit50100.txt:2757 [data_or_transaction] `ERROR('Maximum Level in Step is 3');`
- codeunit/Codeunit50100.txt:2759 [branch] `IF Cod_P2BUserLvFilter = '' THEN BEGIN  //T24.10  modif for new P2B Mex Approval Setup`
- codeunit/Codeunit50100.txt:2762 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:2765 [branch] `IF LVb_Found THEN BEGIN`
- codeunit/Codeunit50100.txt:2768 [branch] `IF (LVs_StepLevel[LVi_CountStepLevel]='MM') AND (LVs_GroupLevel='DIVISI IV') THEN`
- codeunit/Codeunit50100.txt:2772 [branch] `UNTIL (LVi_Counter = LVi_CountUserLevel) OR (LVb_Found = FALSE);`
- codeunit/Codeunit50100.txt:2777 [branch] `IF P2BUserLevelFilter='' THEN`
- codeunit/Codeunit50100.txt:2779 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2782 [data_or_transaction] `UserSetup.SETFILTER("P2B User Level",P2BUserLevelFilter);`
- codeunit/Codeunit50100.txt:2785 [branch] `END ELSE BEGIN`
- codeunit/Codeunit50100.txt:2786 [data_or_transaction] `UserSetup.SETFILTER("P2B User Level",Cod_P2BUserLvFilter);`
- codeunit/Codeunit50100.txt:2791 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2795 [data_or_transaction] `UserSetup.SETFILTER("P2B User Level",LVs_UserLevel);`
- codeunit/Codeunit50100.txt:2799 [branch] `IF LVb_Found = FALSE THEN`
- codeunit/Codeunit50100.txt:2800 [data_or_transaction] `ERROR('User Level in STEP ' + LVs_UserLevel + ' is not defined');       //T24.07`
- codeunit/Codeunit50100.txt:2803 [branch] `IF GVarStatus <> GVarStatus::Open THEN`
- codeunit/Codeunit50100.txt:2805 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2808 [branch] `IF UserSetup.FINDFIRST THEN BEGIN`
- codeunit/Codeunit50100.txt:2810 [branch] `IF UserSetup.COUNT = 1 THEN BEGIN`
- codeunit/Codeunit50100.txt:2819 [branch] `IF P2BNotification THEN BEGIN`
- codeunit/Codeunit50100.txt:2820 [branch] `IF UserSetup."Not Send P2B Notifikasi" THEN`
- codeunit/Codeunit50100.txt:2822 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2827 [branch] `END ELSE IF UserSetup.COUNT > 1 THEN BEGIN`
- codeunit/Codeunit50100.txt:2830 [branch] `IF P2BNotification = P2BNotification::Manual THEN`
- codeunit/Codeunit50100.txt:2835 [branch] `IF FmUserSetup.RUNMODAL = ACTION::LookupOK THEN`
- codeunit/Codeunit50100.txt:2855 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2858 [data_or_transaction] `ERROR('Transaction Aborted ... ');`
- codeunit/Codeunit50100.txt:2861 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2869 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:2879 [branch] `IF P2BNotification THEN BEGIN`
- codeunit/Codeunit50100.txt:2880 [branch] `IF UserSetup."Not Send P2B Notifikasi" THEN`
- codeunit/Codeunit50100.txt:2882 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2889 [branch] `UNTIL UserSetup.NEXT = 0;`
- codeunit/Codeunit50100.txt:2892 [branch] `END ELSE BEGIN`
- codeunit/Codeunit50100.txt:2893 [data_or_transaction] `ERROR('User does not exist.');`
- codeunit/Codeunit50100.txt:2895 [branch] `END ELSE BEGIN`
- codeunit/Codeunit50100.txt:2896 [data_or_transaction] `ERROR('User Level : ' + LVs_UserLevel + ' not defined ');`

### Codeunit 50100 / ResetAllUserEmailInWorkflow
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:2907 [data_or_transaction] `LP2BLog.SETFILTER("P2B No.",PDocNo);`
- codeunit/Codeunit50100.txt:2908 [data_or_transaction] `LP2BLog.SETFILTER(Reason,'EMAIL');`
- codeunit/Codeunit50100.txt:2909 [branch] `IF LP2BLog.FINDSET THEN`
- codeunit/Codeunit50100.txt:2916 [data_or_transaction] `LP2BLog.SETFILTER("Document No.",PDocNo);`
- codeunit/Codeunit50100.txt:2917 [data_or_transaction] `LP2BLog.SETFILTER(Type,'EMAIL');`

### Codeunit 50100 / CreateLogEmail
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:2929 [data_or_transaction] `LP2BLog.SETRANGE("P2B No.",PDocNo);`
- codeunit/Codeunit50100.txt:2932 [data_or_transaction] `LP2BLog.SETFILTER(Reason,'EMAIL');`
- codeunit/Codeunit50100.txt:2933 [branch] `IF LP2BLog.FINDLAST THEN`
- codeunit/Codeunit50100.txt:2935 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2951 [state_assignment] `LP2BLog.Status := PStatus;`
- codeunit/Codeunit50100.txt:2955 [branch] `IF PEmailNotif THEN`
- codeunit/Codeunit50100.txt:2957 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2966 [data_or_transaction] `LP2BLog.SETFILTER("Document No.",PDocNo);`
- codeunit/Codeunit50100.txt:2967 [data_or_transaction] `LP2BLog.SETFILTER(Type,'EMAIL');`
- codeunit/Codeunit50100.txt:2968 [data_or_transaction] `LP2BLog.SETFILTER(Email,PEmail);`
- codeunit/Codeunit50100.txt:2969 [data_or_transaction] `LP2BLog.SETFILTER(After,PCurrentStep);`
- codeunit/Codeunit50100.txt:2970 [data_or_transaction, branch] `IF NOT LP2BLog.FIND('-') THEN BEGIN`
- codeunit/Codeunit50100.txt:2972 [data_or_transaction] `LP2BLog.SETFILTER("Document No.",PDocNo);`
- codeunit/Codeunit50100.txt:2973 [data_or_transaction] `LP2BLog.SETFILTER(Type,'EMAIL');`
- codeunit/Codeunit50100.txt:2974 [data_or_transaction, branch] `IF LP2BLog.FIND('+') THEN`
- codeunit/Codeunit50100.txt:2976 [branch] `ELSE`
- codeunit/Codeunit50100.txt:2986 [state_assignment] `LP2BLog.Status := PStatus;`

### Codeunit 50100 / CreateLogLine
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3004 [data_or_transaction] `LP2BLog.SETFILTER("Document No.",PDocNo);`
- codeunit/Codeunit50100.txt:3005 [data_or_transaction] `LP2BLog.SETFILTER(Type,'LINE');`
- codeunit/Codeunit50100.txt:3006 [data_or_transaction, branch] `IF LP2BLog.FIND('+') THEN`
- codeunit/Codeunit50100.txt:3008 [branch] `ELSE`
- codeunit/Codeunit50100.txt:3017 [state_assignment] `LP2BLog.Status := PStatus;`
- codeunit/Codeunit50100.txt:3024 [state_assignment] `LP2BLog.Quantity := PQuantity;`
- codeunit/Codeunit50100.txt:3031 [branch] `IF (PTypeLine = 'UPDATE') THEN`

### Codeunit 50100 / GetEmail
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3058 [data_or_transaction] `Rec_UserSetup.SETRANGE("User ID", PUserID);`
- codeunit/Codeunit50100.txt:3059 [branch] `IF Rec_UserSetup.FINDFIRST THEN BEGIN`
- codeunit/Codeunit50100.txt:3060 [branch] `IF Rec_UserSetup."P2B User Email" <> '' THEN`
- codeunit/Codeunit50100.txt:3062 [branch] `ELSE`
- codeunit/Codeunit50100.txt:3063 [data_or_transaction] `ERROR(Text50000,PUserID);`
- codeunit/Codeunit50100.txt:3064 [branch] `END ELSE BEGIN`
- codeunit/Codeunit50100.txt:3066 [data_or_transaction] `Rec_Salesperson.SETRANGE(Code, PUserID);`
- codeunit/Codeunit50100.txt:3067 [branch] `IF Rec_Salesperson.FINDFIRST THEN BEGIN`
- codeunit/Codeunit50100.txt:3068 [branch] `IF Rec_Salesperson."E-Mail" <> '' THEN`
- codeunit/Codeunit50100.txt:3070 [branch] `ELSE`
- codeunit/Codeunit50100.txt:3071 [data_or_transaction] `ERROR(Text50002,PUserID);`
- codeunit/Codeunit50100.txt:3072 [branch] `END ELSE`
- codeunit/Codeunit50100.txt:3073 [data_or_transaction] `ERROR(Text50001,PUserID);`
- codeunit/Codeunit50100.txt:3095 [branch] `IF NOT LADORec.EOF THEN`
- codeunit/Codeunit50100.txt:3100 [branch] `IF Result='' THEN`
- codeunit/Codeunit50100.txt:3101 [data_or_transaction] `ERROR('Email %1 tidak terdaftar di V_UserEmailNavision..',PUserID);`

### Codeunit 50100 / GetUserNameRequesterP2B
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3120 [data_or_transaction] `LP2BLog.SETRANGE("P2B No.",PDocNo);`
- codeunit/Codeunit50100.txt:3121 [data_or_transaction] `LP2BLog.SETFILTER(Reason,'%1','EMAIL');`
- codeunit/Codeunit50100.txt:3122 [data_or_transaction] `LP2BLog.SETRANGE(Status,PStatus);`
- codeunit/Codeunit50100.txt:3123 [branch] `IF LP2BLog.FINDFIRST THEN`

### Codeunit 50100 / GetEmailUserP2BTransaction
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3133 [data_or_transaction] `LP2BLog.SETRANGE("P2B No.",PDocNo);`
- codeunit/Codeunit50100.txt:3134 [data_or_transaction] `LP2BLog.SETFILTER(Reason,'%1','EMAIL');`
- codeunit/Codeunit50100.txt:3135 [data_or_transaction] `LP2BLog.SETRANGE(Status,PStatus);`
- codeunit/Codeunit50100.txt:3136 [branch] `IF LP2BLog.FINDFIRST THEN`

### Codeunit 50100 / SetUserAdministrator
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / GetFlagBySystemFromDocNo
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3150 [data_or_transaction] `LP2BHeader.SETFILTER("No.",PDocNo);`
- codeunit/Codeunit50100.txt:3151 [data_or_transaction, branch] `IF LP2BHeader.FIND('-') THEN`

### Codeunit 50100 / GetUserFlagBySystem
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3160 [data_or_transaction] `LUserSetup.SETFILTER("User ID",PUserID);`
- codeunit/Codeunit50100.txt:3161 [data_or_transaction, branch] `IF LUserSetup.FIND('-') THEN`

### Codeunit 50100 / CekNotifikasiSendEmail
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3216 [branch] `IF NOT LADORec.EOF THEN`
- codeunit/Codeunit50100.txt:3218 [branch] `IF retVal = '' THEN`
- codeunit/Codeunit50100.txt:3220 [branch] `ELSE`

### Codeunit 50100 / ExistUserLevel
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3239 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3241 [branch] `IF STRPOS(PUserLevel,UserLevel[LVi_Counter]) > 0 THEN`
- codeunit/Codeunit50100.txt:3246 [branch] `UNTIL (LVi_Counter = ARRAYLEN(UserLevel)) OR (LVb_Found);`

### Codeunit 50100 / ExistUserID
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3259 [branch] `IF PUserID = SELECTSTR(LVi_Counter,PStrUserID) THEN`

### Codeunit 50100 / strReplace
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3271 [branch] `WHILE p <> 0 DO BEGIN`

### Codeunit 50100 / Approved
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3288 [branch] `IF ("Posting To" = "Posting To"::"Item Journal") THEN`
- codeunit/Codeunit50100.txt:3290 [branch] `IF (IsOwner(USERID,Owner)) THEN`
- codeunit/Codeunit50100.txt:3298 [branch] `IF (IsOwner(USERID,Owner)) THEN`
- codeunit/Codeunit50100.txt:3300 [data_or_transaction] `TESTFIELD(Status,Status::Release);`
- codeunit/Codeunit50100.txt:3301 [data_or_transaction] `TESTFIELD("Document Type");`
- codeunit/Codeunit50100.txt:3302 [data_or_transaction] `TESTFIELD("Warehouse Code");`
- codeunit/Codeunit50100.txt:3303 [data_or_transaction] `TESTFIELD(Requester);`
- codeunit/Codeunit50100.txt:3304 [data_or_transaction] `TESTFIELD(Owner);`
- codeunit/Codeunit50100.txt:3305 [data_or_transaction] `TESTFIELD("User ID Requester");`
- codeunit/Codeunit50100.txt:3313 [data_or_transaction] `ERROR('This document has been approved by other person..');`

### Codeunit 50100 / Released
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3336 [data_or_transaction] `TESTFIELD("Document Type");`
- codeunit/Codeunit50100.txt:3337 [data_or_transaction] `TESTFIELD("Warehouse Code");`
- codeunit/Codeunit50100.txt:3338 [data_or_transaction] `TESTFIELD(Requester);`
- codeunit/Codeunit50100.txt:3339 [data_or_transaction] `TESTFIELD(Owner);`
- codeunit/Codeunit50100.txt:3340 [data_or_transaction] `TESTFIELD("User ID Requester");`
- codeunit/Codeunit50100.txt:3341 [branch] `IF "Flag Consumables/Inventaris" = "Flag Consumables/Inventaris"::"Consumables-Inventaris" THEN`
- codeunit/Codeunit50100.txt:3342 [data_or_transaction] `TESTFIELD("Consumables/Inventaris");`
- codeunit/Codeunit50100.txt:3343 [data_or_transaction] `TESTFIELD("Department Code");`
- codeunit/Codeunit50100.txt:3344 [branch] `CASE "Posting To" OF`
- codeunit/Codeunit50100.txt:3354 [branch] `IF Rec."Flag Fisik" = Rec."Flag System" THEN`
- codeunit/Codeunit50100.txt:3355 [data_or_transaction] `ERROR('Pilih salah satu, Proses sistem atau Fisik..');`
- codeunit/Codeunit50100.txt:3356 [state_assignment] `Status := Status::Release;`

### Codeunit 50100 / Canceled
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3374 [data_or_transaction] `TESTFIELD(Status,Status::Release);`
- codeunit/Codeunit50100.txt:3375 [data_or_transaction] `TESTFIELD("Document Type");`
- codeunit/Codeunit50100.txt:3376 [data_or_transaction] `TESTFIELD("Warehouse Code");`
- codeunit/Codeunit50100.txt:3377 [data_or_transaction] `TESTFIELD(Requester);`
- codeunit/Codeunit50100.txt:3378 [data_or_transaction] `TESTFIELD(Owner);`
- codeunit/Codeunit50100.txt:3379 [data_or_transaction] `TESTFIELD("User ID Requester");`
- codeunit/Codeunit50100.txt:3383 [data_or_transaction] `ERROR('This document has been approved by other person..');`
- codeunit/Codeunit50100.txt:3389 [state_assignment] `Status := Status::Cancel;`

### Codeunit 50100 / IsFirstStepMandatory
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3409 [branch] `IF PFirstStep = FirstStepMandatory[LVi_Counter] THEN`

### Codeunit 50100 / CheckLocationType
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3425 [data_or_transaction] `LP2BLine.SETFILTER("Document No.","Doc No.");`
- codeunit/Codeunit50100.txt:3426 [data_or_transaction] `LP2BLine.SETFILTER("Location Code",'<>''''');`
- codeunit/Codeunit50100.txt:3427 [branch] `IF LP2BLine.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:3428 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3430 [data_or_transaction] `LLocation.SETFILTER(Code,LP2BLine."Location Code");`
- codeunit/Codeunit50100.txt:3431 [branch] `IF LLocation.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:3433 [branch] `IF LLocation."Require Pick" THEN`
- codeunit/Codeunit50100.txt:3436 [branch] `IF LocationCode='' THEN LocationCode:= LP2BLine."Location Code"`
- codeunit/Codeunit50100.txt:3437 [branch] `ELSE IF LocationCode <> LP2BLine."Location Code" THEN`
- codeunit/Codeunit50100.txt:3438 [data_or_transaction] `ERROR('Only 1 WMS location allowed..')`
- codeunit/Codeunit50100.txt:3440 [branch] `ELSE NonWMS := TRUE;`
- codeunit/Codeunit50100.txt:3441 [data_or_transaction, branch] `IF WMS AND NonWMS THEN ERROR('Only 1 Type of Location Allowed..');`
- codeunit/Codeunit50100.txt:3443 [branch] `ELSE`
- codeunit/Codeunit50100.txt:3444 [data_or_transaction] `ERROR('Location Code %1 Line %2 is not Valid',LP2BLine."Location Code",LP2BLine."Line No.");`
- codeunit/Codeunit50100.txt:3445 [branch] `UNTIL LP2BLine.NEXT=0;`

### Codeunit 50100 / InitializeSkipApproveLevel
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / InitializeApproveLevel
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / InitializePostingLevel
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / IsApproveLevel
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3496 [branch] `IF PLevel = ApproveLevel[LVi_Counter] THEN`

### Codeunit 50100 / IsPostingLevel
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3506 [branch] `IF PLevel = PostingLevel[LVi_Counter] THEN`

### Codeunit 50100 / IsSkipApproveLevel
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3517 [data_or_transaction] `LUserSetup.SETFILTER("User ID",USERID);`
- codeunit/Codeunit50100.txt:3518 [data_or_transaction] `LUserSetup.SETRANGE("P2B Force Approve Level",TRUE);`
- codeunit/Codeunit50100.txt:3519 [branch] `IF LUserSetup.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:3523 [branch] `IF PLevel = SkipApproveLevel[LVi_Counter] THEN`

### Codeunit 50100 / GetQuantityAvailable
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3554 [branch] `IF (PLocationCode = '') OR (PItemNo = '') THEN`
- codeunit/Codeunit50100.txt:3567 [data_or_transaction] `LItemLedgerEntry.SETFILTER("Item No.",PItemNo);`
- codeunit/Codeunit50100.txt:3568 [data_or_transaction] `LItemLedgerEntry.SETFILTER("Location Code",PLocationCode);`
- codeunit/Codeunit50100.txt:3569 [data_or_transaction, branch] `IF LItemLedgerEntry.FIND('-') THEN`
- codeunit/Codeunit50100.txt:3570 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3572 [branch] `UNTIL LItemLedgerEntry.NEXT = 0;`
- codeunit/Codeunit50100.txt:3576 [data_or_transaction] `LP2BHeader.SETFILTER(Status,'%1|%2|%3',LP2BHeader.Status::Open,LP2BHeader.Status::Release,LP2BHeader.Status::Approve);`
- codeunit/Codeunit50100.txt:3578 [data_or_transaction] `LP2BHeader.SETRANGE("Posting To",LP2BHeader."Posting To"::"Item Journal");`
- codeunit/Codeunit50100.txt:3579 [data_or_transaction, branch] `IF LP2BHeader.FIND('-') THEN`
- codeunit/Codeunit50100.txt:3580 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3583 [data_or_transaction] `LP2BLine.SETFILTER("Document No.",LP2BHeader."No.");`
- codeunit/Codeunit50100.txt:3584 [data_or_transaction] `LP2BLine.SETFILTER("Item No.",PItemNo);`
- codeunit/Codeunit50100.txt:3585 [data_or_transaction] `LP2BLine.SETFILTER("Location Code",PLocationCode);`
- codeunit/Codeunit50100.txt:3586 [data_or_transaction, branch] `IF LP2BLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:3587 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3589 [branch] `UNTIL LP2BLine.NEXT = 0;`
- codeunit/Codeunit50100.txt:3590 [branch] `UNTIL LP2BHeader.NEXT = 0;`
- codeunit/Codeunit50100.txt:3594 [data_or_transaction] `LP2BHeader.SETFILTER(Status,'%1|%2|%3',LP2BHeader.Status::Open,LP2BHeader.Status::Release,LP2BHeader.Status::Approve);`
- codeunit/Codeunit50100.txt:3596 [data_or_transaction] `LP2BHeader.SETRANGE("Posting To",LP2BHeader."Posting To"::"Transfer Order",LP2BHeader."Posting To"::Loan);`
- codeunit/Codeunit50100.txt:3597 [data_or_transaction] `LP2BHeader.SETFILTER("From Location",PLocationCode);`
- codeunit/Codeunit50100.txt:3598 [data_or_transaction, branch] `IF LP2BHeader.FIND('-') THEN`
- codeunit/Codeunit50100.txt:3599 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3602 [data_or_transaction] `LP2BLine.SETFILTER("Document No.",LP2BHeader."No.");`
- codeunit/Codeunit50100.txt:3603 [data_or_transaction] `LP2BLine.SETFILTER("Item No.",PItemNo);`
- codeunit/Codeunit50100.txt:3604 [data_or_transaction, branch] `IF LP2BLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:3605 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3607 [branch] `UNTIL LP2BLine.NEXT = 0;`
- codeunit/Codeunit50100.txt:3608 [branch] `UNTIL LP2BHeader.NEXT = 0;`
- codeunit/Codeunit50100.txt:3612 [data_or_transaction] `LSalesLine.SETRANGE("Document Type",LSalesLine."Document Type"::Order);`
- codeunit/Codeunit50100.txt:3613 [data_or_transaction] `LSalesLine.SETFILTER("No.",PItemNo);`
- codeunit/Codeunit50100.txt:3614 [data_or_transaction] `LSalesLine.SETFILTER("Location Code",PLocationCode);`
- codeunit/Codeunit50100.txt:3615 [data_or_transaction, branch] `IF LSalesLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:3616 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3618 [branch] `UNTIL LSalesLine.NEXT = 0;`
- codeunit/Codeunit50100.txt:3622 [data_or_transaction] `LPurchLine.SETRANGE("Document Type",LPurchLine."Document Type"::"Return Order");`
- codeunit/Codeunit50100.txt:3623 [data_or_transaction] `LPurchLine.SETFILTER("No.",PItemNo);`
- codeunit/Codeunit50100.txt:3624 [data_or_transaction] `LPurchLine.SETFILTER("Location Code",PLocationCode);`
- codeunit/Codeunit50100.txt:3625 [data_or_transaction, branch] `IF LPurchLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:3626 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3628 [branch] `UNTIL LPurchLine.NEXT = 0;`
- codeunit/Codeunit50100.txt:3632 [data_or_transaction] `LServiceInvLine.SETFILTER("No.",PItemNo);`
- codeunit/Codeunit50100.txt:3633 [data_or_transaction] `LServiceInvLine.SETFILTER("Location Code",PLocationCode);`
- codeunit/Codeunit50100.txt:3634 [branch] `IF LServiceInvLine.FINDSET THEN`
- codeunit/Codeunit50100.txt:3635 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3637 [branch] `UNTIL LServiceInvLine.NEXT = 0;`
- codeunit/Codeunit50100.txt:3641 [data_or_transaction] `LLoaner.SETFILTER("Item No.",PItemNo);`
- codeunit/Codeunit50100.txt:3642 [data_or_transaction] `LLoaner.SETFILTER("Location Code",PLocationCode);`
- codeunit/Codeunit50100.txt:3643 [branch] `IF LLoaner.FINDSET THEN`
- codeunit/Codeunit50100.txt:3644 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3646 [branch] `UNTIL LLoaner.NEXT = 0;`
- codeunit/Codeunit50100.txt:3651 [data_or_transaction] `LTransferLine.SETRANGE("Derived From Line No.",0);`
- codeunit/Codeunit50100.txt:3652 [data_or_transaction] `LTransferLine.SETFILTER("Item No.",PItemNo);`
- codeunit/Codeunit50100.txt:3653 [data_or_transaction] `LTransferLine.SETFILTER("Transfer-from Code",PLocationCode);`
- codeunit/Codeunit50100.txt:3654 [data_or_transaction, branch] `IF LTransferLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:3655 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3657 [branch] `UNTIL LTransferLine.NEXT = 0;`
- codeunit/Codeunit50100.txt:3662 [data_or_transaction] `LItemJurnalLine.SETFILTER("Journal Template Name",'<>PHYS. INVE');`
- codeunit/Codeunit50100.txt:3663 [data_or_transaction] `LItemJurnalLine.SETFILTER("Quantity (Base)",'>0');`
- codeunit/Codeunit50100.txt:3664 [data_or_transaction] `LItemJurnalLine.SETRANGE("Entry Type",LItemJurnalLine."Entry Type"::"Negative Adjmt.");`
- codeunit/Codeunit50100.txt:3665 [data_or_transaction] `LItemJurnalLine.SETFILTER("Item No.",PItemNo);`
- codeunit/Codeunit50100.txt:3666 [data_or_transaction] `LItemJurnalLine.SETFILTER("Location Code",PLocationCode);`
- codeunit/Codeunit50100.txt:3667 [data_or_transaction, branch] `IF LItemJurnalLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:3668 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3670 [branch] `UNTIL LItemJurnalLine.NEXT = 0;`

### Codeunit 50100 / Posted
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3686 [data_or_transaction] `TESTFIELD(Status,Status::Release);`
- codeunit/Codeunit50100.txt:3687 [data_or_transaction] `TESTFIELD("Document Type");`
- codeunit/Codeunit50100.txt:3688 [data_or_transaction] `TESTFIELD("Warehouse Code");`
- codeunit/Codeunit50100.txt:3689 [data_or_transaction] `TESTFIELD(Requester);`
- codeunit/Codeunit50100.txt:3690 [data_or_transaction] `TESTFIELD(Owner);`
- codeunit/Codeunit50100.txt:3691 [data_or_transaction] `TESTFIELD("User ID Requester");`
- codeunit/Codeunit50100.txt:3697 [data_or_transaction] `ERROR('This document has been approved by other person..');`
- codeunit/Codeunit50100.txt:3699 [branch] `IF "Posting To" = "Posting To"::Loan THEN`
- codeunit/Codeunit50100.txt:3701 [branch] `IF "Loan Type"="Loan Type"::Customer THEN`
- codeunit/Codeunit50100.txt:3702 [data_or_transaction] `TESTFIELD("Loan-to Customer No.")`
- codeunit/Codeunit50100.txt:3703 [branch] `ELSE IF "Loan Type"="Loan Type"::Department THEN`
- codeunit/Codeunit50100.txt:3704 [data_or_transaction] `TESTFIELD(Rec."Purchaser Code");`
- codeunit/Codeunit50100.txt:3707 [branch] `CASE "Posting To" OF`
- codeunit/Codeunit50100.txt:3713 [branch] `IF WMS THEN`
- codeunit/Codeunit50100.txt:3718 [branch] `ELSE`
- codeunit/Codeunit50100.txt:3725 [branch] `IF LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location") THEN`
- codeunit/Codeunit50100.txt:3727 [branch] `ELSE`
- codeunit/Codeunit50100.txt:3745 [state_assignment] `Status := Status::Close;`
- codeunit/Codeunit50100.txt:3749 [data_or_transaction] `COMMIT;`

### Codeunit 50100 / CheckingLine
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3761 [data_or_transaction] `LP2BLine.SETFILTER("Document No.",PDocNo);`
- codeunit/Codeunit50100.txt:3762 [data_or_transaction] `LP2BLine.SETFILTER("Item No.",'<>''''');`
- codeunit/Codeunit50100.txt:3763 [branch] `IF LP2BLine.FINDSET THEN`
- codeunit/Codeunit50100.txt:3765 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3766 [branch] `CASE POption OF`
- codeunit/Codeunit50100.txt:3768 [branch] `IF LP2BLine.Quantity = 0 THEN`
- codeunit/Codeunit50100.txt:3769 [data_or_transaction] `ERROR('Quantity Item No : ' + LP2BLine."Item No." + ' must be more than 0 ...');`
- codeunit/Codeunit50100.txt:3771 [branch] `IF LP2BLine."Location Code" = '' THEN`
- codeunit/Codeunit50100.txt:3772 [data_or_transaction] `ERROR('Location Item No : ' + LP2BLine."Item No." + ' must be fill ...');`
- codeunit/Codeunit50100.txt:3775 [branch] `IF tLoc.GET(LP2BLine."Location Code") AND tLoc.Ownership THEN`
- codeunit/Codeunit50100.txt:3776 [data_or_transaction] `LP2BLine.TESTFIELD(Owner);`
- codeunit/Codeunit50100.txt:3779 [branch] `UNTIL LP2BLine.NEXT = 0;`
- codeunit/Codeunit50100.txt:3781 [branch] `ELSE`
- codeunit/Codeunit50100.txt:3782 [data_or_transaction] `ERROR('P2B Line must be fill...');`

### Codeunit 50100 / PostingTransferOrderWMS
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3799 [data_or_transaction, branch] `IF LTrfHeader.FIND('+') THEN`
- codeunit/Codeunit50100.txt:3811 [data_or_transaction] `LTrfHeader.VALIDATE("P2B Document No.","No.");`
- codeunit/Codeunit50100.txt:3812 [data_or_transaction] `LTrfHeader.VALIDATE("Posting Date","Posting Date");`
- codeunit/Codeunit50100.txt:3813 [data_or_transaction] `LTrfHeader.INSERT(TRUE);`
- codeunit/Codeunit50100.txt:3815 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-from Code",LocationCode);`
- codeunit/Codeunit50100.txt:3816 [branch] `IF "From Location Ownership" <> '' THEN`
- codeunit/Codeunit50100.txt:3817 [data_or_transaction] `LTrfHeader.VALIDATE("From Location Ownership","From Location Ownership");`
- codeunit/Codeunit50100.txt:3818 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Code",InvtSetup."P2B Location Code");`
- codeunit/Codeunit50100.txt:3819 [data_or_transaction] `LTrfHeader.VALIDATE("In-Transit Code",'TRANSIT');`
- codeunit/Codeunit50100.txt:3820 [data_or_transaction] `LTrfHeader.VALIDATE("Shortcut Dimension 1 Code","Department Code");`
- codeunit/Codeunit50100.txt:3821 [data_or_transaction] `LTrfHeader.VALIDATE("Shortcut Dimension 2 Code","Area Code");`
- codeunit/Codeunit50100.txt:3824 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Name", "Ship-to Name");`
- codeunit/Codeunit50100.txt:3825 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Name 2", "Ship-to Name 2");`
- codeunit/Codeunit50100.txt:3826 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Address", "Ship-to Address 1");`
- codeunit/Codeunit50100.txt:3827 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Address 2", "Ship-to Address 2");`
- codeunit/Codeunit50100.txt:3828 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Address 3", "Ship-to Address 3");`
- codeunit/Codeunit50100.txt:3829 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to City", "Ship-to City");`
- codeunit/Codeunit50100.txt:3830 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Post Code", "Ship-to Post Code");`
- codeunit/Codeunit50100.txt:3834 [data_or_transaction] `LTrfHeader.VALIDATE("Tipe Franco","Tipe Franco");`
- codeunit/Codeunit50100.txt:3837 [data_or_transaction] `LTrfHeader.VALIDATE("Flag Interdivision", "Flag Interdivision");`
- codeunit/Codeunit50100.txt:3838 [data_or_transaction] `LTrfHeader.VALIDATE("No. PO Interdivision", "No. PO Interdivision");`
- codeunit/Codeunit50100.txt:3842 [data_or_transaction] `LTrfHeader.VALIDATE("Dept/Div Beban Ongkir","Dept/Div Beban Ongkir");`
- codeunit/Codeunit50100.txt:3845 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer to Item Journal",TRUE);`
- codeunit/Codeunit50100.txt:3846 [data_or_transaction] `LTrfHeader.VALIDATE("Journal Template Name",Rec."Journal Template Name");`
- codeunit/Codeunit50100.txt:3847 [data_or_transaction] `LTrfHeader.VALIDATE("Journal Batch Name",Rec."Journal Batch Name");`
- codeunit/Codeunit50100.txt:3848 [data_or_transaction] `LTrfHeader.VALIDATE("Gen. Bus. Posting Group",Rec."Gen. Bus. Posting Group");`
- codeunit/Codeunit50100.txt:3853 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit50100.txt:3856 [data_or_transaction] `LP2BLine.SETFILTER("Document No.","No.");`
- codeunit/Codeunit50100.txt:3857 [data_or_transaction, branch] `IF LP2BLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:3858 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3861 [data_or_transaction] `LTrfLine.VALIDATE("Document No.",LTrfHeader."No.");`
- codeunit/Codeunit50100.txt:3862 [data_or_transaction] `LTrfLine.VALIDATE("Line No.",LVi_LineNo);`
- codeunit/Codeunit50100.txt:3863 [data_or_transaction] `LTrfLine.VALIDATE("Item No.",LP2BLine."Item No.");`
- codeunit/Codeunit50100.txt:3866 [data_or_transaction] `LTrfLine.VALIDATE("Transfer-from Code",LocationCode);`
- codeunit/Codeunit50100.txt:3867 [data_or_transaction] `LTrfLine.VALIDATE("Transfer-to Code",InvtSetup."P2B Location Code");`
- codeunit/Codeunit50100.txt:3868 [branch] `IF LP2BLine.Owner <> '' THEN`
- codeunit/Codeunit50100.txt:3869 [data_or_transaction] `LTrfLine.VALIDATE(Owner,LP2BLine.Owner)`
- codeunit/Codeunit50100.txt:3870 [branch] `ELSE IF LTrfHeader."From Location Ownership" <> '' THEN`
- codeunit/Codeunit50100.txt:3871 [data_or_transaction] `LTrfLine.VALIDATE(Owner,LTrfHeader."From Location Ownership");`
- codeunit/Codeunit50100.txt:3872 [data_or_transaction] `LTrfLine.VALIDATE(Description,LP2BLine.Description);`
- codeunit/Codeunit50100.txt:3873 [data_or_transaction] `LTrfLine.VALIDATE(Quantity,LP2BLine.Quantity);`
- codeunit/Codeunit50100.txt:3877 [data_or_transaction] `LTrfLine2.SETFILTER("Document No.",LTrfHeader."No.");`
- codeunit/Codeunit50100.txt:3878 [data_or_transaction] `LTrfLine2.SETFILTER("Item No.",LP2BLine."Item No.");`
- codeunit/Codeunit50100.txt:3879 [data_or_transaction] `LTrfLine2.SETFILTER("Line No.",FORMAT(LVi_LineNo));`
- codeunit/Codeunit50100.txt:3880 [data_or_transaction, branch] `IF LTrfLine2.FINDSET (TRUE, TRUE) THEN`
- codeunit/Codeunit50100.txt:3881 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3885 [branch] `UNTIL LTrfLine2.NEXT = 0;`
- codeunit/Codeunit50100.txt:3887 [branch] `UNTIL LP2BLine.NEXT = 0;`
- codeunit/Codeunit50100.txt:3893 [data_or_transaction] `LTrfLine2.SETFILTER(LTrfLine2."Document No.",LTrfHeader."No.");`
- codeunit/Codeunit50100.txt:3894 [data_or_transaction, branch] `IF LTrfLine2.FIND('-') THEN`
- codeunit/Codeunit50100.txt:3895 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3896 [data_or_transaction] `DocDim.SETRANGE("Table ID",DATABASE::"Transfer Line");`
- codeunit/Codeunit50100.txt:3897 [data_or_transaction] `DocDim.SETFILTER(DocDim."Document No.",LTrfLine2."Document No.");`
- codeunit/Codeunit50100.txt:3898 [data_or_transaction] `DocDim.SETFILTER(DocDim."Line No.",FORMAT(LTrfLine2."Line No."));`
- codeunit/Codeunit50100.txt:3899 [data_or_transaction] `DocDim.SETFILTER (DocDim."Dimension Code",'SUBGROUP');`
- codeunit/Codeunit50100.txt:3900 [branch] `IF DocDim.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:3905 [branch] `UNTIL LTrfLine2.NEXT = 0;`

### Codeunit 50100 / PostingItemJournal
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:3931 [data_or_transaction] `LOldItemJnlLine.SETFILTER("P2B Document No.",Rec."No.");`
- codeunit/Codeunit50100.txt:3932 [branch] `IF LOldItemJnlLine.COUNT<>0 THEN`
- codeunit/Codeunit50100.txt:3934 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit50100.txt:3939 [data_or_transaction] `LOldItemJnlLine.SETFILTER("P2B Document No.",'<>''''');`
- codeunit/Codeunit50100.txt:3940 [data_or_transaction] `LOldItemJnlLine.SETRANGE("Journal Template Name","Journal Template Name");`
- codeunit/Codeunit50100.txt:3941 [data_or_transaction] `LOldItemJnlLine.SETRANGE("Journal Batch Name","Journal Batch Name");`
- codeunit/Codeunit50100.txt:3942 [data_or_transaction, branch] `IF LOldItemJnlLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:3945 [data_or_transaction] `LP2BLine.SETFILTER("Document No.",LOldItemJnlLine."P2B Document No.");`
- codeunit/Codeunit50100.txt:3946 [data_or_transaction, branch] `IF LP2BLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:3948 [branch] `IF LP2BLine.Status = LP2BLine.Status::Close THEN`
- codeunit/Codeunit50100.txt:3949 [data_or_transaction] `ERROR('%1 belum terposting..',LOldItemJnlLine."Document No.")`
- codeunit/Codeunit50100.txt:3950 [branch] `ELSE IF LP2BLine.Status=LP2BLine.Status::Release THEN`
- codeunit/Codeunit50100.txt:3951 [data_or_transaction] `ERROR('%1 gagal Posting, Item Journal No. %2 harap dihapus terlebih dahulu..',`
- codeunit/Codeunit50100.txt:3953 [branch] `ELSE`
- codeunit/Codeunit50100.txt:3954 [data_or_transaction] `ERROR('Hubungi MIS untuk pengecekan Error 1...');`
- codeunit/Codeunit50100.txt:3960 [data_or_transaction] `LOldItemJnlLine.SETRANGE("Journal Template Name","Journal Template Name");`
- codeunit/Codeunit50100.txt:3961 [data_or_transaction] `LOldItemJnlLine.SETRANGE("Journal Batch Name","Journal Batch Name");`
- codeunit/Codeunit50100.txt:3962 [branch] `IF LOldItemJnlLine.FINDLAST THEN`
- codeunit/Codeunit50100.txt:3965 [data_or_transaction] `LP2BLine.SETFILTER("Document No.",Rec."No.");`
- codeunit/Codeunit50100.txt:3966 [data_or_transaction, branch] `IF LP2BLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:3967 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:3971 [data_or_transaction] `LItemJnlLine.VALIDATE("P2B Document No.","No.");`
- codeunit/Codeunit50100.txt:3973 [branch] `IF LItemJnlLine."Document No." = '' THEN`
- codeunit/Codeunit50100.txt:3980 [data_or_transaction] `LItemJnlLine.VALIDATE("Line No.",LVi_MaxLine);`
- codeunit/Codeunit50100.txt:3981 [data_or_transaction] `LItemJnlLine.VALIDATE("Entry Type",LItemJnlLine."Entry Type"::"Negative Adjmt.");`
- codeunit/Codeunit50100.txt:3982 [data_or_transaction] `LItemJnlLine.VALIDATE("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- codeunit/Codeunit50100.txt:3983 [data_or_transaction] `LItemJnlLine.VALIDATE("Item No.",LP2BLine."Item No.");`
- codeunit/Codeunit50100.txt:3984 [data_or_transaction] `LItemJnlLine.VALIDATE("Unit of Measure Code",LP2BLine."Unit of Measure");`
- codeunit/Codeunit50100.txt:3985 [data_or_transaction] `LItemJnlLine.VALIDATE("Location Code",LP2BLine."Location Code");`
- codeunit/Codeunit50100.txt:3987 [data_or_transaction, branch] `IF LP2BLine.Owner<>'' THEN LItemJnlLine.VALIDATE(Owner, LP2BLine.Owner);`
- codeunit/Codeunit50100.txt:3990 [data_or_transaction] `LItemJnlLine.VALIDATE(Quantity,LP2BLine.Quantity);`
- codeunit/Codeunit50100.txt:3992 [data_or_transaction] `LItemJnlLine.VALIDATE("Salespers./Purch. Code","Salesperson Code");`
- codeunit/Codeunit50100.txt:3993 [data_or_transaction] `LItemJnlLine.VALIDATE("Shortcut Dimension 1 Code","Department Code");`
- codeunit/Codeunit50100.txt:3994 [data_or_transaction] `LItemJnlLine.VALIDATE("Shortcut Dimension 2 Code","Area Code");`
- codeunit/Codeunit50100.txt:3997 [data_or_transaction] `LItemJnlLine.VALIDATE("Flag Interdivision", "Flag Interdivision");`
- codeunit/Codeunit50100.txt:3998 [data_or_transaction] `LItemJnlLine.VALIDATE("No. PO Interdivision", "No. PO Interdivision");`
- codeunit/Codeunit50100.txt:4009 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit50100.txt:4018 [branch] `IF LItemJnlLine."Salespers./Purch. Code" <> '' THEN`
- codeunit/Codeunit50100.txt:4027 [branch] `IF LItemJnlLine."Salespers./Purch. Code" <> '' THEN BEGIN`
- codeunit/Codeunit50100.txt:4028 [branch] `IF Rec_DfltDim.GET(13,LItemJnlLine."Salespers./Purch. Code",'SLSPERSON') THEN`
- codeunit/Codeunit50100.txt:4033 [branch] `UNTIL LP2BLine.NEXT = 0;`
- codeunit/Codeunit50100.txt:4040 [data_or_transaction] `FromCommentLineJnl.SETRANGE("Table Name", 13);`
- codeunit/Codeunit50100.txt:4041 [data_or_transaction] `FromCommentLineJnl.SETRANGE("No.", LDocNo);`
- codeunit/Codeunit50100.txt:4042 [branch] `IF FromCommentLineJnl.FINDFIRST THEN`

### Codeunit 50100 / LocationWMS
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4084 [data_or_transaction] `LLocation.SETFILTER(Code,LocationCode);`
- codeunit/Codeunit50100.txt:4085 [branch] `IF LLocation.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:4087 [branch] `IF LLocation.Ownership THEN`
- codeunit/Codeunit50100.txt:4089 [branch] `ELSE`
- codeunit/Codeunit50100.txt:4092 [branch] `ELSE`
- codeunit/Codeunit50100.txt:4093 [data_or_transaction] `ERROR('Location Code %1 not Found...',LocationCode);`

### Codeunit 50100 / PostingOwnerTransfer
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4111 [data_or_transaction] `LOldOwnTransfer.SETFILTER("P2B Document No.","No.");`
- codeunit/Codeunit50100.txt:4112 [branch] `IF LOldOwnTransfer.COUNT<>0 THEN`
- codeunit/Codeunit50100.txt:4114 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit50100.txt:4116 [branch] `IF "Warehouse Code"='CKG' THEN OwnJnlBatchName:='TR-OWNC' ELSE OwnJnlBatchName:='TR-OWN';`
- codeunit/Codeunit50100.txt:4120 [data_or_transaction] `LOldOwnTransfer.SETRANGE("Journal Batch Name",OwnJnlBatchName);`
- codeunit/Codeunit50100.txt:4121 [data_or_transaction, branch] `IF LOldOwnTransfer.FIND('-') THEN`
- codeunit/Codeunit50100.txt:4124 [data_or_transaction] `LP2BLine.SETFILTER("Document No.",LOldOwnTransfer."P2B Document No.");`
- codeunit/Codeunit50100.txt:4125 [data_or_transaction, branch] `IF LP2BLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:4127 [branch] `IF LP2BLine.Status=LP2BLine.Status::Close THEN`
- codeunit/Codeunit50100.txt:4128 [data_or_transaction] `ERROR('%1 belum terposting..',LOldOwnTransfer."Document No.")`
- codeunit/Codeunit50100.txt:4129 [branch] `ELSE IF LP2BLine.Status=LP2BLine.Status::Release THEN`
- codeunit/Codeunit50100.txt:4130 [data_or_transaction] `ERROR('%1 gagal Posting, Item Journal No. %2 harap dihapus terlebih dahulu..',`
- codeunit/Codeunit50100.txt:4132 [branch] `ELSE`
- codeunit/Codeunit50100.txt:4133 [data_or_transaction] `ERROR('Hubungi MIS untuk pengecekan Error 2...');`
- codeunit/Codeunit50100.txt:4138 [data_or_transaction] `LP2BLine.SETFILTER("Document No.","No.");`
- codeunit/Codeunit50100.txt:4139 [data_or_transaction] `LP2BLine.SETFILTER("Item No.",'<>''''');`
- codeunit/Codeunit50100.txt:4140 [data_or_transaction, branch] `IF LP2BLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:4141 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:4143 [data_or_transaction] `LOldOwnTransfer.SETRANGE("Journal Batch Name",OwnJnlBatchName);`
- codeunit/Codeunit50100.txt:4144 [branch] `IF LOldOwnTransfer.FINDLAST THEN`
- codeunit/Codeunit50100.txt:4147 [data_or_transaction] `LOwnTransfer.VALIDATE("P2B Document No.","No.");`
- codeunit/Codeunit50100.txt:4148 [data_or_transaction] `LOwnTransfer.VALIDATE("Journal Batch Name",OwnJnlBatchName);`
- codeunit/Codeunit50100.txt:4153 [branch] `IF LOwnTransfer."Journal Batch Name" = '' THEN`
- codeunit/Codeunit50100.txt:4155 [branch] `ELSE`
- codeunit/Codeunit50100.txt:4158 [data_or_transaction] `tOT.SETRANGE("Journal Batch Name", LOwnTransfer."Journal Batch Name");`
- codeunit/Codeunit50100.txt:4159 [data_or_transaction, branch] `IF tOT.FIND('-') THEN`
- codeunit/Codeunit50100.txt:4161 [branch] `ELSE`
- codeunit/Codeunit50100.txt:4163 [branch] `IF tOJB."No. Series" <> '' THEN`
- codeunit/Codeunit50100.txt:4175 [branch] `IF LOwnTransfer."Document No." = '' THEN`
- codeunit/Codeunit50100.txt:4181 [data_or_transaction] `LOwnTransfer.VALIDATE("Line No.",LVi_MaxLine);`
- codeunit/Codeunit50100.txt:4182 [data_or_transaction] `LOwnTransfer.VALIDATE("Item No.",LP2BLine."Item No.");`
- codeunit/Codeunit50100.txt:4183 [data_or_transaction] `LOwnTransfer.VALIDATE("Unit of Measure Code",LP2BLine."Unit of Measure");`
- codeunit/Codeunit50100.txt:4184 [data_or_transaction] `LOwnTransfer.VALIDATE("Location Code","From Location");`
- codeunit/Codeunit50100.txt:4186 [data_or_transaction] `LOwnTransfer.VALIDATE("Transfer-from Owner","From Location Ownership");`
- codeunit/Codeunit50100.txt:4187 [data_or_transaction] `LOwnTransfer.VALIDATE(Quantity,LP2BLine.Quantity);`
- codeunit/Codeunit50100.txt:4191 [data_or_transaction] `LOldOwnTransfer.SETRANGE("Journal Batch Name",OwnJnlBatchName);`
- codeunit/Codeunit50100.txt:4192 [branch] `IF LOldOwnTransfer.FINDLAST THEN`
- codeunit/Codeunit50100.txt:4196 [data_or_transaction] `LOwnTransfer.VALIDATE("P2B Document No.","No.");`
- codeunit/Codeunit50100.txt:4197 [data_or_transaction] `LOwnTransfer.VALIDATE("Journal Batch Name",OwnJnlBatchName);`
- codeunit/Codeunit50100.txt:4199 [branch] `IF LOwnTransfer."Document No." = '' THEN`
- codeunit/Codeunit50100.txt:4205 [data_or_transaction] `LOwnTransfer.VALIDATE("Line No.",LVi_MaxLine);`
- codeunit/Codeunit50100.txt:4206 [data_or_transaction] `LOwnTransfer.VALIDATE("Item No.",LP2BLine."Item No.");`
- codeunit/Codeunit50100.txt:4207 [data_or_transaction] `LOwnTransfer.VALIDATE("Unit of Measure Code",LP2BLine."Unit of Measure");`
- codeunit/Codeunit50100.txt:4208 [data_or_transaction] `LOwnTransfer.VALIDATE("Location Code","To Location");`
- codeunit/Codeunit50100.txt:4210 [data_or_transaction] `LOwnTransfer.VALIDATE("Transfer-to Owner", "To Location Ownership");`
- codeunit/Codeunit50100.txt:4211 [data_or_transaction] `LOwnTransfer.VALIDATE(Quantity,LP2BLine.Quantity);`
- codeunit/Codeunit50100.txt:4218 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit50100.txt:4219 [branch] `UNTIL LP2BLine.NEXT = 0;`

### Codeunit 50100 / PostingTransferOrder
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4243 [data_or_transaction, branch] `IF LTrfHeader.FIND('+') THEN`
- codeunit/Codeunit50100.txt:4256 [data_or_transaction] `LTrfHeader.VALIDATE("P2B Document No.","No.");`
- codeunit/Codeunit50100.txt:4257 [data_or_transaction] `LTrfHeader.VALIDATE("Posting Date",TODAY);`
- codeunit/Codeunit50100.txt:4260 [data_or_transaction] `LTrfHeader.VALIDATE("Salesperson Code","Salesperson Code");`
- codeunit/Codeunit50100.txt:4264 [data_or_transaction] `LTrfHeader.INSERT(TRUE);`
- codeunit/Codeunit50100.txt:4265 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-from Code","From Location");`
- codeunit/Codeunit50100.txt:4266 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Code","To Location");`
- codeunit/Codeunit50100.txt:4268 [data_or_transaction] `LTrfHeader.VALIDATE("From Location Ownership","From Location Ownership");`
- codeunit/Codeunit50100.txt:4269 [data_or_transaction] `LTrfHeader.VALIDATE("To Location Ownership","To Location Ownership");`
- codeunit/Codeunit50100.txt:4272 [data_or_transaction] `LTrfHeader.VALIDATE("Salesperson Code", "Salesperson Code");`
- codeunit/Codeunit50100.txt:4275 [data_or_transaction] `LTrfHeader.VALIDATE("Tipe Franco","Tipe Franco");`
- codeunit/Codeunit50100.txt:4278 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Name", "Ship-to Name");`
- codeunit/Codeunit50100.txt:4279 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Name 2", "Ship-to Name 2");`
- codeunit/Codeunit50100.txt:4280 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Address", "Ship-to Address 1");`
- codeunit/Codeunit50100.txt:4281 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Address 2", "Ship-to Address 2");`
- codeunit/Codeunit50100.txt:4282 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Address 3", "Ship-to Address 3");`
- codeunit/Codeunit50100.txt:4283 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to City", "Ship-to City");`
- codeunit/Codeunit50100.txt:4286 [data_or_transaction] `LTrfHeader.VALIDATE("Dept/Div Beban Ongkir","Dept/Div Beban Ongkir");`
- codeunit/Codeunit50100.txt:4287 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Post Code", "Ship-to Post Code");`
- codeunit/Codeunit50100.txt:4290 [data_or_transaction] `LTrfHeader.VALIDATE("Flag Interdivision", "Flag Interdivision");`
- codeunit/Codeunit50100.txt:4291 [data_or_transaction] `LTrfHeader.VALIDATE("No. PO Interdivision", "No. PO Interdivision");`
- codeunit/Codeunit50100.txt:4294 [data_or_transaction] `LTrfHeader.VALIDATE("In-Transit Code","Transit Location");`
- codeunit/Codeunit50100.txt:4295 [data_or_transaction] `LTrfHeader.VALIDATE("Shortcut Dimension 1 Code","Department Code");`
- codeunit/Codeunit50100.txt:4296 [data_or_transaction] `LTrfHeader.VALIDATE("Shortcut Dimension 2 Code","Area Code");`
- codeunit/Codeunit50100.txt:4301 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit50100.txt:4304 [data_or_transaction] `LP2BLine.SETFILTER("Document No.","No.");`
- codeunit/Codeunit50100.txt:4305 [data_or_transaction, branch] `IF LP2BLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:4306 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:4309 [data_or_transaction] `LTrfLine.VALIDATE("Document No.",LTrfHeader."No.");`
- codeunit/Codeunit50100.txt:4310 [data_or_transaction] `LTrfLine.VALIDATE("Line No.",LVi_LineNo);`
- codeunit/Codeunit50100.txt:4311 [data_or_transaction] `LTrfLine.VALIDATE("Item No.",LP2BLine."Item No.");`
- codeunit/Codeunit50100.txt:4312 [data_or_transaction] `LTrfLine.VALIDATE(Description,LP2BLine.Description);`
- codeunit/Codeunit50100.txt:4315 [data_or_transaction] `LTrfLine.VALIDATE("Transfer-from Code","From Location");`
- codeunit/Codeunit50100.txt:4316 [data_or_transaction] `LTrfLine.VALIDATE("Transfer-to Code","To Location");`
- codeunit/Codeunit50100.txt:4317 [data_or_transaction] `LTrfLine.VALIDATE("From Location Ownership","From Location Ownership");`
- codeunit/Codeunit50100.txt:4318 [data_or_transaction] `LTrfLine.VALIDATE("To Location Ownership","To Location Ownership");`
- codeunit/Codeunit50100.txt:4319 [branch] `IF LP2BLine.Owner <> '' THEN`
- codeunit/Codeunit50100.txt:4320 [data_or_transaction] `LTrfLine.VALIDATE(Owner,LP2BLine.Owner);`
- codeunit/Codeunit50100.txt:4321 [data_or_transaction] `LTrfLine.VALIDATE(Quantity,LP2BLine.Quantity);`
- codeunit/Codeunit50100.txt:4326 [data_or_transaction] `LTrfLine2.SETFILTER("Document No.",LTrfHeader."No.");`
- codeunit/Codeunit50100.txt:4327 [data_or_transaction] `LTrfLine2.SETFILTER("Item No.",LP2BLine."Item No.");`
- codeunit/Codeunit50100.txt:4328 [data_or_transaction] `LTrfLine2.SETFILTER("Line No.",FORMAT(LVi_LineNo));`
- codeunit/Codeunit50100.txt:4329 [data_or_transaction, branch] `IF LTrfLine2.FINDSET (TRUE, TRUE) THEN`
- codeunit/Codeunit50100.txt:4330 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:4334 [branch] `UNTIL LTrfLine2.NEXT = 0;`
- codeunit/Codeunit50100.txt:4335 [branch] `UNTIL LP2BLine.NEXT = 0;`
- codeunit/Codeunit50100.txt:4341 [data_or_transaction] `LTrfLine2.SETFILTER(LTrfLine2."Document No.",LTrfHeader."No.");`
- codeunit/Codeunit50100.txt:4342 [branch] `IF LTrfLine2.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:4343 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:4344 [data_or_transaction] `DocDim.SETRANGE("Table ID",DATABASE::"Transfer Line");`
- codeunit/Codeunit50100.txt:4345 [data_or_transaction] `DocDim.SETFILTER(DocDim."Document No.",LTrfLine2."Document No.");`
- codeunit/Codeunit50100.txt:4346 [data_or_transaction] `DocDim.SETFILTER(DocDim."Line No.",FORMAT(LTrfLine2."Line No."));`
- codeunit/Codeunit50100.txt:4347 [data_or_transaction] `DocDim.SETFILTER (DocDim."Dimension Code",'SUBGROUP');`
- codeunit/Codeunit50100.txt:4348 [branch] `IF DocDim.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:4353 [branch] `UNTIL LTrfLine2.NEXT = 0;`

### Codeunit 50100 / PostingLoan
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4377 [data_or_transaction, branch] `IF LTrfHeader.FIND('+') THEN`
- codeunit/Codeunit50100.txt:4388 [data_or_transaction] `LTrfHeader.VALIDATE("P2B Document No.","No.");`
- codeunit/Codeunit50100.txt:4389 [data_or_transaction] `LTrfHeader.VALIDATE("Posting Date",TODAY);`
- codeunit/Codeunit50100.txt:4390 [data_or_transaction] `LTrfHeader.VALIDATE("Loan Due Date","Loan Due Date");`
- codeunit/Codeunit50100.txt:4392 [data_or_transaction] `LTrfHeader.INSERT(TRUE);`
- codeunit/Codeunit50100.txt:4393 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-from Code","From Location");`
- codeunit/Codeunit50100.txt:4394 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Code","To Location");`
- codeunit/Codeunit50100.txt:4395 [data_or_transaction] `LTrfHeader.VALIDATE("From Location Ownership","From Location Ownership");`
- codeunit/Codeunit50100.txt:4396 [data_or_transaction] `LTrfHeader.VALIDATE("To Location Ownership","To Location Ownership");`
- codeunit/Codeunit50100.txt:4398 [data_or_transaction] `LTrfHeader.VALIDATE("In-Transit Code","Transit Location");`
- codeunit/Codeunit50100.txt:4400 [data_or_transaction] `LTrfHeader.VALIDATE("Loan Type","Loan Type");`
- codeunit/Codeunit50100.txt:4401 [branch] `IF "Loan-to Customer No."<> '' THEN`
- codeunit/Codeunit50100.txt:4402 [data_or_transaction] `LTrfHeader.VALIDATE("Loan-to Customer No.","Loan-to Customer No.");`
- codeunit/Codeunit50100.txt:4403 [data_or_transaction] `LTrfHeader.VALIDATE("Shortcut Dimension 1 Code","Department Code");`
- codeunit/Codeunit50100.txt:4404 [branch] `IF "Area Code"<>'' THEN`
- codeunit/Codeunit50100.txt:4405 [data_or_transaction] `LTrfHeader.VALIDATE("Shortcut Dimension 2 Code","Area Code");`
- codeunit/Codeunit50100.txt:4406 [data_or_transaction] `LTrfHeader.VALIDATE("Salesperson Code","Salesperson Code");`
- codeunit/Codeunit50100.txt:4407 [branch] `IF "Purchaser Code"<>'' THEN`
- codeunit/Codeunit50100.txt:4408 [data_or_transaction] `LTrfHeader.VALIDATE("Purchaser Code","Purchaser Code");`
- codeunit/Codeunit50100.txt:4411 [branch] `IF "Ship-to Code" <> '' THEN`
- codeunit/Codeunit50100.txt:4412 [data_or_transaction] `LTrfHeader.VALIDATE("Ship-to Code","Ship-to Code");`
- codeunit/Codeunit50100.txt:4415 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Name", "Ship-to Name");`
- codeunit/Codeunit50100.txt:4416 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Name 2", "Ship-to Name 2");`
- codeunit/Codeunit50100.txt:4417 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Address", "Ship-to Address 1");`
- codeunit/Codeunit50100.txt:4418 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Address 2", "Ship-to Address 2");`
- codeunit/Codeunit50100.txt:4419 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Address 3", "Ship-to Address 3");`
- codeunit/Codeunit50100.txt:4420 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to City", "Ship-to City");`
- codeunit/Codeunit50100.txt:4421 [data_or_transaction] `LTrfHeader.VALIDATE("Transfer-to Post Code", "Ship-to Post Code");`
- codeunit/Codeunit50100.txt:4424 [data_or_transaction] `LTrfHeader.VALIDATE("Tipe Franco","Tipe Franco");`
- codeunit/Codeunit50100.txt:4428 [data_or_transaction] `LTrfHeader.VALIDATE("Dept/Div Beban Ongkir","Dept/Div Beban Ongkir");`
- codeunit/Codeunit50100.txt:4431 [data_or_transaction] `LTrfHeader.VALIDATE("Flag Interdivision", "Flag Interdivision");`
- codeunit/Codeunit50100.txt:4432 [data_or_transaction] `LTrfHeader.VALIDATE("No. PO Interdivision", "No. PO Interdivision");`
- codeunit/Codeunit50100.txt:4435 [data_or_transaction] `LTrfHeader.VALIDATE("Ex Loan No.","Ex Loan No."); //BNY 25.12.09`
- codeunit/Codeunit50100.txt:4441 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit50100.txt:4444 [data_or_transaction] `LP2BLine.SETFILTER("Document No.","No.");`
- codeunit/Codeunit50100.txt:4445 [data_or_transaction, branch] `IF LP2BLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:4446 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:4449 [data_or_transaction] `LTrfLine.VALIDATE("Document No.",LTrfHeader."No.");`
- codeunit/Codeunit50100.txt:4450 [data_or_transaction] `LTrfLine.VALIDATE("Line No.",LVi_LineNo);`
- codeunit/Codeunit50100.txt:4451 [data_or_transaction] `LTrfLine.VALIDATE("Item No.",LP2BLine."Item No.");`
- codeunit/Codeunit50100.txt:4452 [data_or_transaction] `LTrfLine.VALIDATE(Description,LP2BLine.Description);`
- codeunit/Codeunit50100.txt:4455 [data_or_transaction] `LTrfLine.VALIDATE("Transfer-from Code","From Location");`
- codeunit/Codeunit50100.txt:4456 [data_or_transaction] `LTrfLine.VALIDATE("Transfer-to Code","To Location");`
- codeunit/Codeunit50100.txt:4457 [data_or_transaction] `LTrfLine.VALIDATE("From Location Ownership","From Location Ownership");`
- codeunit/Codeunit50100.txt:4458 [data_or_transaction] `LTrfLine.VALIDATE("To Location Ownership","To Location Ownership");`
- codeunit/Codeunit50100.txt:4459 [branch] `IF LP2BLine.Owner <> '' THEN`
- codeunit/Codeunit50100.txt:4460 [data_or_transaction] `LTrfLine.VALIDATE(Owner,LP2BLine.Owner);`
- codeunit/Codeunit50100.txt:4461 [data_or_transaction] `LTrfLine.VALIDATE(Quantity,LP2BLine.Quantity);`
- codeunit/Codeunit50100.txt:4467 [data_or_transaction] `LTrfLine2.SETFILTER("Document No.",LTrfHeader."No.");`
- codeunit/Codeunit50100.txt:4468 [data_or_transaction] `LTrfLine2.SETFILTER("Item No.",LP2BLine."Item No.");`
- codeunit/Codeunit50100.txt:4469 [data_or_transaction] `LTrfLine2.SETFILTER("Line No.",FORMAT(LVi_LineNo));`
- codeunit/Codeunit50100.txt:4470 [data_or_transaction, branch] `IF LTrfLine2.FINDSET (TRUE, TRUE) THEN`
- codeunit/Codeunit50100.txt:4471 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:4475 [branch] `UNTIL LTrfLine2.NEXT = 0;`
- codeunit/Codeunit50100.txt:4477 [branch] `UNTIL LP2BLine.NEXT = 0;`
- codeunit/Codeunit50100.txt:4483 [data_or_transaction] `LTrfLine2.SETFILTER(LTrfLine2."Document No.",LTrfHeader."No.");`
- codeunit/Codeunit50100.txt:4484 [branch] `IF LTrfLine2.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:4485 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:4486 [data_or_transaction] `DocDim.SETRANGE("Table ID",DATABASE::"Transfer Line");`
- codeunit/Codeunit50100.txt:4487 [data_or_transaction] `DocDim.SETFILTER(DocDim."Document No.",LTrfLine2."Document No.");`
- codeunit/Codeunit50100.txt:4488 [data_or_transaction] `DocDim.SETFILTER(DocDim."Line No.",FORMAT(LTrfLine2."Line No."));`
- codeunit/Codeunit50100.txt:4489 [data_or_transaction] `DocDim.SETFILTER (DocDim."Dimension Code",'SUBGROUP');`
- codeunit/Codeunit50100.txt:4490 [branch] `IF DocDim.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:4495 [branch] `UNTIL LTrfLine2.NEXT = 0;`

### Codeunit 50100 / CopyCommentLines
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4507 [data_or_transaction] `CommentLine.SETRANGE("Table Name",14);   //14 : P2B`
- codeunit/Codeunit50100.txt:4508 [data_or_transaction] `CommentLine.SETRANGE("No.",FromNumber);`
- codeunit/Codeunit50100.txt:4510 [branch] `CASE ToDocumentType OF`
- codeunit/Codeunit50100.txt:4512 [branch] `IF CommentLine.FINDSET THEN`
- codeunit/Codeunit50100.txt:4513 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:4521 [branch] `UNTIL CommentLine.NEXT = 0;`
- codeunit/Codeunit50100.txt:4524 [data_or_transaction] `ToCommentLine.SETRANGE("Table Name",13);  //To Item Jnl use 13 : IC Partner`
- codeunit/Codeunit50100.txt:4525 [data_or_transaction] `ToCommentLine.SETRANGE("No.",ToNumber);`
- codeunit/Codeunit50100.txt:4527 [branch] `IF CommentLine.FINDSET THEN`
- codeunit/Codeunit50100.txt:4528 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:4537 [branch] `UNTIL CommentLine.NEXT = 0;`

### Codeunit 50100 / AppendDimension
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4547 [data_or_transaction] `JnlLineDim.FIND('-');`
- codeunit/Codeunit50100.txt:4548 [data_or_transaction] `JnlLineDim.SETRANGE(JnlLineDim."Table ID",PTableID);`
- codeunit/Codeunit50100.txt:4549 [data_or_transaction] `JnlLineDim.SETRANGE(JnlLineDim."Journal Template Name",PJnlTempName);`
- codeunit/Codeunit50100.txt:4550 [data_or_transaction] `JnlLineDim.SETRANGE(JnlLineDim."Journal Batch Name",PJnlBatchName);`
- codeunit/Codeunit50100.txt:4551 [data_or_transaction] `JnlLineDim.SETRANGE(JnlLineDim."Journal Line No.",PLineNo);`
- codeunit/Codeunit50100.txt:4552 [data_or_transaction] `JnlLineDim.SETRANGE(JnlLineDim."Dimension Code",PDimCode);`
- codeunit/Codeunit50100.txt:4554 [data_or_transaction, branch] `IF NOT JnlLineDim.FIND('-') THEN`
- codeunit/Codeunit50100.txt:4564 [branch] `ELSE`

### Codeunit 50100 / CancelTransaction
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4585 [data_or_transaction] `CommentLineTemp.SETRANGE("Table Name",CommentLineTemp."Table Name"::P2B);`
- codeunit/Codeunit50100.txt:4586 [data_or_transaction] `CommentLineTemp.SETRANGE("No.", Rec_P2BHdr."No.");`
- codeunit/Codeunit50100.txt:4594 [branch] `IF FormCommentSheet.RUNMODAL = ACTION::OK THEN BEGIN`
- codeunit/Codeunit50100.txt:4595 [branch] `IF xJumlah = FormCommentSheet.GETRECORDCOUNT THEN BEGIN`
- codeunit/Codeunit50100.txt:4597 [data_or_transaction] `ERROR('Comment Line perlu ditambahkan sebelum Cancel... ');`
- codeunit/Codeunit50100.txt:4603 [branch] `END ELSE`
- codeunit/Codeunit50100.txt:4604 [data_or_transaction] `ERROR('Cancel dibatalkan..');`

### Codeunit 50100 / Fn_GetSvrName
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4620 [branch] `IF ISSERVICETIER THEN BEGIN`
- codeunit/Codeunit50100.txt:4621 [branch] `IF ISCLEAR(DomDoc) THEN`
- codeunit/Codeunit50100.txt:4634 [branch] `END ELSE BEGIN`
- codeunit/Codeunit50100.txt:4635 [data_or_transaction] `MyServer.SETRANGE("My Server",TRUE);`
- codeunit/Codeunit50100.txt:4639 [data_or_transaction] `MyDatabase.SETRANGE("My Database",TRUE);`
- codeunit/Codeunit50100.txt:4651 [data_or_transaction] `ActiveSession.SETRANGE("Session ID",SESSIONID);`
- codeunit/Codeunit50100.txt:4655 [branch] `IF Int_Dot > 1 THEN`

### Codeunit 50100 / GetDeptCodeByP2BLine
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4668 [data_or_transaction] `LP2BLine.SETFILTER("Document No.",PDocNo);`
- codeunit/Codeunit50100.txt:4669 [data_or_transaction] `LP2BLine.SETFILTER("Item No.",'<>%1','');`
- codeunit/Codeunit50100.txt:4670 [branch] `IF LP2BLine.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:4672 [branch] `IF LItem.GET(LP2BLine."Item No.") THEN`

### Codeunit 50100 / GetP2BNotificationBySubGroup
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4685 [data_or_transaction] `LRespCenter.SETFILTER(Code,PRespCenter);`
- codeunit/Codeunit50100.txt:4686 [data_or_transaction, branch] `IF LRespCenter.FIND('-') THEN`
- codeunit/Codeunit50100.txt:4687 [branch] `IF LRespCenter."P2B Notification by Prod. Grp" THEN`
- codeunit/Codeunit50100.txt:4689 [branch] `ELSE`

### Codeunit 50100 / GetUserIDByLevelP2BRespCenter
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4699 [data_or_transaction] `LUserSetup.SETFILTER("P2B Resp. Ctr. Filter",PRespCenter);`
- codeunit/Codeunit50100.txt:4700 [data_or_transaction] `LUserSetup.SETFILTER("P2B User Level",PUserLevel);`
- codeunit/Codeunit50100.txt:4701 [data_or_transaction, branch] `IF LUserSetup.FIND('-') THEN`

### Codeunit 50100 / HasStepSubstitution
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4711 [branch] `IF STRPOS(PStep,' ') > 0 THEN`
- codeunit/Codeunit50100.txt:4715 [branch] `IF StepSubstitution[LVi_Counter] <> '' THEN`
- codeunit/Codeunit50100.txt:4719 [branch] `IF PStep = LStepSubstitution THEN`

### Codeunit 50100 / IsMoreThanOneSubGroup
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4739 [data_or_transaction] `LP2BLine.SETFILTER("Document No.",PDocNo);`
- codeunit/Codeunit50100.txt:4740 [data_or_transaction] `LP2BLine.SETFILTER("Item No.",'<>''''');`
- codeunit/Codeunit50100.txt:4741 [data_or_transaction, branch] `IF LP2BLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:4745 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:4746 [branch] `IF LSubGroup <> LP2BLine."User ID Responsibility" THEN`
- codeunit/Codeunit50100.txt:4751 [branch] `UNTIL (LP2BLine.NEXT = 0) OR (LJumlahSubGroup > 1);`

### Codeunit 50100 / IsMoreThanOneSubDept
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4763 [data_or_transaction] `LP2BLine.SETFILTER("Document No.",PDocNo);`
- codeunit/Codeunit50100.txt:4764 [data_or_transaction] `LP2BLine.SETFILTER("Item No.",'<>''''');`
- codeunit/Codeunit50100.txt:4765 [data_or_transaction, branch] `IF LP2BLine.FIND('-') THEN`
- codeunit/Codeunit50100.txt:4769 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:4770 [branch] `IF LSubDept <> LP2BLine."Sub Dept" THEN`
- codeunit/Codeunit50100.txt:4775 [branch] `UNTIL (LP2BLine.NEXT = 0) OR (LJumlahSubDept > 1);`
- codeunit/Codeunit50100.txt:4779 [branch] `IF OneSubDept THEN SubDept:=LSubDept`
- codeunit/Codeunit50100.txt:4780 [branch] `ELSE SubDept:= '';`

### Codeunit 50100 / IsSubGroupLevel
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4788 [branch] `IF PLevel = SubGroupLevel[LVi_Counter] THEN`

### Codeunit 50100 / GetUserP2BSupervisor
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4799 [data_or_transaction] `LUserSetup.SETFILTER("User ID",PUserID);`
- codeunit/Codeunit50100.txt:4800 [data_or_transaction, branch] `IF LUserSetup.FIND('-') THEN`

### Codeunit 50100 / GetDeptCodeByP2BNo
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4809 [data_or_transaction] `LP2BHeader.SETFILTER("No.",PDocNo);`
- codeunit/Codeunit50100.txt:4810 [data_or_transaction, branch] `IF LP2BHeader.FIND('-') THEN`

### Codeunit 50100 / GetP2BSupervisorGlobal
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4821 [data_or_transaction] `LRespCenter.SETFILTER(Code,PRespCenter);`
- codeunit/Codeunit50100.txt:4822 [data_or_transaction, branch] `IF LRespCenter.FIND('-') THEN BEGIN`
- codeunit/Codeunit50100.txt:4825 [branch] `IF LRespCenter."P2B Global Supervisor" <> '' THEN BEGIN`
- codeunit/Codeunit50100.txt:4827 [data_or_transaction] `LUserSetup.SETFILTER("User ID",LRespCenter."P2B Global Supervisor");`
- codeunit/Codeunit50100.txt:4828 [data_or_transaction, branch] `IF LUserSetup.FIND('-') THEN`

### Codeunit 50100 / Fn_CheckP2BNotifByProdGrp
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4843 [data_or_transaction] `Rec_P2BSetup.SETRANGE(Type, Rec_P2BSetup.Type::"User Level");`
- codeunit/Codeunit50100.txt:4844 [data_or_transaction] `Rec_P2BSetup.SETRANGE(Code, Cod_UsrLv);`
- codeunit/Codeunit50100.txt:4845 [branch] `IF Rec_P2BSetup.FINDFIRST THEN BEGIN`
- codeunit/Codeunit50100.txt:4846 [branch] `IF Rec_P2BSetup."P2B Notification by Prod. Grp" THEN`
- codeunit/Codeunit50100.txt:4848 [branch] `ELSE`
- codeunit/Codeunit50100.txt:4850 [branch] `END ELSE`

### Codeunit 50100 / Fn_GetP2BMexApprovalFilter
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4861 [data_or_transaction] `Rec_P2BMEXApprovalSetup.SETRANGE("Responsibility Center", Cod_Owner);`
- codeunit/Codeunit50100.txt:4862 [data_or_transaction] `Rec_P2BMEXApprovalSetup.SETRANGE("User Level", Cod_P2BUserLevel);`
- codeunit/Codeunit50100.txt:4863 [branch] `IF Rec_P2BMEXApprovalSetup.FINDSET THEN`
- codeunit/Codeunit50100.txt:4864 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:4866 [branch] `IF (Rec_P2BMEXApprovalSetup.Approval <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup.Approval)<>0) THEN BEGIN`
- codeunit/Codeunit50100.txt:4867 [branch] `IF Cod_P2BUserLvList = '' THEN`
- codeunit/Codeunit50100.txt:4869 [branch] `ELSE`
- codeunit/Codeunit50100.txt:4874 [branch] `IF (Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup."Approval 2")<>0) THEN BEGIN`
- codeunit/Codeunit50100.txt:4875 [branch] `IF Cod_P2BUserLvList = '' THEN`
- codeunit/Codeunit50100.txt:4877 [branch] `ELSE`
- codeunit/Codeunit50100.txt:4882 [branch] `IF (Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup."Approval 3")<>0) THEN BEGIN`
- codeunit/Codeunit50100.txt:4883 [branch] `IF Cod_P2BUserLvList = '' THEN`
- codeunit/Codeunit50100.txt:4885 [branch] `ELSE`
- codeunit/Codeunit50100.txt:4890 [branch] `IF (Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup."Approval 4")<>0) THEN BEGIN`
- codeunit/Codeunit50100.txt:4891 [branch] `IF Cod_P2BUserLvList = '' THEN`
- codeunit/Codeunit50100.txt:4893 [branch] `ELSE`
- codeunit/Codeunit50100.txt:4898 [branch] `IF (Rec_P2BMEXApprovalSetup."Approval 5" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup."Approval 5")<>0) THEN BEGIN`
- codeunit/Codeunit50100.txt:4899 [branch] `IF Cod_P2BUserLvList = '' THEN`
- codeunit/Codeunit50100.txt:4901 [branch] `ELSE`
- codeunit/Codeunit50100.txt:4904 [branch] `UNTIL Rec_P2BMEXApprovalSetup.NEXT = 0;`

### Codeunit 50100 / GetHistoryRecordByUserID
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4920 [data_or_transaction] `LP2BHeader.SETFILTER(Status,'CLOSE|CANCEL');`
- codeunit/Codeunit50100.txt:4921 [branch] `IF LP2BHeader.FINDSET THEN`
- codeunit/Codeunit50100.txt:4924 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:4926 [branch] `IF (LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH','AQ','AD','SSN']) THEN`
- codeunit/Codeunit50100.txt:4928 [branch] `ELSE`
- codeunit/Codeunit50100.txt:4931 [data_or_transaction] `LP2BLog.SETFILTER("P2B No.",LP2BHeader."No.");`
- codeunit/Codeunit50100.txt:4932 [data_or_transaction] `LP2BLog.SETFILTER(Reason,'EMAIL');`
- codeunit/Codeunit50100.txt:4933 [data_or_transaction] `LP2BLog.SETFILTER("User ID",USERID);`
- codeunit/Codeunit50100.txt:4934 [data_or_transaction, branch] `IF LP2BLog.FIND('-') THEN`
- codeunit/Codeunit50100.txt:4938 [branch] `IF (LP2BHeader."Salesperson Code"=USERID) THEN`
- codeunit/Codeunit50100.txt:4941 [branch] `IF AppendData THEN`
- codeunit/Codeunit50100.txt:4944 [data_or_transaction] `TmpP2BHeader.TRANSFERFIELDS(LP2BHeader);`
- codeunit/Codeunit50100.txt:4948 [branch] `UNTIL LP2BHeader.NEXT=0;`

### Codeunit 50100 / GetTextValueColor
Source: codeunit/Codeunit50100.txt

### Codeunit 50100 / CheckDeptMAS
Source: codeunit/Codeunit50100.txt
- codeunit/Codeunit50100.txt:4964 [branch] `IF (p2bh."Department Code" = '') THEN`
- codeunit/Codeunit50100.txt:4965 [data_or_transaction] `ERROR('Dept. Code masih kosong');`
- codeunit/Codeunit50100.txt:4971 [data_or_transaction] `p2b_header.SETFILTER("Department Code",'%1..%2','301','399');`
- codeunit/Codeunit50100.txt:4972 [data_or_transaction] `p2b_header.SETRANGE("No.",p2bh."No.");`
- codeunit/Codeunit50100.txt:4974 [branch] `IF p2b_header.COUNT > 0 THEN`
- codeunit/Codeunit50100.txt:4975 [data_or_transaction] `ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');`

### Codeunit 50051 / OnRun
Source: codeunit/Codeunit50051.txt

### Codeunit 50051 / OpenJnl
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:30 [data_or_transaction] `Rec_OwnTransfer.SETRANGE("Journal Batch Name", Cod_CurrentOwnBatchName);`

### Codeunit 50051 / BatchSelection
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:45 [branch] `IF (Rec_US."Journal Template Filter" <> Rec_US."Journal Template Filter"::" ") THEN`
- codeunit/Codeunit50051.txt:48 [data_or_transaction] `Rec_OJB.SETRANGE("Journal Template Filter" ,Rec_US."Journal Template Filter");`
- codeunit/Codeunit50051.txt:52 [branch] `IF Rec_OJB.FINDFIRST THEN`
- codeunit/Codeunit50051.txt:54 [branch] `ELSE`

### Codeunit 50051 / PostingOwnershipTransfer
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:69 [branch] `IF NOT CekPostOwnTransfer(Rec_OwnershipTransfer) THEN  //SH1`
- codeunit/Codeunit50051.txt:72 [branch] `IF NOT DIALOG.CONFIRM(Text50000, TRUE) THEN`
- codeunit/Codeunit50051.txt:79 [branch] `IF Rec_OLE.FINDLAST THEN`
- codeunit/Codeunit50051.txt:81 [branch] `ELSE`
- codeunit/Codeunit50051.txt:87 [branch] `REPEAT`
- codeunit/Codeunit50051.txt:88 [branch] `IF Quantity <> 0 THEN`
- codeunit/Codeunit50051.txt:91 [branch] `IF (Txt_DocNo <> "Document No.") THEN`
- codeunit/Codeunit50051.txt:94 [branch] `IF (Rec_OJB."No. Series" <> '') THEN`
- codeunit/Codeunit50051.txt:95 [data_or_transaction] `TESTFIELD("Document No.", CU_NSM.GetNextNo(Rec_OJB."No. Series",0D,FALSE));`
- codeunit/Codeunit50051.txt:98 [branch] `IF "Transfer-from Owner" <> '' THEN BEGIN`
- codeunit/Codeunit50051.txt:107 [state_assignment] `Rec_OLE.Quantity := -"Quantity (Base)";`
- codeunit/Codeunit50051.txt:117 [branch] `END ELSE BEGIN`
- codeunit/Codeunit50051.txt:126 [state_assignment] `Rec_OLE.Quantity := "Quantity (Base)";`
- codeunit/Codeunit50051.txt:137 [branch] `IF (Rec_OJB."No. Series" <> '') THEN`
- codeunit/Codeunit50051.txt:140 [branch] `UNTIL NEXT = 0;`

### Codeunit 50051 / CekPostOwnTransfer
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:157 [branch] `REPEAT`
- codeunit/Codeunit50051.txt:160 [data_or_transaction] `TESTFIELD("Item No.");`
- codeunit/Codeunit50051.txt:161 [data_or_transaction] `TESTFIELD("Posting Date");`
- codeunit/Codeunit50051.txt:162 [data_or_transaction] `TESTFIELD("Document No.");`
- codeunit/Codeunit50051.txt:164 [data_or_transaction] `TESTFIELD("Location Code");`
- codeunit/Codeunit50051.txt:167 [branch] `IF Rec_Location.Ownership THEN`
- codeunit/Codeunit50051.txt:168 [data_or_transaction] `Rec_Location.TESTFIELD(Ownership,TRUE);`
- codeunit/Codeunit50051.txt:170 [data_or_transaction] `TESTFIELD(Quantity);`
- codeunit/Codeunit50051.txt:172 [data_or_transaction] `TESTFIELD(Owner);`
- codeunit/Codeunit50051.txt:175 [branch] `IF ("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '') THEN`
- codeunit/Codeunit50051.txt:176 [data_or_transaction] `ERROR('Transfer-from Owner dan Transfer-to Owner hanya boleh diisi salah satu.');`
- codeunit/Codeunit50051.txt:179 [branch] `IF "P2B Document No." <> '' THEN BEGIN`
- codeunit/Codeunit50051.txt:182 [data_or_transaction] `Rec_OLE.SETRANGE("P2B Doc No.", "P2B Document No.");`
- codeunit/Codeunit50051.txt:183 [branch] `IF Rec_OLE.FINDFIRST THEN`
- codeunit/Codeunit50051.txt:184 [data_or_transaction] `ERROR('Ownership Ledger Entry dengan No. P2B %1 sudah pernah diposting.', "P2B Document No.");`
- codeunit/Codeunit50051.txt:190 [branch] `IF "Transfer-from Owner" <> '' THEN`
- codeunit/Codeunit50051.txt:192 [branch] `ELSE IF "Transfer-to Owner" <> '' THEN`
- codeunit/Codeunit50051.txt:196 [data_or_transaction] `Rec_OwnershipTrans.SETRANGE("Journal Batch Name", "Journal Batch Name");`
- codeunit/Codeunit50051.txt:197 [data_or_transaction] `Rec_OwnershipTrans.SETFILTER("Line No.", '<>%1', "Line No.");`
- codeunit/Codeunit50051.txt:198 [data_or_transaction] `Rec_OwnershipTrans.SETRANGE("Item No.", "Item No.");`
- codeunit/Codeunit50051.txt:199 [data_or_transaction] `Rec_OwnershipTrans.SETRANGE("Document No.", "Document No.");`
- codeunit/Codeunit50051.txt:200 [data_or_transaction] `Rec_OwnershipTrans.SETRANGE("Posting Date", "Posting Date");`
- codeunit/Codeunit50051.txt:201 [data_or_transaction] `Rec_OwnershipTrans.SETFILTER("Transfer-from Owner", '<>%1', '');`
- codeunit/Codeunit50051.txt:202 [data_or_transaction] `Rec_OwnershipTrans.SETRANGE("Transfer-to Owner", '');`
- codeunit/Codeunit50051.txt:203 [branch] `IF Rec_OwnershipTrans.FINDSET THEN`
- codeunit/Codeunit50051.txt:204 [branch] `REPEAT`
- codeunit/Codeunit50051.txt:206 [branch] `UNTIL Rec_OwnershipTrans.NEXT = 0;`
- codeunit/Codeunit50051.txt:208 [data_or_transaction] `Rec_OwnershipTrans.SETRANGE("Transfer-from Owner", '');`
- codeunit/Codeunit50051.txt:209 [data_or_transaction] `Rec_OwnershipTrans.SETFILTER("Transfer-to Owner", '<>%1', '');`
- codeunit/Codeunit50051.txt:210 [branch] `IF Rec_OwnershipTrans.FINDSET THEN`
- codeunit/Codeunit50051.txt:211 [branch] `REPEAT`
- codeunit/Codeunit50051.txt:213 [branch] `UNTIL Rec_OwnershipTrans.NEXT = 0;`
- codeunit/Codeunit50051.txt:215 [branch] `IF Dec_QtyFrom <> Dec_QtyTo THEN`
- codeunit/Codeunit50051.txt:216 [data_or_transaction] `ERROR('Quantity must be Balance for Item %1 Doc No. %2 Posting Date %3',Rec_OwnershipTrans."Item No.",`
- codeunit/Codeunit50051.txt:219 [branch] `UNTIL NEXT = 0;`

### Codeunit 50051 / ValidateOwnerField
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:230 [branch] `IF pLocationCode = '' THEN`
- codeunit/Codeunit50051.txt:231 [data_or_transaction] `ERROR('Location Code cannot be blank');`
- codeunit/Codeunit50051.txt:234 [data_or_transaction] `tLoc.TESTFIELD(Ownership,TRUE);`

### Codeunit 50051 / TempUpdateItemTracking
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:253 [data_or_transaction] `tWRL.SETRANGE("No.", tWRH."No.");`
- codeunit/Codeunit50051.txt:254 [data_or_transaction, branch] `IF tWRL.FIND('-') THEN`
- codeunit/Codeunit50051.txt:255 [branch] `REPEAT`
- codeunit/Codeunit50051.txt:256 [branch] `IF (tWRL."Source Type" = 37) THEN //SALES LINE - RETURN RECEIPT`
- codeunit/Codeunit50051.txt:259 [data_or_transaction] `tSL.SETRANGE("Document Type", tWRL."Source Subtype");`
- codeunit/Codeunit50051.txt:260 [data_or_transaction] `tSL.SETRANGE("Document No.", tWRL."Source No.");`
- codeunit/Codeunit50051.txt:261 [data_or_transaction] `tSL.SETRANGE("Line No.", tWRL."Source Line No.");`
- codeunit/Codeunit50051.txt:262 [data_or_transaction, branch] `IF tSL.FIND('-') THEN`
- codeunit/Codeunit50051.txt:264 [branch] `IF (tSL."Appl.-from Item Entry" <> 0) THEN`
- codeunit/Codeunit50051.txt:267 [branch] `IF (tItem."Item Tracking Code" <> '') THEN`
- codeunit/Codeunit50051.txt:270 [data_or_transaction] `tILE.SETRANGE("Entry No.", tSL."Appl.-from Item Entry");`
- codeunit/Codeunit50051.txt:271 [data_or_transaction, branch] `IF tILE.FIND('-') THEN`
- codeunit/Codeunit50051.txt:273 [branch] `IF (tILE."Lot No." = '') AND (tILE."Expiration Date" = 0D) THEN`
- codeunit/Codeunit50051.txt:281 [data_or_transaction] `tRE.SETRANGE("Source Type", tWRL."Source Type");`
- codeunit/Codeunit50051.txt:282 [data_or_transaction] `tRE.SETRANGE("Source Subtype", tWRL."Source Subtype");`
- codeunit/Codeunit50051.txt:283 [data_or_transaction] `tRE.SETRANGE("Source ID", tWRL."Source No.");`
- codeunit/Codeunit50051.txt:284 [data_or_transaction] `tRE.SETRANGE("Source Ref. No.", tWRL."Source Line No.");`
- codeunit/Codeunit50051.txt:285 [data_or_transaction, branch] `IF tRE.FIND('-') THEN`
- codeunit/Codeunit50051.txt:297 [branch] `UNTIL tWRL.NEXT = 0;`

### Codeunit 50051 / GetLocFilterFromWhseEmployee
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:312 [data_or_transaction] `WhsEmply.SETRANGE("User ID", CurrUserID);`
- codeunit/Codeunit50051.txt:313 [data_or_transaction, branch] `IF WhsEmply.FINDSET(FALSE,FALSE) THEN`
- codeunit/Codeunit50051.txt:314 [branch] `REPEAT`
- codeunit/Codeunit50051.txt:315 [branch] `IF WhsEmply."Location Code" <> '' THEN`
- codeunit/Codeunit50051.txt:317 [branch] `IF tempInteger > 0 THEN tempText += '|';`
- codeunit/Codeunit50051.txt:321 [branch] `UNTIL WhsEmply.NEXT = 0;`

### Codeunit 50051 / CekQuantity
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:372 [branch] `IF tLocation.GET(pLocationCode) THEN; //T30.03`
- codeunit/Codeunit50051.txt:379 [data_or_transaction] `ERROR('Owner cannot be blank');`
- codeunit/Codeunit50051.txt:381 [branch] `IF NOT IsLocOwnership THEN`
- codeunit/Codeunit50051.txt:387 [data_or_transaction] `tItem.SETRANGE("Location Filter", pLocationCode);`
- codeunit/Codeunit50051.txt:388 [data_or_transaction] `tItem.CALCFIELDS(`
- codeunit/Codeunit50051.txt:400 [branch] `ELSE`
- codeunit/Codeunit50051.txt:406 [data_or_transaction] `tItem.SETRANGE("Location Filter", pLocationCode);`
- codeunit/Codeunit50051.txt:407 [branch] `IF NOT SkipBlankOwner THEN`
- codeunit/Codeunit50051.txt:408 [data_or_transaction] `tItem.SETRANGE("Owner Filter", pOwner);`
- codeunit/Codeunit50051.txt:410 [data_or_transaction] `tItem.CALCFIELDS(`
- codeunit/Codeunit50051.txt:425 [branch] `IF (pTransType = 1) THEN`
- codeunit/Codeunit50051.txt:431 [branch] `IF (pTransType = 2) THEN`
- codeunit/Codeunit50051.txt:440 [branch] `IF (pTransType = 3) THEN`
- codeunit/Codeunit50051.txt:447 [data_or_transaction] `tIJL.SETFILTER("Journal Template Name",'<>%1&<>%2', 'PHYS. INVE', 'REVALUATIO');`
- codeunit/Codeunit50051.txt:448 [data_or_transaction] `tIJL.SETRANGE("Entry Type", tIJL."Entry Type"::"Negative Adjmt.");`
- codeunit/Codeunit50051.txt:449 [data_or_transaction] `tIJL.SETRANGE("Item No.", pItemNo);`
- codeunit/Codeunit50051.txt:450 [data_or_transaction] `tIJL.SETRANGE("Location Code", pLocationCode);`
- codeunit/Codeunit50051.txt:451 [branch] `IF IsLocOwnership THEN`
- codeunit/Codeunit50051.txt:452 [branch] `IF NOT SkipBlankOwner THEN`
- codeunit/Codeunit50051.txt:453 [data_or_transaction] `tIJL.SETRANGE(Owner, pOwner);`
- codeunit/Codeunit50051.txt:459 [data_or_transaction] `tIJL.SETFILTER("Quantity (Base)",'>0');`
- codeunit/Codeunit50051.txt:462 [branch] `IF tIJL.FINDFIRST THEN`
- codeunit/Codeunit50051.txt:464 [branch] `IF tIJL.CALCSUMS("Quantity (Base)") THEN`
- codeunit/Codeunit50051.txt:468 [branch] `IF (pTransType = 4) THEN`
- codeunit/Codeunit50051.txt:477 [branch] `IF (pTransType = 5) THEN`
- codeunit/Codeunit50051.txt:486 [data_or_transaction] `tIUoM.SETRANGE("Item No.", pItemNo);`
- codeunit/Codeunit50051.txt:487 [data_or_transaction] `tIUoM.SETRANGE(Code, pUoMCode);`
- codeunit/Codeunit50051.txt:488 [branch] `IF tIUoM.FINDFIRST THEN`
- codeunit/Codeunit50051.txt:490 [branch] `ELSE`
- codeunit/Codeunit50051.txt:491 [data_or_transaction] `ERROR('Unit of Measure Code invalid ...');`
- codeunit/Codeunit50051.txt:495 [data_or_transaction] `tIUoM.SETRANGE("Item No.", pItemNo);`
- codeunit/Codeunit50051.txt:496 [data_or_transaction] `tIUoM.SETRANGE(Code, pxUoMCode);`
- codeunit/Codeunit50051.txt:497 [branch] `IF tIUoM.FINDFIRST THEN`
- codeunit/Codeunit50051.txt:499 [branch] `ELSE`
- codeunit/Codeunit50051.txt:500 [data_or_transaction] `ERROR('Unit of Measure Code invalid ...');`
- codeunit/Codeunit50051.txt:506 [branch] `IF (pTransType = 6) THEN`
- codeunit/Codeunit50051.txt:517 [branch] `IF ((Q_Base - Q_xBase) <= 0) THEN`
- codeunit/Codeunit50051.txt:530 [branch] `ELSE`
- codeunit/Codeunit50051.txt:543 [branch] `ELSE`
- codeunit/Codeunit50051.txt:568 [branch] `IF (tItem."Allow Negative Availability") AND (pTransType = 1) THEN BEGIN`
- codeunit/Codeunit50051.txt:577 [data_or_transaction] `tItem.CALCFIELDS("Qty. on Purch. Order"); //T37.02`
- codeunit/Codeunit50051.txt:580 [branch] `IF vQtyAvailable >= 0 THEN`
- codeunit/Codeunit50051.txt:582 [branch] `ELSE`

### Codeunit 50051 / LookUpOwnerGlobal
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:598 [data_or_transaction] `tDV.SETRANGE("Dimension Code",'OWNERSHIP');`
- codeunit/Codeunit50051.txt:599 [branch] `IF PAGE.RUNMODAL(0,tDV) = ACTION::LookupOK THEN`

### Codeunit 50051 / ValidateOwnerTransferField
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:612 [branch] `IF NOT (tLoc[1].Ownership OR tLoc[2].Ownership) THEN`
- codeunit/Codeunit50051.txt:613 [data_or_transaction] `ERROR(FORMAT(TxtErr001),pFromLocation, pToLocation);`

### Codeunit 50051 / AddWmsLog
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:628 [data_or_transaction] `AllPurpTbl.SETRANGE(Table_Type, Tipe);`
- codeunit/Codeunit50051.txt:629 [data_or_transaction] `AllPurpTbl.SETRANGE(Text50_1, DocNo);`
- codeunit/Codeunit50051.txt:630 [branch] `IF AllPurpTbl.FINDLAST THEN`

### Codeunit 50051 / EncodeCode39
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:670 [branch] `IF NOT (pintSize IN [1,2,3,4,5]) THEN`
- codeunit/Codeunit50051.txt:671 [data_or_transaction] `ERROR(txcErrorSize);`
- codeunit/Codeunit50051.txt:676 [branch] `IF pblnCheckDigit THEN BEGIN`
- codeunit/Codeunit50051.txt:680 [data_or_transaction] `lrecTmpAPT.SETRANGE(Code10_1, FORMAT(pcodBarcode[lintCount1]));`
- codeunit/Codeunit50051.txt:681 [data_or_transaction] `lrecTmpAPT.FIND('-');`
- codeunit/Codeunit50051.txt:693 [data_or_transaction] `lrecTmpAPT.SETRANGE(Code10_1, '*');`
- codeunit/Codeunit50051.txt:694 [data_or_transaction] `lrecTmpAPT.FIND('-');`
- codeunit/Codeunit50051.txt:707 [data_or_transaction] `lrecTmpAPT.SETFILTER(Code10_1, '=%1', FORMAT(pcodBarcode[lintCount1]));`
- codeunit/Codeunit50051.txt:708 [data_or_transaction] `lrecTmpAPT.FIND('-');`
- codeunit/Codeunit50051.txt:718 [data_or_transaction] `lrecTmpAPT.SETRANGE(Code10_1, '*');`
- codeunit/Codeunit50051.txt:719 [data_or_transaction] `lrecTmpAPT.FIND('-');`

### Codeunit 50051 / CreateBMPHeader
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:745 [branch] `IF pblnVertical THEN BEGIN`
- codeunit/Codeunit50051.txt:748 [branch] `END ELSE BEGIN`

### Codeunit 50051 / CreateBarcodeDetail
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:782 [branch] `IF pblnVertical THEN BEGIN`
- codeunit/Codeunit50051.txt:788 [branch] `IF ltxtByte = '1' THEN`
- codeunit/Codeunit50051.txt:790 [branch] `ELSE`
- codeunit/Codeunit50051.txt:804 [branch] `END ELSE BEGIN`
- codeunit/Codeunit50051.txt:809 [branch] `IF ltxtByte = '1' THEN`
- codeunit/Codeunit50051.txt:811 [branch] `ELSE`

### Codeunit 50051 / InitCode39
Source: codeunit/Codeunit50051.txt

### Codeunit 50051 / NewCekQuantity
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:1284 [data_or_transaction] `ERROR('Owner cannot be blank');`
- codeunit/Codeunit50051.txt:1286 [branch] `IF NOT IsLocOwnership THEN`
- codeunit/Codeunit50051.txt:1292 [data_or_transaction] `tItem.SETRANGE("Location Filter", pLocationCode);`
- codeunit/Codeunit50051.txt:1293 [data_or_transaction] `tItem.CALCFIELDS(`
- codeunit/Codeunit50051.txt:1305 [branch] `ELSE`
- codeunit/Codeunit50051.txt:1311 [data_or_transaction] `tItem.SETRANGE("Location Filter", pLocationCode);`
- codeunit/Codeunit50051.txt:1312 [branch] `IF NOT SkipBlankOwner THEN`
- codeunit/Codeunit50051.txt:1313 [data_or_transaction] `tItem.SETRANGE("Owner Filter", pOwner);`
- codeunit/Codeunit50051.txt:1315 [data_or_transaction] `tItem.CALCFIELDS(`
- codeunit/Codeunit50051.txt:1343 [data_or_transaction] `tIJL.SETFILTER("Journal Template Name",'<>%1&<>%2', 'PHYS. INVE', 'REVALUATIO');`
- codeunit/Codeunit50051.txt:1344 [data_or_transaction] `tIJL.SETRANGE("Entry Type", tIJL."Entry Type"::"Negative Adjmt.");`
- codeunit/Codeunit50051.txt:1345 [data_or_transaction] `tIJL.SETRANGE("Item No.", pItemNo);`
- codeunit/Codeunit50051.txt:1346 [data_or_transaction] `tIJL.SETRANGE("Location Code", pLocationCode);`
- codeunit/Codeunit50051.txt:1347 [branch] `IF IsLocOwnership THEN`
- codeunit/Codeunit50051.txt:1348 [branch] `IF NOT SkipBlankOwner THEN`
- codeunit/Codeunit50051.txt:1349 [data_or_transaction] `tIJL.SETRANGE(Owner, pOwner);`
- codeunit/Codeunit50051.txt:1354 [data_or_transaction] `tIJL.SETFILTER("Quantity (Base)",'>0');`
- codeunit/Codeunit50051.txt:1356 [data_or_transaction, branch] `IF tIJL.FIND('-') THEN`
- codeunit/Codeunit50051.txt:1358 [branch] `IF tIJL.CALCSUMS("Quantity (Base)") THEN`
- codeunit/Codeunit50051.txt:1367 [data_or_transaction] `tIUoM.SETRANGE("Item No.", pItemNo);`
- codeunit/Codeunit50051.txt:1368 [data_or_transaction] `tIUoM.SETRANGE(Code, pUoMCode);`
- codeunit/Codeunit50051.txt:1369 [data_or_transaction, branch] `IF tIUoM.FIND('-') THEN`
- codeunit/Codeunit50051.txt:1371 [branch] `ELSE`
- codeunit/Codeunit50051.txt:1372 [data_or_transaction] `ERROR('Unit of Measure Code invalid ...');`
- codeunit/Codeunit50051.txt:1376 [data_or_transaction] `tIUoM.SETRANGE("Item No.", pItemNo);`
- codeunit/Codeunit50051.txt:1377 [data_or_transaction] `tIUoM.SETRANGE(Code, pxUoMCode);`
- codeunit/Codeunit50051.txt:1378 [data_or_transaction, branch] `IF tIUoM.FIND('-') THEN`
- codeunit/Codeunit50051.txt:1380 [branch] `ELSE`
- codeunit/Codeunit50051.txt:1381 [data_or_transaction] `ERROR('Unit of Measure Code invalid ...');`
- codeunit/Codeunit50051.txt:1387 [branch] `IF (pxLocationCode=pLocationCode) AND (pxOwner=pOwner) THEN`
- codeunit/Codeunit50051.txt:1389 [branch] `ELSE`
- codeunit/Codeunit50051.txt:1395 [branch] `IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) THEN`
- codeunit/Codeunit50051.txt:1397 [branch] `IF ((Q_Base - Q_xBase) <= 0) THEN`
- codeunit/Codeunit50051.txt:1399 [branch] `ELSE`
- codeunit/Codeunit50051.txt:1414 [branch] `ELSE`
- codeunit/Codeunit50051.txt:1430 [branch] `ELSE`

### Codeunit 50051 / CheckName
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:1461 [branch] `IF (Rec_UserSetup."Journal Template Filter" <> Rec_UserSetup."Journal Template Filter"::" ") THEN`
- codeunit/Codeunit50051.txt:1462 [data_or_transaction] `Rec_OwnJnlBatch.SETRANGE("Journal Template Filter", Rec_UserSetup."Journal Template Filter");`

### Codeunit 50051 / SetName
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:1471 [data_or_transaction] `tOwnTransfer.SETRANGE("Journal Batch Name", CurrentOwnBatchName);`
- codeunit/Codeunit50051.txt:1473 [branch] `IF tOwnTransfer.FINDFIRST THEN;`

### Page 50062 / NewOnFormLoad
Source: page/Page50062.txt
- page/Page50062.txt:450 [branch] `IF PermissionApprove THEN`
- page/Page50062.txt:466 [data_or_transaction] `SETFILTER("View Font Color",'<0');`

### Page 50062 / GetPermissionPosting
Source: page/Page50062.txt
- page/Page50062.txt:472 [data_or_transaction] `UserSetup.SETRANGE("User ID",USERID);`
- page/Page50062.txt:473 [branch] `IF UserSetup.FINDFIRST THEN`

### Page 50062 / GetPermissionApprove
Source: page/Page50062.txt
- page/Page50062.txt:480 [data_or_transaction] `UserSetup.SETRANGE("User ID",USERID);`
- page/Page50062.txt:481 [branch] `IF UserSetup.FINDFIRST THEN`

### Page 50062 / GetPermissionSkipApprove
Source: page/Page50062.txt
- page/Page50062.txt:488 [data_or_transaction] `UserSetup.SETRANGE("User ID",USERID);`
- page/Page50062.txt:489 [branch] `IF UserSetup.FINDFIRST THEN`

### Page 50062 / CheckFilterAfterGetRecord
Source: page/Page50062.txt

## Conditional structure (static AST, not runtime reachability)
- Codeunit 50100 / IsRespCenterHasNoLocation: IF=3, CASE=0, diagnostics=[]
- Codeunit 50100 / ExistLocationCode: IF=2, CASE=0, diagnostics=[]
- Codeunit 50100 / GetDeptCodeByRespCenter: IF=3, CASE=0, diagnostics=[]
- Codeunit 50100 / CheckingHeader: IF=5, CASE=0, diagnostics=[]
- Codeunit 50100 / IsRespCenterOwner: IF=2, CASE=0, diagnostics=[]
- Codeunit 50100 / IsCrossDivisi: IF=3, CASE=0, diagnostics=[]
- Codeunit 50100 / IsDivisi: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / IsOwner: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / IsSalesAdmin: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / IsBackOffice: IF=2, CASE=0, diagnostics=[]
- Codeunit 50100 / IsKPC: IF=2, CASE=0, diagnostics=[]
- Codeunit 50100 / IsSpesialPerson: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / GetUserP2BRespCenter: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / GetUserLevelP2B: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / ExistOwnershipCode: IF=2, CASE=0, diagnostics=[]
- Codeunit 50100 / CreateLog: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / InitializeUserID: IF=3, CASE=0, diagnostics=[]
- Codeunit 50100 / SetViewWorkflow: IF=2, CASE=0, diagnostics=[]
- Codeunit 50100 / InitializeWorkflowStep: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / ProcessWorkflow: IF=10, CASE=0, diagnostics=[]
- Codeunit 50100 / GetAllUserEmailInWorkflow: IF=4, CASE=0, diagnostics=[]
- Codeunit 50100 / GetPriorStep: IF=3, CASE=0, diagnostics=[]
- Codeunit 50100 / GetNextStep: IF=5, CASE=0, diagnostics=[]
- Codeunit 50100 / UpdateStatusP2BLine: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / GetUserApprovalFromList: IF=154, CASE=0, diagnostics=[]
- Codeunit 50100 / SendEmail: IF=20, CASE=0, diagnostics=[]
- Codeunit 50100 / SendEmailToSalesperson: IF=9, CASE=0, diagnostics=[]
- Codeunit 50100 / GetUserEmail: IF=3, CASE=0, diagnostics=[]
- Codeunit 50100 / GetUserName: IF=2, CASE=0, diagnostics=[]
- Codeunit 50100 / GetUserApproval: IF=25, CASE=1, diagnostics=[]
- Codeunit 50100 / ResetAllUserEmailInWorkflow: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / CreateLogEmail: IF=2, CASE=0, diagnostics=[]
- Codeunit 50100 / GetEmail: IF=4, CASE=0, diagnostics=[]
- Codeunit 50100 / GetUserNameRequesterP2B: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / GetEmailUserP2BTransaction: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / GetFlagBySystemFromDocNo: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / GetUserFlagBySystem: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / CekNotifikasiSendEmail: IF=2, CASE=0, diagnostics=[]
- Codeunit 50100 / ExistUserLevel: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / Approved: IF=2, CASE=0, diagnostics=[]
- Codeunit 50100 / Released: IF=2, CASE=1, diagnostics=[]
- Codeunit 50100 / Canceled: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / CheckLocationType: IF=6, CASE=0, diagnostics=[]
- Codeunit 50100 / IsSkipApproveLevel: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / GetQuantityAvailable: IF=12, CASE=0, diagnostics=[]
- Codeunit 50100 / Posted: IF=6, CASE=1, diagnostics=[]
- Codeunit 50100 / CheckingLine: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / PostingTransferOrderWMS: IF=5, CASE=0, diagnostics=[]
- Codeunit 50100 / PostingItemJournal: IF=12, CASE=0, diagnostics=[]
- Codeunit 50100 / LocationWMS: IF=2, CASE=0, diagnostics=[]
- Codeunit 50100 / PostingOwnerTransfer: IF=14, CASE=0, diagnostics=[]
- Codeunit 50100 / PostingTransferOrder: IF=3, CASE=0, diagnostics=[]
- Codeunit 50100 / PostingLoan: IF=7, CASE=0, diagnostics=[]
- Codeunit 50100 / CopyCommentLines: IF=2, CASE=1, diagnostics=[]
- Codeunit 50100 / CancelTransaction: IF=2, CASE=0, diagnostics=[]
- Codeunit 50100 / Fn_GetSvrName: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / GetDeptCodeByP2BLine: IF=2, CASE=0, diagnostics=[]
- Codeunit 50100 / GetP2BNotificationBySubGroup: IF=2, CASE=0, diagnostics=[]
- Codeunit 50100 / GetUserIDByLevelP2BRespCenter: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / HasStepSubstitution: IF=2, CASE=0, diagnostics=[]
- Codeunit 50100 / IsMoreThanOneSubGroup: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / IsMoreThanOneSubDept: IF=2, CASE=0, diagnostics=[]
- Codeunit 50100 / GetUserP2BSupervisor: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / GetDeptCodeByP2BNo: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / GetP2BSupervisorGlobal: IF=1, CASE=0, diagnostics=[]
- Codeunit 50100 / Fn_CheckP2BNotifByProdGrp: IF=2, CASE=0, diagnostics=[]
- Codeunit 50100 / Fn_GetP2BMexApprovalFilter: IF=9, CASE=0, diagnostics=[]
- Codeunit 50100 / GetHistoryRecordByUserID: IF=5, CASE=0, diagnostics=[]
- Codeunit 50100 / CheckDeptMAS: IF=2, CASE=0, diagnostics=[]
- Codeunit 50051 / OnRun: IF=0, CASE=0, diagnostics=['procedure_body_not_found']
- Codeunit 50051 / BatchSelection: IF=2, CASE=0, diagnostics=[]
- Codeunit 50051 / PostingOwnershipTransfer: IF=7, CASE=0, diagnostics=[]
- Codeunit 50051 / CekPostOwnTransfer: IF=9, CASE=0, diagnostics=[]
- Codeunit 50051 / ValidateOwnerField: IF=1, CASE=0, diagnostics=[]
- Codeunit 50051 / TempUpdateItemTracking: IF=7, CASE=0, diagnostics=[]
- Codeunit 50051 / GetLocFilterFromWhseEmployee: IF=1, CASE=0, diagnostics=[]
- Codeunit 50051 / CekQuantity: IF=21, CASE=0, diagnostics=[]
- Codeunit 50051 / LookUpOwnerGlobal: IF=1, CASE=0, diagnostics=[]
- Codeunit 50051 / ValidateOwnerTransferField: IF=1, CASE=0, diagnostics=[]
- Codeunit 50051 / AddWmsLog: IF=1, CASE=0, diagnostics=[]
- Codeunit 50051 / EncodeCode39: IF=2, CASE=0, diagnostics=[]
- Codeunit 50051 / CreateBMPHeader: IF=1, CASE=0, diagnostics=[]
- Codeunit 50051 / CreateBarcodeDetail: IF=3, CASE=0, diagnostics=[]
- Codeunit 50051 / NewCekQuantity: IF=14, CASE=0, diagnostics=[]
- Codeunit 50051 / CheckName: IF=1, CASE=0, diagnostics=[]
- Codeunit 50051 / SetName: IF=1, CASE=0, diagnostics=[]
- Page 50062 / NewOnFormLoad: IF=1, CASE=0, diagnostics=[]
- Page 50062 / GetPermissionPosting: IF=1, CASE=0, diagnostics=[]
- Page 50062 / GetPermissionApprove: IF=1, CASE=0, diagnostics=[]
- Page 50062 / GetPermissionSkipApprove: IF=1, CASE=0, diagnostics=[]

## Guarded ledger/record effects (static provenance, not execution)
- Codeunit 50100:1045 -> Codeunit 50100.UpdateStatusP2BLine -> Table 50014.MODIFYALL [guards: (if_true: WorkflowP2B.FINDFIRST) AND (if_false: GVarStatus = GVarStatus::Open) AND (if_true: GVarStatus = GVarStatus::Release) AND (if_true: ("Current Step" = '') OR ("Current Step" = 'FINISH'))] (target source line 1345, static_callee_source_effect_not_execution)
- Codeunit 50100:3292 -> Codeunit 50100.CheckingLine -> Table 50014.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3776, static_callee_source_effect_not_execution)
- Codeunit 50100:3293 -> Codeunit 50100.CheckingLine -> Table 50014.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3776, static_callee_source_effect_not_execution)
- Codeunit 50100:3294 -> Codeunit 50100.CheckingLine -> Table 50014.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3776, static_callee_source_effect_not_execution)
- Codeunit 50100:3299 -> Codeunit 50100.CheckingLine -> Table 50014.TESTFIELD [guards: (if_true: (IsOwner(USERID,Owner)))] (target source line 3776, static_callee_source_effect_not_execution)
- Codeunit 50100:3363 -> Codeunit 50100.UpdateStatusP2BLine -> Table 50014.MODIFYALL [guards: no_enclosing_branch_identified] (target source line 1345, static_callee_source_effect_not_execution)
- Codeunit 50100:3398 -> Codeunit 50100.UpdateStatusP2BLine -> Table 50014.MODIFYALL [guards: no_enclosing_branch_identified] (target source line 1345, static_callee_source_effect_not_execution)
- Codeunit 50100:3693 -> Codeunit 50100.CheckingLine -> Table 50014.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3776, static_callee_source_effect_not_execution)
- Codeunit 50100:3715 -> Codeunit 50100.CheckingLine -> Table 50014.TESTFIELD [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3776, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3811, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3812, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.INSERT [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3813, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3815, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3817, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3818, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3819, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3820, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3821, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3824, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3825, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3826, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3827, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3828, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3829, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3830, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3834, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3837, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3838, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3842, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3845, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3846, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3847, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3848, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3861, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3862, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3863, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3866, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3867, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3869, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3871, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3872, static_callee_source_effect_not_execution)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (target source line 3873, static_callee_source_effect_not_execution)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_false: WMS)] (target source line 3971, static_callee_source_effect_not_execution)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_false: WMS)] (target source line 3980, static_callee_source_effect_not_execution)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_false: WMS)] (target source line 3981, static_callee_source_effect_not_execution)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_false: WMS)] (target source line 3982, static_callee_source_effect_not_execution)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_false: WMS)] (target source line 3983, static_callee_source_effect_not_execution)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_false: WMS)] (target source line 3984, static_callee_source_effect_not_execution)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_false: WMS)] (target source line 3985, static_callee_source_effect_not_execution)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_false: WMS)] (target source line 3987, static_callee_source_effect_not_execution)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_false: WMS)] (target source line 3990, static_callee_source_effect_not_execution)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_false: WMS)] (target source line 3992, static_callee_source_effect_not_execution)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_false: WMS)] (target source line 3993, static_callee_source_effect_not_execution)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_false: WMS)] (target source line 3994, static_callee_source_effect_not_execution)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_false: WMS)] (target source line 3997, static_callee_source_effect_not_execution)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_false: WMS)] (target source line 3998, static_callee_source_effect_not_execution)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_true: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4147, static_callee_source_effect_not_execution)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_true: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4148, static_callee_source_effect_not_execution)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_true: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4181, static_callee_source_effect_not_execution)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_true: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4182, static_callee_source_effect_not_execution)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_true: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4183, static_callee_source_effect_not_execution)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_true: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4184, static_callee_source_effect_not_execution)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_true: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4186, static_callee_source_effect_not_execution)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_true: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4187, static_callee_source_effect_not_execution)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_true: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4196, static_callee_source_effect_not_execution)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_true: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4197, static_callee_source_effect_not_execution)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_true: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4205, static_callee_source_effect_not_execution)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_true: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4206, static_callee_source_effect_not_execution)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_true: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4207, static_callee_source_effect_not_execution)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_true: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4208, static_callee_source_effect_not_execution)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_true: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4210, static_callee_source_effect_not_execution)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_true: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4211, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4256, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4257, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4260, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.INSERT [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4264, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4265, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4266, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4268, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4269, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4272, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4275, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4278, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4279, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4280, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4281, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4282, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4283, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4286, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4287, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4290, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4291, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4294, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4295, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4296, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4309, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4310, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4311, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4312, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4315, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4316, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4317, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4318, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4320, static_callee_source_effect_not_execution)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (target source line 4321, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4388, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4389, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4390, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.INSERT [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4392, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4393, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4394, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4395, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4396, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4398, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4400, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4402, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4403, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4405, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4406, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4408, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4412, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4415, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4416, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4417, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4418, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4419, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4420, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4421, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4424, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4428, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4431, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4432, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4435, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4449, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4450, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4451, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4452, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4455, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4456, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4457, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4458, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4460, static_callee_source_effect_not_execution)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE [guards: (case_arm: "Posting To" = "Posting To"::Loan)] (target source line 4461, static_callee_source_effect_not_execution)
- Codeunit 50100:3746 -> Codeunit 50100.UpdateStatusP2BLine -> Table 50014.MODIFYALL [guards: no_enclosing_branch_identified] (target source line 1345, static_callee_source_effect_not_execution)
- Codeunit 50051:69 -> Codeunit 50051.CekPostOwnTransfer -> Table 14.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 168, static_callee_source_effect_not_execution)
- Codeunit 50051:596 -> Codeunit 50051.ValidateOwnerField -> Table 14.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 234, static_callee_source_effect_not_execution)

## Callsite path conditions (static branch containment only)
- Codeunit 50100:204 -> Codeunit 50100.GetCountSeparator [(if_true: PVariant)] (static containment, satisfiability unknown)
- Codeunit 50100:214 -> Codeunit 50100.GetCountSeparator [(if_true: LRespCenter.GET(PRespCenter))] (static containment, satisfiability unknown)
- Codeunit 50100:495 -> Codeunit 50100.GetCountSeparator [(if_true: PVariant)] (static containment, satisfiability unknown)
- Codeunit 50100:505 -> Codeunit 50100.GetCountSeparator [(if_true: LRespCenter.GET(PRespCenter))] (static containment, satisfiability unknown)
- Codeunit 50100:1022 -> Codeunit 50100.GetAllUserEmailInWorkflow [(if_true: WorkflowP2B.FINDFIRST) AND (if_true: GVarStatus = GVarStatus::Open)] (static containment, satisfiability unknown)
- Codeunit 50100:1032 -> Codeunit 50100.IsOwner [(if_true: WorkflowP2B.FINDFIRST) AND (if_false: GVarStatus = GVarStatus::Open) AND (if_true: GVarStatus = GVarStatus::Release)] (static containment, satisfiability unknown)
- Codeunit 50100:1036 -> Codeunit 50100.GetNextStep [(if_true: WorkflowP2B.FINDFIRST) AND (if_false: GVarStatus = GVarStatus::Open) AND (if_true: GVarStatus = GVarStatus::Release)] (static containment, satisfiability unknown)
- Codeunit 50100:1045 -> Codeunit 50100.UpdateStatusP2BLine [(if_true: WorkflowP2B.FINDFIRST) AND (if_false: GVarStatus = GVarStatus::Open) AND (if_true: GVarStatus = GVarStatus::Release) AND (if_true: ("Current Step" = '') OR ("Current Step" = 'FINISH'))] (static containment, satisfiability unknown)
- Codeunit 50100:1046 -> Codeunit 50100.CreateLog [(if_true: WorkflowP2B.FINDFIRST) AND (if_false: GVarStatus = GVarStatus::Open) AND (if_true: GVarStatus = GVarStatus::Release) AND (if_true: ("Current Step" = '') OR ("Current Step" = 'FINISH'))] (static containment, satisfiability unknown)
- Codeunit 50100:1049 -> Codeunit 50100.SendEmail [(if_true: WorkflowP2B.FINDFIRST) AND (if_false: GVarStatus = GVarStatus::Open) AND (if_true: GVarStatus = GVarStatus::Release) AND (if_true: ("Current Step" = '') OR ("Current Step" = 'FINISH'))] (static containment, satisfiability unknown)
- Codeunit 50100:1055 -> Codeunit 50100.GetUserApprovalFromList [(if_true: WorkflowP2B.FINDFIRST) AND (if_false: GVarStatus = GVarStatus::Open) AND (if_true: GVarStatus = GVarStatus::Release) AND (if_false: ("Current Step" = '') OR ("Current Step" = 'FINISH'))] (static containment, satisfiability unknown)
- Codeunit 50100:1061 -> Codeunit 50100.GetNextStep [ambiguous branch association]
- Codeunit 50100:1065 -> Codeunit 50100.GetUserApprovalFromList [(if_true: WorkflowP2B.FINDFIRST) AND (if_false: GVarStatus = GVarStatus::Open) AND (if_true: GVarStatus = GVarStatus::Release) AND (if_false: ("Current Step" = '') OR ("Current Step" = 'FINISH')) AND (if_true: GetNextStep("Current Step") <> '')] (static containment, satisfiability unknown)
- Codeunit 50100:1065 -> Codeunit 50100.GetNextStep [(if_true: WorkflowP2B.FINDFIRST) AND (if_false: GVarStatus = GVarStatus::Open) AND (if_true: GVarStatus = GVarStatus::Release) AND (if_false: ("Current Step" = '') OR ("Current Step" = 'FINISH')) AND (if_true: GetNextStep("Current Step") <> '')] (static containment, satisfiability unknown)
- Codeunit 50100:1074 -> Codeunit 50100.CreateLog [(if_true: WorkflowP2B.FINDFIRST) AND (if_false: GVarStatus = GVarStatus::Open) AND (if_true: GVarStatus = GVarStatus::Release) AND (if_false: ("Current Step" = '') OR ("Current Step" = 'FINISH'))] (static containment, satisfiability unknown)
- Codeunit 50100:1077 -> Codeunit 50100.SendEmail [(if_true: WorkflowP2B.FINDFIRST) AND (if_false: GVarStatus = GVarStatus::Open) AND (if_true: GVarStatus = GVarStatus::Release) AND (if_false: ("Current Step" = '') OR ("Current Step" = 'FINISH'))] (static containment, satisfiability unknown)
- Codeunit 50100:1084 -> Codeunit 50100.GetPriorStep [(if_true: WorkflowP2B.FINDFIRST) AND (if_false: GVarStatus = GVarStatus::Open) AND (if_false: GVarStatus = GVarStatus::Release) AND (if_true: GVarStatus = GVarStatus::Cancel)] (static containment, satisfiability unknown)
- Codeunit 50100:1087 -> Codeunit 50100.CreateLog [(if_true: WorkflowP2B.FINDFIRST) AND (if_false: GVarStatus = GVarStatus::Open) AND (if_false: GVarStatus = GVarStatus::Release) AND (if_true: GVarStatus = GVarStatus::Cancel)] (static containment, satisfiability unknown)
- Codeunit 50100:1090 -> Codeunit 50100.SendEmail [(if_true: WorkflowP2B.FINDFIRST) AND (if_false: GVarStatus = GVarStatus::Open) AND (if_false: GVarStatus = GVarStatus::Release) AND (if_true: GVarStatus = GVarStatus::Cancel)] (static containment, satisfiability unknown)
- Codeunit 50100:1095 -> Codeunit 50100.SendEmailToSalesperson [(if_true: WorkflowP2B.FINDFIRST) AND (if_true: ("Posting To"="Posting To"::Loan)AND("Salesperson Code"<>''))] (static containment, satisfiability unknown)
- Codeunit 50100:1122 -> Codeunit 50100.SetGlobalTempLogEmail [(if_true: LVi_Counter = 1)] (static containment, satisfiability unknown)
- Codeunit 50100:1123 -> Codeunit 50100.GetUserEmail [(if_true: LVi_Counter = 1)] (static containment, satisfiability unknown)
- Codeunit 50100:1124 -> Codeunit 50100.GetUserName [(if_true: LVi_Counter = 1)] (static containment, satisfiability unknown)
- Codeunit 50100:1127 -> Codeunit 50100.SetGlobalTempLogSequence [(if_true: LVi_Counter = 1)] (static containment, satisfiability unknown)
- Codeunit 50100:1131 -> Codeunit 50100.SetGlobalTempLogEmailNotif [(if_true: LVi_Counter = 1) AND (if_true: Rec_UserSetup."Not Send P2B Notifikasi")] (static containment, satisfiability unknown)
- Codeunit 50100:1133 -> Codeunit 50100.SetGlobalTempLogEmailNotif [(if_true: LVi_Counter = 1) AND (if_false: Rec_UserSetup."Not Send P2B Notifikasi")] (static containment, satisfiability unknown)
- Codeunit 50100:1139 -> Codeunit 50100.GetUserApproval [(if_false: LVi_Counter = 1) AND (if_true: LVi_Counter = 2)] (static containment, satisfiability unknown)
- Codeunit 50100:1142 -> Codeunit 50100.GetUserApproval [(if_false: LVi_Counter = 1) AND (if_false: LVi_Counter = 2)] (static containment, satisfiability unknown)
- Codeunit 50100:1159 -> Codeunit 50100.CreateLogEmail [(if_true: GTempStep[LVi_Counter] = GTempStep[GTempCounter])] (static containment, satisfiability unknown)
- Codeunit 50100:1160 -> Codeunit 50100.GetUserEmail [(if_true: GTempStep[LVi_Counter] = GTempStep[GTempCounter])] (static containment, satisfiability unknown)
- Codeunit 50100:1165 -> Codeunit 50100.CreateLogEmail [(if_false: GTempStep[LVi_Counter] = GTempStep[GTempCounter])] (static containment, satisfiability unknown)
- Codeunit 50100:1166 -> Codeunit 50100.GetUserEmail [(if_false: GTempStep[LVi_Counter] = GTempStep[GTempCounter])] (static containment, satisfiability unknown)
- Codeunit 50100:1407 -> Codeunit 50100.GetUserP2BRespCenter [(if_true: PCurrentOnly) AND (if_true: LP2BLog.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 50100:1408 -> Codeunit 50100.GetDeptCodeByRespCenter [(if_true: PCurrentOnly) AND (if_true: LP2BLog.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 50100:1408 -> Codeunit 50100.GetDeptCodeByP2BLine [(if_true: PCurrentOnly) AND (if_true: LP2BLog.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 50100:1409 -> Codeunit 50100.GetUserP2BRespCenter [(if_true: PCurrentOnly) AND (if_true: LP2BLog.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 50100:1411 -> Codeunit 50100.GetUserP2BRespCenter [(if_true: PCurrentOnly) AND (if_true: LP2BLog.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 50100:1413 -> Codeunit 50100.GetP2BNotificationBySubGroup [(if_true: PCurrentOnly) AND (if_true: LP2BLog.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 50100:1417 -> Codeunit 50100.GetUserP2BRespCenter [(if_false: PCurrentOnly)] (static containment, satisfiability unknown)
- Codeunit 50100:1419 -> Codeunit 50100.GetP2BNotificationBySubGroup [(if_false: PCurrentOnly) AND (if_true: (WorkflowP2B.Owner = GetUserP2BRespCenter(LP2BLog."User ID")))] (static containment, satisfiability unknown)
- Codeunit 50100:1428 -> Codeunit 50100.HasStepSubstitution [(if_true: LP2BNotificationBySubGroup = 1)] (static containment, satisfiability unknown)
- Codeunit 50100:1430 -> Codeunit 50100.IsMoreThanOneSubGroup [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution))] (static containment, satisfiability unknown)
- Codeunit 50100:1434 -> Codeunit 50100.IsMoreThanOneSubDept [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo))] (static containment, satisfiability unknown)
- Codeunit 50100:1439 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERID')] (static containment, satisfiability unknown)
- Codeunit 50100:1444 -> Codeunit 50100.GetUserName [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1444 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1449 -> Codeunit 50100.GetUserEmail [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1449 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1454 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERID')] (static containment, satisfiability unknown)
- Codeunit 50100:1459 -> Codeunit 50100.GetUserName [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1459 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1464 -> Codeunit 50100.GetUserEmail [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1464 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1472 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERID')] (static containment, satisfiability unknown)
- Codeunit 50100:1477 -> Codeunit 50100.GetUserName [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1477 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1482 -> Codeunit 50100.GetUserEmail [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1482 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1487 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERID')] (static containment, satisfiability unknown)
- Codeunit 50100:1492 -> Codeunit 50100.GetUserName [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1492 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1497 -> Codeunit 50100.GetUserEmail [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1497 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1502 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERID')] (static containment, satisfiability unknown)
- Codeunit 50100:1507 -> Codeunit 50100.GetUserName [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1507 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1512 -> Codeunit 50100.GetUserEmail [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1512 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1525 -> Codeunit 50100.IsMoreThanOneSubGroup [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_false: IsMoreThanOneSubGroup(PDocNo))] (static containment, satisfiability unknown)
- Codeunit 50100:1530 -> Codeunit 50100.IsSubGroupLevel [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_false: IsMoreThanOneSubGroup(PDocNo))] (static containment, satisfiability unknown)
- Codeunit 50100:1530 -> Codeunit 50100.GetUserLevelP2B [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_false: IsMoreThanOneSubGroup(PDocNo))] (static containment, satisfiability unknown)
- Codeunit 50100:1535 -> Codeunit 50100.ExistUserID [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_false: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID")))] (static containment, satisfiability unknown)
- Codeunit 50100:1554 -> Codeunit 50100.IsSupervisorLevel [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution))] (static containment, satisfiability unknown)
- Codeunit 50100:1554 -> Codeunit 50100.GetUserLevelP2B [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution))] (static containment, satisfiability unknown)
- Codeunit 50100:1558 -> Codeunit 50100.GetUserP2BSupervisor [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) AND (if_true: LP2BLine.FINDFIRST)] (static containment, satisfiability unknown)
- Codeunit 50100:1573 -> Codeunit 50100.GetUserLevelP2B [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) AND (if_true: LP2BLine.FINDFIRST) AND (if_false: LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility"))] (static containment, satisfiability unknown)
- Codeunit 50100:1598 -> Codeunit 50100.IsMoreThanOneSubDept [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0))] (static containment, satisfiability unknown)
- Codeunit 50100:1603 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERID')] (static containment, satisfiability unknown)
- Codeunit 50100:1608 -> Codeunit 50100.GetUserName [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1608 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1613 -> Codeunit 50100.GetUserEmail [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1613 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1618 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERID')] (static containment, satisfiability unknown)
- Codeunit 50100:1623 -> Codeunit 50100.GetUserName [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1623 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1628 -> Codeunit 50100.GetUserEmail [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1628 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_true: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1636 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERID')] (static containment, satisfiability unknown)
- Codeunit 50100:1641 -> Codeunit 50100.GetUserName [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1641 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1646 -> Codeunit 50100.GetUserEmail [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1646 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1651 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERID')] (static containment, satisfiability unknown)
- Codeunit 50100:1656 -> Codeunit 50100.GetUserName [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1656 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1661 -> Codeunit 50100.GetUserEmail [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1661 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_false: LP2BNotificationBySubGroup = 1) AND (if_true: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_false: VOneSubDept AND (VSubDept='4B')) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1673 -> Codeunit 50100.IsSubGroupLevel [(if_false: LP2BNotificationBySubGroup = 1) AND (if_false: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0))] (static containment, satisfiability unknown)
- Codeunit 50100:1673 -> Codeunit 50100.GetUserLevelP2B [(if_false: LP2BNotificationBySubGroup = 1) AND (if_false: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0))] (static containment, satisfiability unknown)
- Codeunit 50100:1693 -> Codeunit 50100.IsSupervisorLevel [(if_false: LP2BNotificationBySubGroup = 1) AND (if_false: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_false: IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID")))] (static containment, satisfiability unknown)
- Codeunit 50100:1693 -> Codeunit 50100.GetUserLevelP2B [(if_false: LP2BNotificationBySubGroup = 1) AND (if_false: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_false: IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID")))] (static containment, satisfiability unknown)
- Codeunit 50100:1697 -> Codeunit 50100.GetUserP2BSupervisor [(if_false: LP2BNotificationBySubGroup = 1) AND (if_false: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_false: IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) AND (if_true: IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) AND (if_true: LP2BLine.FINDFIRST)] (static containment, satisfiability unknown)
- Codeunit 50100:1712 -> Codeunit 50100.GetUserLevelP2B [(if_false: LP2BNotificationBySubGroup = 1) AND (if_false: (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0)) AND (if_false: IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) AND (if_true: IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) AND (if_true: LP2BLine.FINDFIRST) AND (if_false: LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility"))] (static containment, satisfiability unknown)
- Codeunit 50100:1771 -> Codeunit 50100.GetFlagBySystemFromDocNo [(if_true: (GetNextStep(CurrentStep) = '') AND (PResult = 'EMAIL') AND (CurrentStep='SALES ADMIN'))] (static containment, satisfiability unknown)
- Codeunit 50100:1772 -> Codeunit 50100.GetUserFlagBySystem [(if_true: (GetNextStep(CurrentStep) = '') AND (PResult = 'EMAIL') AND (CurrentStep='SALES ADMIN')) AND (if_true: GetFlagBySystemFromDocNo(LP2BLog."P2B No."))] (static containment, satisfiability unknown)
- Codeunit 50100:1774 -> Codeunit 50100.GetUserFlagBySystem [(if_true: (GetNextStep(CurrentStep) = '') AND (PResult = 'EMAIL') AND (CurrentStep='SALES ADMIN')) AND (if_false: GetFlagBySystemFromDocNo(LP2BLog."P2B No."))] (static containment, satisfiability unknown)
- Codeunit 50100:1779 -> Codeunit 50100.GetDeptCodeByP2BNo [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0)] (static containment, satisfiability unknown)
- Codeunit 50100:1783 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_true: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'USERID')] (static containment, satisfiability unknown)
- Codeunit 50100:1788 -> Codeunit 50100.GetUserName [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_true: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1788 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_true: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1793 -> Codeunit 50100.GetUserEmail [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_true: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1793 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_true: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1798 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_true: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'USERID')] (static containment, satisfiability unknown)
- Codeunit 50100:1803 -> Codeunit 50100.GetUserName [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_true: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1803 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_true: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1808 -> Codeunit 50100.GetUserEmail [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_true: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1808 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_true: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1814 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_false: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'USERID')] (static containment, satisfiability unknown)
- Codeunit 50100:1819 -> Codeunit 50100.GetUserName [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_false: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1819 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_false: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1824 -> Codeunit 50100.GetUserEmail [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_false: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1824 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_false: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1829 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_false: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'USERID')] (static containment, satisfiability unknown)
- Codeunit 50100:1834 -> Codeunit 50100.GetUserName [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_false: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1834 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_false: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1839 -> Codeunit 50100.GetUserEmail [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_false: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1839 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0) AND (if_false: GetDeptCodeByP2BNo(PDocNo)='104-B') AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1885 -> Codeunit 50100.GetUserP2BRespCenter [(if_true: LP2BLog.FINDLAST) AND (if_true: LP2BLog.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 50100:1886 -> Codeunit 50100.GetUserP2BRespCenter [(if_true: LP2BLog.FINDLAST) AND (if_true: LP2BLog.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 50100:1888 -> Codeunit 50100.GetUserP2BRespCenter [(if_true: LP2BLog.FINDLAST) AND (if_true: LP2BLog.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 50100:1890 -> Codeunit 50100.GetP2BNotificationBySubGroup [(if_true: LP2BLog.FINDLAST) AND (if_true: LP2BLog.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 50100:1894 -> Codeunit 50100.GetUserP2BRespCenter [(if_false: LP2BLog.FINDLAST)] (static containment, satisfiability unknown)
- Codeunit 50100:1896 -> Codeunit 50100.GetP2BNotificationBySubGroup [(if_false: LP2BLog.FINDLAST) AND (if_true: (WorkflowP2B.Owner = GetUserP2BRespCenter(LP2BLog."User ID")))] (static containment, satisfiability unknown)
- Codeunit 50100:1906 -> Codeunit 50100.HasStepSubstitution [(if_true: LP2BNotificationBySubGroup = 1)] (static containment, satisfiability unknown)
- Codeunit 50100:1908 -> Codeunit 50100.IsMoreThanOneSubGroup [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution))] (static containment, satisfiability unknown)
- Codeunit 50100:1910 -> Codeunit 50100.GetCountSeparator [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo))] (static containment, satisfiability unknown)
- Codeunit 50100:1914 -> Codeunit 50100.GetP2BSupervisorGlobal [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo))] (static containment, satisfiability unknown)
- Codeunit 50100:1917 -> Codeunit 50100.ExistUserLevel [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: LVs_SpvGlobalRespCenter <> '')] (static containment, satisfiability unknown)
- Codeunit 50100:1925 -> Codeunit 50100.GetUserName [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: LVs_SpvGlobalRespCenter <> '') AND (if_true: LVb_Found) AND (if_true: LVs_SpvLevelRespCenter = SELECTSTR(LVi_Counter,LStepWorkflowSubstitution)) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1927 -> Codeunit 50100.GetUserEmail [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: LVs_SpvGlobalRespCenter <> '') AND (if_true: LVb_Found) AND (if_true: LVs_SpvLevelRespCenter = SELECTSTR(LVi_Counter,LStepWorkflowSubstitution)) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1933 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: LVs_SpvGlobalRespCenter <> '') AND (if_true: LVb_Found) AND (if_false: LVs_SpvLevelRespCenter = SELECTSTR(LVi_Counter,LStepWorkflowSubstitution)) AND (if_true: PResult = 'USERID')] (static containment, satisfiability unknown)
- Codeunit 50100:1938 -> Codeunit 50100.GetUserName [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: LVs_SpvGlobalRespCenter <> '') AND (if_true: LVb_Found) AND (if_false: LVs_SpvLevelRespCenter = SELECTSTR(LVi_Counter,LStepWorkflowSubstitution)) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1938 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: LVs_SpvGlobalRespCenter <> '') AND (if_true: LVb_Found) AND (if_false: LVs_SpvLevelRespCenter = SELECTSTR(LVi_Counter,LStepWorkflowSubstitution)) AND (if_true: PResult = 'USERNAME')] (static containment, satisfiability unknown)
- Codeunit 50100:1943 -> Codeunit 50100.GetUserEmail [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: LVs_SpvGlobalRespCenter <> '') AND (if_true: LVb_Found) AND (if_false: LVs_SpvLevelRespCenter = SELECTSTR(LVi_Counter,LStepWorkflowSubstitution)) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1943 -> Codeunit 50100.GetUserIDByLevelP2BRespCenter [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_true: IsMoreThanOneSubGroup(PDocNo)) AND (if_true: LVs_SpvGlobalRespCenter <> '') AND (if_true: LVb_Found) AND (if_false: LVs_SpvLevelRespCenter = SELECTSTR(LVi_Counter,LStepWorkflowSubstitution)) AND (if_true: PResult = 'EMAIL')] (static containment, satisfiability unknown)
- Codeunit 50100:1957 -> Codeunit 50100.IsSubGroupLevel [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_false: IsMoreThanOneSubGroup(PDocNo))] (static containment, satisfiability unknown)
- Codeunit 50100:1957 -> Codeunit 50100.GetUserLevelP2B [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_false: IsMoreThanOneSubGroup(PDocNo))] (static containment, satisfiability unknown)
- Codeunit 50100:1977 -> Codeunit 50100.IsSupervisorLevel [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_false: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID")))] (static containment, satisfiability unknown)
- Codeunit 50100:1977 -> Codeunit 50100.GetUserLevelP2B [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_false: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID")))] (static containment, satisfiability unknown)
- Codeunit 50100:1981 -> Codeunit 50100.GetUserP2BSupervisor [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_false: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) AND (if_true: IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) AND (if_true: LP2BLine.FINDFIRST)] (static containment, satisfiability unknown)
- Codeunit 50100:1996 -> Codeunit 50100.GetUserLevelP2B [(if_true: LP2BNotificationBySubGroup = 1) AND (if_true: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_false: IsMoreThanOneSubGroup(PDocNo)) AND (if_false: IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) AND (if_true: IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) AND (if_true: LP2BLine.FINDFIRST) AND (if_false: LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility"))] (static containment, satisfiability unknown)
- Codeunit 50100:2021 -> Codeunit 50100.IsSubGroupLevel [(if_true: LP2BNotificationBySubGroup = 1) AND (if_false: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution))] (static containment, satisfiability unknown)
- Codeunit 50100:2021 -> Codeunit 50100.GetUserLevelP2B [(if_true: LP2BNotificationBySubGroup = 1) AND (if_false: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution))] (static containment, satisfiability unknown)
- Codeunit 50100:2041 -> Codeunit 50100.IsSupervisorLevel [(if_true: LP2BNotificationBySubGroup = 1) AND (if_false: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_false: IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID")))] (static containment, satisfiability unknown)
- Codeunit 50100:2041 -> Codeunit 50100.GetUserLevelP2B [(if_true: LP2BNotificationBySubGroup = 1) AND (if_false: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_false: IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID")))] (static containment, satisfiability unknown)
- Codeunit 50100:2045 -> Codeunit 50100.GetUserP2BSupervisor [(if_true: LP2BNotificationBySubGroup = 1) AND (if_false: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_false: IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) AND (if_true: IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) AND (if_true: LP2BLine.FINDFIRST)] (static containment, satisfiability unknown)
- Codeunit 50100:2060 -> Codeunit 50100.GetUserLevelP2B [(if_true: LP2BNotificationBySubGroup = 1) AND (if_false: HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution)) AND (if_false: IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID"))) AND (if_true: IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID"))) AND (if_true: LP2BLine.FINDFIRST) AND (if_false: LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility"))] (static containment, satisfiability unknown)
- Codeunit 50100:2115 -> Codeunit 50100.GetFlagBySystemFromDocNo [(if_true: GetNextStep(CurrentStep) = '')] (static containment, satisfiability unknown)
- Codeunit 50100:2116 -> Codeunit 50100.GetUserFlagBySystem [(if_true: GetNextStep(CurrentStep) = '') AND (if_true: GetFlagBySystemFromDocNo(LP2BLog."P2B No."))] (static containment, satisfiability unknown)
- Codeunit 50100:2118 -> Codeunit 50100.GetUserFlagBySystem [(if_true: GetNextStep(CurrentStep) = '') AND (if_false: GetFlagBySystemFromDocNo(LP2BLog."P2B No."))] (static containment, satisfiability unknown)
- Codeunit 50100:2204 -> Codeunit 50100.GetEmail [(if_true: UserAdministrator <> '')] (static containment, satisfiability unknown)
- Codeunit 50100:2220 -> Codeunit 50100.GetUserApprovalFromList [(if_true: PCurrentStep = '')] (static containment, satisfiability unknown)
- Codeunit 50100:2223 -> Codeunit 50100.GetUserApprovalFromList [(if_false: PCurrentStep = '')] (static containment, satisfiability unknown)
- Codeunit 50100:2236 -> Codeunit 50100.GetCountSeparator [(if_true: STRPOS(PCurrentApproval,',') > 0)] (static containment, satisfiability unknown)
- Codeunit 50100:2239 -> Codeunit 50100.GetNextStep [(if_true: STRPOS(PCurrentApproval,',') > 0)] (static containment, satisfiability unknown)
- Codeunit 50100:2241 -> Codeunit 50100.GetUserFlagBySystem [(if_true: STRPOS(PCurrentApproval,',') > 0)] (static containment, satisfiability unknown)
- Codeunit 50100:2242 -> Codeunit 50100.GetUserFlagBySystem [(if_true: STRPOS(PCurrentApproval,',') > 0)] (static containment, satisfiability unknown)
- Codeunit 50100:2244 -> Codeunit 50100.GetUserName [(if_true: STRPOS(PCurrentApproval,',') > 0)] (static containment, satisfiability unknown)
- Codeunit 50100:2249 -> Codeunit 50100.GetUserName [(if_false: STRPOS(PCurrentApproval,',') > 0)] (static containment, satisfiability unknown)
- Codeunit 50100:2734 -> Codeunit 50100.Fn_CheckP2BNotifByProdGrp [(if_false: LVs_GroupLevel = '')] (static containment, satisfiability unknown)
- Codeunit 50100:2735 -> Codeunit 50100.Fn_GetP2BMexApprovalFilter [(if_false: LVs_GroupLevel = '') AND (if_true: (LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."User Level")))] (static containment, satisfiability unknown)
- Codeunit 50100:2739 -> Codeunit 50100.Fn_CheckP2BNotifByProdGrp [(if_false: LVs_GroupLevel = '') AND (if_true: Rec_P2BWorkflowLine."User Level 2" <> '')] (static containment, satisfiability unknown)
- Codeunit 50100:2740 -> Codeunit 50100.Fn_GetP2BMexApprovalFilter [(if_false: LVs_GroupLevel = '') AND (if_true: Rec_P2BWorkflowLine."User Level 2" <> '') AND (if_true: (LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."User Level 2")))] (static containment, satisfiability unknown)
- Codeunit 50100:2745 -> Codeunit 50100.Fn_CheckP2BNotifByProdGrp [(if_false: LVs_GroupLevel = '') AND (if_true: Rec_P2BWorkflowLine."User Level 3" <> '')] (static containment, satisfiability unknown)
- Codeunit 50100:2746 -> Codeunit 50100.Fn_GetP2BMexApprovalFilter [(if_false: LVs_GroupLevel = '') AND (if_true: Rec_P2BWorkflowLine."User Level 3" <> '') AND (if_true: (LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."User Level 3")))] (static containment, satisfiability unknown)
- Codeunit 50100:2755 -> Codeunit 50100.GetCountSeparator [(if_false: LVs_GroupLevel = '') AND (if_true: STRPOS(LVs_UserLevel,',') > 0)] (static containment, satisfiability unknown)
- Codeunit 50100:2764 -> Codeunit 50100.ExistUserLevel [(if_false: LVs_GroupLevel = '') AND (if_true: STRPOS(LVs_UserLevel,',') > 0) AND (if_true: Cod_P2BUserLvFilter = '')] (static containment, satisfiability unknown)
- Codeunit 50100:2812 -> Codeunit 50100.SetGlobalTempLogEmail [(if_true: UserSetup.FINDFIRST) AND (if_true: UserSetup.COUNT = 1)] (static containment, satisfiability unknown)
- Codeunit 50100:2813 -> Codeunit 50100.GetUserEmail [(if_true: UserSetup.FINDFIRST) AND (if_true: UserSetup.COUNT = 1)] (static containment, satisfiability unknown)
- Codeunit 50100:2814 -> Codeunit 50100.GetUserName [(if_true: UserSetup.FINDFIRST) AND (if_true: UserSetup.COUNT = 1)] (static containment, satisfiability unknown)
- Codeunit 50100:2817 -> Codeunit 50100.SetGlobalTempLogSequence [(if_true: UserSetup.FINDFIRST) AND (if_true: UserSetup.COUNT = 1)] (static containment, satisfiability unknown)
- Codeunit 50100:2821 -> Codeunit 50100.SetGlobalTempLogEmailNotif [(if_true: UserSetup.FINDFIRST) AND (if_true: UserSetup.COUNT = 1) AND (if_true: P2BNotification) AND (if_true: UserSetup."Not Send P2B Notifikasi")] (static containment, satisfiability unknown)
- Codeunit 50100:2823 -> Codeunit 50100.SetGlobalTempLogEmailNotif [(if_true: UserSetup.FINDFIRST) AND (if_true: UserSetup.COUNT = 1) AND (if_true: P2BNotification) AND (if_false: UserSetup."Not Send P2B Notifikasi")] (static containment, satisfiability unknown)
- Codeunit 50100:2839 -> Codeunit 50100.GetCountSeparator [(if_true: UserSetup.FINDFIRST) AND (if_false: UserSetup.COUNT = 1) AND (if_true: UserSetup.COUNT > 1)] (static containment, satisfiability unknown)
- Codeunit 50100:2843 -> Codeunit 50100.SetGlobalTempLogEmail [(if_true: UserSetup.FINDFIRST) AND (if_false: UserSetup.COUNT = 1) AND (if_true: UserSetup.COUNT > 1)] (static containment, satisfiability unknown)
- Codeunit 50100:2844 -> Codeunit 50100.GetUserEmail [(if_true: UserSetup.FINDFIRST) AND (if_false: UserSetup.COUNT = 1) AND (if_true: UserSetup.COUNT > 1)] (static containment, satisfiability unknown)
- Codeunit 50100:2845 -> Codeunit 50100.GetUserName [(if_true: UserSetup.FINDFIRST) AND (if_false: UserSetup.COUNT = 1) AND (if_true: UserSetup.COUNT > 1)] (static containment, satisfiability unknown)
- Codeunit 50100:2872 -> Codeunit 50100.SetGlobalTempLogEmail [(if_true: UserSetup.FINDFIRST) AND (if_false: UserSetup.COUNT = 1) AND (if_true: UserSetup.COUNT > 1)] (static containment, satisfiability unknown)
- Codeunit 50100:2873 -> Codeunit 50100.GetUserEmail [(if_true: UserSetup.FINDFIRST) AND (if_false: UserSetup.COUNT = 1) AND (if_true: UserSetup.COUNT > 1)] (static containment, satisfiability unknown)
- Codeunit 50100:2874 -> Codeunit 50100.GetUserName [(if_true: UserSetup.FINDFIRST) AND (if_false: UserSetup.COUNT = 1) AND (if_true: UserSetup.COUNT > 1)] (static containment, satisfiability unknown)
- Codeunit 50100:2877 -> Codeunit 50100.SetGlobalTempLogSequence [(if_true: UserSetup.FINDFIRST) AND (if_false: UserSetup.COUNT = 1) AND (if_true: UserSetup.COUNT > 1)] (static containment, satisfiability unknown)
- Codeunit 50100:2881 -> Codeunit 50100.SetGlobalTempLogEmailNotif [(if_true: UserSetup.FINDFIRST) AND (if_false: UserSetup.COUNT = 1) AND (if_true: UserSetup.COUNT > 1) AND (if_true: P2BNotification) AND (if_true: UserSetup."Not Send P2B Notifikasi")] (static containment, satisfiability unknown)
- Codeunit 50100:2883 -> Codeunit 50100.SetGlobalTempLogEmailNotif [(if_true: UserSetup.FINDFIRST) AND (if_false: UserSetup.COUNT = 1) AND (if_true: UserSetup.COUNT > 1) AND (if_true: P2BNotification) AND (if_false: UserSetup."Not Send P2B Notifikasi")] (static containment, satisfiability unknown)
- Codeunit 50100:3137 -> Codeunit 50100.GetEmail [(if_true: LP2BLog.FINDFIRST)] (static containment, satisfiability unknown)
- Codeunit 50100:3299 -> Codeunit 50100.CheckingLine [(if_true: (IsOwner(USERID,Owner)))] (static containment, satisfiability unknown)
- Codeunit 50100:3347 -> Codeunit 50100.CheckingHeader [(case_arm: "Posting To" = "Posting To"::"Transfer Order","Posting To"::Loan)] (static containment, satisfiability unknown)
- Codeunit 50100:3351 -> Codeunit 50100.CheckLocationType [(case_arm: "Posting To" = "Posting To"::"Item Journal")] (static containment, satisfiability unknown)
- Codeunit 50100:3712 -> Codeunit 50100.CheckLocationType [(case_arm: "Posting To" = "Posting To"::"Item Journal")] (static containment, satisfiability unknown)
- Codeunit 50100:3715 -> Codeunit 50100.CheckingLine [(case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (static containment, satisfiability unknown)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS [(case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_true: WMS)] (static containment, satisfiability unknown)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal [(case_arm: "Posting To" = "Posting To"::"Item Journal") AND (if_false: WMS)] (static containment, satisfiability unknown)
- Codeunit 50100:3725 -> Codeunit 50100.LocationWMS [(case_arm: "Posting To" = "Posting To"::"Transfer Order")] (static containment, satisfiability unknown)
- Codeunit 50100:3725 -> Codeunit 50100.LocationWMS [(case_arm: "Posting To" = "Posting To"::"Transfer Order")] (static containment, satisfiability unknown)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer [(case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_true: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (static containment, satisfiability unknown)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder [(case_arm: "Posting To" = "Posting To"::"Transfer Order") AND (if_false: LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location"))] (static containment, satisfiability unknown)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan [(case_arm: "Posting To" = "Posting To"::Loan)] (static containment, satisfiability unknown)

## Cross-object OnRun entrypoint source (static, not transitive reachability)

## OnRun bounded local-call effects (static reachability only)

## Cross-object dispatch to target record inventory (not proven execution)

## Local callsite to callee record effects (static evidence only)
- Codeunit 50100:1045 -> Codeunit 50100.UpdateStatusP2BLine -> Table 50014.MODIFYALL (callee line 1345, not executed-path proof)
- Codeunit 50100:3292 -> Codeunit 50100.CheckingLine -> Table 50014.TESTFIELD (callee line 3776, not executed-path proof)
- Codeunit 50100:3293 -> Codeunit 50100.CheckingLine -> Table 50014.TESTFIELD (callee line 3776, not executed-path proof)
- Codeunit 50100:3294 -> Codeunit 50100.CheckingLine -> Table 50014.TESTFIELD (callee line 3776, not executed-path proof)
- Codeunit 50100:3299 -> Codeunit 50100.CheckingLine -> Table 50014.TESTFIELD (callee line 3776, not executed-path proof)
- Codeunit 50100:3363 -> Codeunit 50100.UpdateStatusP2BLine -> Table 50014.MODIFYALL (callee line 1345, not executed-path proof)
- Codeunit 50100:3398 -> Codeunit 50100.UpdateStatusP2BLine -> Table 50014.MODIFYALL (callee line 1345, not executed-path proof)
- Codeunit 50100:3693 -> Codeunit 50100.CheckingLine -> Table 50014.TESTFIELD (callee line 3776, not executed-path proof)
- Codeunit 50100:3715 -> Codeunit 50100.CheckingLine -> Table 50014.TESTFIELD (callee line 3776, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3811, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3812, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.INSERT (callee line 3813, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3815, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3817, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3818, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3819, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3820, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3821, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3824, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3825, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3826, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3827, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3828, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3829, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3830, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3834, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3837, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3838, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3842, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3845, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3846, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3847, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5740.VALIDATE (callee line 3848, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE (callee line 3861, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE (callee line 3862, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE (callee line 3863, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE (callee line 3866, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE (callee line 3867, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE (callee line 3869, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE (callee line 3871, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE (callee line 3872, not executed-path proof)
- Codeunit 50100:3716 -> Codeunit 50100.PostingTransferOrderWMS -> Table 5741.VALIDATE (callee line 3873, not executed-path proof)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE (callee line 3971, not executed-path proof)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE (callee line 3980, not executed-path proof)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE (callee line 3981, not executed-path proof)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE (callee line 3982, not executed-path proof)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE (callee line 3983, not executed-path proof)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE (callee line 3984, not executed-path proof)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE (callee line 3985, not executed-path proof)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE (callee line 3987, not executed-path proof)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE (callee line 3990, not executed-path proof)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE (callee line 3992, not executed-path proof)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE (callee line 3993, not executed-path proof)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE (callee line 3994, not executed-path proof)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE (callee line 3997, not executed-path proof)
- Codeunit 50100:3719 -> Codeunit 50100.PostingItemJournal -> Table 83.VALIDATE (callee line 3998, not executed-path proof)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE (callee line 4147, not executed-path proof)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE (callee line 4148, not executed-path proof)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE (callee line 4181, not executed-path proof)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE (callee line 4182, not executed-path proof)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE (callee line 4183, not executed-path proof)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE (callee line 4184, not executed-path proof)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE (callee line 4186, not executed-path proof)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE (callee line 4187, not executed-path proof)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE (callee line 4196, not executed-path proof)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE (callee line 4197, not executed-path proof)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE (callee line 4205, not executed-path proof)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE (callee line 4206, not executed-path proof)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE (callee line 4207, not executed-path proof)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE (callee line 4208, not executed-path proof)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE (callee line 4210, not executed-path proof)
- Codeunit 50100:3726 -> Codeunit 50100.PostingOwnerTransfer -> Table 50037.VALIDATE (callee line 4211, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4256, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4257, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4260, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.INSERT (callee line 4264, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4265, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4266, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4268, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4269, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4272, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4275, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4278, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4279, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4280, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4281, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4282, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4283, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4286, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4287, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4290, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4291, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4294, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4295, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5740.VALIDATE (callee line 4296, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE (callee line 4309, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE (callee line 4310, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE (callee line 4311, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE (callee line 4312, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE (callee line 4315, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE (callee line 4316, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE (callee line 4317, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE (callee line 4318, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE (callee line 4320, not executed-path proof)
- Codeunit 50100:3728 -> Codeunit 50100.PostingTransferOrder -> Table 5741.VALIDATE (callee line 4321, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4388, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4389, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4390, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.INSERT (callee line 4392, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4393, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4394, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4395, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4396, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4398, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4400, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4402, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4403, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4405, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4406, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4408, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4412, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4415, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4416, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4417, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4418, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4419, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4420, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4421, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4424, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4428, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4431, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4432, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5740.VALIDATE (callee line 4435, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE (callee line 4449, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE (callee line 4450, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE (callee line 4451, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE (callee line 4452, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE (callee line 4455, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE (callee line 4456, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE (callee line 4457, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE (callee line 4458, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE (callee line 4460, not executed-path proof)
- Codeunit 50100:3733 -> Codeunit 50100.PostingLoan -> Table 5741.VALIDATE (callee line 4461, not executed-path proof)
- Codeunit 50100:3746 -> Codeunit 50100.UpdateStatusP2BLine -> Table 50014.MODIFYALL (callee line 1345, not executed-path proof)
- Codeunit 50051:69 -> Codeunit 50051.CekPostOwnTransfer -> Table 14.TESTFIELD (callee line 168, not executed-path proof)
- Codeunit 50051:596 -> Codeunit 50051.ValidateOwnerField -> Table 14.TESTFIELD (callee line 234, not executed-path proof)

## Typed record operations (explicit receivers only)
- codeunit/Codeunit50100.txt:1345 LP2BLine.MODIFYALL => Table 50014 (typed_record)
- codeunit/Codeunit50100.txt:3776 LP2BLine.TESTFIELD => Table 50014 (typed_record)
- codeunit/Codeunit50100.txt:3811 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3812 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3813 LTrfHeader.INSERT => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3815 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3817 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3818 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3819 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3820 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3821 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3824 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3825 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3826 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3827 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3828 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3829 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3830 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3834 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3837 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3838 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3842 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3845 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3846 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3847 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3848 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:3861 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:3862 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:3863 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:3866 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:3867 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:3869 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:3871 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:3872 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:3873 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:3971 LItemJnlLine.VALIDATE => Table 83 (typed_record)
- codeunit/Codeunit50100.txt:3980 LItemJnlLine.VALIDATE => Table 83 (typed_record)
- codeunit/Codeunit50100.txt:3981 LItemJnlLine.VALIDATE => Table 83 (typed_record)
- codeunit/Codeunit50100.txt:3982 LItemJnlLine.VALIDATE => Table 83 (typed_record)
- codeunit/Codeunit50100.txt:3983 LItemJnlLine.VALIDATE => Table 83 (typed_record)
- codeunit/Codeunit50100.txt:3984 LItemJnlLine.VALIDATE => Table 83 (typed_record)
- codeunit/Codeunit50100.txt:3985 LItemJnlLine.VALIDATE => Table 83 (typed_record)
- codeunit/Codeunit50100.txt:3987 LItemJnlLine.VALIDATE => Table 83 (typed_record)
- codeunit/Codeunit50100.txt:3990 LItemJnlLine.VALIDATE => Table 83 (typed_record)
- codeunit/Codeunit50100.txt:3992 LItemJnlLine.VALIDATE => Table 83 (typed_record)
- codeunit/Codeunit50100.txt:3993 LItemJnlLine.VALIDATE => Table 83 (typed_record)
- codeunit/Codeunit50100.txt:3994 LItemJnlLine.VALIDATE => Table 83 (typed_record)
- codeunit/Codeunit50100.txt:3997 LItemJnlLine.VALIDATE => Table 83 (typed_record)
- codeunit/Codeunit50100.txt:3998 LItemJnlLine.VALIDATE => Table 83 (typed_record)
- codeunit/Codeunit50100.txt:4147 LOwnTransfer.VALIDATE => Table 50037 (typed_record)
- codeunit/Codeunit50100.txt:4148 LOwnTransfer.VALIDATE => Table 50037 (typed_record)
- codeunit/Codeunit50100.txt:4181 LOwnTransfer.VALIDATE => Table 50037 (typed_record)
- codeunit/Codeunit50100.txt:4182 LOwnTransfer.VALIDATE => Table 50037 (typed_record)
- codeunit/Codeunit50100.txt:4183 LOwnTransfer.VALIDATE => Table 50037 (typed_record)
- codeunit/Codeunit50100.txt:4184 LOwnTransfer.VALIDATE => Table 50037 (typed_record)
- codeunit/Codeunit50100.txt:4186 LOwnTransfer.VALIDATE => Table 50037 (typed_record)
- codeunit/Codeunit50100.txt:4187 LOwnTransfer.VALIDATE => Table 50037 (typed_record)
- codeunit/Codeunit50100.txt:4196 LOwnTransfer.VALIDATE => Table 50037 (typed_record)
- codeunit/Codeunit50100.txt:4197 LOwnTransfer.VALIDATE => Table 50037 (typed_record)
- codeunit/Codeunit50100.txt:4205 LOwnTransfer.VALIDATE => Table 50037 (typed_record)
- codeunit/Codeunit50100.txt:4206 LOwnTransfer.VALIDATE => Table 50037 (typed_record)
- codeunit/Codeunit50100.txt:4207 LOwnTransfer.VALIDATE => Table 50037 (typed_record)
- codeunit/Codeunit50100.txt:4208 LOwnTransfer.VALIDATE => Table 50037 (typed_record)
- codeunit/Codeunit50100.txt:4210 LOwnTransfer.VALIDATE => Table 50037 (typed_record)
- codeunit/Codeunit50100.txt:4211 LOwnTransfer.VALIDATE => Table 50037 (typed_record)
- codeunit/Codeunit50100.txt:4256 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4257 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4260 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4264 LTrfHeader.INSERT => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4265 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4266 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4268 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4269 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4272 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4275 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4278 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4279 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4280 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4281 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4282 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4283 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4286 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4287 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4290 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4291 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4294 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4295 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4296 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4309 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4310 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4311 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4312 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4315 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4316 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4317 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4318 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4320 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4321 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4388 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4389 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4390 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4392 LTrfHeader.INSERT => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4393 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4394 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4395 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4396 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4398 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4400 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4402 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4403 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4405 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4406 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4408 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4412 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4415 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4416 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4417 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4418 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4419 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4420 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4421 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4424 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4428 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4431 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4432 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4435 LTrfHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit50100.txt:4449 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4450 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4451 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4452 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4455 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4456 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4457 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4458 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4460 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50100.txt:4461 LTrfLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit50051.txt:168 Rec_Location.TESTFIELD => Table 14 (typed_record)
- codeunit/Codeunit50051.txt:234 tLoc.TESTFIELD => Table 14 (typed_record)

## Branch-associated source effects (static containment, not executed paths)
- codeunit/Codeunit50100.txt:281 [if_true @280] (LLocation.GET("From Location"))AND(LLocation.Ownership) => TESTFIELD("From Location Ownership");
- codeunit/Codeunit50100.txt:284 [if_true @283] (LLocation.GET("To Location"))AND(LLocation.Ownership) => TESTFIELD("To Location Ownership");
- codeunit/Codeunit50100.txt:291 [if_true @290] (LLocation.GET("From Location"))AND(LLocation.Ownership) => TESTFIELD("From Location Ownership");
- codeunit/Codeunit50100.txt:294 [if_true @293] (LLocation.GET("To Location"))AND(LLocation.Ownership) => TESTFIELD("To Location Ownership");
- codeunit/Codeunit50100.txt:301 [if_true @300] "Loan Type"="Loan Type"::Customer => TESTFIELD("Loan-to Customer No.")
- codeunit/Codeunit50100.txt:763 [if_true @752] UserSetup.FINDFIRST => ERROR('User ID P2B not defined for Global Level ' + GlobalLevel[LVi_Counter]);
- codeunit/Codeunit50100.txt:766 [if_false @752] UserSetup.FINDFIRST => ERROR('User ID P2B not defined for Responsibility Center ' + PRespCenter);
- codeunit/Codeunit50100.txt:1014 [if_false @1008] WorkflowP2BLine.FINDFIRST => ERROR('Cannot find P2B Workflow Setup Line.');
- codeunit/Codeunit50100.txt:1044 [if_true @1042] ("Current Step" = '') OR ("Current Step" = 'FINISH') => Status := Status::Approve;
- codeunit/Codeunit50100.txt:1098 [if_false @998] WorkflowP2B.FINDFIRST => ERROR('Workflow P2B does not exist');
- codeunit/Codeunit50100.txt:1182 [if_true @1181] CurrentStep = '' => ERROR('The Current Step cannot be blank');
- codeunit/Codeunit50100.txt:1197 [if_false @1193] Rec_P2BWorkflowLine.FINDFIRST => ERROR('The Current Step is the first step, there is no prior step');
- codeunit/Codeunit50100.txt:1345 [if_true @1344] LP2BLine.FINDSET => LP2BLine.MODIFYALL(Status,Opt_Status);
- codeunit/Codeunit50100.txt:1867 [if_false @1864] PResult = 'EMAIL' => ERROR('Tidak ada user approval dalam list informasi document P2B');
- codeunit/Codeunit50100.txt:2141 [if_false @2138] PResult = 'EMAIL' => ERROR('Tidak ada user approval dalam list informasi document P2B');
- codeunit/Codeunit50100.txt:2571 [if_false @2568] Rec_UserSetup."P2B User Email" <> '' => ERROR(Text50000,PUserID);
- codeunit/Codeunit50100.txt:2573 [if_false @2567] Rec_UserSetup.GET(PUserID) => ERROR(Text50001,PUserID);
- codeunit/Codeunit50100.txt:2757 [if_true @2756] LVi_CountUserLevel > 3 => ERROR('Maximum Level in Step is 3');
- codeunit/Codeunit50100.txt:2800 [if_true @2799] LVb_Found = FALSE => ERROR('User Level in STEP ' + LVs_UserLevel + ' is not defined');       //T24.07
- codeunit/Codeunit50100.txt:2858 [if_true @2827] UserSetup.COUNT > 1 => ERROR('Transaction Aborted ... ');
- codeunit/Codeunit50100.txt:2893 [if_false @2827] UserSetup.COUNT > 1 => ERROR('User does not exist.');
- codeunit/Codeunit50100.txt:2896 [if_false @2808] UserSetup.FINDFIRST => ERROR('User Level : ' + LVs_UserLevel + ' not defined ');
- codeunit/Codeunit50100.txt:3063 [if_false @3060] Rec_UserSetup."P2B User Email" <> '' => ERROR(Text50000,PUserID);
- codeunit/Codeunit50100.txt:3071 [if_false @3068] Rec_Salesperson."E-Mail" <> '' => ERROR(Text50002,PUserID);
- codeunit/Codeunit50100.txt:3073 [if_false @3067] Rec_Salesperson.FINDFIRST => ERROR(Text50001,PUserID);
- codeunit/Codeunit50100.txt:3313 [if_true @3309] NOT ExistCurrentApproval(USERID,"LP2B Header"."Current Approval"+"LP2B Header"."Current Approval2"+" => ERROR('This document has been approved by other person..');
- codeunit/Codeunit50100.txt:3342 [if_true @3341] "Flag Consumables/Inventaris" = "Flag Consumables/Inventaris"::"Consumables-Inventaris" => TESTFIELD("Consumables/Inventaris");
- codeunit/Codeunit50100.txt:3355 [if_true @3354] Rec."Flag Fisik" = Rec."Flag System" => ERROR('Pilih salah satu, Proses sistem atau Fisik..');
- codeunit/Codeunit50100.txt:3383 [if_true @3381] NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current  => ERROR('This document has been approved by other person..');
- codeunit/Codeunit50100.txt:3438 [if_true @3437] LocationCode <> LP2BLine."Location Code" => ERROR('Only 1 WMS location allowed..')
- codeunit/Codeunit50100.txt:3441 [if_true @3441] WMS AND NonWMS => IF WMS AND NonWMS THEN ERROR('Only 1 Type of Location Allowed..');
- codeunit/Codeunit50100.txt:3444 [if_false @3431] LLocation.FINDFIRST => ERROR('Location Code %1 Line %2 is not Valid',LP2BLine."Location Code",LP2BLine."Line No.");
- codeunit/Codeunit50100.txt:3697 [if_true @3695] NOT ExistCurrentApproval(USERID,"Current Approval"+"Current Approval2"+"Current Approval3"+"Current  => ERROR('This document has been approved by other person..');
- codeunit/Codeunit50100.txt:3702 [if_true @3701] "Loan Type"="Loan Type"::Customer => TESTFIELD("Loan-to Customer No.")
- codeunit/Codeunit50100.txt:3704 [if_true @3703] "Loan Type"="Loan Type"::Department => TESTFIELD(Rec."Purchaser Code");
- codeunit/Codeunit50100.txt:3769 [if_true @3763] LP2BLine.FINDSET => ERROR('Quantity Item No : ' + LP2BLine."Item No." + ' must be more than 0 ...');
- codeunit/Codeunit50100.txt:3772 [if_true @3763] LP2BLine.FINDSET => ERROR('Location Item No : ' + LP2BLine."Item No." + ' must be fill ...');
- codeunit/Codeunit50100.txt:3776 [if_true @3763] LP2BLine.FINDSET => LP2BLine.TESTFIELD(Owner);
- codeunit/Codeunit50100.txt:3817 [if_true @3816] "From Location Ownership" <> '' => LTrfHeader.VALIDATE("From Location Ownership","From Location Ownership");
- codeunit/Codeunit50100.txt:3869 [if_true @3868] LP2BLine.Owner <> '' => LTrfLine.VALIDATE(Owner,LP2BLine.Owner)
- codeunit/Codeunit50100.txt:3871 [if_true @3870] LTrfHeader."From Location Ownership" <> '' => LTrfLine.VALIDATE(Owner,LTrfHeader."From Location Ownership");
- codeunit/Codeunit50100.txt:3949 [if_true @3948] LP2BLine.Status = LP2BLine.Status::Close => ERROR('%1 belum terposting..',LOldItemJnlLine."Document No.")
- codeunit/Codeunit50100.txt:3951 [if_true @3950] LP2BLine.Status=LP2BLine.Status::Release => ERROR('%1 gagal Posting, Item Journal No. %2 harap dihapus terlebih dahulu..',
- codeunit/Codeunit50100.txt:3954 [if_false @3950] LP2BLine.Status=LP2BLine.Status::Release => ERROR('Hubungi MIS untuk pengecekan Error 1...');
- codeunit/Codeunit50100.txt:3987 [if_true @3987] LP2BLine.Owner<>'' => IF LP2BLine.Owner<>'' THEN LItemJnlLine.VALIDATE(Owner, LP2BLine.Owner);
- codeunit/Codeunit50100.txt:4093 [if_false @4085] LLocation.FINDFIRST => ERROR('Location Code %1 not Found...',LocationCode);
- codeunit/Codeunit50100.txt:4128 [if_true @4127] LP2BLine.Status=LP2BLine.Status::Close => ERROR('%1 belum terposting..',LOldOwnTransfer."Document No.")
- codeunit/Codeunit50100.txt:4130 [if_true @4129] LP2BLine.Status=LP2BLine.Status::Release => ERROR('%1 gagal Posting, Item Journal No. %2 harap dihapus terlebih dahulu..',
- codeunit/Codeunit50100.txt:4133 [if_false @4129] LP2BLine.Status=LP2BLine.Status::Release => ERROR('Hubungi MIS untuk pengecekan Error 2...');
- codeunit/Codeunit50100.txt:4320 [if_true @4319] LP2BLine.Owner <> '' => LTrfLine.VALIDATE(Owner,LP2BLine.Owner);
- codeunit/Codeunit50100.txt:4402 [if_true @4401] "Loan-to Customer No."<> '' => LTrfHeader.VALIDATE("Loan-to Customer No.","Loan-to Customer No.");
- codeunit/Codeunit50100.txt:4405 [if_true @4404] "Area Code"<>'' => LTrfHeader.VALIDATE("Shortcut Dimension 2 Code","Area Code");
- codeunit/Codeunit50100.txt:4408 [if_true @4407] "Purchaser Code"<>'' => LTrfHeader.VALIDATE("Purchaser Code","Purchaser Code");
- codeunit/Codeunit50100.txt:4412 [if_true @4411] "Ship-to Code" <> '' => LTrfHeader.VALIDATE("Ship-to Code","Ship-to Code");
- codeunit/Codeunit50100.txt:4460 [if_true @4459] LP2BLine.Owner <> '' => LTrfLine.VALIDATE(Owner,LP2BLine.Owner);
- codeunit/Codeunit50100.txt:4597 [if_true @4595] xJumlah = FormCommentSheet.GETRECORDCOUNT => ERROR('Comment Line perlu ditambahkan sebelum Cancel... ');
- codeunit/Codeunit50100.txt:4604 [if_false @4594] FormCommentSheet.RUNMODAL = ACTION::OK => ERROR('Cancel dibatalkan..');
- codeunit/Codeunit50100.txt:4965 [if_true @4964] (p2bh."Department Code" = '') => ERROR('Dept. Code masih kosong');
- codeunit/Codeunit50100.txt:4975 [if_true @4974] p2b_header.COUNT > 0 => ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');
- codeunit/Codeunit50051.txt:95 [if_true @94] (Rec_OJB."No. Series" <> '') => TESTFIELD("Document No.", CU_NSM.GetNextNo(Rec_OJB."No. Series",0D,FALSE));
- codeunit/Codeunit50051.txt:107 [if_true @98] "Transfer-from Owner" <> '' => Rec_OLE.Quantity := -"Quantity (Base)";
- codeunit/Codeunit50051.txt:126 [if_false @98] "Transfer-from Owner" <> '' => Rec_OLE.Quantity := "Quantity (Base)";
- codeunit/Codeunit50051.txt:168 [if_true @167] Rec_Location.Ownership => Rec_Location.TESTFIELD(Ownership,TRUE);
- codeunit/Codeunit50051.txt:176 [if_true @175] ("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '') => ERROR('Transfer-from Owner dan Transfer-to Owner hanya boleh diisi salah satu.');
- codeunit/Codeunit50051.txt:184 [if_true @183] Rec_OLE.FINDFIRST => ERROR('Ownership Ledger Entry dengan No. P2B %1 sudah pernah diposting.', "P2B Document No.");
- codeunit/Codeunit50051.txt:216 [if_true @215] Dec_QtyFrom <> Dec_QtyTo => ERROR('Quantity must be Balance for Item %1 Doc No. %2 Posting Date %3',Rec_OwnershipTrans."Item No.",
- codeunit/Codeunit50051.txt:231 [if_true @230] pLocationCode = '' => ERROR('Location Code cannot be blank');
- codeunit/Codeunit50051.txt:379 [if_true @375] IsLocOwnership
        AND (pOwner = '' )
        AND NOT SkipBlankOwner => ERROR('Owner cannot be blank');
- codeunit/Codeunit50051.txt:491 [if_false @488] tIUoM.FINDFIRST => ERROR('Unit of Measure Code invalid ...');
- codeunit/Codeunit50051.txt:500 [if_false @497] tIUoM.FINDFIRST => ERROR('Unit of Measure Code invalid ...');
- codeunit/Codeunit50051.txt:613 [if_true @612] NOT (tLoc[1].Ownership OR tLoc[2].Ownership) => ERROR(FORMAT(TxtErr001),pFromLocation, pToLocation);
- codeunit/Codeunit50051.txt:671 [if_true @670] NOT (pintSize IN [1,2,3,4,5]) => ERROR(txcErrorSize);
- codeunit/Codeunit50051.txt:1284 [if_true @1280] IsLocOwnership
        AND (pOwner = '' )
        AND NOT SkipBlankOwner => ERROR('Owner cannot be blank');
- codeunit/Codeunit50051.txt:1372 [if_false @1369] tIUoM.FIND('-') => ERROR('Unit of Measure Code invalid ...');
- codeunit/Codeunit50051.txt:1381 [if_false @1378] tIUoM.FIND('-') => ERROR('Unit of Measure Code invalid ...');

## Procedure-local source order (not runtime execution order)
### Codeunit 50100 / OnRun
Source: codeunit/Codeunit50100.txt
- L20 [conditional_branch] IF (STRPOS(StrGetServerName,'dtsnavision5')=0)AND(SMTPMailSetup."SMTP Server"='Venus') THEN
- L21 [validation] ERROR('Server Mail ke Live..');

### Codeunit 50100 / IsRespCenterHasNoLocation
Source: codeunit/Codeunit50100.txt
- L162 [conditional_branch] IF RespCenterHasNoLocation[LVi_Counter] <> '' THEN
- L166 [conditional_branch] IF (PRespCenter = LRespCode) AND (LVariantCode = PVariant) THEN
- L175 [conditional_branch] IF PRangeLocationCode = '' THEN
- L178 [conditional_branch] ELSE
- L188 [conditional_branch] IF PRangeLocationCode<>'' THEN
- L190 [conditional_branch] ELSE  //END FDR 2 May 2011 {2}

### Codeunit 50100 / ExistLocationCode
Source: codeunit/Codeunit50100.txt
- L202 [conditional_branch] IF PVariant THEN
- L207 [conditional_branch] IF PLocationCode = SELECTSTR(LVi_Counter,PVariantLocationCode) THEN
- L211 [conditional_branch] ELSE
- L212 [conditional_branch] IF LRespCenter.GET(PRespCenter) THEN
- L217 [conditional_branch] IF PLocationCode = SELECTSTR(LVi_Counter,LRespCenter."P2B Location Code") THEN

### Codeunit 50100 / GetCountSeparator
Source: codeunit/Codeunit50100.txt
- L230 [conditional_branch] IF Ps_VarString[LVi_Counter] = Ps_VarSeparator THEN

### Codeunit 50100 / GetDeptCodeByRespCenter
Source: codeunit/Codeunit50100.txt
- L254 [conditional_branch] IF PRespCenter='DIVISI IV' THEN EXIT('104');
- L255 [conditional_branch] IF PRespCenter='DIVISI IX' THEN EXIT('109-A|109-B'); // BNY 26.10.07
- L259 [conditional_branch] IF LRespCenter.FINDFIRST THEN

### Codeunit 50100 / CheckingHeader
Source: codeunit/Codeunit50100.txt
- L270 [conditional_branch] CASE "Posting To" OF
- L273 [validation] TESTFIELD("Journal Template Name");
- L274 [validation] TESTFIELD("Journal Batch Name");
- L275 [validation] TESTFIELD("Gen. Bus. Posting Group");
- L279 [validation] TESTFIELD("From Location");
- L280 [conditional_branch] IF (LLocation.GET("From Location"))AND(LLocation.Ownership) THEN
- L281 [validation] TESTFIELD("From Location Ownership");
- L282 [validation] TESTFIELD("To Location");
- L283 [conditional_branch] IF (LLocation.GET("To Location"))AND(LLocation.Ownership) THEN
- L284 [validation] TESTFIELD("To Location Ownership");
- L285 [validation] TESTFIELD("Transit Location");
- L289 [validation] TESTFIELD("From Location");
- L290 [conditional_branch] IF (LLocation.GET("From Location"))AND(LLocation.Ownership) THEN
- L291 [validation] TESTFIELD("From Location Ownership");
- L292 [validation] TESTFIELD("To Location");
- L293 [conditional_branch] IF (LLocation.GET("To Location"))AND(LLocation.Ownership) THEN
- L294 [validation] TESTFIELD("To Location Ownership");
- L295 [validation] TESTFIELD("Transit Location");
- L296 [validation] TESTFIELD("Loan Type");
- L297 [validation] TESTFIELD("Department Code");
- L298 [validation] TESTFIELD("Salesperson Code");
- L299 [validation] TESTFIELD("Loan Due Date");
- L300 [conditional_branch] IF "Loan Type"="Loan Type"::Customer THEN
- L301 [validation] TESTFIELD("Loan-to Customer No.")

### Codeunit 50100 / IsRespCenterOwner
Source: codeunit/Codeunit50100.txt
- L312 [conditional_branch] IF LRespCenter.GET(PRespCenter) THEN
- L313 [conditional_branch] IF LRespCenter."P2B Resp. Owner" THEN
- L319 [conditional_branch] IF PRespCenter = RespCenterOwner[LVi_Counter] THEN
- L321 [conditional_branch] IF LRespCenter.GET(PRespCenter) THEN

### Codeunit 50100 / IsCrossDivisi
Source: codeunit/Codeunit50100.txt
- L368 [conditional_branch] IF P2BHeader.Owner='' THEN EXIT(FALSE);
- L369 [conditional_branch] IF P2BHeader.Owner= P2BHeader.Requester THEN
- L372 [conditional_branch] IF IsDivisi(P2BHeader.Owner) OR IsDivisi(P2BHeader.Requester) THEN
- L374 [conditional_branch] ELSE

### Codeunit 50100 / IsDivisi
Source: codeunit/Codeunit50100.txt
- L383 [conditional_branch] IF LRespCtr."P2B Resp. Owner" THEN
- L385 [conditional_branch] ELSE

### Codeunit 50100 / IsOwner
Source: codeunit/Codeunit50100.txt
- L391 [conditional_branch] IF PRespCenterOwner = GetUserP2BRespCenter(PUserID) THEN
- L393 [conditional_branch] ELSE

### Codeunit 50100 / IsSalesAdmin
Source: codeunit/Codeunit50100.txt
- L403 [conditional_branch] IF (LevelUserID IN ['SALES ADMIN CIKARANG','SALES ADMIN PLG','SALES ADMIN 18BD','SALES ADMIN STR']) THEN
- L405 [conditional_branch] ELSE

### Codeunit 50100 / IsBackOffice
Source: codeunit/Codeunit50100.txt
- L415 [conditional_branch] IF LRespCtr.GET(RespCtrCode) THEN
- L418 [conditional_branch] IF LRespCtr."P2B Job Title" = LRespCtr."P2B Job Title"::"Back Office" THEN
- L420 [conditional_branch] ELSE
- L423 [conditional_branch] ELSE

### Codeunit 50100 / IsKPC
Source: codeunit/Codeunit50100.txt
- L437 [conditional_branch] IF LRespCtr.GET(RespCtrCode) THEN
- L442 [conditional_branch] IF (LRespCtr."P2B Job Title" = LRespCtr."P2B Job Title"::KPC) AND (Rec_UserSetup."P2B Sub Dept. Filter" <> '') THEN
- L444 [conditional_branch] ELSE
- L447 [conditional_branch] ELSE

### Codeunit 50100 / IsSpesialPerson
Source: codeunit/Codeunit50100.txt
- L463 [conditional_branch] ELSE

### Codeunit 50100 / GetUserP2BRespCenter
Source: codeunit/Codeunit50100.txt
- L473 [conditional_branch] IF LUserSetup.FINDFIRST THEN

### Codeunit 50100 / GetUserLevelP2B
Source: codeunit/Codeunit50100.txt
- L483 [conditional_branch] IF LUserSetup.FINDFIRST THEN

### Codeunit 50100 / ExistOwnershipCode
Source: codeunit/Codeunit50100.txt
- L493 [conditional_branch] IF PVariant THEN
- L498 [conditional_branch] IF POwnershipCode = SELECTSTR(LVi_Counter,PVariantOwnershipCode) THEN
- L502 [conditional_branch] ELSE
- L503 [conditional_branch] IF LRespCenter.GET(PRespCenter) THEN
- L508 [conditional_branch] IF POwnershipCode = SELECTSTR(LVi_Counter,LRespCenter."P2B Ownership Code") THEN

### Codeunit 50100 / CreateLog
Source: codeunit/Codeunit50100.txt
- L532 [conditional_branch] IF LP2BLog.FIND('+') THEN
- L534 [conditional_branch] ELSE
- L542 [state_transition] LP2BLog.Status := Status;
- L554 [conditional_branch] IF LP2BLog.FINDLAST THEN
- L556 [conditional_branch] ELSE
- L565 [state_transition] LP2BLog.Status := Status;

### Codeunit 50100 / InitializeUserID
Source: codeunit/Codeunit50100.txt
- L747 [conditional_branch] IF PUserLevel = GlobalLevel[LVi_Counter] THEN
- L752 [conditional_branch] IF UserSetup.FINDFIRST THEN
- L755 [conditional_branch] IF PAGE.RUNMODAL(119,UserSetup) = ACTION::LookupOK THEN
- L761 [conditional_branch] ELSE
- L763 [validation] ERROR('User ID P2B not defined for Global Level ' + GlobalLevel[LVi_Counter]);
- L765 [conditional_branch] ELSE
- L766 [validation] ERROR('User ID P2B not defined for Responsibility Center ' + PRespCenter);
- L769 [conditional_branch] IF LVb_Found = FALSE THEN

### Codeunit 50100 / IsSupervisorLevel
Source: codeunit/Codeunit50100.txt
- L779 [conditional_branch] IF PLevel = SupervisorLevel[LVi_Counter] THEN

### Codeunit 50100 / ExistCurrentApproval
Source: codeunit/Codeunit50100.txt
- L792 [conditional_branch] IF SELECTSTR(LVi_Counter,PCurrentApprovals) = PUserID THEN

### Codeunit 50100 / SetViewWorkflow
Source: codeunit/Codeunit50100.txt
- L810 [conditional_branch] IF WorkflowP2B.FINDSET THEN
- L813 [conditional_branch] IF LAppendData THEN

### Codeunit 50100 / InitializeWorkflow
Source: codeunit/Codeunit50100.txt
- L827 [validation] TESTFIELD(Status,Status::Open);
- L828 [validation] TESTFIELD("Document Type");
- L829 [validation] TESTFIELD("Warehouse Code");
- L830 [validation] TESTFIELD(Requester);
- L831 [validation] TESTFIELD(Owner);
- L832 [validation] TESTFIELD("User ID Requester");

### Codeunit 50100 / InitializeWorkflowStep
Source: codeunit/Codeunit50100.txt
- L848 [conditional_branch] IF Rec_P2BWorkflowSetupLine.FINDSET THEN
- L850 [conditional_branch] IF Rec_P2BWorkflowSetupLine."User Level" <> '' THEN BEGIN
- L867 [conditional_branch] IF "Step 01" <> '' THEN
- L872 [conditional_branch] IF "Step 02" <> '' THEN
- L877 [conditional_branch] IF "Step 03" <> '' THEN
- L882 [conditional_branch] IF "Step 04" <> '' THEN
- L887 [conditional_branch] IF "Step 05" <> '' THEN
- L892 [conditional_branch] IF "Step 06" <> '' THEN
- L897 [conditional_branch] IF "Step 07" <> '' THEN
- L902 [conditional_branch] IF "Step 08" <> '' THEN
- L907 [conditional_branch] IF "Step 09" <> '' THEN
- L912 [conditional_branch] IF "Step 10" <> '' THEN
- L918 [conditional_branch] IF "Step 11" <> '' THEN
- L923 [conditional_branch] IF "Step 12" <> '' THEN
- L928 [conditional_branch] IF "Step 13" <> '' THEN
- L933 [conditional_branch] IF "Step 14" <> '' THEN
- L938 [conditional_branch] IF "Step 15" <> '' THEN
- L943 [conditional_branch] IF "Step 16" <> '' THEN
- L948 [conditional_branch] IF "Step 17" <> '' THEN
- L953 [conditional_branch] IF "Step 18" <> '' THEN
- L958 [conditional_branch] IF "Step 19" <> '' THEN
- L963 [conditional_branch] IF "Step 20" <> '' THEN

### Codeunit 50100 / ProcessWorkflow
Source: codeunit/Codeunit50100.txt
- L985 [validation] TESTFIELD("Document Type");
- L986 [validation] TESTFIELD("Warehouse Code");
- L987 [validation] TESTFIELD(Requester);
- L988 [validation] TESTFIELD(Owner);
- L989 [validation] TESTFIELD("User ID Requester");
- L998 [conditional_branch] IF WorkflowP2B.FINDFIRST THEN
- L1008 [conditional_branch] IF WorkflowP2BLine.FINDFIRST THEN BEGIN
- L1009 [conditional_branch] IF GVarOldStep = WorkflowP2BLine."User Level" THEN  //IF GVarOldStep = WorkflowP2B."Step 01" THEN
- L1011 [conditional_branch] ELSE
- L1013 [conditional_branch] END ELSE
- L1014 [validation] ERROR('Cannot find P2B Workflow Setup Line.');
- L1016 [conditional_branch] IF GVarStatus = GVarStatus::Open THEN
- L1029 [conditional_branch] ELSE
- L1030 [conditional_branch] IF GVarStatus = GVarStatus::Release THEN
- L1042 [conditional_branch] IF ("Current Step" = '') OR ("Current Step" = 'FINISH') THEN
- L1044 [state_transition] Status := Status::Approve;
- L1051 [conditional_branch] END ELSE
- L1061 [conditional_branch] IF GetNextStep("Current Step") <> '' THEN BEGIN
- L1071 [conditional_branch] END ELSE
- L1081 [conditional_branch] ELSE
- L1082 [conditional_branch] IF GVarStatus = GVarStatus::Cancel THEN
- L1094 [conditional_branch] IF ("Posting To"="Posting To"::Loan)AND("Salesperson Code"<>'') THEN
- L1097 [conditional_branch] END ELSE
- L1098 [validation] ERROR('Workflow P2B does not exist');

### Codeunit 50100 / GetAllUserEmailInWorkflow
Source: codeunit/Codeunit50100.txt
- L1119 [conditional_branch] IF LVi_Counter = 1 THEN
- L1130 [conditional_branch] IF Rec_UserSetup."Not Send P2B Notifikasi" THEN
- L1132 [conditional_branch] ELSE
- L1136 [conditional_branch] ELSE
- L1138 [conditional_branch] IF LVi_Counter = 2 THEN
- L1141 [conditional_branch] ELSE
- L1152 [conditional_branch] CASE LVi_Counter OF
- L1156 [conditional_branch] ELSE
- L1157 [conditional_branch] IF GTempStep[LVi_Counter] = GTempStep[GTempCounter] THEN
- L1163 [conditional_branch] ELSE

### Codeunit 50100 / GetPriorStep
Source: codeunit/Codeunit50100.txt
- L1181 [conditional_branch] IF CurrentStep = '' THEN
- L1182 [validation] ERROR('The Current Step cannot be blank');
- L1187 [conditional_branch] IF Rec_P2BWorkflowLine.FINDFIRST THEN
- L1193 [conditional_branch] IF Rec_P2BWorkflowLine.FINDFIRST THEN BEGIN
- L1196 [conditional_branch] END ELSE
- L1197 [validation] ERROR('The Current Step is the first step, there is no prior step');
- L1201 [conditional_branch] IF CurrentStep = WorkflowP2BLine."User Level" THEN
- L1202 [validation] ERROR('The Current Step is the first step, there is no prior step');
- L1203 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 01" THEN
- L1204 [validation] ERROR('The Current Step is the first step, there is no prior step');
- L1205 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 02" THEN
- L1207 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 03" THEN
- L1209 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 04" THEN
- L1211 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 05" THEN
- L1213 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 06" THEN
- L1215 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 07" THEN
- L1217 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 08" THEN
- L1219 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 09" THEN
- L1221 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 10" THEN
- L1223 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 11" THEN
- L1225 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 12" THEN
- L1227 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 13" THEN
- L1229 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 14" THEN
- L1231 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 15" THEN
- L1233 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 16" THEN
- L1235 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 17" THEN
- L1237 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 18" THEN
- L1239 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 19" THEN
- L1241 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 20" THEN

### Codeunit 50100 / GetNextStep
Source: codeunit/Codeunit50100.txt
- L1250 [conditional_branch] IF CurrentStep = '' THEN BEGIN
- L1253 [conditional_branch] IF Rec_P2BWorkflowLine.FINDFIRST THEN BEGIN
- L1256 [conditional_branch] END ELSE BEGIN
- L1260 [conditional_branch] END ELSE BEGIN
- L1265 [conditional_branch] IF Rec_P2BWorkflowLine.FINDSET THEN BEGIN
- L1268 [conditional_branch] IF (Rec_P2BWorkflowLine."User Level" = CurrentStep) AND (Rec_P2BWorkflowLine."Sequence No." >= gInt_CurrentStepSeqNo) THEN BEGIN
- L1269 [conditional_branch] IF Rec_P2BWorkflowLine.NEXT > 0 THEN BEGIN
- L1272 [conditional_branch] IF Rec_P2BWorkflowLine."User Level 2" <> '' THEN
- L1274 [conditional_branch] IF Rec_P2BWorkflowLine."User Level 3" <> '' THEN
- L1277 [conditional_branch] END ELSE BEGIN
- L1293 [conditional_branch] IF CurrentStep = '' THEN
- L1295 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 01" THEN
- L1297 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 02" THEN
- L1299 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 03" THEN
- L1301 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 04" THEN
- L1303 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 05" THEN
- L1305 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 06" THEN
- L1307 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 07" THEN
- L1309 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 08" THEN
- L1311 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 09" THEN
- L1313 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 10" THEN
- L1315 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 11" THEN
- L1317 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 12" THEN
- L1319 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 13" THEN
- L1321 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 14" THEN
- L1323 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 15" THEN
- L1325 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 16" THEN
- L1327 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 17" THEN
- L1329 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 18" THEN
- L1331 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 19" THEN
- L1333 [conditional_branch] IF CurrentStep = WorkflowP2B."Step 20" THEN

### Codeunit 50100 / UpdateStatusP2BLine
Source: codeunit/Codeunit50100.txt
- L1344 [conditional_branch] IF LP2BLine.FINDSET THEN
- L1345 [record_update] LP2BLine.MODIFYALL(Status,Opt_Status);

### Codeunit 50100 / GetUserApprovalFromList
Source: codeunit/Codeunit50100.txt
- L1374 [conditional_branch] IF CurrentStep <> '' THEN BEGIN
- L1382 [conditional_branch] IF Rec_P2BWorkflowSetupLine."User Level 2" <> '' THEN
- L1384 [conditional_branch] IF Rec_P2BWorkflowSetupLine."User Level 3" <> '' THEN
- L1400 [conditional_branch] IF PResult = 'EMAIL' THEN
- L1403 [conditional_branch] IF PCurrentOnly THEN
- L1405 [conditional_branch] IF LP2BLog.FINDSET THEN
- L1411 [conditional_branch] IF (WorkflowP2B.Requester = GetUserP2BRespCenter(LP2BLog."User ID")) THEN
- L1416 [conditional_branch] ELSE
- L1417 [conditional_branch] IF (WorkflowP2B.Owner = GetUserP2BRespCenter(LP2BLog."User ID")) THEN
- L1422 [conditional_branch] ELSE
- L1424 [conditional_branch] IF LP2BNotificationBySubGroup = 1 THEN     //design awal untuk DIVISI4
- L1428 [conditional_branch] IF HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution) THEN
- L1430 [conditional_branch] IF IsMoreThanOneSubGroup(PDocNo) THEN
- L1435 [conditional_branch] IF VOneSubDept AND (VSubDept='4B') THEN
- L1437 [conditional_branch] IF PResult = 'USERID' THEN
- L1442 [conditional_branch] IF PResult = 'USERNAME' THEN
- L1447 [conditional_branch] IF PResult = 'EMAIL' THEN
- L1452 [conditional_branch] IF PResult = 'USERID' THEN
- L1457 [conditional_branch] IF PResult = 'USERNAME' THEN
- L1462 [conditional_branch] IF PResult = 'EMAIL' THEN
- L1468 [conditional_branch] ELSE
- L1470 [conditional_branch] IF PResult = 'USERID' THEN
- L1475 [conditional_branch] IF PResult = 'USERNAME' THEN
- L1480 [conditional_branch] IF PResult = 'EMAIL' THEN
- L1485 [conditional_branch] IF PResult = 'USERID' THEN
- L1490 [conditional_branch] IF PResult = 'USERNAME' THEN
- L1495 [conditional_branch] IF PResult = 'EMAIL' THEN
- L1500 [conditional_branch] IF PResult = 'USERID' THEN
- L1505 [conditional_branch] IF PResult = 'USERNAME' THEN
- L1510 [conditional_branch] IF PResult = 'EMAIL' THEN
- L1524 [conditional_branch] ELSE
- L1525 [conditional_branch] BEGIN //IF not IsMoreThanOneSubGroup(PDocNo) THEN
- L1530 [conditional_branch] IF IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID")) THEN
- L1535 [conditional_branch] IF ExistUserID(LP2BLog."User ID",LP2BLine."User ID Responsibility") THEN
- L1538 [conditional_branch] IF PResult = 'USERID' THEN
- L1540 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L1545 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L1553 [conditional_branch] ELSE
- L1554 [conditional_branch] IF IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID")) THEN
- L1556 [conditional_branch] IF LP2BLine.FINDFIRST THEN
- L1558 [conditional_branch] IF LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility") THEN
- L1560 [conditional_branch] IF PResult = 'USERID' THEN
- L1562 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L1567 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L1572 [conditional_branch] END ELSE
- L1573 [conditional_branch] IF (GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0) THEN
- L1575 [conditional_branch] IF PResult = 'USERID' THEN
- L1577 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L1582 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L1592 [conditional_branch] ELSE
- L1595 [conditional_branch] IF (STRPOS(CurrentStep, 'MMX')<>0) OR (STRPOS(CurrentStep, 'DM')<>0) OR (STRPOS(CurrentStep, 'DIV_DIR')<>0) THEN     //new codes
- L1599 [conditional_branch] IF VOneSubDept AND (VSubDept='4B') THEN
- L1601 [conditional_branch] IF PResult = 'USERID' THEN
- L1606 [conditional_branch] IF PResult = 'USERNAME' THEN
- L1611 [conditional_branch] IF PResult = 'EMAIL' THEN
- L1616 [conditional_branch] IF PResult = 'USERID' THEN
- L1621 [conditional_branch] IF PResult = 'USERNAME' THEN
- L1626 [conditional_branch] IF PResult = 'EMAIL' THEN
- L1632 [conditional_branch] ELSE
- L1634 [conditional_branch] IF PResult = 'USERID' THEN
- L1639 [conditional_branch] IF PResult = 'USERNAME' THEN
- L1644 [conditional_branch] IF PResult = 'EMAIL' THEN
- L1649 [conditional_branch] IF PResult = 'USERID' THEN
- L1654 [conditional_branch] IF PResult = 'USERNAME' THEN
- L1659 [conditional_branch] IF PResult = 'EMAIL' THEN
- L1666 [conditional_branch] END ELSE //END FDR 11 Feb 2011 Mod. Restrukturisasi Div 4
- L1673 [conditional_branch] IF IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID")) THEN
- L1676 [conditional_branch] IF LP2BLine.FINDFIRST THEN
- L1678 [conditional_branch] IF PResult = 'USERID' THEN
- L1680 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L1685 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L1692 [conditional_branch] ELSE
- L1693 [conditional_branch] IF IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID")) THEN
- L1695 [conditional_branch] IF LP2BLine.FINDFIRST THEN
- L1697 [conditional_branch] IF LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility") THEN
- L1699 [conditional_branch] IF PResult = 'USERID' THEN
- L1701 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L1706 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L1711 [conditional_branch] END ELSE
- L1712 [conditional_branch] IF (GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0) THEN
- L1714 [conditional_branch] IF PResult = 'USERID' THEN
- L1716 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L1721 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L1729 [conditional_branch] ELSE
- L1731 [conditional_branch] IF PResult = 'USERID' THEN
- L1733 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L1738 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L1746 [conditional_branch] ELSE
- L1747 [conditional_branch] BEGIN //IF LP2BNotificationBySubGroup = 0 THEN bukan divisi4
- L1749 [conditional_branch] IF PResult = 'USERID' THEN
- L1751 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L1756 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L1763 [conditional_branch] ELSE
- L1770 [conditional_branch] IF (GetNextStep(CurrentStep) = '') AND (PResult = 'EMAIL') AND (CurrentStep='SALES ADMIN') THEN
- L1771 [conditional_branch] IF GetFlagBySystemFromDocNo(LP2BLog."P2B No.") THEN
- L1773 [conditional_branch] ELSE
- L1776 [conditional_branch] IF STRPOS(CurrentStep, 'MMX,DM,DIV_DIR')<>0 THEN
- L1779 [conditional_branch] IF  GetDeptCodeByP2BNo(PDocNo)='104-B' THEN
- L1781 [conditional_branch] IF PResult = 'USERID' THEN
- L1786 [conditional_branch] IF PResult = 'USERNAME' THEN
- L1791 [conditional_branch] IF PResult = 'EMAIL' THEN
- L1796 [conditional_branch] IF PResult = 'USERID' THEN
- L1801 [conditional_branch] IF PResult = 'USERNAME' THEN
- L1806 [conditional_branch] IF PResult = 'EMAIL' THEN
- L1811 [conditional_branch] END ELSE BEGIN
- L1812 [conditional_branch] IF PResult = 'USERID' THEN
- L1817 [conditional_branch] IF PResult = 'USERNAME' THEN
- L1822 [conditional_branch] IF PResult = 'EMAIL' THEN
- L1827 [conditional_branch] IF PResult = 'USERID' THEN
- L1832 [conditional_branch] IF PResult = 'USERNAME' THEN
- L1837 [conditional_branch] IF PResult = 'EMAIL' THEN
- L1846 [conditional_branch] IF LVb_AddDetail THEN
- L1848 [conditional_branch] IF PResult = 'USERID' THEN
- L1850 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L1855 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L1863 [conditional_branch] ELSE
- L1864 [conditional_branch] IF PResult = 'EMAIL' THEN
- L1866 [conditional_branch] ELSE
- L1867 [validation] ERROR('Tidak ada user approval dalam list informasi document P2B');
- L1869 [conditional_branch] ELSE
- L1870 [conditional_branch] IF LP2BLog.FINDLAST THEN
- L1883 [conditional_branch] IF LP2BLog.FINDSET THEN
- L1888 [conditional_branch] IF (WorkflowP2B.Requester = GetUserP2BRespCenter(LP2BLog."User ID")) THEN
- L1893 [conditional_branch] ELSE
- L1894 [conditional_branch] IF (WorkflowP2B.Owner = GetUserP2BRespCenter(LP2BLog."User ID")) THEN
- L1899 [conditional_branch] ELSE
- L1902 [conditional_branch] IF LP2BNotificationBySubGroup = 1 THEN
- L1906 [conditional_branch] IF HasStepSubstitution(LP2BLog."Next Step",LStepWorkflowSubstitution) THEN    //T24.07
- L1908 [conditional_branch] IF IsMoreThanOneSubGroup(PDocNo) THEN
- L1915 [conditional_branch] IF LVs_SpvGlobalRespCenter <> '' THEN
- L1918 [conditional_branch] IF LVb_Found THEN
- L1920 [conditional_branch] IF LVs_SpvLevelRespCenter = SELECTSTR(LVi_Counter,LStepWorkflowSubstitution) THEN
- L1922 [conditional_branch] IF PResult = 'USERID' THEN
- L1924 [conditional_branch] IF PResult = 'USERNAME' THEN
- L1926 [conditional_branch] IF PResult = 'EMAIL' THEN
- L1929 [conditional_branch] ELSE
- L1931 [conditional_branch] IF PResult = 'USERID' THEN
- L1936 [conditional_branch] IF PResult = 'USERNAME' THEN
- L1941 [conditional_branch] IF PResult = 'EMAIL' THEN
- L1952 [conditional_branch] ELSE
- L1957 [conditional_branch] IF IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID")) THEN
- L1960 [conditional_branch] IF LP2BLine.FINDFIRST THEN
- L1962 [conditional_branch] IF PResult = 'USERID' THEN
- L1964 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L1969 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L1976 [conditional_branch] ELSE
- L1977 [conditional_branch] IF IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID")) THEN
- L1979 [conditional_branch] IF LP2BLine.FINDFIRST THEN
- L1981 [conditional_branch] IF LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility") THEN
- L1983 [conditional_branch] IF PResult = 'USERID' THEN
- L1985 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L1990 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L1995 [conditional_branch] END ELSE
- L1996 [conditional_branch] IF (GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0) THEN
- L1998 [conditional_branch] IF PResult = 'USERID' THEN
- L2000 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L2005 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L2015 [conditional_branch] ELSE
- L2021 [conditional_branch] IF IsSubGroupLevel(GetUserLevelP2B(LP2BLog."User ID")) THEN
- L2024 [conditional_branch] IF LP2BLine.FINDFIRST THEN
- L2026 [conditional_branch] IF PResult = 'USERID' THEN
- L2028 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L2033 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L2040 [conditional_branch] ELSE
- L2041 [conditional_branch] IF IsSupervisorLevel(GetUserLevelP2B(LP2BLog."User ID")) THEN
- L2043 [conditional_branch] IF LP2BLine.FINDFIRST THEN
- L2045 [conditional_branch] IF LP2BLog."User ID" = GetUserP2BSupervisor(LP2BLine."User ID Responsibility") THEN
- L2047 [conditional_branch] IF PResult = 'USERID' THEN
- L2049 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L2054 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L2059 [conditional_branch] END ELSE
- L2060 [conditional_branch] IF (GetUserLevelP2B(LP2BLog."User ID")='MMX')AND(STRPOS(CurrentStep, 'MMX')<>0) THEN
- L2062 [conditional_branch] IF PResult = 'USERID' THEN
- L2064 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L2069 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L2077 [conditional_branch] ELSE
- L2079 [conditional_branch] IF PResult = 'USERID' THEN
- L2081 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L2086 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L2094 [conditional_branch] ELSE
- L2097 [conditional_branch] IF PResult = 'USERID' THEN
- L2099 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L2104 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L2111 [conditional_branch] ELSE
- L2114 [conditional_branch] IF GetNextStep(CurrentStep) = '' THEN
- L2115 [conditional_branch] IF GetFlagBySystemFromDocNo(LP2BLog."P2B No.") THEN
- L2117 [conditional_branch] ELSE
- L2120 [conditional_branch] IF LVb_AddDetail THEN
- L2122 [conditional_branch] IF PResult = 'USERID' THEN
- L2124 [conditional_branch] IF PResult = 'USERNAME' THEN BEGIN
- L2129 [conditional_branch] IF PResult = 'EMAIL' THEN BEGIN
- L2137 [conditional_branch] ELSE
- L2138 [conditional_branch] IF PResult = 'EMAIL' THEN
- L2140 [conditional_branch] ELSE
- L2141 [validation] ERROR('Tidak ada user approval dalam list informasi document P2B');

### Codeunit 50100 / SendEmail
Source: codeunit/Codeunit50100.txt
- L2183 [conditional_branch] IF (STRPOS(StrGetServerName,'dtsnavision5')=0)AND(SMTPMailSetup."SMTP Server"='Venus') THEN
- L2184 [validation] ERROR('Server Mail ke Live..');
- L2203 [conditional_branch] IF UserAdministrator <> '' THEN
- L2213 [conditional_branch] IF InvtSetup."P2B Send Email Previous Step" THEN
- L2215 [conditional_branch] ELSE
- L2218 [conditional_branch] IF PCurrentStep = '' THEN BEGIN
- L2221 [conditional_branch] END ELSE BEGIN
- L2227 [conditional_branch] IF LRecipient <> '' THEN
- L2229 [conditional_branch] IF LUserNameHasBeenApproval <> '' THEN
- L2234 [conditional_branch] IF STRPOS(PCurrentApproval,',') > 0 THEN
- L2239 [conditional_branch] IF (GetNextStep(PCurrentStep) = '') THEN
- L2245 [conditional_branch] ELSE
- L2248 [conditional_branch] ELSE
- L2253 [conditional_branch] ELSE
- L2259 [conditional_branch] IF PCurrentStatus = PCurrentStatus::Approve THEN  //new codes
- L2269 [conditional_branch] IF PVariant = '' THEN
- L2271 [conditional_branch] ELSE
- L2274 [conditional_branch] ELSE
- L2276 [conditional_branch] IF PCurrentStatus = PCurrentStatus::Cancel THEN   //new codes
- L2291 [conditional_branch] IF PVariant = '' THEN
- L2293 [conditional_branch] ELSE
- L2296 [conditional_branch] ELSE
- L2301 [conditional_branch] IF PVariant = '' THEN
- L2303 [conditional_branch] ELSE
- L2309 [conditional_branch] IF LP2BLine.FIND('-') THEN
- L2313 [conditional_branch] IF NOT LItemVariant.FIND('-') THEN
- L2322 [conditional_branch] IF LItemVariant.COUNT >10 THEN
- L2326 [conditional_branch] IF LItemVariant.FIND('-') THEN
- L2331 [conditional_branch] END ELSE
- L2335 [conditional_branch] IF LItemVariant.FIND('-') THEN
- L2343 [conditional_branch] IF (LUserNameHasBeenApproval <> '') AND (PCurrentStatus <> PCurrentStatus::Cancel) AND (PCurrentStatus <> PCurrentStatus::Approve) THEN //new codes
- L2350 [conditional_branch] IF PCurrentStatus <> PCurrentStatus::Cancel THEN  //new codes
- L2357 [conditional_branch] IF rDimVal.FINDFIRST THEN
- L2360 [conditional_branch] IF LP2BHeader."Posting To" =  LP2BHeader."Posting To"::"Item Journal" THEN BEGIN
- L2379 [conditional_branch] IF LP2BLine.FIND('-') THEN
- L2410 [conditional_branch] IF Recipient <> '' THEN
- L2423 [conditional_branch] IF InvtSetup."P2B Send Email Previous Step" THEN
- L2430 [conditional_branch] IF LRecipient <> '' THEN

### Codeunit 50100 / SendEmailToSalesperson
Source: codeunit/Codeunit50100.txt
- L2456 [conditional_branch] IF (STRPOS(StrGetServerName,'dtsnavision5')=0)AND(SMTPMailSetup."SMTP Server"='Venus') THEN
- L2457 [validation] ERROR('Server Mail ke Live..');
- L2472 [conditional_branch] IF LP2BHeader."Loan-to Customer No." <> '' THEN
- L2477 [conditional_branch] IF PCurrentStatus = PCurrentStatus::Cancel THEN
- L2490 [conditional_branch] IF PVariant = '' THEN
- L2492 [conditional_branch] ELSE
- L2495 [conditional_branch] ELSE IF PCurrentStatus = PCurrentStatus::Approve THEN
- L2502 [conditional_branch] IF PVariant = '' THEN
- L2504 [conditional_branch] ELSE
- L2507 [conditional_branch] ELSE IF GVarOldStep=TextDefaultFirstStep THEN
- L2513 [conditional_branch] IF PVariant = '' THEN
- L2515 [conditional_branch] ELSE
- L2520 [conditional_branch] IF LP2BHeader."Loan-to Customer No." <> '' THEN
- L2536 [conditional_branch] IF LSubject<>'' THEN

### Codeunit 50100 / GetUserEmail
Source: codeunit/Codeunit50100.txt
- L2566 [conditional_branch] IF PUserID <> '' THEN BEGIN
- L2567 [conditional_branch] IF Rec_UserSetup.GET(PUserID) THEN BEGIN
- L2568 [conditional_branch] IF Rec_UserSetup."P2B User Email" <> '' THEN
- L2570 [conditional_branch] ELSE
- L2571 [validation] ERROR(Text50000,PUserID);
- L2572 [conditional_branch] END ELSE
- L2573 [validation] ERROR(Text50001,PUserID);
- L2592 [conditional_branch] IF NOT LADORec.EOF THEN
- L2597 [conditional_branch] IF Result='' THEN
- L2598 [validation] ERROR('Email %1 tidak terdaftar di V_UserEmailNavision..',PUserID);

### Codeunit 50100 / GetUserName
Source: codeunit/Codeunit50100.txt
- L2617 [conditional_branch] IF User.FINDFIRST THEN
- L2619 [conditional_branch] ELSE
- L2620 [conditional_branch] IF Salesperson.GET(PUserID) THEN

### Codeunit 50100 / GetUserApproval
Source: codeunit/Codeunit50100.txt
- L2645 [conditional_branch] IF CurrentStep = '' THEN
- L2661 [conditional_branch] IF Rec_P2BWorkflowLine.FINDFIRST THEN BEGIN
- L2662 [conditional_branch] CASE Rec_P2BWorkflowLine."P2B Responsibility Type" OF
- L2678 [conditional_branch] ELSE
- L2681 [conditional_branch] END ELSE
- L2686 [conditional_branch] IF STRPOS(CurrentStep,Constanta1) > 0 THEN BEGIN
- L2689 [conditional_branch] END ELSE IF STRPOS(CurrentStep,Constanta2) > 0 THEN BEGIN
- L2692 [conditional_branch] END ELSE IF STRPOS(CurrentStep,Constanta3) > 0 THEN BEGIN
- L2695 [conditional_branch] END ELSE
- L2700 [conditional_branch] IF LVs_GroupLevel = '' THEN
- L2709 [conditional_branch] IF Rec_P2BWorkflowLine."User Level 2" <> '' THEN BEGIN
- L2713 [conditional_branch] IF Rec_P2BWorkflowLine."User Level 3" <> '' THEN BEGIN
- L2722 [conditional_branch] ELSE
- L2726 [conditional_branch] IF LRespCenter.FINDFIRST THEN
- L2734 [conditional_branch] IF (LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."User Level")) THEN
- L2737 [conditional_branch] IF Rec_P2BWorkflowLine."User Level 2" <> '' THEN BEGIN
- L2739 [conditional_branch] IF (LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."User Level 2")) THEN
- L2743 [conditional_branch] IF Rec_P2BWorkflowLine."User Level 3" <> '' THEN BEGIN
- L2745 [conditional_branch] IF (LRespCenter."P2B Notification by Prod. Grp") AND (Fn_CheckP2BNotifByProdGrp(Rec_P2BWorkflowLine."User Level 3")) THEN
- L2749 [conditional_branch] IF STRPOS(LVs_UserLevel,',') > 0 THEN
- L2756 [conditional_branch] IF LVi_CountUserLevel > 3 THEN
- L2757 [validation] ERROR('Maximum Level in Step is 3');
- L2759 [conditional_branch] IF Cod_P2BUserLvFilter = '' THEN BEGIN  //T24.10  modif for new P2B Mex Approval Setup
- L2765 [conditional_branch] IF LVb_Found THEN BEGIN
- L2768 [conditional_branch] IF (LVs_StepLevel[LVi_CountStepLevel]='MM') AND (LVs_GroupLevel='DIVISI IV') THEN
- L2777 [conditional_branch] IF P2BUserLevelFilter='' THEN
- L2779 [conditional_branch] ELSE
- L2785 [conditional_branch] END ELSE BEGIN
- L2791 [conditional_branch] ELSE
- L2799 [conditional_branch] IF LVb_Found = FALSE THEN
- L2800 [validation] ERROR('User Level in STEP ' + LVs_UserLevel + ' is not defined');       //T24.07
- L2803 [conditional_branch] IF GVarStatus <> GVarStatus::Open THEN
- L2805 [conditional_branch] ELSE
- L2808 [conditional_branch] IF UserSetup.FINDFIRST THEN BEGIN
- L2810 [conditional_branch] IF UserSetup.COUNT = 1 THEN BEGIN
- L2819 [conditional_branch] IF P2BNotification THEN BEGIN
- L2820 [conditional_branch] IF UserSetup."Not Send P2B Notifikasi" THEN
- L2822 [conditional_branch] ELSE
- L2827 [conditional_branch] END ELSE IF UserSetup.COUNT > 1 THEN BEGIN
- L2830 [conditional_branch] IF P2BNotification = P2BNotification::Manual THEN
- L2835 [conditional_branch] IF FmUserSetup.RUNMODAL = ACTION::LookupOK THEN
- L2855 [conditional_branch] ELSE
- L2858 [validation] ERROR('Transaction Aborted ... ');
- L2861 [conditional_branch] ELSE
- L2879 [conditional_branch] IF P2BNotification THEN BEGIN
- L2880 [conditional_branch] IF UserSetup."Not Send P2B Notifikasi" THEN
- L2882 [conditional_branch] ELSE
- L2892 [conditional_branch] END ELSE BEGIN
- L2893 [validation] ERROR('User does not exist.');
- L2895 [conditional_branch] END ELSE BEGIN
- L2896 [validation] ERROR('User Level : ' + LVs_UserLevel + ' not defined ');

### Codeunit 50100 / ResetAllUserEmailInWorkflow
Source: codeunit/Codeunit50100.txt
- L2909 [conditional_branch] IF LP2BLog.FINDSET THEN

### Codeunit 50100 / CreateLogEmail
Source: codeunit/Codeunit50100.txt
- L2933 [conditional_branch] IF LP2BLog.FINDLAST THEN
- L2935 [conditional_branch] ELSE
- L2951 [state_transition] LP2BLog.Status := PStatus;
- L2955 [conditional_branch] IF PEmailNotif THEN
- L2957 [conditional_branch] ELSE
- L2970 [conditional_branch] IF NOT LP2BLog.FIND('-') THEN BEGIN
- L2974 [conditional_branch] IF LP2BLog.FIND('+') THEN
- L2976 [conditional_branch] ELSE
- L2986 [state_transition] LP2BLog.Status := PStatus;

### Codeunit 50100 / CreateLogLine
Source: codeunit/Codeunit50100.txt
- L3006 [conditional_branch] IF LP2BLog.FIND('+') THEN
- L3008 [conditional_branch] ELSE
- L3017 [state_transition] LP2BLog.Status := PStatus;
- L3024 [state_transition] LP2BLog.Quantity := PQuantity;
- L3031 [conditional_branch] IF (PTypeLine = 'UPDATE') THEN

### Codeunit 50100 / GetEmail
Source: codeunit/Codeunit50100.txt
- L3059 [conditional_branch] IF Rec_UserSetup.FINDFIRST THEN BEGIN
- L3060 [conditional_branch] IF Rec_UserSetup."P2B User Email" <> '' THEN
- L3062 [conditional_branch] ELSE
- L3063 [validation] ERROR(Text50000,PUserID);
- L3064 [conditional_branch] END ELSE BEGIN
- L3067 [conditional_branch] IF Rec_Salesperson.FINDFIRST THEN BEGIN
- L3068 [conditional_branch] IF Rec_Salesperson."E-Mail" <> '' THEN
- L3070 [conditional_branch] ELSE
- L3071 [validation] ERROR(Text50002,PUserID);
- L3072 [conditional_branch] END ELSE
- L3073 [validation] ERROR(Text50001,PUserID);
- L3095 [conditional_branch] IF NOT LADORec.EOF THEN
- L3100 [conditional_branch] IF Result='' THEN
- L3101 [validation] ERROR('Email %1 tidak terdaftar di V_UserEmailNavision..',PUserID);

### Codeunit 50100 / GetUserNameRequesterP2B
Source: codeunit/Codeunit50100.txt
- L3123 [conditional_branch] IF LP2BLog.FINDFIRST THEN

### Codeunit 50100 / GetEmailUserP2BTransaction
Source: codeunit/Codeunit50100.txt
- L3136 [conditional_branch] IF LP2BLog.FINDFIRST THEN

### Codeunit 50100 / GetFlagBySystemFromDocNo
Source: codeunit/Codeunit50100.txt
- L3151 [conditional_branch] IF LP2BHeader.FIND('-') THEN

### Codeunit 50100 / GetUserFlagBySystem
Source: codeunit/Codeunit50100.txt
- L3161 [conditional_branch] IF LUserSetup.FIND('-') THEN

### Codeunit 50100 / CekNotifikasiSendEmail
Source: codeunit/Codeunit50100.txt
- L3216 [conditional_branch] IF NOT LADORec.EOF THEN
- L3218 [conditional_branch] IF retVal = '' THEN
- L3220 [conditional_branch] ELSE

### Codeunit 50100 / ExistUserLevel
Source: codeunit/Codeunit50100.txt
- L3241 [conditional_branch] IF STRPOS(PUserLevel,UserLevel[LVi_Counter]) > 0 THEN

### Codeunit 50100 / ExistUserID
Source: codeunit/Codeunit50100.txt
- L3259 [conditional_branch] IF PUserID = SELECTSTR(LVi_Counter,PStrUserID) THEN

### Codeunit 50100 / Approved
Source: codeunit/Codeunit50100.txt
- L3288 [conditional_branch] IF ("Posting To" = "Posting To"::"Item Journal") THEN
- L3290 [conditional_branch] IF (IsOwner(USERID,Owner)) THEN
- L3298 [conditional_branch] IF (IsOwner(USERID,Owner)) THEN
- L3300 [validation] TESTFIELD(Status,Status::Release);
- L3301 [validation] TESTFIELD("Document Type");
- L3302 [validation] TESTFIELD("Warehouse Code");
- L3303 [validation] TESTFIELD(Requester);
- L3304 [validation] TESTFIELD(Owner);
- L3305 [validation] TESTFIELD("User ID Requester");
- L3313 [validation] ERROR('This document has been approved by other person..');

### Codeunit 50100 / Released
Source: codeunit/Codeunit50100.txt
- L3336 [validation] TESTFIELD("Document Type");
- L3337 [validation] TESTFIELD("Warehouse Code");
- L3338 [validation] TESTFIELD(Requester);
- L3339 [validation] TESTFIELD(Owner);
- L3340 [validation] TESTFIELD("User ID Requester");
- L3341 [conditional_branch] IF "Flag Consumables/Inventaris" = "Flag Consumables/Inventaris"::"Consumables-Inventaris" THEN
- L3342 [validation] TESTFIELD("Consumables/Inventaris");
- L3343 [validation] TESTFIELD("Department Code");
- L3344 [conditional_branch] CASE "Posting To" OF
- L3354 [conditional_branch] IF Rec."Flag Fisik" = Rec."Flag System" THEN
- L3355 [validation] ERROR('Pilih salah satu, Proses sistem atau Fisik..');
- L3356 [state_transition] Status := Status::Release;

### Codeunit 50100 / Canceled
Source: codeunit/Codeunit50100.txt
- L3374 [validation] TESTFIELD(Status,Status::Release);
- L3375 [validation] TESTFIELD("Document Type");
- L3376 [validation] TESTFIELD("Warehouse Code");
- L3377 [validation] TESTFIELD(Requester);
- L3378 [validation] TESTFIELD(Owner);
- L3379 [validation] TESTFIELD("User ID Requester");
- L3383 [validation] ERROR('This document has been approved by other person..');
- L3389 [state_transition] Status := Status::Cancel;

### Codeunit 50100 / IsFirstStepMandatory
Source: codeunit/Codeunit50100.txt
- L3409 [conditional_branch] IF PFirstStep = FirstStepMandatory[LVi_Counter] THEN

### Codeunit 50100 / CheckLocationType
Source: codeunit/Codeunit50100.txt
- L3427 [conditional_branch] IF LP2BLine.FINDFIRST THEN
- L3431 [conditional_branch] IF LLocation.FINDFIRST THEN
- L3433 [conditional_branch] IF LLocation."Require Pick" THEN
- L3436 [conditional_branch] IF LocationCode='' THEN LocationCode:= LP2BLine."Location Code"
- L3437 [conditional_branch] ELSE IF LocationCode <> LP2BLine."Location Code" THEN
- L3438 [validation] ERROR('Only 1 WMS location allowed..')
- L3440 [conditional_branch] ELSE NonWMS := TRUE;
- L3441 [validation, conditional_branch] IF WMS AND NonWMS THEN ERROR('Only 1 Type of Location Allowed..');
- L3443 [conditional_branch] ELSE
- L3444 [validation] ERROR('Location Code %1 Line %2 is not Valid',LP2BLine."Location Code",LP2BLine."Line No.");

### Codeunit 50100 / IsApproveLevel
Source: codeunit/Codeunit50100.txt
- L3496 [conditional_branch] IF PLevel = ApproveLevel[LVi_Counter] THEN

### Codeunit 50100 / IsPostingLevel
Source: codeunit/Codeunit50100.txt
- L3506 [conditional_branch] IF PLevel = PostingLevel[LVi_Counter] THEN

### Codeunit 50100 / IsSkipApproveLevel
Source: codeunit/Codeunit50100.txt
- L3519 [conditional_branch] IF LUserSetup.FINDFIRST THEN
- L3523 [conditional_branch] IF PLevel = SkipApproveLevel[LVi_Counter] THEN

### Codeunit 50100 / GetQuantityAvailable
Source: codeunit/Codeunit50100.txt
- L3554 [conditional_branch] IF (PLocationCode = '') OR (PItemNo = '') THEN
- L3569 [conditional_branch] IF LItemLedgerEntry.FIND('-') THEN
- L3579 [conditional_branch] IF LP2BHeader.FIND('-') THEN
- L3586 [conditional_branch] IF LP2BLine.FIND('-') THEN
- L3598 [conditional_branch] IF LP2BHeader.FIND('-') THEN
- L3604 [conditional_branch] IF LP2BLine.FIND('-') THEN
- L3615 [conditional_branch] IF LSalesLine.FIND('-') THEN
- L3625 [conditional_branch] IF LPurchLine.FIND('-') THEN
- L3634 [conditional_branch] IF LServiceInvLine.FINDSET THEN
- L3643 [conditional_branch] IF LLoaner.FINDSET THEN
- L3654 [conditional_branch] IF LTransferLine.FIND('-') THEN
- L3667 [conditional_branch] IF LItemJurnalLine.FIND('-') THEN

### Codeunit 50100 / Posted
Source: codeunit/Codeunit50100.txt
- L3686 [validation] TESTFIELD(Status,Status::Release);
- L3687 [validation] TESTFIELD("Document Type");
- L3688 [validation] TESTFIELD("Warehouse Code");
- L3689 [validation] TESTFIELD(Requester);
- L3690 [validation] TESTFIELD(Owner);
- L3691 [validation] TESTFIELD("User ID Requester");
- L3697 [validation] ERROR('This document has been approved by other person..');
- L3699 [conditional_branch] IF "Posting To" = "Posting To"::Loan THEN
- L3701 [conditional_branch] IF "Loan Type"="Loan Type"::Customer THEN
- L3702 [validation] TESTFIELD("Loan-to Customer No.")
- L3703 [conditional_branch] ELSE IF "Loan Type"="Loan Type"::Department THEN
- L3704 [validation] TESTFIELD(Rec."Purchaser Code");
- L3707 [conditional_branch] CASE "Posting To" OF
- L3713 [conditional_branch] IF WMS THEN
- L3718 [conditional_branch] ELSE
- L3725 [conditional_branch] IF LocationWMS("From Location") AND LocationWMS("To Location") AND ("From Location"="To Location") THEN
- L3727 [conditional_branch] ELSE
- L3745 [state_transition] Status := Status::Close;
- L3749 [transaction_boundary] COMMIT;

### Codeunit 50100 / CheckingLine
Source: codeunit/Codeunit50100.txt
- L3763 [conditional_branch] IF LP2BLine.FINDSET THEN
- L3766 [conditional_branch] CASE POption OF
- L3768 [conditional_branch] IF LP2BLine.Quantity = 0 THEN
- L3769 [validation] ERROR('Quantity Item No : ' + LP2BLine."Item No." + ' must be more than 0 ...');
- L3771 [conditional_branch] IF LP2BLine."Location Code" = '' THEN
- L3772 [validation] ERROR('Location Item No : ' + LP2BLine."Item No." + ' must be fill ...');
- L3775 [conditional_branch] IF tLoc.GET(LP2BLine."Location Code") AND tLoc.Ownership THEN
- L3776 [validation] LP2BLine.TESTFIELD(Owner);
- L3781 [conditional_branch] ELSE
- L3782 [validation] ERROR('P2B Line must be fill...');

### Codeunit 50100 / PostingTransferOrderWMS
Source: codeunit/Codeunit50100.txt
- L3799 [conditional_branch] IF LTrfHeader.FIND('+') THEN
- L3811 [record_update] LTrfHeader.VALIDATE("P2B Document No.","No.");
- L3812 [record_update] LTrfHeader.VALIDATE("Posting Date","Posting Date");
- L3813 [record_insert] LTrfHeader.INSERT(TRUE);
- L3815 [record_update] LTrfHeader.VALIDATE("Transfer-from Code",LocationCode);
- L3816 [conditional_branch] IF "From Location Ownership" <> '' THEN
- L3817 [record_update] LTrfHeader.VALIDATE("From Location Ownership","From Location Ownership");
- L3818 [record_update] LTrfHeader.VALIDATE("Transfer-to Code",InvtSetup."P2B Location Code");
- L3819 [record_update] LTrfHeader.VALIDATE("In-Transit Code",'TRANSIT');
- L3820 [record_update] LTrfHeader.VALIDATE("Shortcut Dimension 1 Code","Department Code");
- L3821 [record_update] LTrfHeader.VALIDATE("Shortcut Dimension 2 Code","Area Code");
- L3824 [record_update] LTrfHeader.VALIDATE("Transfer-to Name", "Ship-to Name");
- L3825 [record_update] LTrfHeader.VALIDATE("Transfer-to Name 2", "Ship-to Name 2");
- L3826 [record_update] LTrfHeader.VALIDATE("Transfer-to Address", "Ship-to Address 1");
- L3827 [record_update] LTrfHeader.VALIDATE("Transfer-to Address 2", "Ship-to Address 2");
- L3828 [record_update] LTrfHeader.VALIDATE("Transfer-to Address 3", "Ship-to Address 3");
- L3829 [record_update] LTrfHeader.VALIDATE("Transfer-to City", "Ship-to City");
- L3830 [record_update] LTrfHeader.VALIDATE("Transfer-to Post Code", "Ship-to Post Code");
- L3834 [record_update] LTrfHeader.VALIDATE("Tipe Franco","Tipe Franco");
- L3837 [record_update] LTrfHeader.VALIDATE("Flag Interdivision", "Flag Interdivision");
- L3838 [record_update] LTrfHeader.VALIDATE("No. PO Interdivision", "No. PO Interdivision");
- L3842 [record_update] LTrfHeader.VALIDATE("Dept/Div Beban Ongkir","Dept/Div Beban Ongkir");
- L3845 [record_update] LTrfHeader.VALIDATE("Transfer to Item Journal",TRUE);
- L3846 [record_update] LTrfHeader.VALIDATE("Journal Template Name",Rec."Journal Template Name");
- L3847 [record_update] LTrfHeader.VALIDATE("Journal Batch Name",Rec."Journal Batch Name");
- L3848 [record_update] LTrfHeader.VALIDATE("Gen. Bus. Posting Group",Rec."Gen. Bus. Posting Group");
- L3853 [transaction_boundary] COMMIT;
- L3857 [conditional_branch] IF LP2BLine.FIND('-') THEN
- L3861 [record_update] LTrfLine.VALIDATE("Document No.",LTrfHeader."No.");
- L3862 [record_update] LTrfLine.VALIDATE("Line No.",LVi_LineNo);
- L3863 [record_update] LTrfLine.VALIDATE("Item No.",LP2BLine."Item No.");
- L3866 [record_update] LTrfLine.VALIDATE("Transfer-from Code",LocationCode);
- L3867 [record_update] LTrfLine.VALIDATE("Transfer-to Code",InvtSetup."P2B Location Code");
- L3868 [conditional_branch] IF LP2BLine.Owner <> '' THEN
- L3869 [record_update] LTrfLine.VALIDATE(Owner,LP2BLine.Owner)
- L3870 [conditional_branch] ELSE IF LTrfHeader."From Location Ownership" <> '' THEN
- L3871 [record_update] LTrfLine.VALIDATE(Owner,LTrfHeader."From Location Ownership");
- L3872 [record_update] LTrfLine.VALIDATE(Description,LP2BLine.Description);
- L3873 [record_update] LTrfLine.VALIDATE(Quantity,LP2BLine.Quantity);
- L3880 [conditional_branch] IF LTrfLine2.FINDSET (TRUE, TRUE) THEN
- L3894 [conditional_branch] IF LTrfLine2.FIND('-') THEN
- L3900 [conditional_branch] IF DocDim.FINDFIRST THEN

### Codeunit 50100 / PostingItemJournal
Source: codeunit/Codeunit50100.txt
- L3932 [conditional_branch] IF LOldItemJnlLine.COUNT<>0 THEN
- L3934 [transaction_boundary] COMMIT;
- L3942 [conditional_branch] IF LOldItemJnlLine.FIND('-') THEN
- L3946 [conditional_branch] IF LP2BLine.FIND('-') THEN
- L3948 [conditional_branch] IF LP2BLine.Status = LP2BLine.Status::Close THEN
- L3949 [validation] ERROR('%1 belum terposting..',LOldItemJnlLine."Document No.")
- L3950 [conditional_branch] ELSE IF LP2BLine.Status=LP2BLine.Status::Release THEN
- L3951 [validation] ERROR('%1 gagal Posting, Item Journal No. %2 harap dihapus terlebih dahulu..',
- L3953 [conditional_branch] ELSE
- L3954 [validation] ERROR('Hubungi MIS untuk pengecekan Error 1...');
- L3962 [conditional_branch] IF LOldItemJnlLine.FINDLAST THEN
- L3966 [conditional_branch] IF LP2BLine.FIND('-') THEN
- L3971 [record_update] LItemJnlLine.VALIDATE("P2B Document No.","No.");
- L3973 [conditional_branch] IF LItemJnlLine."Document No." = '' THEN
- L3980 [record_update] LItemJnlLine.VALIDATE("Line No.",LVi_MaxLine);
- L3981 [record_update] LItemJnlLine.VALIDATE("Entry Type",LItemJnlLine."Entry Type"::"Negative Adjmt.");
- L3982 [record_update] LItemJnlLine.VALIDATE("Gen. Bus. Posting Group","Gen. Bus. Posting Group");
- L3983 [record_update] LItemJnlLine.VALIDATE("Item No.",LP2BLine."Item No.");
- L3984 [record_update] LItemJnlLine.VALIDATE("Unit of Measure Code",LP2BLine."Unit of Measure");
- L3985 [record_update] LItemJnlLine.VALIDATE("Location Code",LP2BLine."Location Code");
- L3987 [record_update, conditional_branch] IF LP2BLine.Owner<>'' THEN LItemJnlLine.VALIDATE(Owner, LP2BLine.Owner);
- L3990 [record_update] LItemJnlLine.VALIDATE(Quantity,LP2BLine.Quantity);
- L3992 [record_update] LItemJnlLine.VALIDATE("Salespers./Purch. Code","Salesperson Code");
- L3993 [record_update] LItemJnlLine.VALIDATE("Shortcut Dimension 1 Code","Department Code");
- L3994 [record_update] LItemJnlLine.VALIDATE("Shortcut Dimension 2 Code","Area Code");
- L3997 [record_update] LItemJnlLine.VALIDATE("Flag Interdivision", "Flag Interdivision");
- L3998 [record_update] LItemJnlLine.VALIDATE("No. PO Interdivision", "No. PO Interdivision");
- L4009 [transaction_boundary] COMMIT;
- L4018 [conditional_branch] IF LItemJnlLine."Salespers./Purch. Code" <> '' THEN
- L4027 [conditional_branch] IF LItemJnlLine."Salespers./Purch. Code" <> '' THEN BEGIN
- L4028 [conditional_branch] IF Rec_DfltDim.GET(13,LItemJnlLine."Salespers./Purch. Code",'SLSPERSON') THEN
- L4042 [conditional_branch] IF FromCommentLineJnl.FINDFIRST THEN

### Codeunit 50100 / LocationWMS
Source: codeunit/Codeunit50100.txt
- L4085 [conditional_branch] IF LLocation.FINDFIRST THEN
- L4087 [conditional_branch] IF LLocation.Ownership THEN
- L4089 [conditional_branch] ELSE
- L4092 [conditional_branch] ELSE
- L4093 [validation] ERROR('Location Code %1 not Found...',LocationCode);

### Codeunit 50100 / PostingOwnerTransfer
Source: codeunit/Codeunit50100.txt
- L4112 [conditional_branch] IF LOldOwnTransfer.COUNT<>0 THEN
- L4114 [transaction_boundary] COMMIT;
- L4116 [conditional_branch] IF "Warehouse Code"='CKG' THEN OwnJnlBatchName:='TR-OWNC' ELSE OwnJnlBatchName:='TR-OWN';
- L4121 [conditional_branch] IF LOldOwnTransfer.FIND('-') THEN
- L4125 [conditional_branch] IF LP2BLine.FIND('-') THEN
- L4127 [conditional_branch] IF LP2BLine.Status=LP2BLine.Status::Close THEN
- L4128 [validation] ERROR('%1 belum terposting..',LOldOwnTransfer."Document No.")
- L4129 [conditional_branch] ELSE IF LP2BLine.Status=LP2BLine.Status::Release THEN
- L4130 [validation] ERROR('%1 gagal Posting, Item Journal No. %2 harap dihapus terlebih dahulu..',
- L4132 [conditional_branch] ELSE
- L4133 [validation] ERROR('Hubungi MIS untuk pengecekan Error 2...');
- L4140 [conditional_branch] IF LP2BLine.FIND('-') THEN
- L4144 [conditional_branch] IF LOldOwnTransfer.FINDLAST THEN
- L4147 [record_update] LOwnTransfer.VALIDATE("P2B Document No.","No.");
- L4148 [record_update] LOwnTransfer.VALIDATE("Journal Batch Name",OwnJnlBatchName);
- L4153 [conditional_branch] IF LOwnTransfer."Journal Batch Name" = '' THEN
- L4155 [conditional_branch] ELSE
- L4159 [conditional_branch] IF tOT.FIND('-') THEN
- L4161 [conditional_branch] ELSE
- L4163 [conditional_branch] IF tOJB."No. Series" <> '' THEN
- L4175 [conditional_branch] IF LOwnTransfer."Document No." = '' THEN
- L4181 [record_update] LOwnTransfer.VALIDATE("Line No.",LVi_MaxLine);
- L4182 [record_update] LOwnTransfer.VALIDATE("Item No.",LP2BLine."Item No.");
- L4183 [record_update] LOwnTransfer.VALIDATE("Unit of Measure Code",LP2BLine."Unit of Measure");
- L4184 [record_update] LOwnTransfer.VALIDATE("Location Code","From Location");
- L4186 [record_update] LOwnTransfer.VALIDATE("Transfer-from Owner","From Location Ownership");
- L4187 [record_update] LOwnTransfer.VALIDATE(Quantity,LP2BLine.Quantity);
- L4192 [conditional_branch] IF LOldOwnTransfer.FINDLAST THEN
- L4196 [record_update] LOwnTransfer.VALIDATE("P2B Document No.","No.");
- L4197 [record_update] LOwnTransfer.VALIDATE("Journal Batch Name",OwnJnlBatchName);
- L4199 [conditional_branch] IF LOwnTransfer."Document No." = '' THEN
- L4205 [record_update] LOwnTransfer.VALIDATE("Line No.",LVi_MaxLine);
- L4206 [record_update] LOwnTransfer.VALIDATE("Item No.",LP2BLine."Item No.");
- L4207 [record_update] LOwnTransfer.VALIDATE("Unit of Measure Code",LP2BLine."Unit of Measure");
- L4208 [record_update] LOwnTransfer.VALIDATE("Location Code","To Location");
- L4210 [record_update] LOwnTransfer.VALIDATE("Transfer-to Owner", "To Location Ownership");
- L4211 [record_update] LOwnTransfer.VALIDATE(Quantity,LP2BLine.Quantity);
- L4218 [transaction_boundary] COMMIT;

### Codeunit 50100 / PostingTransferOrder
Source: codeunit/Codeunit50100.txt
- L4243 [conditional_branch] IF LTrfHeader.FIND('+') THEN
- L4256 [record_update] LTrfHeader.VALIDATE("P2B Document No.","No.");
- L4257 [record_update] LTrfHeader.VALIDATE("Posting Date",TODAY);
- L4260 [record_update] LTrfHeader.VALIDATE("Salesperson Code","Salesperson Code");
- L4264 [record_insert] LTrfHeader.INSERT(TRUE);
- L4265 [record_update] LTrfHeader.VALIDATE("Transfer-from Code","From Location");
- L4266 [record_update] LTrfHeader.VALIDATE("Transfer-to Code","To Location");
- L4268 [record_update] LTrfHeader.VALIDATE("From Location Ownership","From Location Ownership");
- L4269 [record_update] LTrfHeader.VALIDATE("To Location Ownership","To Location Ownership");
- L4272 [record_update] LTrfHeader.VALIDATE("Salesperson Code", "Salesperson Code");
- L4275 [record_update] LTrfHeader.VALIDATE("Tipe Franco","Tipe Franco");
- L4278 [record_update] LTrfHeader.VALIDATE("Transfer-to Name", "Ship-to Name");
- L4279 [record_update] LTrfHeader.VALIDATE("Transfer-to Name 2", "Ship-to Name 2");
- L4280 [record_update] LTrfHeader.VALIDATE("Transfer-to Address", "Ship-to Address 1");
- L4281 [record_update] LTrfHeader.VALIDATE("Transfer-to Address 2", "Ship-to Address 2");
- L4282 [record_update] LTrfHeader.VALIDATE("Transfer-to Address 3", "Ship-to Address 3");
- L4283 [record_update] LTrfHeader.VALIDATE("Transfer-to City", "Ship-to City");
- L4286 [record_update] LTrfHeader.VALIDATE("Dept/Div Beban Ongkir","Dept/Div Beban Ongkir");
- L4287 [record_update] LTrfHeader.VALIDATE("Transfer-to Post Code", "Ship-to Post Code");
- L4290 [record_update] LTrfHeader.VALIDATE("Flag Interdivision", "Flag Interdivision");
- L4291 [record_update] LTrfHeader.VALIDATE("No. PO Interdivision", "No. PO Interdivision");
- L4294 [record_update] LTrfHeader.VALIDATE("In-Transit Code","Transit Location");
- L4295 [record_update] LTrfHeader.VALIDATE("Shortcut Dimension 1 Code","Department Code");
- L4296 [record_update] LTrfHeader.VALIDATE("Shortcut Dimension 2 Code","Area Code");
- L4301 [transaction_boundary] COMMIT;
- L4305 [conditional_branch] IF LP2BLine.FIND('-') THEN
- L4309 [record_update] LTrfLine.VALIDATE("Document No.",LTrfHeader."No.");
- L4310 [record_update] LTrfLine.VALIDATE("Line No.",LVi_LineNo);
- L4311 [record_update] LTrfLine.VALIDATE("Item No.",LP2BLine."Item No.");
- L4312 [record_update] LTrfLine.VALIDATE(Description,LP2BLine.Description);
- L4315 [record_update] LTrfLine.VALIDATE("Transfer-from Code","From Location");
- L4316 [record_update] LTrfLine.VALIDATE("Transfer-to Code","To Location");
- L4317 [record_update] LTrfLine.VALIDATE("From Location Ownership","From Location Ownership");
- L4318 [record_update] LTrfLine.VALIDATE("To Location Ownership","To Location Ownership");
- L4319 [conditional_branch] IF LP2BLine.Owner <> '' THEN
- L4320 [record_update] LTrfLine.VALIDATE(Owner,LP2BLine.Owner);
- L4321 [record_update] LTrfLine.VALIDATE(Quantity,LP2BLine.Quantity);
- L4329 [conditional_branch] IF LTrfLine2.FINDSET (TRUE, TRUE) THEN
- L4342 [conditional_branch] IF LTrfLine2.FINDFIRST THEN
- L4348 [conditional_branch] IF DocDim.FINDFIRST THEN

### Codeunit 50100 / PostingLoan
Source: codeunit/Codeunit50100.txt
- L4377 [conditional_branch] IF LTrfHeader.FIND('+') THEN
- L4388 [record_update] LTrfHeader.VALIDATE("P2B Document No.","No.");
- L4389 [record_update] LTrfHeader.VALIDATE("Posting Date",TODAY);
- L4390 [record_update] LTrfHeader.VALIDATE("Loan Due Date","Loan Due Date");
- L4392 [record_insert] LTrfHeader.INSERT(TRUE);
- L4393 [record_update] LTrfHeader.VALIDATE("Transfer-from Code","From Location");
- L4394 [record_update] LTrfHeader.VALIDATE("Transfer-to Code","To Location");
- L4395 [record_update] LTrfHeader.VALIDATE("From Location Ownership","From Location Ownership");
- L4396 [record_update] LTrfHeader.VALIDATE("To Location Ownership","To Location Ownership");
- L4398 [record_update] LTrfHeader.VALIDATE("In-Transit Code","Transit Location");
- L4400 [record_update] LTrfHeader.VALIDATE("Loan Type","Loan Type");
- L4401 [conditional_branch] IF "Loan-to Customer No."<> '' THEN
- L4402 [record_update] LTrfHeader.VALIDATE("Loan-to Customer No.","Loan-to Customer No.");
- L4403 [record_update] LTrfHeader.VALIDATE("Shortcut Dimension 1 Code","Department Code");
- L4404 [conditional_branch] IF "Area Code"<>'' THEN
- L4405 [record_update] LTrfHeader.VALIDATE("Shortcut Dimension 2 Code","Area Code");
- L4406 [record_update] LTrfHeader.VALIDATE("Salesperson Code","Salesperson Code");
- L4407 [conditional_branch] IF "Purchaser Code"<>'' THEN
- L4408 [record_update] LTrfHeader.VALIDATE("Purchaser Code","Purchaser Code");
- L4411 [conditional_branch] IF "Ship-to Code" <> '' THEN
- L4412 [record_update] LTrfHeader.VALIDATE("Ship-to Code","Ship-to Code");
- L4415 [record_update] LTrfHeader.VALIDATE("Transfer-to Name", "Ship-to Name");
- L4416 [record_update] LTrfHeader.VALIDATE("Transfer-to Name 2", "Ship-to Name 2");
- L4417 [record_update] LTrfHeader.VALIDATE("Transfer-to Address", "Ship-to Address 1");
- L4418 [record_update] LTrfHeader.VALIDATE("Transfer-to Address 2", "Ship-to Address 2");
- L4419 [record_update] LTrfHeader.VALIDATE("Transfer-to Address 3", "Ship-to Address 3");
- L4420 [record_update] LTrfHeader.VALIDATE("Transfer-to City", "Ship-to City");
- L4421 [record_update] LTrfHeader.VALIDATE("Transfer-to Post Code", "Ship-to Post Code");
- L4424 [record_update] LTrfHeader.VALIDATE("Tipe Franco","Tipe Franco");
- L4428 [record_update] LTrfHeader.VALIDATE("Dept/Div Beban Ongkir","Dept/Div Beban Ongkir");
- L4431 [record_update] LTrfHeader.VALIDATE("Flag Interdivision", "Flag Interdivision");
- L4432 [record_update] LTrfHeader.VALIDATE("No. PO Interdivision", "No. PO Interdivision");
- L4435 [record_update] LTrfHeader.VALIDATE("Ex Loan No.","Ex Loan No."); //BNY 25.12.09
- L4441 [transaction_boundary] COMMIT;
- L4445 [conditional_branch] IF LP2BLine.FIND('-') THEN
- L4449 [record_update] LTrfLine.VALIDATE("Document No.",LTrfHeader."No.");
- L4450 [record_update] LTrfLine.VALIDATE("Line No.",LVi_LineNo);
- L4451 [record_update] LTrfLine.VALIDATE("Item No.",LP2BLine."Item No.");
- L4452 [record_update] LTrfLine.VALIDATE(Description,LP2BLine.Description);
- L4455 [record_update] LTrfLine.VALIDATE("Transfer-from Code","From Location");
- L4456 [record_update] LTrfLine.VALIDATE("Transfer-to Code","To Location");
- L4457 [record_update] LTrfLine.VALIDATE("From Location Ownership","From Location Ownership");
- L4458 [record_update] LTrfLine.VALIDATE("To Location Ownership","To Location Ownership");
- L4459 [conditional_branch] IF LP2BLine.Owner <> '' THEN
- L4460 [record_update] LTrfLine.VALIDATE(Owner,LP2BLine.Owner);
- L4461 [record_update] LTrfLine.VALIDATE(Quantity,LP2BLine.Quantity);
- L4470 [conditional_branch] IF LTrfLine2.FINDSET (TRUE, TRUE) THEN
- L4484 [conditional_branch] IF LTrfLine2.FINDFIRST THEN
- L4490 [conditional_branch] IF DocDim.FINDFIRST THEN

### Codeunit 50100 / CopyCommentLines
Source: codeunit/Codeunit50100.txt
- L4510 [conditional_branch] CASE ToDocumentType OF
- L4512 [conditional_branch] IF CommentLine.FINDSET THEN
- L4527 [conditional_branch] IF CommentLine.FINDSET THEN

### Codeunit 50100 / AppendDimension
Source: codeunit/Codeunit50100.txt
- L4554 [conditional_branch] IF NOT JnlLineDim.FIND('-') THEN
- L4564 [conditional_branch] ELSE

### Codeunit 50100 / CancelTransaction
Source: codeunit/Codeunit50100.txt
- L4594 [conditional_branch] IF FormCommentSheet.RUNMODAL = ACTION::OK THEN BEGIN
- L4595 [conditional_branch] IF xJumlah = FormCommentSheet.GETRECORDCOUNT THEN BEGIN
- L4597 [validation] ERROR('Comment Line perlu ditambahkan sebelum Cancel... ');
- L4603 [conditional_branch] END ELSE
- L4604 [validation] ERROR('Cancel dibatalkan..');

### Codeunit 50100 / Fn_GetSvrName
Source: codeunit/Codeunit50100.txt
- L4620 [conditional_branch] IF ISSERVICETIER THEN BEGIN
- L4621 [conditional_branch] IF ISCLEAR(DomDoc) THEN
- L4634 [conditional_branch] END ELSE BEGIN
- L4655 [conditional_branch] IF Int_Dot > 1 THEN

### Codeunit 50100 / GetDeptCodeByP2BLine
Source: codeunit/Codeunit50100.txt
- L4670 [conditional_branch] IF LP2BLine.FINDFIRST THEN
- L4672 [conditional_branch] IF LItem.GET(LP2BLine."Item No.") THEN

### Codeunit 50100 / GetP2BNotificationBySubGroup
Source: codeunit/Codeunit50100.txt
- L4686 [conditional_branch] IF LRespCenter.FIND('-') THEN
- L4687 [conditional_branch] IF LRespCenter."P2B Notification by Prod. Grp" THEN
- L4689 [conditional_branch] ELSE

### Codeunit 50100 / GetUserIDByLevelP2BRespCenter
Source: codeunit/Codeunit50100.txt
- L4701 [conditional_branch] IF LUserSetup.FIND('-') THEN

### Codeunit 50100 / HasStepSubstitution
Source: codeunit/Codeunit50100.txt
- L4711 [conditional_branch] IF STRPOS(PStep,' ') > 0 THEN
- L4715 [conditional_branch] IF StepSubstitution[LVi_Counter] <> '' THEN
- L4719 [conditional_branch] IF PStep = LStepSubstitution THEN

### Codeunit 50100 / IsMoreThanOneSubGroup
Source: codeunit/Codeunit50100.txt
- L4741 [conditional_branch] IF LP2BLine.FIND('-') THEN
- L4746 [conditional_branch] IF LSubGroup <> LP2BLine."User ID Responsibility" THEN

### Codeunit 50100 / IsMoreThanOneSubDept
Source: codeunit/Codeunit50100.txt
- L4765 [conditional_branch] IF LP2BLine.FIND('-') THEN
- L4770 [conditional_branch] IF LSubDept <> LP2BLine."Sub Dept" THEN
- L4779 [conditional_branch] IF OneSubDept THEN SubDept:=LSubDept
- L4780 [conditional_branch] ELSE SubDept:= '';

### Codeunit 50100 / IsSubGroupLevel
Source: codeunit/Codeunit50100.txt
- L4788 [conditional_branch] IF PLevel = SubGroupLevel[LVi_Counter] THEN

### Codeunit 50100 / GetUserP2BSupervisor
Source: codeunit/Codeunit50100.txt
- L4800 [conditional_branch] IF LUserSetup.FIND('-') THEN

### Codeunit 50100 / GetDeptCodeByP2BNo
Source: codeunit/Codeunit50100.txt
- L4810 [conditional_branch] IF LP2BHeader.FIND('-') THEN

### Codeunit 50100 / GetP2BSupervisorGlobal
Source: codeunit/Codeunit50100.txt
- L4822 [conditional_branch] IF LRespCenter.FIND('-') THEN BEGIN
- L4825 [conditional_branch] IF LRespCenter."P2B Global Supervisor" <> '' THEN BEGIN
- L4828 [conditional_branch] IF LUserSetup.FIND('-') THEN

### Codeunit 50100 / Fn_CheckP2BNotifByProdGrp
Source: codeunit/Codeunit50100.txt
- L4845 [conditional_branch] IF Rec_P2BSetup.FINDFIRST THEN BEGIN
- L4846 [conditional_branch] IF Rec_P2BSetup."P2B Notification by Prod. Grp" THEN
- L4848 [conditional_branch] ELSE
- L4850 [conditional_branch] END ELSE

### Codeunit 50100 / Fn_GetP2BMexApprovalFilter
Source: codeunit/Codeunit50100.txt
- L4863 [conditional_branch] IF Rec_P2BMEXApprovalSetup.FINDSET THEN
- L4866 [conditional_branch] IF (Rec_P2BMEXApprovalSetup.Approval <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup.Approval)<>0) THEN BEGIN
- L4867 [conditional_branch] IF Cod_P2BUserLvList = '' THEN
- L4869 [conditional_branch] ELSE
- L4874 [conditional_branch] IF (Rec_P2BMEXApprovalSetup."Approval 2" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup."Approval 2")<>0) THEN BEGIN
- L4875 [conditional_branch] IF Cod_P2BUserLvList = '' THEN
- L4877 [conditional_branch] ELSE
- L4882 [conditional_branch] IF (Rec_P2BMEXApprovalSetup."Approval 3" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup."Approval 3")<>0) THEN BEGIN
- L4883 [conditional_branch] IF Cod_P2BUserLvList = '' THEN
- L4885 [conditional_branch] ELSE
- L4890 [conditional_branch] IF (Rec_P2BMEXApprovalSetup."Approval 4" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup."Approval 4")<>0) THEN BEGIN
- L4891 [conditional_branch] IF Cod_P2BUserLvList = '' THEN
- L4893 [conditional_branch] ELSE
- L4898 [conditional_branch] IF (Rec_P2BMEXApprovalSetup."Approval 5" <> '') AND (STRPOS(Cod_P2BUserLvList, Rec_P2BMEXApprovalSetup."Approval 5")<>0) THEN BEGIN
- L4899 [conditional_branch] IF Cod_P2BUserLvList = '' THEN
- L4901 [conditional_branch] ELSE

### Codeunit 50100 / GetHistoryRecordByUserID
Source: codeunit/Codeunit50100.txt
- L4921 [conditional_branch] IF LP2BHeader.FINDSET THEN
- L4926 [conditional_branch] IF (LP2BHeader.Requester=RespCenter)OR(RespCenter IN ['SALES ADM','']) OR (UPPERCASE(USERID) IN ['FDH','AQ','AD','SSN']) THEN
- L4928 [conditional_branch] ELSE
- L4934 [conditional_branch] IF LP2BLog.FIND('-') THEN
- L4938 [conditional_branch] IF (LP2BHeader."Salesperson Code"=USERID) THEN
- L4941 [conditional_branch] IF AppendData THEN

### Codeunit 50100 / CheckDeptMAS
Source: codeunit/Codeunit50100.txt
- L4964 [conditional_branch] IF (p2bh."Department Code" = '') THEN
- L4965 [validation] ERROR('Dept. Code masih kosong');
- L4974 [conditional_branch] IF p2b_header.COUNT > 0 THEN
- L4975 [validation] ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');

### Codeunit 50051 / BatchSelection
Source: codeunit/Codeunit50051.txt
- L45 [conditional_branch] IF (Rec_US."Journal Template Filter" <> Rec_US."Journal Template Filter"::" ") THEN
- L52 [conditional_branch] IF Rec_OJB.FINDFIRST THEN
- L54 [conditional_branch] ELSE

### Codeunit 50051 / PostingOwnershipTransfer
Source: codeunit/Codeunit50051.txt
- L69 [conditional_branch] IF NOT CekPostOwnTransfer(Rec_OwnershipTransfer) THEN  //SH1
- L72 [validation, conditional_branch] IF NOT DIALOG.CONFIRM(Text50000, TRUE) THEN
- L79 [conditional_branch] IF Rec_OLE.FINDLAST THEN
- L81 [conditional_branch] ELSE
- L88 [conditional_branch] IF Quantity <> 0 THEN
- L91 [conditional_branch] IF (Txt_DocNo <> "Document No.") THEN
- L94 [conditional_branch] IF (Rec_OJB."No. Series" <> '') THEN
- L95 [validation] TESTFIELD("Document No.", CU_NSM.GetNextNo(Rec_OJB."No. Series",0D,FALSE));
- L98 [conditional_branch] IF "Transfer-from Owner" <> '' THEN BEGIN
- L107 [state_transition] Rec_OLE.Quantity := -"Quantity (Base)";
- L117 [conditional_branch] END ELSE BEGIN
- L126 [state_transition] Rec_OLE.Quantity := "Quantity (Base)";
- L137 [conditional_branch] IF (Rec_OJB."No. Series" <> '') THEN

### Codeunit 50051 / CekPostOwnTransfer
Source: codeunit/Codeunit50051.txt
- L160 [validation] TESTFIELD("Item No.");
- L161 [validation] TESTFIELD("Posting Date");
- L162 [validation] TESTFIELD("Document No.");
- L164 [validation] TESTFIELD("Location Code");
- L167 [conditional_branch] IF Rec_Location.Ownership THEN
- L168 [validation] Rec_Location.TESTFIELD(Ownership,TRUE);
- L170 [validation] TESTFIELD(Quantity);
- L172 [validation] TESTFIELD(Owner);
- L175 [conditional_branch] IF ("Transfer-from Owner" <> '') AND ("Transfer-to Owner" <> '') THEN
- L176 [validation] ERROR('Transfer-from Owner dan Transfer-to Owner hanya boleh diisi salah satu.');
- L179 [conditional_branch] IF "P2B Document No." <> '' THEN BEGIN
- L183 [conditional_branch] IF Rec_OLE.FINDFIRST THEN
- L184 [validation] ERROR('Ownership Ledger Entry dengan No. P2B %1 sudah pernah diposting.', "P2B Document No.");
- L190 [conditional_branch] IF "Transfer-from Owner" <> '' THEN
- L192 [conditional_branch] ELSE IF "Transfer-to Owner" <> '' THEN
- L203 [conditional_branch] IF Rec_OwnershipTrans.FINDSET THEN
- L210 [conditional_branch] IF Rec_OwnershipTrans.FINDSET THEN
- L215 [conditional_branch] IF Dec_QtyFrom <> Dec_QtyTo THEN
- L216 [validation] ERROR('Quantity must be Balance for Item %1 Doc No. %2 Posting Date %3',Rec_OwnershipTrans."Item No.",

### Codeunit 50051 / ValidateOwnerField
Source: codeunit/Codeunit50051.txt
- L230 [conditional_branch] IF pLocationCode = '' THEN
- L231 [validation] ERROR('Location Code cannot be blank');
- L234 [validation] tLoc.TESTFIELD(Ownership,TRUE);

### Codeunit 50051 / TempUpdateItemTracking
Source: codeunit/Codeunit50051.txt
- L254 [conditional_branch] IF tWRL.FIND('-') THEN
- L256 [conditional_branch] IF (tWRL."Source Type" = 37) THEN //SALES LINE - RETURN RECEIPT
- L262 [conditional_branch] IF tSL.FIND('-') THEN
- L264 [conditional_branch] IF (tSL."Appl.-from Item Entry" <> 0) THEN
- L267 [conditional_branch] IF (tItem."Item Tracking Code" <> '') THEN
- L271 [conditional_branch] IF tILE.FIND('-') THEN
- L273 [conditional_branch] IF (tILE."Lot No." = '') AND (tILE."Expiration Date" = 0D) THEN
- L285 [conditional_branch] IF tRE.FIND('-') THEN

### Codeunit 50051 / GetLocFilterFromWhseEmployee
Source: codeunit/Codeunit50051.txt
- L313 [conditional_branch] IF WhsEmply.FINDSET(FALSE,FALSE) THEN
- L315 [conditional_branch] IF WhsEmply."Location Code" <> '' THEN
- L317 [conditional_branch] IF tempInteger > 0 THEN tempText += '|';

### Codeunit 50051 / CekQuantity
Source: codeunit/Codeunit50051.txt
- L372 [conditional_branch] IF tLocation.GET(pLocationCode) THEN; //T30.03
- L379 [validation] ERROR('Owner cannot be blank');
- L381 [conditional_branch] IF NOT IsLocOwnership THEN
- L400 [conditional_branch] ELSE
- L407 [conditional_branch] IF NOT SkipBlankOwner THEN
- L425 [conditional_branch] IF (pTransType = 1) THEN
- L431 [conditional_branch] IF (pTransType = 2) THEN
- L440 [conditional_branch] IF (pTransType = 3) THEN
- L451 [conditional_branch] IF IsLocOwnership THEN
- L452 [conditional_branch] IF NOT SkipBlankOwner THEN
- L462 [conditional_branch] IF tIJL.FINDFIRST THEN
- L464 [conditional_branch] IF tIJL.CALCSUMS("Quantity (Base)") THEN
- L468 [conditional_branch] IF (pTransType = 4) THEN
- L477 [conditional_branch] IF (pTransType = 5) THEN
- L488 [conditional_branch] IF tIUoM.FINDFIRST THEN
- L490 [conditional_branch] ELSE
- L491 [validation] ERROR('Unit of Measure Code invalid ...');
- L497 [conditional_branch] IF tIUoM.FINDFIRST THEN
- L499 [conditional_branch] ELSE
- L500 [validation] ERROR('Unit of Measure Code invalid ...');
- L506 [conditional_branch] IF (pTransType = 6) THEN
- L517 [conditional_branch] IF ((Q_Base - Q_xBase) <= 0) THEN
- L530 [conditional_branch] ELSE
- L543 [conditional_branch] ELSE
- L568 [conditional_branch] IF (tItem."Allow Negative Availability") AND (pTransType = 1) THEN BEGIN
- L580 [conditional_branch] IF vQtyAvailable >= 0 THEN
- L582 [conditional_branch] ELSE

### Codeunit 50051 / LookUpOwnerGlobal
Source: codeunit/Codeunit50051.txt
- L599 [conditional_branch] IF PAGE.RUNMODAL(0,tDV) = ACTION::LookupOK THEN

### Codeunit 50051 / ValidateOwnerTransferField
Source: codeunit/Codeunit50051.txt
- L612 [conditional_branch] IF NOT (tLoc[1].Ownership OR tLoc[2].Ownership) THEN
- L613 [validation] ERROR(FORMAT(TxtErr001),pFromLocation, pToLocation);

### Codeunit 50051 / AddWmsLog
Source: codeunit/Codeunit50051.txt
- L630 [conditional_branch] IF AllPurpTbl.FINDLAST THEN

### Codeunit 50051 / EncodeCode39
Source: codeunit/Codeunit50051.txt
- L670 [conditional_branch] IF NOT (pintSize IN [1,2,3,4,5]) THEN
- L671 [validation] ERROR(txcErrorSize);
- L676 [conditional_branch] IF pblnCheckDigit THEN BEGIN

### Codeunit 50051 / CreateBMPHeader
Source: codeunit/Codeunit50051.txt
- L745 [conditional_branch] IF pblnVertical THEN BEGIN
- L748 [conditional_branch] END ELSE BEGIN

### Codeunit 50051 / CreateBarcodeDetail
Source: codeunit/Codeunit50051.txt
- L782 [conditional_branch] IF pblnVertical THEN BEGIN
- L788 [conditional_branch] IF ltxtByte = '1' THEN
- L790 [conditional_branch] ELSE
- L804 [conditional_branch] END ELSE BEGIN
- L809 [conditional_branch] IF ltxtByte = '1' THEN
- L811 [conditional_branch] ELSE

### Codeunit 50051 / NewCekQuantity
Source: codeunit/Codeunit50051.txt
- L1284 [validation] ERROR('Owner cannot be blank');
- L1286 [conditional_branch] IF NOT IsLocOwnership THEN
- L1305 [conditional_branch] ELSE
- L1312 [conditional_branch] IF NOT SkipBlankOwner THEN
- L1347 [conditional_branch] IF IsLocOwnership THEN
- L1348 [conditional_branch] IF NOT SkipBlankOwner THEN
- L1356 [conditional_branch] IF tIJL.FIND('-') THEN
- L1358 [conditional_branch] IF tIJL.CALCSUMS("Quantity (Base)") THEN
- L1369 [conditional_branch] IF tIUoM.FIND('-') THEN
- L1371 [conditional_branch] ELSE
- L1372 [validation] ERROR('Unit of Measure Code invalid ...');
- L1378 [conditional_branch] IF tIUoM.FIND('-') THEN
- L1380 [conditional_branch] ELSE
- L1381 [validation] ERROR('Unit of Measure Code invalid ...');
- L1387 [conditional_branch] IF (pxLocationCode=pLocationCode) AND (pxOwner=pOwner) THEN
- L1389 [conditional_branch] ELSE
- L1395 [conditional_branch] IF ((pxLocationCode=pLocationCode) AND (pxOwner=pOwner)) THEN
- L1397 [conditional_branch] IF ((Q_Base - Q_xBase) <= 0) THEN
- L1399 [conditional_branch] ELSE
- L1414 [conditional_branch] ELSE
- L1430 [conditional_branch] ELSE

### Codeunit 50051 / CheckName
Source: codeunit/Codeunit50051.txt
- L1461 [conditional_branch] IF (Rec_UserSetup."Journal Template Filter" <> Rec_UserSetup."Journal Template Filter"::" ") THEN

### Codeunit 50051 / SetName
Source: codeunit/Codeunit50051.txt
- L1473 [conditional_branch] IF tOwnTransfer.FINDFIRST THEN;

### Page 50062 / NewOnFormLoad
Source: page/Page50062.txt
- L450 [conditional_branch] IF PermissionApprove THEN

### Page 50062 / GetPermissionPosting
Source: page/Page50062.txt
- L473 [conditional_branch] IF UserSetup.FINDFIRST THEN

### Page 50062 / GetPermissionApprove
Source: page/Page50062.txt
- L481 [conditional_branch] IF UserSetup.FINDFIRST THEN

### Page 50062 / GetPermissionSkipApprove
Source: page/Page50062.txt
- L489 [conditional_branch] IF UserSetup.FINDFIRST THEN

## Semantic evidence summary (static observations, not execution order)
### Conditional Branch (780)
- page/Page50062.txt:27 IF Rec.COUNT = 0 THEN
- page/Page50062.txt:39 IF PermissionPosting THEN
- page/Page50062.txt:94 IF P2BLine.FINDFIRST THEN
- page/Page50062.txt:97 IF P2BHeader.GET("No.") THEN
- page/Page50062.txt:99 IF ((PermissionPosting) AND (P2BHeader.Status = P2BHeader.Status::Approve)) = FALSE THEN
- page/Page50062.txt:102 IF P2BHeader.Status = P2BHeader.Status::Approve THEN
- page/Page50062.txt:117 IF NOT CONFIRM('This process will cancel the transaction, continue?') THEN
- page/Page50062.txt:120 IF P2BHeader.GET("No.") THEN
- page/Page50062.txt:122 IF ((PermissionPosting) AND (P2BHeader.Status = P2BHeader.Status::Cancel)) = FALSE THEN
- page/Page50062.txt:151 IF P2BLine.FINDFIRST THEN
- page/Page50062.txt:157 IF P2BLine.FINDFIRST THEN
- page/Page50062.txt:159 IF Item.GET(P2BLine."Item No.") THEN
- page/Page50062.txt:160 IF Item.Blocked THEN
- page/Page50062.txt:165 IF P2BHeader.GET("No.") THEN
- page/Page50062.txt:176 IF NOT CONFIRM('This process will cancel the transaction, continue?') THEN
- page/Page50062.txt:179 IF P2BHeader.GET("No.") THEN
- page/Page50062.txt:181 IF ((PermissionPosting) AND (P2BHeader.Status = P2BHeader.Status::Cancel)) = FALSE THEN
- page/Page50062.txt:258 IF gBol_Filter THEN
- page/Page50062.txt:260 ELSE
- page/Page50062.txt:263 IF NOT FIND('-') THEN
- codeunit/Codeunit50100.txt:20 IF (STRPOS(StrGetServerName,'dtsnavision5')=0)AND(SMTPMailSetup."SMTP Server"='Venus') THEN
- codeunit/Codeunit50100.txt:162 IF RespCenterHasNoLocation[LVi_Counter] <> '' THEN
- codeunit/Codeunit50100.txt:166 IF (PRespCenter = LRespCode) AND (LVariantCode = PVariant) THEN
- codeunit/Codeunit50100.txt:175 IF PRangeLocationCode = '' THEN
- codeunit/Codeunit50100.txt:178 ELSE
- Further observations appear in source-level reconstruction above.
### Record Insert (3)
- codeunit/Codeunit50100.txt:3813 LTrfHeader.INSERT(TRUE);
- codeunit/Codeunit50100.txt:4264 LTrfHeader.INSERT(TRUE);
- codeunit/Codeunit50100.txt:4392 LTrfHeader.INSERT(TRUE);
### Record Update (132)
- codeunit/Codeunit50100.txt:1345 LP2BLine.MODIFYALL(Status,Opt_Status);
- codeunit/Codeunit50100.txt:3811 LTrfHeader.VALIDATE("P2B Document No.","No.");
- codeunit/Codeunit50100.txt:3812 LTrfHeader.VALIDATE("Posting Date","Posting Date");
- codeunit/Codeunit50100.txt:3815 LTrfHeader.VALIDATE("Transfer-from Code",LocationCode);
- codeunit/Codeunit50100.txt:3817 LTrfHeader.VALIDATE("From Location Ownership","From Location Ownership");
- codeunit/Codeunit50100.txt:3818 LTrfHeader.VALIDATE("Transfer-to Code",InvtSetup."P2B Location Code");
- codeunit/Codeunit50100.txt:3819 LTrfHeader.VALIDATE("In-Transit Code",'TRANSIT');
- codeunit/Codeunit50100.txt:3820 LTrfHeader.VALIDATE("Shortcut Dimension 1 Code","Department Code");
- codeunit/Codeunit50100.txt:3821 LTrfHeader.VALIDATE("Shortcut Dimension 2 Code","Area Code");
- codeunit/Codeunit50100.txt:3824 LTrfHeader.VALIDATE("Transfer-to Name", "Ship-to Name");
- codeunit/Codeunit50100.txt:3825 LTrfHeader.VALIDATE("Transfer-to Name 2", "Ship-to Name 2");
- codeunit/Codeunit50100.txt:3826 LTrfHeader.VALIDATE("Transfer-to Address", "Ship-to Address 1");
- codeunit/Codeunit50100.txt:3827 LTrfHeader.VALIDATE("Transfer-to Address 2", "Ship-to Address 2");
- codeunit/Codeunit50100.txt:3828 LTrfHeader.VALIDATE("Transfer-to Address 3", "Ship-to Address 3");
- codeunit/Codeunit50100.txt:3829 LTrfHeader.VALIDATE("Transfer-to City", "Ship-to City");
- codeunit/Codeunit50100.txt:3830 LTrfHeader.VALIDATE("Transfer-to Post Code", "Ship-to Post Code");
- codeunit/Codeunit50100.txt:3834 LTrfHeader.VALIDATE("Tipe Franco","Tipe Franco");
- codeunit/Codeunit50100.txt:3837 LTrfHeader.VALIDATE("Flag Interdivision", "Flag Interdivision");
- codeunit/Codeunit50100.txt:3838 LTrfHeader.VALIDATE("No. PO Interdivision", "No. PO Interdivision");
- codeunit/Codeunit50100.txt:3842 LTrfHeader.VALIDATE("Dept/Div Beban Ongkir","Dept/Div Beban Ongkir");
- codeunit/Codeunit50100.txt:3845 LTrfHeader.VALIDATE("Transfer to Item Journal",TRUE);
- codeunit/Codeunit50100.txt:3846 LTrfHeader.VALIDATE("Journal Template Name",Rec."Journal Template Name");
- codeunit/Codeunit50100.txt:3847 LTrfHeader.VALIDATE("Journal Batch Name",Rec."Journal Batch Name");
- codeunit/Codeunit50100.txt:3848 LTrfHeader.VALIDATE("Gen. Bus. Posting Group",Rec."Gen. Bus. Posting Group");
- codeunit/Codeunit50100.txt:3861 LTrfLine.VALIDATE("Document No.",LTrfHeader."No.");
- Further observations appear in source-level reconstruction above.
### State Transition (13)
- page/Page50062.txt:104 Status := P2BHeader.Status::Approve;
- codeunit/Codeunit50100.txt:542 LP2BLog.Status := Status;
- codeunit/Codeunit50100.txt:565 LP2BLog.Status := Status;
- codeunit/Codeunit50100.txt:1044 Status := Status::Approve;
- codeunit/Codeunit50100.txt:2951 LP2BLog.Status := PStatus;
- codeunit/Codeunit50100.txt:2986 LP2BLog.Status := PStatus;
- codeunit/Codeunit50100.txt:3017 LP2BLog.Status := PStatus;
- codeunit/Codeunit50100.txt:3024 LP2BLog.Quantity := PQuantity;
- codeunit/Codeunit50100.txt:3356 Status := Status::Release;
- codeunit/Codeunit50100.txt:3389 Status := Status::Cancel;
- codeunit/Codeunit50100.txt:3745 Status := Status::Close;
- codeunit/Codeunit50051.txt:107 Rec_OLE.Quantity := -"Quantity (Base)";
- codeunit/Codeunit50051.txt:126 Rec_OLE.Quantity := "Quantity (Base)";
### Transaction Boundary (8)
- codeunit/Codeunit50100.txt:3749 COMMIT;
- codeunit/Codeunit50100.txt:3853 COMMIT;
- codeunit/Codeunit50100.txt:3934 COMMIT;
- codeunit/Codeunit50100.txt:4009 COMMIT;
- codeunit/Codeunit50100.txt:4114 COMMIT;
- codeunit/Codeunit50100.txt:4218 COMMIT;
- codeunit/Codeunit50100.txt:4301 COMMIT;
- codeunit/Codeunit50100.txt:4441 COMMIT;
### Validation (130)
- page/Page50062.txt:95 ERROR('Please insert Item No.');
- page/Page50062.txt:117 IF NOT CONFIRM('This process will cancel the transaction, continue?') THEN
- page/Page50062.txt:152 ERROR('Please insert Item No.');
- page/Page50062.txt:161 ERROR('Item '+ P2BLine."Item No." + ' blocked.');
- page/Page50062.txt:176 IF NOT CONFIRM('This process will cancel the transaction, continue?') THEN
- codeunit/Codeunit50100.txt:21 ERROR('Server Mail ke Live..');
- codeunit/Codeunit50100.txt:273 TESTFIELD("Journal Template Name");
- codeunit/Codeunit50100.txt:274 TESTFIELD("Journal Batch Name");
- codeunit/Codeunit50100.txt:275 TESTFIELD("Gen. Bus. Posting Group");
- codeunit/Codeunit50100.txt:279 TESTFIELD("From Location");
- codeunit/Codeunit50100.txt:281 TESTFIELD("From Location Ownership");
- codeunit/Codeunit50100.txt:282 TESTFIELD("To Location");
- codeunit/Codeunit50100.txt:284 TESTFIELD("To Location Ownership");
- codeunit/Codeunit50100.txt:285 TESTFIELD("Transit Location");
- codeunit/Codeunit50100.txt:289 TESTFIELD("From Location");
- codeunit/Codeunit50100.txt:291 TESTFIELD("From Location Ownership");
- codeunit/Codeunit50100.txt:292 TESTFIELD("To Location");
- codeunit/Codeunit50100.txt:294 TESTFIELD("To Location Ownership");
- codeunit/Codeunit50100.txt:295 TESTFIELD("Transit Location");
- codeunit/Codeunit50100.txt:296 TESTFIELD("Loan Type");
- codeunit/Codeunit50100.txt:297 TESTFIELD("Department Code");
- codeunit/Codeunit50100.txt:298 TESTFIELD("Salesperson Code");
- codeunit/Codeunit50100.txt:299 TESTFIELD("Loan Due Date");
- codeunit/Codeunit50100.txt:301 TESTFIELD("Loan-to Customer No.")
- codeunit/Codeunit50100.txt:763 ERROR('User ID P2B not defined for Global Level ' + GlobalLevel[LVi_Counter]);
- Further observations appear in source-level reconstruction above.

## Cross-object and local dispatch edges
- Codeunit 50100:204 → Codeunit 50100.GetCountSeparator (local)
- Codeunit 50100:214 → Codeunit 50100.GetCountSeparator (local)
- Codeunit 50100:372 → Codeunit 50100.IsDivisi (local)
- Codeunit 50100:372 → Codeunit 50100.IsDivisi (local)
- Codeunit 50100:391 → Codeunit 50100.GetUserP2BRespCenter (local)
- Codeunit 50100:401 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:414 → Codeunit 50100.GetUserP2BRespCenter (local)
- Codeunit 50100:436 → Codeunit 50100.GetUserP2BRespCenter (local)
- Codeunit 50100:453 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:495 → Codeunit 50100.GetCountSeparator (local)
- Codeunit 50100:505 → Codeunit 50100.GetCountSeparator (local)
- Codeunit 50100:790 → Codeunit 50100.GetCountSeparator (local)
- Codeunit 50100:833 → Codeunit 50100.ProcessWorkflow (local)
- Codeunit 50100:1022 → Codeunit 50100.GetAllUserEmailInWorkflow (local)
- Codeunit 50100:1032 → Codeunit 50100.IsOwner (local)
- Codeunit 50100:1036 → Codeunit 50100.GetNextStep (local)
- Codeunit 50100:1045 → Codeunit 50100.UpdateStatusP2BLine (local)
- Codeunit 50100:1046 → Codeunit 50100.CreateLog (local)
- Codeunit 50100:1049 → Codeunit 50100.SendEmail (local)
- Codeunit 50100:1055 → Codeunit 50100.GetUserApprovalFromList (local)
- Codeunit 50100:1061 → Codeunit 50100.GetNextStep (local)
- Codeunit 50100:1065 → Codeunit 50100.GetUserApprovalFromList (local)
- Codeunit 50100:1065 → Codeunit 50100.GetNextStep (local)
- Codeunit 50100:1074 → Codeunit 50100.CreateLog (local)
- Codeunit 50100:1077 → Codeunit 50100.SendEmail (local)
- Codeunit 50100:1084 → Codeunit 50100.GetPriorStep (local)
- Codeunit 50100:1087 → Codeunit 50100.CreateLog (local)
- Codeunit 50100:1090 → Codeunit 50100.SendEmail (local)
- Codeunit 50100:1095 → Codeunit 50100.SendEmailToSalesperson (local)
- Codeunit 50100:1115 → Codeunit 50100.InitializeWorkflowStep (local)
- Codeunit 50100:1122 → Codeunit 50100.SetGlobalTempLogEmail (local)
- Codeunit 50100:1123 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1124 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:1127 → Codeunit 50100.SetGlobalTempLogSequence (local)
- Codeunit 50100:1131 → Codeunit 50100.SetGlobalTempLogEmailNotif (local)
- Codeunit 50100:1133 → Codeunit 50100.SetGlobalTempLogEmailNotif (local)
- Codeunit 50100:1139 → Codeunit 50100.GetUserApproval (local)
- Codeunit 50100:1142 → Codeunit 50100.GetUserApproval (local)
- Codeunit 50100:1148 → Codeunit 50100.ResetAllUserEmailInWorkflow (local)
- Codeunit 50100:1154 → Codeunit 50100.CreateLogEmail (local)
- Codeunit 50100:1154 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1154 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:1159 → Codeunit 50100.CreateLogEmail (local)
- Codeunit 50100:1160 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1165 → Codeunit 50100.CreateLogEmail (local)
- Codeunit 50100:1166 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1407 → Codeunit 50100.GetUserP2BRespCenter (local)
- Codeunit 50100:1408 → Codeunit 50100.GetDeptCodeByRespCenter (local)
- Codeunit 50100:1408 → Codeunit 50100.GetDeptCodeByP2BLine (local)
- Codeunit 50100:1409 → Codeunit 50100.GetUserP2BRespCenter (local)
- Codeunit 50100:1411 → Codeunit 50100.GetUserP2BRespCenter (local)
- Codeunit 50100:1413 → Codeunit 50100.GetP2BNotificationBySubGroup (local)
- Codeunit 50100:1417 → Codeunit 50100.GetUserP2BRespCenter (local)
- Codeunit 50100:1419 → Codeunit 50100.GetP2BNotificationBySubGroup (local)
- Codeunit 50100:1428 → Codeunit 50100.HasStepSubstitution (local)
- Codeunit 50100:1430 → Codeunit 50100.IsMoreThanOneSubGroup (local)
- Codeunit 50100:1434 → Codeunit 50100.IsMoreThanOneSubDept (local)
- Codeunit 50100:1439 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1444 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:1444 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1449 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1449 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1454 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1459 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:1459 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1464 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1464 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1472 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1477 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:1477 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1482 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1482 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1487 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1492 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:1492 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1497 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1497 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1502 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1507 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:1507 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1512 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1512 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1525 → Codeunit 50100.IsMoreThanOneSubGroup (local)
- Codeunit 50100:1530 → Codeunit 50100.IsSubGroupLevel (local)
- Codeunit 50100:1530 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:1535 → Codeunit 50100.ExistUserID (local)
- Codeunit 50100:1554 → Codeunit 50100.IsSupervisorLevel (local)
- Codeunit 50100:1554 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:1558 → Codeunit 50100.GetUserP2BSupervisor (local)
- Codeunit 50100:1573 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:1598 → Codeunit 50100.IsMoreThanOneSubDept (local)
- Codeunit 50100:1603 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1608 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:1608 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1613 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1613 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1618 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1623 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:1623 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1628 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1628 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1636 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1641 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:1641 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1646 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1646 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1651 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1656 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:1656 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1661 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1661 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1673 → Codeunit 50100.IsSubGroupLevel (local)
- Codeunit 50100:1673 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:1693 → Codeunit 50100.IsSupervisorLevel (local)
- Codeunit 50100:1693 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:1697 → Codeunit 50100.GetUserP2BSupervisor (local)
- Codeunit 50100:1712 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:1770 → Codeunit 50100.GetNextStep (local)
- Codeunit 50100:1771 → Codeunit 50100.GetFlagBySystemFromDocNo (local)
- Codeunit 50100:1772 → Codeunit 50100.GetUserFlagBySystem (local)
- Codeunit 50100:1774 → Codeunit 50100.GetUserFlagBySystem (local)
- Codeunit 50100:1779 → Codeunit 50100.GetDeptCodeByP2BNo (local)
- Codeunit 50100:1783 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1788 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:1788 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1793 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1793 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1798 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1803 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:1803 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1808 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1808 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1814 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1819 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:1819 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1824 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1824 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1829 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1834 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:1834 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1839 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1839 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1885 → Codeunit 50100.GetUserP2BRespCenter (local)
- Codeunit 50100:1886 → Codeunit 50100.GetUserP2BRespCenter (local)
- Codeunit 50100:1888 → Codeunit 50100.GetUserP2BRespCenter (local)
- Codeunit 50100:1890 → Codeunit 50100.GetP2BNotificationBySubGroup (local)
- Codeunit 50100:1894 → Codeunit 50100.GetUserP2BRespCenter (local)
- Codeunit 50100:1896 → Codeunit 50100.GetP2BNotificationBySubGroup (local)
- Codeunit 50100:1906 → Codeunit 50100.HasStepSubstitution (local)
- Codeunit 50100:1908 → Codeunit 50100.IsMoreThanOneSubGroup (local)
- Codeunit 50100:1910 → Codeunit 50100.GetCountSeparator (local)
- Codeunit 50100:1914 → Codeunit 50100.GetP2BSupervisorGlobal (local)
- Codeunit 50100:1917 → Codeunit 50100.ExistUserLevel (local)
- Codeunit 50100:1925 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:1927 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1933 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1938 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:1938 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1943 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:1943 → Codeunit 50100.GetUserIDByLevelP2BRespCenter (local)
- Codeunit 50100:1957 → Codeunit 50100.IsSubGroupLevel (local)
- Codeunit 50100:1957 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:1977 → Codeunit 50100.IsSupervisorLevel (local)
- Codeunit 50100:1977 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:1981 → Codeunit 50100.GetUserP2BSupervisor (local)
- Codeunit 50100:1996 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:2021 → Codeunit 50100.IsSubGroupLevel (local)
- Codeunit 50100:2021 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:2041 → Codeunit 50100.IsSupervisorLevel (local)
- Codeunit 50100:2041 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:2045 → Codeunit 50100.GetUserP2BSupervisor (local)
- Codeunit 50100:2060 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:2114 → Codeunit 50100.GetNextStep (local)
- Codeunit 50100:2115 → Codeunit 50100.GetFlagBySystemFromDocNo (local)
- Codeunit 50100:2116 → Codeunit 50100.GetUserFlagBySystem (local)
- Codeunit 50100:2118 → Codeunit 50100.GetUserFlagBySystem (local)
- Codeunit 50100:2190 → Codeunit 50100.GetEmail (local)
- Codeunit 50100:2192 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:2194 → Codeunit 50100.GetUserNameRequesterP2B (local)
- Codeunit 50100:2198 → Codeunit 50100.GetEmailUserP2BTransaction (local)
- Codeunit 50100:2204 → Codeunit 50100.GetEmail (local)
- Codeunit 50100:2209 → Codeunit 50100.GetUserApprovalFromList (local)
- Codeunit 50100:2214 → Codeunit 50100.GetUserApprovalFromList (local)
- Codeunit 50100:2216 → Codeunit 50100.GetUserApprovalFromList (local)
- Codeunit 50100:2220 → Codeunit 50100.GetUserApprovalFromList (local)
- Codeunit 50100:2223 → Codeunit 50100.GetUserApprovalFromList (local)
- Codeunit 50100:2232 → Codeunit 50100.GetFlagBySystemFromDocNo (local)
- Codeunit 50100:2236 → Codeunit 50100.GetCountSeparator (local)
- Codeunit 50100:2239 → Codeunit 50100.GetNextStep (local)
- Codeunit 50100:2241 → Codeunit 50100.GetUserFlagBySystem (local)
- Codeunit 50100:2242 → Codeunit 50100.GetUserFlagBySystem (local)
- Codeunit 50100:2244 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:2249 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:2254 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:2463 → Codeunit 50100.GetEmail (local)
- Codeunit 50100:2464 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:2466 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:2468 → Codeunit 50100.GetEmail (local)
- Codeunit 50100:2734 → Codeunit 50100.Fn_CheckP2BNotifByProdGrp (local)
- Codeunit 50100:2735 → Codeunit 50100.Fn_GetP2BMexApprovalFilter (local)
- Codeunit 50100:2739 → Codeunit 50100.Fn_CheckP2BNotifByProdGrp (local)
- Codeunit 50100:2740 → Codeunit 50100.Fn_GetP2BMexApprovalFilter (local)
- Codeunit 50100:2745 → Codeunit 50100.Fn_CheckP2BNotifByProdGrp (local)
- Codeunit 50100:2746 → Codeunit 50100.Fn_GetP2BMexApprovalFilter (local)
- Codeunit 50100:2755 → Codeunit 50100.GetCountSeparator (local)
- Codeunit 50100:2764 → Codeunit 50100.ExistUserLevel (local)
- Codeunit 50100:2794 → Codeunit 50100.ExistUserLevel (local)
- Codeunit 50100:2812 → Codeunit 50100.SetGlobalTempLogEmail (local)
- Codeunit 50100:2813 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:2814 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:2817 → Codeunit 50100.SetGlobalTempLogSequence (local)
- Codeunit 50100:2821 → Codeunit 50100.SetGlobalTempLogEmailNotif (local)
- Codeunit 50100:2823 → Codeunit 50100.SetGlobalTempLogEmailNotif (local)
- Codeunit 50100:2839 → Codeunit 50100.GetCountSeparator (local)
- Codeunit 50100:2843 → Codeunit 50100.SetGlobalTempLogEmail (local)
- Codeunit 50100:2844 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:2845 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:2872 → Codeunit 50100.SetGlobalTempLogEmail (local)
- Codeunit 50100:2873 → Codeunit 50100.GetUserEmail (local)
- Codeunit 50100:2874 → Codeunit 50100.GetUserName (local)
- Codeunit 50100:2877 → Codeunit 50100.SetGlobalTempLogSequence (local)
- Codeunit 50100:2881 → Codeunit 50100.SetGlobalTempLogEmailNotif (local)
- Codeunit 50100:2883 → Codeunit 50100.SetGlobalTempLogEmailNotif (local)
- Codeunit 50100:3137 → Codeunit 50100.GetEmail (local)
- Codeunit 50100:3177 → Codeunit 50100.GetCountSeparator (local)
- Codeunit 50100:3197 → Codeunit 50100.strReplace (local)
- Codeunit 50100:3198 → Codeunit 50100.strReplace (local)
- Codeunit 50100:3256 → Codeunit 50100.GetCountSeparator (local)
- Codeunit 50100:3285 → Codeunit 50100.CheckDeptMAS (local)
- Codeunit 50100:3290 → Codeunit 50100.IsOwner (local)
- Codeunit 50100:3292 → Codeunit 50100.CheckingLine (local)
- Codeunit 50100:3293 → Codeunit 50100.CheckingLine (local)
- Codeunit 50100:3294 → Codeunit 50100.CheckingLine (local)
- Codeunit 50100:3296 → Codeunit 50100.CheckLocationType (local)
- Codeunit 50100:3298 → Codeunit 50100.IsOwner (local)
- Codeunit 50100:3299 → Codeunit 50100.CheckingLine (local)
- Codeunit 50100:3309 → Codeunit 50100.ExistCurrentApproval (local)
- Codeunit 50100:3311 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:3312 → Codeunit 50100.IsSkipApproveLevel (local)
- Codeunit 50100:3312 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:3320 → Codeunit 50100.ProcessWorkflow (local)
- Codeunit 50100:3331 → Codeunit 50100.CheckDeptMAS (local)
- Codeunit 50100:3347 → Codeunit 50100.CheckingHeader (local)
- Codeunit 50100:3351 → Codeunit 50100.CheckLocationType (local)
- Codeunit 50100:3363 → Codeunit 50100.UpdateStatusP2BLine (local)
- Codeunit 50100:3364 → Codeunit 50100.ProcessWorkflow (local)
- Codeunit 50100:3381 → Codeunit 50100.ExistCurrentApproval (local)
- Codeunit 50100:3382 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:3396 → Codeunit 50100.CancelTransaction (local)
- Codeunit 50100:3397 → Codeunit 50100.ProcessWorkflow (local)
- Codeunit 50100:3398 → Codeunit 50100.UpdateStatusP2BLine (local)
- Codeunit 50100:3683 → Codeunit 50100.CheckDeptMAS (local)
- Codeunit 50100:3692 → Codeunit 50100.CheckingHeader (local)
- Codeunit 50100:3693 → Codeunit 50100.CheckingLine (local)
- Codeunit 50100:3695 → Codeunit 50100.ExistCurrentApproval (local)
- Codeunit 50100:3696 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:3712 → Codeunit 50100.CheckLocationType (local)
- Codeunit 50100:3715 → Codeunit 50100.CheckingLine (local)
- Codeunit 50100:3716 → Codeunit 50100.PostingTransferOrderWMS (local)
- Codeunit 50100:3719 → Codeunit 50100.PostingItemJournal (local)
- Codeunit 50100:3725 → Codeunit 50100.LocationWMS (local)
- Codeunit 50100:3725 → Codeunit 50100.LocationWMS (local)
- Codeunit 50100:3726 → Codeunit 50100.PostingOwnerTransfer (local)
- Codeunit 50100:3728 → Codeunit 50100.PostingTransferOrder (local)
- Codeunit 50100:3733 → Codeunit 50100.PostingLoan (local)
- Codeunit 50100:3741 → Codeunit 50100.ProcessWorkflow (local)
- Codeunit 50100:3746 → Codeunit 50100.UpdateStatusP2BLine (local)
- Codeunit 50100:3908 → Codeunit 50100.CopyCommentLines (local)
- Codeunit 50100:4013 → Codeunit 50100.AppendDimension (local)
- Codeunit 50100:4015 → Codeunit 50100.AppendDimension (local)
- Codeunit 50100:4019 → Codeunit 50100.AppendDimension (local)
- Codeunit 50100:4035 → Codeunit 50100.CopyCommentLines (local)
- Codeunit 50100:4357 → Codeunit 50100.CopyCommentLines (local)
- Codeunit 50100:4498 → Codeunit 50100.CopyCommentLines (local)
- Codeunit 50100:4917 → Codeunit 50100.GetUserP2BRespCenter (local)
- Codeunit 50100:4918 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50100:4986 → Codeunit 50100.InitializeRespHasNoLocation (local)
- Codeunit 50100:4987 → Codeunit 50100.IsRespCenterHasNoLocation (local)
- Codeunit 50100:4988 → Codeunit 50100.ExistLocationCode (local)
- Codeunit 50100:4989 → Codeunit 50100.GetCountSeparator (local)
- Codeunit 50100:4991 → Codeunit 50100.InitializeRespCenterOwner (local)
- Codeunit 50100:4992 → Codeunit 50100.GetDeptCodeByRespCenter (local)
- Codeunit 50100:4993 → Codeunit 50100.CheckingHeader (local)
- Codeunit 50100:4994 → Codeunit 50100.IsRespCenterOwner (local)
- Codeunit 50100:4995 → Codeunit 50100.GetTextStatusOpen (local)
- Codeunit 50100:4996 → Codeunit 50100.GetTextStatusRelease (local)
- Codeunit 50100:4997 → Codeunit 50100.GetTextStatusCancel (local)
- Codeunit 50100:4998 → Codeunit 50100.GetTextStatusApprove (local)
- Codeunit 50100:4999 → Codeunit 50100.GetTextStatusClose (local)
- Codeunit 50100:5000 → Codeunit 50100.IsCrossDivisi (local)
- Codeunit 50100:5001 → Codeunit 50100.IsDivisi (local)
- Codeunit 50100:5002 → Codeunit 50100.IsOwner (local)
- Codeunit 50100:5003 → Codeunit 50100.IsSalesAdmin (local)
- Codeunit 50100:5004 → Codeunit 50100.IsBackOffice (local)
- Codeunit 50100:5005 → Codeunit 50100.IsKPC (local)
- Codeunit 50100:5006 → Codeunit 50100.IsSpesialPerson (local)
- Codeunit 50100:5007 → Codeunit 50100.GetUserP2BRespCenter (local)
- Codeunit 50100:5008 → Codeunit 50100.GetUserLevelP2B (local)
- Codeunit 50051:69 → Codeunit 50051.CekPostOwnTransfer (local)
- Codeunit 50051:596 → Codeunit 50051.ValidateOwnerField (local)
- Codeunit 50051:673 → Codeunit 50051.InitCode39 (local)
- Codeunit 50051:729 → Codeunit 50051.CreateBMPHeader (local)
- Codeunit 50051:732 → Codeunit 50051.CreateBarcodeDetail (local)

## Source-order evidence links
- Adjacent source observations (not CFG or runtime reachability): 1363

## Source traversal limitations
- Traversal truncated: false
- Unresolved targets: 0
- Discovered procedures in loaded objects: 129
- Visited procedures: 129
- Pending nodes at cap: 0
- Source statements line-verified: 1467
- Invalid source evidence: 0
- Variable-typed and event-based dispatch may not resolve statically.

## Coverage metrics
- Source nodes visited: 132
- Source call edges: 1666
- Source statements: 1467
- Unresolved source nodes: 0
- Discovered procedures: 129
- Visited procedures: 129
- Pending at cap: 0
- Source lines verified: 1467

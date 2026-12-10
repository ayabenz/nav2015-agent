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
- codeunit/Codeunit50100.txt:20 [branch] `IF (STRPOS(StrGetServerName,'dtsnavision5')=0)AND(SMTPMailSetup."SMTP Server"='Venus') THEN`
- codeunit/Codeunit50100.txt:21 [data_or_transaction] `ERROR('Server Mail ke Live..');`
- codeunit/Codeunit50100.txt:162 [branch] `IF RespCenterHasNoLocation[LVi_Counter] <> '' THEN`
- codeunit/Codeunit50100.txt:166 [branch] `IF (PRespCenter = LRespCode) AND (LVariantCode = PVariant) THEN`
- codeunit/Codeunit50100.txt:175 [branch] `IF PRangeLocationCode = '' THEN`
- codeunit/Codeunit50100.txt:178 [branch] `ELSE`
- codeunit/Codeunit50100.txt:188 [branch] `IF PRangeLocationCode<>'' THEN`
- codeunit/Codeunit50100.txt:190 [branch] `ELSE  //END FDR 2 May 2011 {2}`
- codeunit/Codeunit50100.txt:202 [branch] `IF PVariant THEN`
- codeunit/Codeunit50100.txt:207 [branch] `IF PLocationCode = SELECTSTR(LVi_Counter,PVariantLocationCode) THEN`
- codeunit/Codeunit50100.txt:211 [branch] `ELSE`
- codeunit/Codeunit50100.txt:212 [branch] `IF LRespCenter.GET(PRespCenter) THEN`
- codeunit/Codeunit50100.txt:217 [branch] `IF PLocationCode = SELECTSTR(LVi_Counter,LRespCenter."P2B Location Code") THEN`
- codeunit/Codeunit50100.txt:230 [branch] `IF Ps_VarString[LVi_Counter] = Ps_VarSeparator THEN`
- codeunit/Codeunit50100.txt:254 [branch] `IF PRespCenter='DIVISI IV' THEN EXIT('104');`
- codeunit/Codeunit50100.txt:255 [branch] `IF PRespCenter='DIVISI IX' THEN EXIT('109-A|109-B'); // BNY 26.10.07`
- codeunit/Codeunit50100.txt:258 [data_or_transaction] `LRespCenter.SETFILTER(Code,PRespCenter);`
- codeunit/Codeunit50100.txt:259 [branch] `IF LRespCenter.FINDFIRST THEN`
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
- codeunit/Codeunit50100.txt:312 [branch] `IF LRespCenter.GET(PRespCenter) THEN`
- codeunit/Codeunit50100.txt:313 [branch] `IF LRespCenter."P2B Resp. Owner" THEN`
- codeunit/Codeunit50100.txt:319 [branch] `IF PRespCenter = RespCenterOwner[LVi_Counter] THEN`
- codeunit/Codeunit50100.txt:321 [branch] `IF LRespCenter.GET(PRespCenter) THEN`
- codeunit/Codeunit50100.txt:368 [branch] `IF P2BHeader.Owner='' THEN EXIT(FALSE);`
- codeunit/Codeunit50100.txt:369 [branch] `IF P2BHeader.Owner= P2BHeader.Requester THEN`
- codeunit/Codeunit50100.txt:372 [branch] `IF IsDivisi(P2BHeader.Owner) OR IsDivisi(P2BHeader.Requester) THEN`
- codeunit/Codeunit50100.txt:374 [branch] `ELSE`
- codeunit/Codeunit50100.txt:383 [branch] `IF LRespCtr."P2B Resp. Owner" THEN`
- codeunit/Codeunit50100.txt:385 [branch] `ELSE`
- codeunit/Codeunit50100.txt:391 [branch] `IF PRespCenterOwner = GetUserP2BRespCenter(PUserID) THEN`
- codeunit/Codeunit50100.txt:393 [branch] `ELSE`
- codeunit/Codeunit50100.txt:403 [branch] `IF (LevelUserID IN ['SALES ADMIN CIKARANG','SALES ADMIN PLG','SALES ADMIN 18BD','SALES ADMIN STR']) THEN`
- codeunit/Codeunit50100.txt:405 [branch] `ELSE`
- codeunit/Codeunit50100.txt:415 [branch] `IF LRespCtr.GET(RespCtrCode) THEN`
- codeunit/Codeunit50100.txt:418 [branch] `IF LRespCtr."P2B Job Title" = LRespCtr."P2B Job Title"::"Back Office" THEN`
- codeunit/Codeunit50100.txt:420 [branch] `ELSE`
- codeunit/Codeunit50100.txt:423 [branch] `ELSE`
- codeunit/Codeunit50100.txt:437 [branch] `IF LRespCtr.GET(RespCtrCode) THEN`
- codeunit/Codeunit50100.txt:442 [branch] `IF (LRespCtr."P2B Job Title" = LRespCtr."P2B Job Title"::KPC) AND (Rec_UserSetup."P2B Sub Dept. Filter" <> '') THEN`
- codeunit/Codeunit50100.txt:444 [branch] `ELSE`
- codeunit/Codeunit50100.txt:447 [branch] `ELSE`
- codeunit/Codeunit50100.txt:463 [branch] `ELSE`
- codeunit/Codeunit50100.txt:472 [data_or_transaction] `LUserSetup.SETFILTER("User ID",PUserID);`
- codeunit/Codeunit50100.txt:473 [branch] `IF LUserSetup.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:482 [data_or_transaction] `LUserSetup.SETRANGE("User ID",PUserID);`
- codeunit/Codeunit50100.txt:483 [branch] `IF LUserSetup.FINDFIRST THEN`
- codeunit/Codeunit50100.txt:493 [branch] `IF PVariant THEN`
- codeunit/Codeunit50100.txt:498 [branch] `IF POwnershipCode = SELECTSTR(LVi_Counter,PVariantOwnershipCode) THEN`
- codeunit/Codeunit50100.txt:502 [branch] `ELSE`
- codeunit/Codeunit50100.txt:503 [branch] `IF LRespCenter.GET(PRespCenter) THEN`
- codeunit/Codeunit50100.txt:508 [branch] `IF POwnershipCode = SELECTSTR(LVi_Counter,LRespCenter."P2B Ownership Code") THEN`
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
- codeunit/Codeunit50100.txt:779 [branch] `IF PLevel = SupervisorLevel[LVi_Counter] THEN`
- codeunit/Codeunit50100.txt:792 [branch] `IF SELECTSTR(LVi_Counter,PCurrentApprovals) = PUserID THEN`
- codeunit/Codeunit50100.txt:808 [data_or_transaction] `WorkflowP2B.SETFILTER(Requester,PRespCenterCode);`
- codeunit/Codeunit50100.txt:809 [data_or_transaction] `WorkflowP2B.SETFILTER("Sub Dept. Requester",PUserVariant);`
- codeunit/Codeunit50100.txt:810 [branch] `IF WorkflowP2B.FINDSET THEN`
- codeunit/Codeunit50100.txt:811 [branch] `REPEAT`
- codeunit/Codeunit50100.txt:813 [branch] `IF LAppendData THEN`
- codeunit/Codeunit50100.txt:816 [data_or_transaction] `TRANSFERFIELDS(WorkflowP2B);`
- codeunit/Codeunit50100.txt:819 [branch] `UNTIL WorkflowP2B.NEXT = 0;`
- codeunit/Codeunit50100.txt:827 [data_or_transaction] `TESTFIELD(Status,Status::Open);`
- codeunit/Codeunit50100.txt:828 [data_or_transaction] `TESTFIELD("Document Type");`
- codeunit/Codeunit50100.txt:829 [data_or_transaction] `TESTFIELD("Warehouse Code");`
- codeunit/Codeunit50100.txt:830 [data_or_transaction] `TESTFIELD(Requester);`
- codeunit/Codeunit50100.txt:831 [data_or_transaction] `TESTFIELD(Owner);`
- codeunit/Codeunit50100.txt:832 [data_or_transaction] `TESTFIELD("User ID Requester");`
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

### Codeunit 50051 / object scope
Source: codeunit/Codeunit50051.txt
- codeunit/Codeunit50051.txt:30 [data_or_transaction] `Rec_OwnTransfer.SETRANGE("Journal Batch Name", Cod_CurrentOwnBatchName);`
- codeunit/Codeunit50051.txt:45 [branch] `IF (Rec_US."Journal Template Filter" <> Rec_US."Journal Template Filter"::" ") THEN`
- codeunit/Codeunit50051.txt:48 [data_or_transaction] `Rec_OJB.SETRANGE("Journal Template Filter" ,Rec_US."Journal Template Filter");`
- codeunit/Codeunit50051.txt:52 [branch] `IF Rec_OJB.FINDFIRST THEN`
- codeunit/Codeunit50051.txt:54 [branch] `ELSE`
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
- codeunit/Codeunit50051.txt:230 [branch] `IF pLocationCode = '' THEN`
- codeunit/Codeunit50051.txt:231 [data_or_transaction] `ERROR('Location Code cannot be blank');`
- codeunit/Codeunit50051.txt:234 [data_or_transaction] `tLoc.TESTFIELD(Ownership,TRUE);`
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
- codeunit/Codeunit50051.txt:312 [data_or_transaction] `WhsEmply.SETRANGE("User ID", CurrUserID);`
- codeunit/Codeunit50051.txt:313 [data_or_transaction, branch] `IF WhsEmply.FINDSET(FALSE,FALSE) THEN`
- codeunit/Codeunit50051.txt:314 [branch] `REPEAT`
- codeunit/Codeunit50051.txt:315 [branch] `IF WhsEmply."Location Code" <> '' THEN`
- codeunit/Codeunit50051.txt:317 [branch] `IF tempInteger > 0 THEN tempText += '|';`
- codeunit/Codeunit50051.txt:321 [branch] `UNTIL WhsEmply.NEXT = 0;`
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
- codeunit/Codeunit50051.txt:598 [data_or_transaction] `tDV.SETRANGE("Dimension Code",'OWNERSHIP');`
- codeunit/Codeunit50051.txt:599 [branch] `IF PAGE.RUNMODAL(0,tDV) = ACTION::LookupOK THEN`
- codeunit/Codeunit50051.txt:612 [branch] `IF NOT (tLoc[1].Ownership OR tLoc[2].Ownership) THEN`
- codeunit/Codeunit50051.txt:613 [data_or_transaction] `ERROR(FORMAT(TxtErr001),pFromLocation, pToLocation);`
- codeunit/Codeunit50051.txt:628 [data_or_transaction] `AllPurpTbl.SETRANGE(Table_Type, Tipe);`
- codeunit/Codeunit50051.txt:629 [data_or_transaction] `AllPurpTbl.SETRANGE(Text50_1, DocNo);`
- codeunit/Codeunit50051.txt:630 [branch] `IF AllPurpTbl.FINDLAST THEN`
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
- codeunit/Codeunit50051.txt:745 [branch] `IF pblnVertical THEN BEGIN`
- codeunit/Codeunit50051.txt:748 [branch] `END ELSE BEGIN`
- codeunit/Codeunit50051.txt:782 [branch] `IF pblnVertical THEN BEGIN`
- codeunit/Codeunit50051.txt:788 [branch] `IF ltxtByte = '1' THEN`
- codeunit/Codeunit50051.txt:790 [branch] `ELSE`
- codeunit/Codeunit50051.txt:804 [branch] `END ELSE BEGIN`
- codeunit/Codeunit50051.txt:809 [branch] `IF ltxtByte = '1' THEN`
- codeunit/Codeunit50051.txt:811 [branch] `ELSE`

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
- page/Page50062.txt:450 [branch] `IF PermissionApprove THEN`
- page/Page50062.txt:466 [data_or_transaction] `SETFILTER("View Font Color",'<0');`
- page/Page50062.txt:472 [data_or_transaction] `UserSetup.SETRANGE("User ID",USERID);`
- page/Page50062.txt:473 [branch] `IF UserSetup.FINDFIRST THEN`
- page/Page50062.txt:480 [data_or_transaction] `UserSetup.SETRANGE("User ID",USERID);`
- page/Page50062.txt:481 [branch] `IF UserSetup.FINDFIRST THEN`
- page/Page50062.txt:488 [data_or_transaction] `UserSetup.SETRANGE("User ID",USERID);`
- page/Page50062.txt:489 [branch] `IF UserSetup.FINDFIRST THEN`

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

## Semantic evidence summary (static observations, not execution order)
### Conditional Branch (972)
- codeunit/Codeunit50100.txt:20 IF (STRPOS(StrGetServerName,'dtsnavision5')=0)AND(SMTPMailSetup."SMTP Server"='Venus') THEN
- codeunit/Codeunit50100.txt:162 IF RespCenterHasNoLocation[LVi_Counter] <> '' THEN
- codeunit/Codeunit50100.txt:166 IF (PRespCenter = LRespCode) AND (LVariantCode = PVariant) THEN
- codeunit/Codeunit50100.txt:175 IF PRangeLocationCode = '' THEN
- codeunit/Codeunit50100.txt:178 ELSE
- codeunit/Codeunit50100.txt:188 IF PRangeLocationCode<>'' THEN
- codeunit/Codeunit50100.txt:190 ELSE  //END FDR 2 May 2011 {2}
- codeunit/Codeunit50100.txt:202 IF PVariant THEN
- codeunit/Codeunit50100.txt:207 IF PLocationCode = SELECTSTR(LVi_Counter,PVariantLocationCode) THEN
- codeunit/Codeunit50100.txt:211 ELSE
- codeunit/Codeunit50100.txt:212 IF LRespCenter.GET(PRespCenter) THEN
- codeunit/Codeunit50100.txt:217 IF PLocationCode = SELECTSTR(LVi_Counter,LRespCenter."P2B Location Code") THEN
- codeunit/Codeunit50100.txt:230 IF Ps_VarString[LVi_Counter] = Ps_VarSeparator THEN
- codeunit/Codeunit50100.txt:254 IF PRespCenter='DIVISI IV' THEN EXIT('104');
- codeunit/Codeunit50100.txt:255 IF PRespCenter='DIVISI IX' THEN EXIT('109-A|109-B'); // BNY 26.10.07
- codeunit/Codeunit50100.txt:259 IF LRespCenter.FINDFIRST THEN
- codeunit/Codeunit50100.txt:270 CASE "Posting To" OF
- codeunit/Codeunit50100.txt:280 IF (LLocation.GET("From Location"))AND(LLocation.Ownership) THEN
- codeunit/Codeunit50100.txt:283 IF (LLocation.GET("To Location"))AND(LLocation.Ownership) THEN
- codeunit/Codeunit50100.txt:290 IF (LLocation.GET("From Location"))AND(LLocation.Ownership) THEN
- codeunit/Codeunit50100.txt:293 IF (LLocation.GET("To Location"))AND(LLocation.Ownership) THEN
- codeunit/Codeunit50100.txt:300 IF "Loan Type"="Loan Type"::Customer THEN
- codeunit/Codeunit50100.txt:312 IF LRespCenter.GET(PRespCenter) THEN
- codeunit/Codeunit50100.txt:313 IF LRespCenter."P2B Resp. Owner" THEN
- codeunit/Codeunit50100.txt:319 IF PRespCenter = RespCenterOwner[LVi_Counter] THEN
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
### State Transition (18)
- codeunit/Codeunit50100.txt:542 LP2BLog.Status := Status;
- codeunit/Codeunit50100.txt:565 LP2BLog.Status := Status;
- codeunit/Codeunit50100.txt:1044 Status := Status::Approve;
- codeunit/Codeunit50051.txt:107 Rec_OLE.Quantity := -"Quantity (Base)";
- codeunit/Codeunit50051.txt:126 Rec_OLE.Quantity := "Quantity (Base)";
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
### Validation (184)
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
- codeunit/Codeunit50100.txt:766 ERROR('User ID P2B not defined for Responsibility Center ' + PRespCenter);
- codeunit/Codeunit50100.txt:827 TESTFIELD(Status,Status::Open);
- codeunit/Codeunit50100.txt:828 TESTFIELD("Document Type");
- codeunit/Codeunit50100.txt:829 TESTFIELD("Warehouse Code");
- codeunit/Codeunit50100.txt:830 TESTFIELD(Requester);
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
- Codeunit 50051:69 → Codeunit 50051.CekPostOwnTransfer (local)
- Codeunit 50051:596 → Codeunit 50051.ValidateOwnerField (local)
- Codeunit 50051:673 → Codeunit 50051.InitCode39 (local)
- Codeunit 50051:729 → Codeunit 50051.CreateBMPHeader (local)
- Codeunit 50051:732 → Codeunit 50051.CreateBarcodeDetail (local)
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

## Source traversal limitations
- Traversal truncated: false
- Unresolved targets: 0
- Discovered procedures in loaded objects: 127
- Visited procedures: 127
- Pending nodes at cap: 0
- Source statements line-verified: 1805
- Invalid source evidence: 0
- Variable-typed and event-based dispatch may not resolve statically.

## Coverage metrics
- Source nodes visited: 130
- Source call edges: 354
- Source statements: 1805
- Unresolved source nodes: 0
- Discovered procedures: 127
- Visited procedures: 127
- Pending at cap: 0
- Source lines verified: 1805

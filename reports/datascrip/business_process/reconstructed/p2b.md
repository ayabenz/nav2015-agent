# P2B

Status: PARTIAL STATIC RECONSTRUCTION; source-line verification required.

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

## Cross-object and local dispatch edges

## Source traversal limitations
- Traversal truncated: false
- Unresolved targets: 0
- Variable-typed and event-based dispatch may not resolve statically.

## Coverage metrics
- Source nodes visited: 3
- Source call edges: 0
- Source statements: 317
- Unresolved source nodes: 0

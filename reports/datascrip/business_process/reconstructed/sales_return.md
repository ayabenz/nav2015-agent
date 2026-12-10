# Sales Return

Status: PARTIAL SOURCE-LEVEL RECONSTRUCTION; full control-flow coverage and runtime verification pending.

## Provenance
Source commit: 5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d
Source ZIP SHA256: d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86
Global fingerprint: 9fe850b617324e1c45a9a997f1acaff553c0acfee077e0494468344452582607
Candidate fingerprint: dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f

## Candidate evidence

### Codeunit 80
Candidate: candidates/Codeunit_80.md
Source object: codeunit/Codeunit80.txt
Candidate SHA256: 11d4b2428b5e4c30133be703dd0b069a259d79fb6dd6ad019ed6dfa83cb80ce5
Trace excerpts (not yet source-line verified):
- > transaction commit, or actual business outcome.
- - Maximum call depth: `6`
- - CALL edges: `2207`
- - Procedures with condition analysis: `1327`
- | Call edges | 2207 |
- | Unresolved call targets | 0 |
- | Source effect commit | 16 |
- | Source effect error | 202 |
- ## 3. Procedure call paths
- - Call path: Codeunit 80.AdjustFinalInvWith100PctPrepmt
- - Condition analysis: analyzed
- **Source-level effects by branch**

### Codeunit 5760
Candidate: candidates/Codeunit_5760.md
Source object: codeunit/Codeunit5760.txt
Candidate SHA256: d23ee76939d8986dbb6cd01a9108b1faf4123078adfd8407a17481c65f277352
Trace excerpts (not yet source-line verified):
- > transaction commit, or actual business outcome.
- - Maximum call depth: `5`
- - CALL edges: `123`
- - Procedures with condition analysis: `103`
- | Call edges | 123 |
- | Unresolved call targets | 0 |
- | Source effect commit | 2 |
- | Source effect error | 17 |
- ## 3. Procedure call paths
- - Call path: Codeunit 5760.Code
- - Condition analysis: analyzed
- **Source-level effects by branch**

## Gaps
Missing candidates: none
Branch semantics, ledger effects, document state changes, COMMIT and error paths require original C/AL source-line review.
Static traces do not prove runtime execution.

## Source-level reconstruction
Every statement below is anchored to the original C/AL export. Reachability is static, not runtime execution.

### Codeunit 80 / object scope
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:88 [branch] `IF PostingDateExists AND (ReplacePostingDate OR ("Posting Date" = 0D)) THEN BEGIN`
- codeunit/Codeunit80.txt:90 [data_or_transaction] `VALIDATE("Currency Code");`
- codeunit/Codeunit80.txt:93 [branch] `IF PostingDateExists AND (ReplaceDocumentDate OR ("Document Date" = 0D)) THEN`
- codeunit/Codeunit80.txt:94 [data_or_transaction] `VALIDATE("Document Date",PostingDate);`
- codeunit/Codeunit80.txt:101 [data_or_transaction] `TESTFIELD("Document Type");`
- codeunit/Codeunit80.txt:102 [data_or_transaction] `TESTFIELD("Sell-to Customer No.");`
- codeunit/Codeunit80.txt:103 [data_or_transaction] `TESTFIELD("Bill-to Customer No.");`
- codeunit/Codeunit80.txt:104 [data_or_transaction] `TESTFIELD("Posting Date");`
- codeunit/Codeunit80.txt:105 [data_or_transaction] `TESTFIELD("Document Date");`
- codeunit/Codeunit80.txt:109 [branch] `IF ("Document Type" = "Document Type"::Order) THEN`
- codeunit/Codeunit80.txt:110 [branch] `IF Invoice AND ("Tipe FP." = "Tipe FP."::Parsial) THEN`
- codeunit/Codeunit80.txt:111 [data_or_transaction] `TESTFIELD("Completely Shipped",TRUE);`
- codeunit/Codeunit80.txt:119 [data_or_transaction] `TESTFIELD("Reason Code");`
- codeunit/Codeunit80.txt:126 [data_or_transaction] `TESTFIELD("Reason Code");    } // tutup code karena tidak ada field "Enable GST (Australia)" di table "General Ledger Setup"`
- codeunit/Codeunit80.txt:129 [branch] `IF GenJnlCheckLine.DateNotAllowed("Posting Date") THEN`
- codeunit/Codeunit80.txt:132 [branch] `CASE "Document Type" OF`
- codeunit/Codeunit80.txt:151 [branch] `IF NOT (Ship OR Invoice OR Receive) THEN`
- codeunit/Codeunit80.txt:152 [data_or_transaction] `ERROR(`
- codeunit/Codeunit80.txt:159 [branch] `IF Invoice THEN`
- codeunit/Codeunit80.txt:170 [branch] `IF "Bill-to Customer No." <> "Sell-to Customer No." THEN`
- codeunit/Codeunit80.txt:173 [branch] `IF Invoice THEN BEGIN`
- codeunit/Codeunit80.txt:178 [branch] `IF ("Code Transaction" = '') AND ("Tax Invoice No. Series"=SalesSetup."Standard Invoice Tax Nos.") THEN`
- codeunit/Codeunit80.txt:179 [branch] `IF LCustomer.GET("Sell-to Customer No.") THEN`
- codeunit/Codeunit80.txt:180 [branch] `IF LCustomer."Transaction Code" <> '' THEN`
- codeunit/Codeunit80.txt:182 [branch] `ELSE`
- codeunit/Codeunit80.txt:183 [data_or_transaction] `ERROR('Kode Transaksi Customer No ' + LCustomer."No." + ' belum diisi ...');`
- codeunit/Codeunit80.txt:189 [data_or_transaction] `SalesLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit80.txt:190 [data_or_transaction] `SalesLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit80.txt:191 [data_or_transaction] `SalesLine.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit80.txt:192 [branch] `IF "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"] THEN`
- codeunit/Codeunit80.txt:193 [data_or_transaction] `SalesLine.SETFILTER("Qty. to Invoice",'<>0');`
- codeunit/Codeunit80.txt:195 [branch] `IF Invoice AND (NOT Ship) AND ("Document Type" = "Document Type"::Order) THEN BEGIN`
- codeunit/Codeunit80.txt:198 [branch] `REPEAT`
- codeunit/Codeunit80.txt:200 [branch] `UNTIL Invoice OR (SalesLine.NEXT = 0);`
- codeunit/Codeunit80.txt:201 [branch] `END ELSE`
- codeunit/Codeunit80.txt:202 [branch] `IF Invoice AND (NOT Receive) AND ("Document Type" = "Document Type"::"Return Order") THEN BEGIN`
- codeunit/Codeunit80.txt:205 [branch] `REPEAT`
- codeunit/Codeunit80.txt:207 [branch] `UNTIL Invoice OR (SalesLine.NEXT = 0);`
- codeunit/Codeunit80.txt:212 [branch] `IF Invoice THEN`
- codeunit/Codeunit80.txt:215 [branch] `IF Invoice AND NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN`
- codeunit/Codeunit80.txt:216 [data_or_transaction] `TESTFIELD("Due Date");`
- codeunit/Codeunit80.txt:218 [branch] `IF Ship THEN BEGIN`
- codeunit/Codeunit80.txt:222 [data_or_transaction] `SalesLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit80.txt:223 [data_or_transaction] `SalesLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit80.txt:224 [data_or_transaction] `SalesLine.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit80.txt:225 [branch] `IF "Document Type" = "Document Type"::Order THEN`
- codeunit/Codeunit80.txt:226 [data_or_transaction] `SalesLine.SETFILTER("Qty. to Ship",'<>0');`
- codeunit/Codeunit80.txt:227 [data_or_transaction] `SalesLine.SETRANGE("Shipment No.",'');`
- codeunit/Codeunit80.txt:229 [data_or_transaction] `SalesLine.SETFILTER("Qty. to Assemble to Order",'<>0');`
- codeunit/Codeunit80.txt:230 [branch] `IF SalesLine.FINDSET THEN`
- codeunit/Codeunit80.txt:231 [branch] `REPEAT`
- codeunit/Codeunit80.txt:233 [branch] `UNTIL SalesLine.NEXT = 0;`
- codeunit/Codeunit80.txt:234 [data_or_transaction] `SalesLine.SETRANGE("Qty. to Assemble to Order");`
- codeunit/Codeunit80.txt:239 [branch] `IF Ship THEN`
- codeunit/Codeunit80.txt:240 [branch] `REPEAT`
- codeunit/Codeunit80.txt:241 [branch] `IF (SalesLine.Type = SalesLine.Type::Item) AND (SalesLine."Document Type" <> SalesLine."Document Type"::Invoice) THEN`
- codeunit/Codeunit80.txt:243 [branch] `IF Ship = FALSE THEN`
- codeunit/Codeunit80.txt:244 [data_or_transaction] `ERROR('Quantity to ship untuk item ' + SalesLine."No." +`
- codeunit/Codeunit80.txt:246 [branch] `UNTIL (SalesLine.NEXT = 0) OR (Ship = FALSE);`
- codeunit/Codeunit80.txt:252 [branch] `IF Ship THEN`
- codeunit/Codeunit80.txt:254 [branch] `IF Ship AND NOT (WhseShip OR WhseReceive OR InvtPickPutaway) THEN`
- codeunit/Codeunit80.txt:258 [branch] `IF Receive THEN BEGIN`
- codeunit/Codeunit80.txt:260 [data_or_transaction] `SalesLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit80.txt:261 [data_or_transaction] `SalesLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit80.txt:262 [data_or_transaction] `SalesLine.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit80.txt:263 [data_or_transaction] `SalesLine.SETFILTER("Return Qty. to Receive",'<>0');`
- codeunit/Codeunit80.txt:264 [data_or_transaction] `SalesLine.SETRANGE("Return Receipt No.",'');`
- codeunit/Codeunit80.txt:269 [branch] `IF Receive THEN`
- codeunit/Codeunit80.txt:271 [branch] `IF Receive AND NOT (WhseReceive OR WhseShip OR InvtPickPutaway) THEN`
- codeunit/Codeunit80.txt:275 [branch] `IF NOT (Ship OR Invoice OR Receive) THEN`
- codeunit/Codeunit80.txt:276 [branch] `IF NOT OnlyAssgntPosting THEN`
- codeunit/Codeunit80.txt:277 [data_or_transaction] `ERROR(Text001);`
- codeunit/Codeunit80.txt:279 [branch] `IF ("Shipping Advice" = "Shipping Advice"::Complete) AND Ship THEN`
- codeunit/Codeunit80.txt:287 [branch] `IF Ship AND ("Shipping No." = '') THEN`
- codeunit/Codeunit80.txt:291 [data_or_transaction] `TESTFIELD("Shipping No. Series");`
- codeunit/Codeunit80.txt:296 [branch] `IF Receive AND ("Return Receipt No." = '') THEN`
- codeunit/Codeunit80.txt:300 [data_or_transaction] `TESTFIELD("Return Receipt No. Series");`
- codeunit/Codeunit80.txt:307 [branch] `IF Invoice AND ("Posting No." = '') THEN`
- codeunit/Codeunit80.txt:309 [branch] `IF ("No. Series" <> '') OR ("Document Type" = "Document Type"::Order) THEN`
- codeunit/Codeunit80.txt:310 [data_or_transaction] `TESTFIELD("Posting No. Series");`
- codeunit/Codeunit80.txt:312 [branch] `IF ("No. Series" <> "Posting No. Series") OR ("Document Type" = "Document Type"::Order) THEN`
- codeunit/Codeunit80.txt:319 [data_or_transaction] `"LSales Header".SETFILTER("Document Type",'%1|%2',"LSales Header"."Document Type"::Invoice,`
- codeunit/Codeunit80.txt:321 [data_or_transaction] `"LSales Header".SETFILTER("Posting No.",'<>''''');`
- codeunit/Codeunit80.txt:322 [data_or_transaction] `"LSales Header".SETFILTER("Tax Invoice No.",'<>''''');`
- codeunit/Codeunit80.txt:323 [data_or_transaction] `"LSales Header".SETFILTER("Tax Invoice No. Series","Tax Invoice No. Series");`
- codeunit/Codeunit80.txt:325 [branch] `IF "Tax Invoice No. Series" = SalesSetup."Standard Invoice Tax Nos." THEN  //AGC`
- codeunit/Codeunit80.txt:327 [data_or_transaction] `"LSales Header".SETRANGE("Code Transaction","Code Transaction");`
- codeunit/Codeunit80.txt:328 [data_or_transaction] `"LSales Header".SETRANGE("Code Status","Code Status");`
- codeunit/Codeunit80.txt:330 [data_or_transaction, branch] `IF "LSales Header".FIND('-') THEN`
- codeunit/Codeunit80.txt:335 [branch] `IF "LStarting Date" < "LNo. Series Line"."Starting Date" THEN`
- codeunit/Codeunit80.txt:337 [data_or_transaction] `"LSales Header".SETFILTER("Posting Date",'%1..%2',"LStarting Date","Posting Date");`
- codeunit/Codeunit80.txt:338 [data_or_transaction, branch] `IF "LSales Header".FIND('-') THEN`
- codeunit/Codeunit80.txt:351 [branch] `IF ("Posting No." = '') THEN`
- codeunit/Codeunit80.txt:356 [branch] `IF (("Document Type" = "Document Type"::Order)OR("Document Type" = "Document Type"::Invoice)) THEN`
- codeunit/Codeunit80.txt:360 [branch] `IF ("Tax Invoice No. Series"<>'') THEN`
- codeunit/Codeunit80.txt:365 [branch] `IF "Tax Invoice No. Series" = SalesSetup."Standard Invoice Tax Nos."  THEN //AGC`
- codeunit/Codeunit80.txt:375 [branch] `ELSE IF Invoice AND ("Posting No." <> '') THEN`
- codeunit/Codeunit80.txt:381 [branch] `IF ("Tax Invoice No. Series"<>'') THEN`
- codeunit/Codeunit80.txt:386 [branch] `IF "Tax Invoice No. Series" = SalesSetup."Standard Invoice Tax Nos."  THEN //AGC`
- codeunit/Codeunit80.txt:397 [branch] `IF ("Tax Invoice No. Series" <> '') AND ("Tax Invoice No." <> '') AND ("Document Type" = "Document Type"::Order) THEN BEGIN`
- codeunit/Codeunit80.txt:403 [branch] `IF NOT ItemChargeAssgntOnly THEN BEGIN`
- codeunit/Codeunit80.txt:405 [data_or_transaction] `SalesLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit80.txt:406 [data_or_transaction] `SalesLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit80.txt:407 [data_or_transaction] `SalesLine.SETFILTER("Purch. Order Line No.",'<>0');`
- codeunit/Codeunit80.txt:408 [branch] `IF NOT SalesLine.ISEMPTY THEN BEGIN`
- codeunit/Codeunit80.txt:410 [branch] `IF Ship THEN BEGIN`
- codeunit/Codeunit80.txt:412 [branch] `REPEAT`
- codeunit/Codeunit80.txt:413 [branch] `IF PurchOrderHeader."No." <> SalesLine."Purchase Order No." THEN BEGIN`
- codeunit/Codeunit80.txt:417 [data_or_transaction] `PurchOrderHeader.TESTFIELD("Pay-to Vendor No.");`
- codeunit/Codeunit80.txt:419 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Release Purchase Document",PurchOrderHeader);`
- codeunit/Codeunit80.txt:420 [branch] `IF PurchOrderHeader."Receiving No." = '' THEN BEGIN`
- codeunit/Codeunit80.txt:421 [data_or_transaction] `PurchOrderHeader.TESTFIELD("Receiving No. Series");`
- codeunit/Codeunit80.txt:428 [branch] `UNTIL SalesLine.NEXT = 0;`
- codeunit/Codeunit80.txt:434 [branch] `IF "Code Status" = '' THEN`
- codeunit/Codeunit80.txt:438 [branch] `IF ModifyHeader THEN BEGIN`
- codeunit/Codeunit80.txt:448 [data_or_transaction] `SalesLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit80.txt:449 [data_or_transaction] `SalesLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit80.txt:463 [branch] `IF Ship OR Receive THEN`
- codeunit/Codeunit80.txt:466 [branch] `IF ("Sell-to IC Partner Code" <> '') AND ICPartner.GET("Sell-to IC Partner Code") THEN`
- codeunit/Codeunit80.txt:467 [data_or_transaction] `ICPartner.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit80.txt:468 [branch] `IF ("Bill-to IC Partner Code" <> '') AND ICPartner.GET("Bill-to IC Partner Code") THEN`
- codeunit/Codeunit80.txt:469 [data_or_transaction] `ICPartner.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit80.txt:477 [branch] `IF "IC Direction" = "IC Direction"::Incoming THEN BEGIN`
- codeunit/Codeunit80.txt:478 [data_or_transaction] `ICHandledInboxTransaction.SETRANGE("Document No.","External Document No.");`
- codeunit/Codeunit80.txt:480 [data_or_transaction] `ICHandledInboxTransaction.SETRANGE("IC Partner Code",Cust."IC Partner Code");`
- codeunit/Codeunit80.txt:482 [branch] `IF ICHandledInboxTransaction.FINDFIRST THEN BEGIN`
- codeunit/Codeunit80.txt:483 [state_assignment] `ICHandledInboxTransaction.Status := ICHandledInboxTransaction.Status::Posted;`
- codeunit/Codeunit80.txt:493 [branch] `IF ("Currency Code" = '') THEN BEGIN`
- codeunit/Codeunit80.txt:494 [branch] `IF ("Document Type" = "Document Type"::Order) AND Invoice THEN BEGIN`
- codeunit/Codeunit80.txt:495 [data_or_transaction] `SalesLine_var_new.SETRANGE(SalesLine_var_new."Document Type","Document Type");`
- codeunit/Codeunit80.txt:496 [data_or_transaction] `SalesLine_var_new.SETRANGE(SalesLine_var_new."Document No.","No.");`
- codeunit/Codeunit80.txt:497 [branch] `IF SalesLine_var_new.FINDFIRST THEN`
- codeunit/Codeunit80.txt:499 [branch] `REPEAT`
- codeunit/Codeunit80.txt:500 [branch] `IF (SalesLine_var_new.Quantity > 0) THEN BEGIN`
- codeunit/Codeunit80.txt:504 [branch] `UNTIL SalesLine_var_new.NEXT = 0;`
- codeunit/Codeunit80.txt:510 [branch] `IF ("Document Type" = "Document Type"::Order) AND Invoice THEN BEGIN`
- codeunit/Codeunit80.txt:511 [branch] `IF (vat_allcalculate > 250000) AND (vat_allcalculate <= 1000000) THEN BEGIN`
- codeunit/Codeunit80.txt:513 [branch] `END ELSE IF (vat_allcalculate > 1000000) THEN BEGIN`
- codeunit/Codeunit80.txt:515 [branch] `END ELSE`
- codeunit/Codeunit80.txt:524 [branch] `IF RECORDLEVELLOCKING THEN BEGIN`
- codeunit/Codeunit80.txt:525 [branch] `IF WhseReceive THEN`
- codeunit/Codeunit80.txt:527 [branch] `IF WhseShip THEN`
- codeunit/Codeunit80.txt:530 [branch] `IF WhseReference <> 0 THEN`
- codeunit/Codeunit80.txt:538 [branch] `IF GLEntry.FINDLAST THEN;`
- codeunit/Codeunit80.txt:540 [branch] `IF ("Currency Code" = '') THEN BEGIN`
- codeunit/Codeunit80.txt:541 [branch] `IF ("Document Type" = "Document Type"::Order) AND Invoice THEN BEGIN`
- codeunit/Codeunit80.txt:542 [branch] `IF (beamaterai <> 0) THEN BEGIN`
- codeunit/Codeunit80.txt:543 [data_or_transaction] `GLEntry.VALIDATE(GLEntry.Amount,(GLEntry.Amount + beamaterai));`
- codeunit/Codeunit80.txt:544 [data_or_transaction] `GLEntry.VALIDATE(GLEntry."Debit Amount",(GLEntry."Debit Amount" + beamaterai));`
- codeunit/Codeunit80.txt:559 [branch] `IF Ship THEN BEGIN`
- codeunit/Codeunit80.txt:563 [branch] `IF DropShipOrder THEN BEGIN`
- codeunit/Codeunit80.txt:570 [data_or_transaction] `SalesShptHeader.TRANSFERFIELDS(SalesHeader);`
- codeunit/Codeunit80.txt:581 [data_or_transaction] `tCust.SETRANGE("No.", SalesShptHeader."Sell-to Customer No.");`
- codeunit/Codeunit80.txt:582 [branch] `IF tCust.FINDFIRST THEN`
- codeunit/Codeunit80.txt:595 [branch] `IF "Document Type" = "Document Type"::Order THEN BEGIN`
- codeunit/Codeunit80.txt:598 [branch] `IF SalesSetup."Ext. Doc. No. Mandatory" THEN`
- codeunit/Codeunit80.txt:599 [data_or_transaction] `TESTFIELD("External Document No.");`
- codeunit/Codeunit80.txt:607 [branch] `IF WhseShip THEN`
- codeunit/Codeunit80.txt:648 [branch] `IF (SalesHeader.IsDtm = TRUE) THEN BEGIN`
- codeunit/Codeunit80.txt:667 [branch] `IF WhseShip THEN`
- codeunit/Codeunit80.txt:669 [branch] `ELSE`
- codeunit/Codeunit80.txt:676 [branch] `IF SalesSetup."Copy Comments Order to Shpt." THEN BEGIN`
- codeunit/Codeunit80.txt:678 [branch] `IF WhseShip THEN`
- codeunit/Codeunit80.txt:682 [data_or_transaction] `tWCL.SETRANGE("Table Name", tWCL."Table Name"::"Whse. Shipment");`
- codeunit/Codeunit80.txt:683 [data_or_transaction] `tWCL.SETRANGE(Type, tWCL.Type::" ");`
- codeunit/Codeunit80.txt:684 [data_or_transaction] `tWCL.SETRANGE("No.", TempWhseShptHeader."No.");`
- codeunit/Codeunit80.txt:685 [data_or_transaction, branch] `IF tWCL.FIND('-') THEN`
- codeunit/Codeunit80.txt:686 [branch] `REPEAT`
- codeunit/Codeunit80.txt:698 [branch] `UNTIL tWCL.NEXT = 0;`
- codeunit/Codeunit80.txt:700 [branch] `ELSE`
- codeunit/Codeunit80.txt:707 [branch] `IF WhseShip THEN BEGIN`
- codeunit/Codeunit80.txt:712 [branch] `IF WhseReceive THEN BEGIN`
- codeunit/Codeunit80.txt:730 [branch] `IF Receive THEN`
- codeunit/Codeunit80.txt:735 [data_or_transaction] `ReturnRcptHeader.TRANSFERFIELDS(SalesHeader);`
- codeunit/Codeunit80.txt:737 [branch] `IF "Document Type" = "Document Type"::"Return Order" THEN BEGIN`
- codeunit/Codeunit80.txt:742 [data_or_transaction] `tPBH.SETFILTER("Whse. Recpt. No.", TempWhseRcptHeader."No.");`
- codeunit/Codeunit80.txt:743 [branch] `IF tPBH.FINDFIRST THEN`
- codeunit/Codeunit80.txt:749 [branch] `IF SalesSetup."Ext. Doc. No. Mandatory" THEN`
- codeunit/Codeunit80.txt:750 [data_or_transaction] `TESTFIELD("External Document No.");`
- codeunit/Codeunit80.txt:756 [data_or_transaction] `ReturnRcptHeader.INSERT(TRUE);`
- codeunit/Codeunit80.txt:762 [branch] `IF SalesSetup."Copy Cmts Ret.Ord. to Ret.Rcpt" THEN BEGIN`
- codeunit/Codeunit80.txt:768 [branch] `IF WhseReceive THEN BEGIN`
- codeunit/Codeunit80.txt:772 [branch] `IF WhseShip THEN BEGIN`
- codeunit/Codeunit80.txt:779 [branch] `IF Invoice THEN`
- codeunit/Codeunit80.txt:780 [branch] `IF "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] THEN BEGIN`
- codeunit/Codeunit80.txt:782 [data_or_transaction] `SalesInvHeader.TRANSFERFIELDS(SalesHeader);`
- codeunit/Codeunit80.txt:786 [branch] `IF (SalesHeader.TTF) OR (SalesHeader.CODJT) THEN`
- codeunit/Codeunit80.txt:794 [branch] `IF "Document Type" = "Document Type"::Order THEN BEGIN`
- codeunit/Codeunit80.txt:796 [branch] `IF SalesSetup."Ext. Doc. No. Mandatory" THEN`
- codeunit/Codeunit80.txt:797 [data_or_transaction] `TESTFIELD("External Document No.");`
- codeunit/Codeunit80.txt:802 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:805 [branch] `IF "Posting No." <> '' THEN BEGIN`
- codeunit/Codeunit80.txt:817 [branch] `IF Cust.GET("Sell-to Customer No.") AND (Cust."Collector Code"<>'') THEN`
- codeunit/Codeunit80.txt:822 [branch] `IF Cust."Coordinator Code" <> ''  THEN`
- codeunit/Codeunit80.txt:840 [branch] `IF SalesSetup."Copy Comments Order to Invoice" THEN BEGIN`
- codeunit/Codeunit80.txt:849 [branch] `END ELSE BEGIN // Credit Memo`
- codeunit/Codeunit80.txt:851 [data_or_transaction] `SalesCrMemoHeader.TRANSFERFIELDS(SalesHeader);`
- codeunit/Codeunit80.txt:852 [branch] `IF "Document Type" = "Document Type"::"Return Order" THEN BEGIN`
- codeunit/Codeunit80.txt:854 [branch] `IF SalesSetup."Ext. Doc. No. Mandatory" THEN`
- codeunit/Codeunit80.txt:855 [data_or_transaction] `TESTFIELD("External Document No.");`
- codeunit/Codeunit80.txt:860 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:863 [branch] `IF "Posting No." <> '' THEN BEGIN`
- codeunit/Codeunit80.txt:877 [branch] `IF SalesSetup."Copy Cmts Ret.Ord. to Cr. Memo" THEN BEGIN`
- codeunit/Codeunit80.txt:901 [data_or_transaction] `SalesLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit80.txt:902 [data_or_transaction] `SalesLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit80.txt:913 [branch] `IF SalesLine.FINDSET THEN`
- codeunit/Codeunit80.txt:914 [branch] `REPEAT`
- codeunit/Codeunit80.txt:915 [branch] `IF SalesLine.Type = SalesLine.Type::Item THEN`
- codeunit/Codeunit80.txt:922 [branch] `IF SalesLine.Type = SalesLine.Type::"Charge (Item)" THEN BEGIN`
- codeunit/Codeunit80.txt:923 [data_or_transaction] `SalesLine.TESTFIELD(Amount);`
- codeunit/Codeunit80.txt:924 [data_or_transaction] `SalesLine.TESTFIELD("Job No.",'');`
- codeunit/Codeunit80.txt:925 [data_or_transaction] `SalesLine.TESTFIELD("Job Contract Entry No.",0);`
- codeunit/Codeunit80.txt:927 [branch] `IF SalesLine.Type = SalesLine.Type::Item THEN`
- codeunit/Codeunit80.txt:929 [branch] `IF SalesLine."Qty. per Unit of Measure" = 0 THEN`
- codeunit/Codeunit80.txt:931 [branch] `CASE "Document Type" OF`
- codeunit/Codeunit80.txt:933 [data_or_transaction] `SalesLine.TESTFIELD("Return Qty. to Receive",0);`
- codeunit/Codeunit80.txt:936 [branch] `IF SalesLine."Shipment No." = '' THEN`
- codeunit/Codeunit80.txt:937 [data_or_transaction] `SalesLine.TESTFIELD("Qty. to Ship",SalesLine.Quantity);`
- codeunit/Codeunit80.txt:938 [data_or_transaction] `SalesLine.TESTFIELD("Return Qty. to Receive",0);`
- codeunit/Codeunit80.txt:939 [data_or_transaction] `SalesLine.TESTFIELD("Qty. to Invoice",SalesLine.Quantity);`
- codeunit/Codeunit80.txt:942 [data_or_transaction] `SalesLine.TESTFIELD("Qty. to Ship",0);`
- codeunit/Codeunit80.txt:945 [branch] `IF SalesLine."Return Receipt No." = '' THEN`
- codeunit/Codeunit80.txt:946 [data_or_transaction] `SalesLine.TESTFIELD("Return Qty. to Receive",SalesLine.Quantity);`
- codeunit/Codeunit80.txt:947 [data_or_transaction] `SalesLine.TESTFIELD("Qty. to Ship",0);`
- codeunit/Codeunit80.txt:948 [data_or_transaction] `SalesLine.TESTFIELD("Qty. to Invoice",SalesLine.Quantity);`
- codeunit/Codeunit80.txt:954 [branch] `IF Ship THEN`
- codeunit/Codeunit80.txt:957 [branch] `IF NOT (Ship OR RoundingLineInserted) THEN BEGIN`
- codeunit/Codeunit80.txt:961 [branch] `IF NOT (Receive OR RoundingLineInserted) THEN BEGIN`
- codeunit/Codeunit80.txt:971 [branch] `IF SalesLine."Job Contract Entry No." > 0 THEN`
- codeunit/Codeunit80.txt:973 [branch] `IF SalesLine.Type = SalesLine.Type::Resource THEN`
- codeunit/Codeunit80.txt:976 [branch] `IF SalesLine.Type = SalesLine.Type::"Fixed Asset" THEN BEGIN`
- codeunit/Codeunit80.txt:977 [data_or_transaction] `SalesLine.TESTFIELD("Job No.",'');`
- codeunit/Codeunit80.txt:978 [data_or_transaction] `SalesLine.TESTFIELD("Depreciation Book Code");`
- codeunit/Codeunit80.txt:980 [data_or_transaction] `DeprBook.TESTFIELD("G/L Integration - Disposal",TRUE);`
- codeunit/Codeunit80.txt:982 [data_or_transaction] `FA.TESTFIELD("Budgeted Asset",FALSE);`
- codeunit/Codeunit80.txt:983 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:984 [data_or_transaction] `SalesLine.TESTFIELD("Depreciation Book Code",'');`
- codeunit/Codeunit80.txt:985 [data_or_transaction, branch] `SalesLine.TESTFIELD("Depr. until FA Posting Date",FALSE);`
- codeunit/Codeunit80.txt:986 [data_or_transaction] `SalesLine.TESTFIELD("FA Posting Date",0D);`
- codeunit/Codeunit80.txt:987 [data_or_transaction] `SalesLine.TESTFIELD("Duplicate in Depreciation Book",'');`
- codeunit/Codeunit80.txt:988 [data_or_transaction] `SalesLine.TESTFIELD("Use Duplication List",FALSE);`
- codeunit/Codeunit80.txt:991 [branch] `IF ("Document Type" = "Document Type"::Invoice) AND (SalesLine."Shipment No." <> '') THEN BEGIN`
- codeunit/Codeunit80.txt:998 [branch] `IF ("Document Type" = "Document Type"::"Credit Memo") AND (SalesLine."Return Receipt No." <> '') THEN BEGIN`
- codeunit/Codeunit80.txt:1005 [branch] `IF Invoice THEN BEGIN`
- codeunit/Codeunit80.txt:1006 [branch] `IF ABS(SalesLine."Qty. to Invoice") > ABS(SalesLine.MaxQtyToInvoice) THEN`
- codeunit/Codeunit80.txt:1008 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:1013 [branch] `IF (SalesLine.Type = SalesLine.Type::Item) AND (SalesLine."No." <> '') THEN BEGIN`
- codeunit/Codeunit80.txt:1015 [branch] `IF (Item."Costing Method" = Item."Costing Method"::Standard) AND NOT SalesLine.IsShipment THEN`
- codeunit/Codeunit80.txt:1019 [branch] `IF SalesLine."Qty. to Invoice" + SalesLine."Quantity Invoiced" <> SalesLine.Quantity THEN`
- codeunit/Codeunit80.txt:1022 [branch] `IF SalesLine.Quantity = 0 THEN`
- codeunit/Codeunit80.txt:1023 [data_or_transaction] `SalesLine.TESTFIELD(Amount,0)`
- codeunit/Codeunit80.txt:1024 [branch] `ELSE BEGIN`
- codeunit/Codeunit80.txt:1025 [data_or_transaction] `SalesLine.TESTFIELD("No.");`
- codeunit/Codeunit80.txt:1026 [data_or_transaction] `SalesLine.TESTFIELD(Type);`
- codeunit/Codeunit80.txt:1027 [data_or_transaction] `SalesLine.TESTFIELD("Gen. Bus. Posting Group");`
- codeunit/Codeunit80.txt:1028 [data_or_transaction] `SalesLine.TESTFIELD("Gen. Prod. Posting Group");`
- codeunit/Codeunit80.txt:1036 [branch] `IF SalesLine."Drop Shipment" THEN BEGIN`
- codeunit/Codeunit80.txt:1037 [branch] `IF SalesLine.Type <> SalesLine.Type::Item THEN`
- codeunit/Codeunit80.txt:1038 [data_or_transaction] `SalesLine.TESTFIELD("Drop Shipment",FALSE);`
- codeunit/Codeunit80.txt:1039 [branch] `IF (SalesLine."Qty. to Ship" <> 0) AND (SalesLine."Purch. Order Line No." = 0) THEN`
- codeunit/Codeunit80.txt:1040 [data_or_transaction] `ERROR(`
- codeunit/Codeunit80.txt:1049 [branch] `IF NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN BEGIN`
- codeunit/Codeunit80.txt:1058 [branch] `IF NOT SalesLine."Prepayment Line" THEN BEGIN`
- codeunit/Codeunit80.txt:1059 [branch] `IF Invoice THEN`
- codeunit/Codeunit80.txt:1060 [branch] `IF SalesLine."Qty. to Invoice" = 0 THEN`
- codeunit/Codeunit80.txt:1062 [branch] `ELSE`
- codeunit/Codeunit80.txt:1067 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN BEGIN`
- codeunit/Codeunit80.txt:1068 [branch] `IF ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Return Qty. to Receive") THEN BEGIN`
- codeunit/Codeunit80.txt:1070 [branch] `CASE "Document Type" OF`
- codeunit/Codeunit80.txt:1074 [data_or_transaction] `ReturnRcptLine.SETRANGE("Return Order No.",SalesLine."Document No.");`
- codeunit/Codeunit80.txt:1075 [data_or_transaction] `ReturnRcptLine.SETRANGE("Return Order Line No.",SalesLine."Line No.");`
- codeunit/Codeunit80.txt:1079 [data_or_transaction] `ReturnRcptLine.SETRANGE("Document No.",SalesLine."Return Receipt No.");`
- codeunit/Codeunit80.txt:1080 [data_or_transaction] `ReturnRcptLine.SETRANGE("Line No.",SalesLine."Return Receipt Line No.");`
- codeunit/Codeunit80.txt:1083 [data_or_transaction] `ReturnRcptLine.SETFILTER("Return Qty. Rcd. Not Invd.",'<>0');`
- codeunit/Codeunit80.txt:1084 [data_or_transaction, branch] `IF ReturnRcptLine.FIND('-') THEN BEGIN`
- codeunit/Codeunit80.txt:1086 [branch] `REPEAT`
- codeunit/Codeunit80.txt:1087 [branch] `IF TrackingSpecificationExists THEN BEGIN  // Item Tracking`
- codeunit/Codeunit80.txt:1090 [branch] `END ELSE`
- codeunit/Codeunit80.txt:1092 [data_or_transaction] `ReturnRcptLine.TESTFIELD("Sell-to Customer No.",SalesLine."Sell-to Customer No.");`
- codeunit/Codeunit80.txt:1093 [data_or_transaction] `ReturnRcptLine.TESTFIELD(Type,SalesLine.Type);`
- codeunit/Codeunit80.txt:1094 [data_or_transaction] `ReturnRcptLine.TESTFIELD("No.",SalesLine."No.");`
- codeunit/Codeunit80.txt:1095 [data_or_transaction] `ReturnRcptLine.TESTFIELD("Gen. Bus. Posting Group",SalesLine."Gen. Bus. Posting Group");`
- codeunit/Codeunit80.txt:1096 [data_or_transaction] `ReturnRcptLine.TESTFIELD("Gen. Prod. Posting Group",SalesLine."Gen. Prod. Posting Group");`
- codeunit/Codeunit80.txt:1097 [data_or_transaction] `ReturnRcptLine.TESTFIELD("Job No.",SalesLine."Job No.");`
- codeunit/Codeunit80.txt:1098 [data_or_transaction] `ReturnRcptLine.TESTFIELD("Unit of Measure Code",SalesLine."Unit of Measure Code");`
- codeunit/Codeunit80.txt:1099 [data_or_transaction] `ReturnRcptLine.TESTFIELD("Variant Code",SalesLine."Variant Code");`
- codeunit/Codeunit80.txt:1100 [branch] `IF SalesLine."Qty. to Invoice" * ReturnRcptLine.Quantity < 0 THEN`
- codeunit/Codeunit80.txt:1102 [branch] `IF TrackingSpecificationExists THEN BEGIN  // Item Tracking`
- codeunit/Codeunit80.txt:1105 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:1116 [branch] `IF TrackingSpecificationExists THEN`
- codeunit/Codeunit80.txt:1130 [branch] `IF SalesLine.Type = SalesLine.Type::Item THEN`
- codeunit/Codeunit80.txt:1138 [branch] `IF TrackingSpecificationExists THEN`
- codeunit/Codeunit80.txt:1140 [branch] `ELSE`
- codeunit/Codeunit80.txt:1143 [branch] `UNTIL EndLoop;`
- codeunit/Codeunit80.txt:1144 [branch] `END ELSE`
- codeunit/Codeunit80.txt:1145 [data_or_transaction] `ERROR(`
- codeunit/Codeunit80.txt:1150 [branch] `IF ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Return Qty. to Receive") THEN BEGIN`
- codeunit/Codeunit80.txt:1151 [branch] `IF "Document Type" = "Document Type"::"Credit Memo" THEN`
- codeunit/Codeunit80.txt:1152 [data_or_transaction] `ERROR(`
- codeunit/Codeunit80.txt:1155 [data_or_transaction] `ERROR(Text037);`
- codeunit/Codeunit80.txt:1157 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:1158 [branch] `IF ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Qty. to Ship") THEN BEGIN`
- codeunit/Codeunit80.txt:1160 [branch] `CASE "Document Type" OF`
- codeunit/Codeunit80.txt:1164 [data_or_transaction] `SalesShptLine.SETRANGE("Order No.",SalesLine."Document No.");`
- codeunit/Codeunit80.txt:1165 [data_or_transaction] `SalesShptLine.SETRANGE("Order Line No.",SalesLine."Line No.");`
- codeunit/Codeunit80.txt:1169 [data_or_transaction] `SalesShptLine.SETRANGE("Document No.",SalesLine."Shipment No.");`
- codeunit/Codeunit80.txt:1170 [data_or_transaction] `SalesShptLine.SETRANGE("Line No.",SalesLine."Shipment Line No.");`
- codeunit/Codeunit80.txt:1174 [branch] `IF NOT TrackingSpecificationExists THEN`
- codeunit/Codeunit80.txt:1177 [data_or_transaction] `SalesShptLine.SETFILTER("Qty. Shipped Not Invoiced",'<>0');`
- codeunit/Codeunit80.txt:1178 [branch] `IF SalesShptLine.FINDFIRST THEN BEGIN`
- codeunit/Codeunit80.txt:1180 [branch] `REPEAT`
- codeunit/Codeunit80.txt:1188 [data_or_transaction] `SalesShptLine.TESTFIELD("Sell-to Customer No.",SalesLine."Sell-to Customer No.");`
- codeunit/Codeunit80.txt:1189 [data_or_transaction] `SalesShptLine.TESTFIELD(Type,SalesLine.Type);`
- codeunit/Codeunit80.txt:1190 [data_or_transaction] `SalesShptLine.TESTFIELD("No.",SalesLine."No.");`
- codeunit/Codeunit80.txt:1191 [data_or_transaction] `SalesShptLine.TESTFIELD("Gen. Bus. Posting Group",SalesLine."Gen. Bus. Posting Group");`
- codeunit/Codeunit80.txt:1192 [data_or_transaction] `SalesShptLine.TESTFIELD("Gen. Prod. Posting Group",SalesLine."Gen. Prod. Posting Group");`
- codeunit/Codeunit80.txt:1193 [data_or_transaction] `SalesShptLine.TESTFIELD("Job No.",SalesLine."Job No.");`
- codeunit/Codeunit80.txt:1194 [data_or_transaction] `SalesShptLine.TESTFIELD("Unit of Measure Code",SalesLine."Unit of Measure Code");`
- codeunit/Codeunit80.txt:1195 [data_or_transaction] `SalesShptLine.TESTFIELD("Variant Code",SalesLine."Variant Code");`
- codeunit/Codeunit80.txt:1196 [branch] `IF -SalesLine."Qty. to Invoice" * SalesShptLine.Quantity < 0 THEN`

### Codeunit 5760 / object scope
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:62 [data_or_transaction] `SETRANGE("No.","No.");`
- codeunit/Codeunit5760.txt:63 [data_or_transaction] `SETFILTER("Qty. to Receive",'>0');`
- codeunit/Codeunit5760.txt:64 [data_or_transaction, branch] `IF FIND('-') THEN`
- codeunit/Codeunit5760.txt:65 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:66 [data_or_transaction] `TESTFIELD("Unit of Measure Code");`
- codeunit/Codeunit5760.txt:69 [branch] `IF WhseRqst."Document Status" <> WhseRqst."Document Status"::Released THEN`
- codeunit/Codeunit5760.txt:70 [data_or_transaction] `ERROR(Text000,"Source Document","Source No.");`
- codeunit/Codeunit5760.txt:73 [branch] `IF Rec_Loc.Ownership THEN`
- codeunit/Codeunit5760.txt:74 [data_or_transaction] `TESTFIELD(Owner);`
- codeunit/Codeunit5760.txt:76 [branch] `UNTIL NEXT = 0`
- codeunit/Codeunit5760.txt:77 [branch] `ELSE`
- codeunit/Codeunit5760.txt:78 [data_or_transaction] `ERROR(Text001);`
- codeunit/Codeunit5760.txt:86 [data_or_transaction] `WhseRcptHeader.TESTFIELD("Posting Date");`
- codeunit/Codeunit5760.txt:88 [branch] `IF WhseRcptHeader."Receiving No." = '' THEN BEGIN`
- codeunit/Codeunit5760.txt:89 [data_or_transaction] `WhseRcptHeader.TESTFIELD("Receiving No. Series");`
- codeunit/Codeunit5760.txt:99 [data_or_transaction] `FINDSET(TRUE,TRUE);`
- codeunit/Codeunit5760.txt:100 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:101 [data_or_transaction] `SETRANGE("Source Type","Source Type");`
- codeunit/Codeunit5760.txt:102 [data_or_transaction] `SETRANGE("Source Subtype","Source Subtype");`
- codeunit/Codeunit5760.txt:103 [data_or_transaction] `SETRANGE("Source No.","Source No.");`
- codeunit/Codeunit5760.txt:113 [branch] `IF FINDLAST THEN;`
- codeunit/Codeunit5760.txt:114 [data_or_transaction] `SETRANGE("Source Type");`
- codeunit/Codeunit5760.txt:115 [data_or_transaction] `SETRANGE("Source Subtype");`
- codeunit/Codeunit5760.txt:116 [data_or_transaction] `SETRANGE("Source No.");`
- codeunit/Codeunit5760.txt:117 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit5760.txt:121 [branch] `IF PutAwayRequired AND NOT Location."Use Put-away Worksheet" THEN`
- codeunit/Codeunit5760.txt:132 [branch] `CASE "Source Type" OF`
- codeunit/Codeunit5760.txt:147 [branch] `IF GenJnlCheckLine.DateNotAllowed("Posting Date") THEN`
- codeunit/Codeunit5760.txt:159 [branch] `CASE "Source Type" OF`
- codeunit/Codeunit5760.txt:167 [data_or_transaction] `PurchHeader.VALIDATE("Posting Date",WhseRcptHeader."Posting Date");`
- codeunit/Codeunit5760.txt:172 [branch] `IF WhseRcptHeader."Vendor Shipment No." <> '' THEN BEGIN`
- codeunit/Codeunit5760.txt:176 [branch] `IF ModifyHeader THEN`
- codeunit/Codeunit5760.txt:186 [data_or_transaction] `SalesHeader.VALIDATE("Posting Date",WhseRcptHeader."Posting Date");`
- codeunit/Codeunit5760.txt:190 [branch] `IF WhseRcptHeader."Vendor Shipment No." <> '' THEN BEGIN`
- codeunit/Codeunit5760.txt:194 [branch] `IF ModifyHeader THEN`
- codeunit/Codeunit5760.txt:203 [data_or_transaction] `TransHeader.VALIDATE("Posting Date",WhseRcptHeader."Posting Date");`
- codeunit/Codeunit5760.txt:206 [branch] `IF WhseRcptHeader."Vendor Shipment No." <> '' THEN BEGIN`
- codeunit/Codeunit5760.txt:210 [branch] `IF ModifyHeader THEN`
- codeunit/Codeunit5760.txt:226 [branch] `CASE "Source Type" OF`
- codeunit/Codeunit5760.txt:229 [data_or_transaction] `PurchLine.SETRANGE("Document Type","Source Subtype");`
- codeunit/Codeunit5760.txt:230 [data_or_transaction] `PurchLine.SETRANGE("Document No.","Source No.");`
- codeunit/Codeunit5760.txt:231 [data_or_transaction, branch] `IF PurchLine.FIND('-') THEN`
- codeunit/Codeunit5760.txt:232 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:233 [data_or_transaction] `SETRANGE("Source Line No.",PurchLine."Line No.");`
- codeunit/Codeunit5760.txt:234 [branch] `IF FINDFIRST THEN BEGIN`
- codeunit/Codeunit5760.txt:235 [branch] `IF "Source Document" = "Source Document"::"Purchase Order" THEN BEGIN`
- codeunit/Codeunit5760.txt:237 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:238 [data_or_transaction] `PurchLine.VALIDATE("Qty. to Receive","Qty. to Receive")`
- codeunit/Codeunit5760.txt:239 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5760.txt:241 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:242 [data_or_transaction] `PurchLine.VALIDATE("Return Qty. to Ship",-"Qty. to Receive");`
- codeunit/Codeunit5760.txt:244 [branch] `IF PurchLine."Bin Code" <> "Bin Code" THEN BEGIN`
- codeunit/Codeunit5760.txt:248 [branch] `END ELSE`
- codeunit/Codeunit5760.txt:249 [branch] `IF "Source Document" = "Source Document"::"Purchase Order" THEN BEGIN`
- codeunit/Codeunit5760.txt:251 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:252 [data_or_transaction] `PurchLine.VALIDATE("Qty. to Receive",0);`
- codeunit/Codeunit5760.txt:253 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5760.txt:255 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:256 [data_or_transaction] `PurchLine.VALIDATE("Return Qty. to Ship",0);`
- codeunit/Codeunit5760.txt:258 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:260 [branch] `UNTIL PurchLine.NEXT = 0;`
- codeunit/Codeunit5760.txt:264 [data_or_transaction] `SalesLine.SETRANGE("Document Type","Source Subtype");`
- codeunit/Codeunit5760.txt:265 [data_or_transaction] `SalesLine.SETRANGE("Document No.","Source No.");`
- codeunit/Codeunit5760.txt:266 [data_or_transaction, branch] `IF SalesLine.FIND('-') THEN`
- codeunit/Codeunit5760.txt:267 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:268 [data_or_transaction] `SETRANGE("Source Line No.",SalesLine."Line No.");`
- codeunit/Codeunit5760.txt:269 [branch] `IF FINDFIRST THEN BEGIN`
- codeunit/Codeunit5760.txt:270 [branch] `IF "Source Document" = "Source Document"::"Sales Order" THEN BEGIN`
- codeunit/Codeunit5760.txt:272 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:273 [data_or_transaction] `SalesLine.VALIDATE("Qty. to Ship",-"Qty. to Receive");`
- codeunit/Codeunit5760.txt:274 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5760.txt:276 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:277 [data_or_transaction] `SalesLine.VALIDATE("Return Qty. to Receive","Qty. to Receive");`
- codeunit/Codeunit5760.txt:279 [branch] `IF SalesLine."Bin Code" <> "Bin Code" THEN BEGIN`
- codeunit/Codeunit5760.txt:283 [branch] `END ELSE`
- codeunit/Codeunit5760.txt:284 [branch] `IF "Source Document" = "Source Document"::"Sales Order" THEN BEGIN`
- codeunit/Codeunit5760.txt:286 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:287 [data_or_transaction] `SalesLine.VALIDATE("Qty. to Ship",0);`
- codeunit/Codeunit5760.txt:288 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5760.txt:290 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:291 [data_or_transaction] `SalesLine.VALIDATE("Return Qty. to Receive",0);`
- codeunit/Codeunit5760.txt:293 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:295 [branch] `UNTIL SalesLine.NEXT = 0;`
- codeunit/Codeunit5760.txt:299 [data_or_transaction] `TransLine.SETRANGE("Document No.","Source No.");`
- codeunit/Codeunit5760.txt:300 [data_or_transaction] `TransLine.SETRANGE("Derived From Line No.",0);`
- codeunit/Codeunit5760.txt:301 [data_or_transaction, branch] `IF TransLine.FIND('-') THEN`
- codeunit/Codeunit5760.txt:302 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:303 [data_or_transaction] `SETRANGE("Source Line No.",TransLine."Line No.");`
- codeunit/Codeunit5760.txt:304 [branch] `IF FINDFIRST THEN BEGIN`
- codeunit/Codeunit5760.txt:306 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:307 [data_or_transaction] `TransLine.VALIDATE("Qty. to Receive","Qty. to Receive");`
- codeunit/Codeunit5760.txt:308 [branch] `IF TransLine."Transfer-To Bin Code" <> "Bin Code" THEN BEGIN`
- codeunit/Codeunit5760.txt:312 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5760.txt:314 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:315 [data_or_transaction] `TransLine.VALIDATE("Qty. to Receive",0);`
- codeunit/Codeunit5760.txt:317 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:319 [branch] `UNTIL TransLine.NEXT = 0;`
- codeunit/Codeunit5760.txt:322 [data_or_transaction] `SETRANGE("Source Line No.");`
- codeunit/Codeunit5760.txt:337 [branch] `CASE "Source Type" OF`
- codeunit/Codeunit5760.txt:340 [branch] `IF "Source Document" = "Source Document"::"Purchase Order" THEN`
- codeunit/Codeunit5760.txt:342 [branch] `ELSE`
- codeunit/Codeunit5760.txt:355 [branch] `CASE WhseSetup."Receipt Posting Policy" OF`
- codeunit/Codeunit5760.txt:358 [branch] `IF PurchPost.RUN(PurchHeader) THEN`
- codeunit/Codeunit5760.txt:371 [branch] `IF "Source Document" = "Source Document"::"Sales Order" THEN`
- codeunit/Codeunit5760.txt:373 [branch] `ELSE`
- codeunit/Codeunit5760.txt:378 [branch] `CASE WhseSetup."Receipt Posting Policy" OF`
- codeunit/Codeunit5760.txt:381 [branch] `IF SalesPost.RUN(SalesHeader) THEN`
- codeunit/Codeunit5760.txt:394 [branch] `IF HideValidationDialog THEN`
- codeunit/Codeunit5760.txt:397 [branch] `CASE WhseSetup."Receipt Posting Policy" OF`
- codeunit/Codeunit5760.txt:400 [branch] `IF TransferPostReceipt.RUN(TransHeader) THEN`
- codeunit/Codeunit5760.txt:420 [branch] `IF CounterPutAways > 0 THEN`
- codeunit/Codeunit5760.txt:431 [data_or_transaction, branch] `IF FIND('-') THEN BEGIN`
- codeunit/Codeunit5760.txt:432 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:437 [branch] `IF "Qty. Outstanding" = "Qty. to Receive" THEN`
- codeunit/Codeunit5760.txt:439 [branch] `ELSE BEGIN`
- codeunit/Codeunit5760.txt:440 [data_or_transaction] `WhseRcptLine2.VALIDATE("Qty. Received","Qty. Received" + "Qty. to Receive");`
- codeunit/Codeunit5760.txt:441 [data_or_transaction] `WhseRcptLine2.VALIDATE("Qty. Outstanding","Qty. Outstanding" - "Qty. to Receive");`
- codeunit/Codeunit5760.txt:444 [state_assignment] `WhseRcptLine2.Status := WhseRcptLine2.GetLineStatus;`
- codeunit/Codeunit5760.txt:447 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit5760.txt:451 [branch] `IF WhseRcptHeader."Create Posted Header" THEN BEGIN`
- codeunit/Codeunit5760.txt:457 [data_or_transaction] `WhseRcptLine2.SETRANGE("No.",WhseRcptHeader."No.");`
- codeunit/Codeunit5760.txt:458 [branch] `IF WhseRcptLine2.FINDFIRST THEN BEGIN`
- codeunit/Codeunit5760.txt:461 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5760.txt:467 [branch] `IF Location."Require Put-away" THEN BEGIN`
- codeunit/Codeunit5760.txt:473 [branch] `IF WhsePutawayRequest.INSERT THEN;`
- codeunit/Codeunit5760.txt:485 [branch] `IF NOT WhseRcptHeader."Create Posted Header" THEN BEGIN`
- codeunit/Codeunit5760.txt:491 [data_or_transaction] `PostedWhseRcptHeader.TRANSFERFIELDS(WhseRcptHeader);`
- codeunit/Codeunit5760.txt:497 [branch] `IF NOT Location."Require Put-away" THEN`
- codeunit/Codeunit5760.txt:502 [data_or_transaction] `WhseComment.SETRANGE("Table Name",WhseComment."Table Name"::"Whse. Receipt");`
- codeunit/Codeunit5760.txt:503 [data_or_transaction] `WhseComment.SETRANGE(Type,WhseComment.Type::" ");`
- codeunit/Codeunit5760.txt:504 [data_or_transaction] `WhseComment.SETRANGE("No.",WhseRcptHeader."No.");`
- codeunit/Codeunit5760.txt:505 [data_or_transaction, branch] `IF WhseComment.FIND('-') THEN`
- codeunit/Codeunit5760.txt:506 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:512 [branch] `UNTIL WhseComment.NEXT = 0;`
- codeunit/Codeunit5760.txt:520 [data_or_transaction] `TRANSFERFIELDS(WhseRcptLine);`
- codeunit/Codeunit5760.txt:522 [state_assignment] `Quantity := WhseRcptLine."Qty. to Receive";`
- codeunit/Codeunit5760.txt:524 [branch] `CASE WhseRcptLine."Source Document" OF`
- codeunit/Codeunit5760.txt:538 [branch] `IF NOT Location."Require Put-away" THEN BEGIN`
- codeunit/Codeunit5760.txt:541 [state_assignment] `Status := Status::"Completely Put Away";`
- codeunit/Codeunit5760.txt:558 [branch] `IF NOT WhseRcptLineBuf.FIND THEN BEGIN`
- codeunit/Codeunit5760.txt:574 [branch] `IF Location."Bin Mandatory" THEN BEGIN`
- codeunit/Codeunit5760.txt:587 [data_or_transaction, branch] `IF TempWhseJnlLine2.FIND('-') THEN`
- codeunit/Codeunit5760.txt:588 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:590 [branch] `UNTIL TempWhseJnlLine2.NEXT = 0;`
- codeunit/Codeunit5760.txt:599 [branch] `IF ItemEntryRelationCreated THEN BEGIN`
- codeunit/Codeunit5760.txt:600 [data_or_transaction, branch] `IF TempWhseItemEntryRelation.FIND('-') THEN BEGIN`
- codeunit/Codeunit5760.txt:601 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:607 [branch] `UNTIL TempWhseItemEntryRelation.NEXT = 0;`
- codeunit/Codeunit5760.txt:613 [data_or_transaction, branch] `IF TempWhseSplitSpecification.FIND('-') THEN`
- codeunit/Codeunit5760.txt:614 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:623 [branch] `UNTIL TempWhseSplitSpecification.NEXT = 0;`
- codeunit/Codeunit5760.txt:653 [branch] `IF Location."Directed Put-away and Pick" THEN BEGIN`
- codeunit/Codeunit5760.txt:660 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5760.txt:676 [data_or_transaction] `WhseRcptLineRec.SETFILTER(WhseRcptLineRec."No.",PostedWhseRcptLine."Whse. Receipt No.");`
- codeunit/Codeunit5760.txt:677 [data_or_transaction] `WhseRcptLineRec.SETRANGE(WhseRcptLineRec."Line No.",PostedWhseRcptLine."Whse Receipt Line No.");`
- codeunit/Codeunit5760.txt:678 [data_or_transaction, branch] `IF WhseRcptLineRec.FIND('-') THEN`
- codeunit/Codeunit5760.txt:682 [branch] `CASE "Source Document" OF`
- codeunit/Codeunit5760.txt:716 [branch] `IF SNRequired THEN`
- codeunit/Codeunit5760.txt:717 [data_or_transaction] `TESTFIELD("Qty. per Unit of Measure",1);`
- codeunit/Codeunit5760.txt:737 [data_or_transaction] `PostedWhseRcptLine.SETRANGE("No.",WhseRcptHeader."Receiving No.");`
- codeunit/Codeunit5760.txt:738 [data_or_transaction, branch] `IF NOT PostedWhseRcptLine.FIND('-') THEN`
- codeunit/Codeunit5760.txt:741 [data_or_transaction, branch] `IF PostedWhseRcptLine.FIND('-') THEN`
- codeunit/Codeunit5760.txt:742 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:747 [branch] `IF WhseSNRequired OR WhseLNRequired THEN`
- codeunit/Codeunit5760.txt:759 [data_or_transaction, branch] `IF TempPostedWhseRcptLine.FIND('-') THEN`
- codeunit/Codeunit5760.txt:760 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:766 [branch] `UNTIL TempPostedWhseRcptLine.NEXT = 0;`
- codeunit/Codeunit5760.txt:767 [branch] `UNTIL PostedWhseRcptLine.NEXT = 0;`
- codeunit/Codeunit5760.txt:768 [branch] `IF GetFirstPutAwayDocument(WhseActivHeader) THEN`
- codeunit/Codeunit5760.txt:769 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:771 [branch] `UNTIL NOT GetNextPutAwayDocument(WhseActivHeader);`
- codeunit/Codeunit5760.txt:776 [branch] `IF LocationCode <> Location.Code THEN`
- codeunit/Codeunit5760.txt:777 [branch] `IF NOT Location.GET(LocationCode) THEN;`
- codeunit/Codeunit5760.txt:790 [branch] `IF NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode) THEN`
- codeunit/Codeunit5760.txt:796 [data_or_transaction, branch] `IF ItemEntryRelation.FIND('-') THEN BEGIN`
- codeunit/Codeunit5760.txt:798 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:800 [data_or_transaction] `TempWhseItemEntryRelation.TRANSFERFIELDS(ItemEntryRelation);`
- codeunit/Codeunit5760.txt:805 [branch] `UNTIL ItemEntryRelation.NEXT = 0;`
- codeunit/Codeunit5760.txt:817 [data_or_transaction] `PenerimaanBrgApply.SETFILTER(PenerimaanBrgApply."Whse. Receipt No.", DocNo);`
- codeunit/Codeunit5760.txt:818 [data_or_transaction] `PenerimaanBrgApply.SETRANGE(PenerimaanBrgApply."Whse. Receipt Line No.", LineNo);`
- codeunit/Codeunit5760.txt:819 [data_or_transaction, branch] `IF PenerimaanBrgApply.FIND('-') THEN`
- codeunit/Codeunit5760.txt:820 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:822 [data_or_transaction] `PenerimaanBrgLine.SETFILTER(PenerimaanBrgLine."No.", PenerimaanBrgApply."Penerimaan No.");`
- codeunit/Codeunit5760.txt:823 [data_or_transaction] `PenerimaanBrgLine.SETRANGE(PenerimaanBrgLine."Line No.", PenerimaanBrgApply."Penerimaan Line No.");`
- codeunit/Codeunit5760.txt:824 [data_or_transaction, branch] `IF PenerimaanBrgLine.FIND('-') THEN`
- codeunit/Codeunit5760.txt:826 [data_or_transaction] `PenerimaanBrgLine.VALIDATE(PenerimaanBrgLine."Qty. Applied", PenerimaanBrgLine."Qty. Applied" + PenerimaanBrgApply."Qty. to Apply");`
- codeunit/Codeunit5760.txt:827 [data_or_transaction] `PenerimaanBrgLine.VALIDATE(PenerimaanBrgLine."Qty. On Apply", PenerimaanBrgLine."Qty. On Apply" - PenerimaanBrgApply."Qty. to Apply");`
- codeunit/Codeunit5760.txt:835 [branch] `UNTIL PenerimaanBrgApply.NEXT = 0;`

### Codeunit 80 / SetPostingDate
Source: codeunit/Codeunit80.txt

### Codeunit 80 / PostItemJnlLine
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:2682 [branch] `IF NOT ItemJnlRollRndg THEN BEGIN`
- codeunit/Codeunit80.txt:2706 [branch] `IF IsATO THEN`
- codeunit/Codeunit80.txt:2708 [branch] `ELSE`
- codeunit/Codeunit80.txt:2738 [branch] `IF QtyToBeShipped = 0 THEN BEGIN`
- codeunit/Codeunit80.txt:2739 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit80.txt:2741 [branch] `ELSE`
- codeunit/Codeunit80.txt:2746 [branch] `IF QtyToBeInvoiced <> 0 THEN`
- codeunit/Codeunit80.txt:2748 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:2749 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN BEGIN`
- codeunit/Codeunit80.txt:2754 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:2760 [branch] `IF QtyToBeInvoiced <> 0 THEN BEGIN`
- codeunit/Codeunit80.txt:2763 [branch] `IF ItemJnlLine."Document No." = '' THEN BEGIN`
- codeunit/Codeunit80.txt:2764 [branch] `IF "Document Type" = "Document Type"::"Credit Memo" THEN`
- codeunit/Codeunit80.txt:2766 [branch] `ELSE`
- codeunit/Codeunit80.txt:2775 [state_assignment] `ItemJnlLine.Quantity := -QtyToBeShipped;`
- codeunit/Codeunit80.txt:2784 [branch] `IF ItemChargeNo <> '' THEN BEGIN`
- codeunit/Codeunit80.txt:2787 [branch] `END ELSE`
- codeunit/Codeunit80.txt:2790 [branch] `IF QtyToBeInvoiced <> 0 THEN BEGIN`
- codeunit/Codeunit80.txt:2792 [branch] `IF SalesHeader."Prices Including VAT" THEN`
- codeunit/Codeunit80.txt:2796 [branch] `ELSE`
- codeunit/Codeunit80.txt:2803 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:2804 [branch] `IF SalesHeader."Prices Including VAT" THEN`
- codeunit/Codeunit80.txt:2807 [branch] `ELSE`
- codeunit/Codeunit80.txt:2811 [branch] `IF SalesHeader."Currency Code" <> '' THEN`
- codeunit/Codeunit80.txt:2817 [branch] `ELSE`
- codeunit/Codeunit80.txt:2827 [branch] `IF NOT JobContractLine THEN BEGIN`
- codeunit/Codeunit80.txt:2828 [branch] `IF SalesSetup."Exact Cost Reversing Mandatory" AND (Type = Type::Item) THEN`
- codeunit/Codeunit80.txt:2829 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit80.txt:2831 [branch] `ELSE`
- codeunit/Codeunit80.txt:2834 [branch] `IF ("Location Code" <> '') AND (Type = Type::Item) AND (ItemJnlLine.Quantity <> 0) THEN`
- codeunit/Codeunit80.txt:2835 [branch] `IF ShouldPostWhseJnlLine(SalesLine) THEN BEGIN`
- codeunit/Codeunit80.txt:2840 [branch] `IF QtyToBeShippedBase <> 0 THEN BEGIN`
- codeunit/Codeunit80.txt:2841 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit80.txt:2844 [branch] `ELSE`
- codeunit/Codeunit80.txt:2848 [branch] `IF CheckApplFromItemEntry AND (NOT IsServiceItem) THEN`
- codeunit/Codeunit80.txt:2849 [data_or_transaction] `TESTFIELD("Appl.-from Item Entry");`
- codeunit/Codeunit80.txt:2854 [branch] `IF ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification) THEN`
- codeunit/Codeunit80.txt:2855 [branch] `IF TempHandlingSpecification.FINDSET THEN`
- codeunit/Codeunit80.txt:2856 [branch] `REPEAT`
- codeunit/Codeunit80.txt:2864 [branch] `IF TempTrackingSpecification.INSERT THEN;`
- codeunit/Codeunit80.txt:2865 [branch] `IF QtyToBeInvoiced <> 0 THEN BEGIN`
- codeunit/Codeunit80.txt:2867 [branch] `IF TempTrackingSpecificationInv.INSERT THEN;`
- codeunit/Codeunit80.txt:2869 [branch] `IF PostWhseJnlLine THEN BEGIN`
- codeunit/Codeunit80.txt:2871 [branch] `IF TempWhseTrackingSpecification.INSERT THEN;`
- codeunit/Codeunit80.txt:2873 [branch] `UNTIL TempHandlingSpecification.NEXT = 0;`
- codeunit/Codeunit80.txt:2874 [branch] `IF PostWhseJnlLine THEN BEGIN`
- codeunit/Codeunit80.txt:2876 [branch] `IF TempWhseJnlLine2.FINDSET THEN`
- codeunit/Codeunit80.txt:2877 [branch] `REPEAT`
- codeunit/Codeunit80.txt:2879 [branch] `UNTIL TempWhseJnlLine2.NEXT = 0;`
- codeunit/Codeunit80.txt:2883 [branch] `IF (Type = Type::Item) AND SalesHeader.Invoice THEN BEGIN`
- codeunit/Codeunit80.txt:2887 [data_or_transaction] `TempItemChargeAssgntSales.SETRANGE("Applies-to Doc. Type","Document Type");`
- codeunit/Codeunit80.txt:2888 [data_or_transaction] `TempItemChargeAssgntSales.SETRANGE("Applies-to Doc. No.","Document No.");`
- codeunit/Codeunit80.txt:2889 [data_or_transaction] `TempItemChargeAssgntSales.SETRANGE("Applies-to Doc. Line No.","Line No.");`
- codeunit/Codeunit80.txt:2890 [branch] `IF TempItemChargeAssgntSales.FINDSET THEN`
- codeunit/Codeunit80.txt:2891 [branch] `REPEAT`
- codeunit/Codeunit80.txt:2892 [data_or_transaction] `TESTFIELD("Allow Item Charge Assignment");`
- codeunit/Codeunit80.txt:2894 [data_or_transaction] `ItemChargeSalesLine.CALCFIELDS("Qty. Assigned");`
- codeunit/Codeunit80.txt:2902 [branch] `UNTIL TempItemChargeAssgntSales.NEXT = 0;`

### Codeunit 80 / ShouldPostWhseJnlLine
Source: codeunit/Codeunit80.txt

### Codeunit 80 / PostItemChargePerOrder
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:2934 [data_or_transaction] `SalesLine.TESTFIELD("Job No.",'');`
- codeunit/Codeunit80.txt:2935 [data_or_transaction] `SalesLine.TESTFIELD("Allow Item Charge Assignment",TRUE);`
- codeunit/Codeunit80.txt:2943 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit80.txt:2946 [branch] `ELSE`
- codeunit/Codeunit80.txt:2949 [branch] `IF ItemJnlLine2."Invoiced Quantity" = 0 THEN BEGIN`
- codeunit/Codeunit80.txt:2956 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit80.txt:2963 [branch] `IF SalesHeader."Currency Code" <> '' THEN BEGIN`
- codeunit/Codeunit80.txt:2968 [branch] `END ELSE`
- codeunit/Codeunit80.txt:2977 [branch] `IF SalesHeader."Currency Code" <> '' THEN`
- codeunit/Codeunit80.txt:2984 [branch] `ELSE`
- codeunit/Codeunit80.txt:2990 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit80.txt:3000 [data_or_transaction] `SETRANGE("Source Type",DATABASE::"Sales Line");`
- codeunit/Codeunit80.txt:3001 [data_or_transaction] `SETRANGE("Source ID",TempItemChargeAssgntSales."Applies-to Doc. No.");`
- codeunit/Codeunit80.txt:3002 [data_or_transaction] `SETRANGE("Source Ref. No.",TempItemChargeAssgntSales."Applies-to Doc. Line No.");`
- codeunit/Codeunit80.txt:3003 [branch] `IF ISEMPTY THEN`
- codeunit/Codeunit80.txt:3005 [branch] `ELSE BEGIN`
- codeunit/Codeunit80.txt:3011 [branch] `IF ("Quantity (Base)" / OriginalQty) > 0 THEN`
- codeunit/Codeunit80.txt:3013 [branch] `ELSE`
- codeunit/Codeunit80.txt:3015 [branch] `REPEAT`
- codeunit/Codeunit80.txt:3017 [branch] `IF ABS("Quantity (Base)") < ABS(NonDistrItemJnlLine."Quantity (Base)") THEN BEGIN`
- codeunit/Codeunit80.txt:3036 [branch] `END ELSE BEGIN // the last time`
- codeunit/Codeunit80.txt:3049 [branch] `UNTIL NEXT = 0;`

### Codeunit 80 / PostItemChargePerShpt
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:3070 [data_or_transaction] `ERROR(Text013);`
- codeunit/Codeunit80.txt:3071 [data_or_transaction] `SalesShptLine.TESTFIELD("Job No.",'');`
- codeunit/Codeunit80.txt:3073 [branch] `IF SalesShptLine."Item Shpt. Entry No." <> 0 THEN`
- codeunit/Codeunit80.txt:3077 [branch] `ELSE BEGIN`
- codeunit/Codeunit80.txt:3083 [data_or_transaction] `ERROR(Text040);`
- codeunit/Codeunit80.txt:3086 [branch] `IF DistributeCharge THEN BEGIN`
- codeunit/Codeunit80.txt:3091 [branch] `REPEAT`
- codeunit/Codeunit80.txt:3095 [branch] `IF Factor < 1 THEN BEGIN`
- codeunit/Codeunit80.txt:3102 [branch] `END ELSE // the last time`
- codeunit/Codeunit80.txt:3106 [branch] `UNTIL TempItemLedgEntry.NEXT = 0;`
- codeunit/Codeunit80.txt:3107 [branch] `END ELSE`

### Codeunit 80 / PostItemChargePerRetRcpt
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:3130 [data_or_transaction] `ERROR(Text013);`
- codeunit/Codeunit80.txt:3131 [data_or_transaction] `ReturnRcptLine.TESTFIELD("Job No.",'');`
- codeunit/Codeunit80.txt:3133 [branch] `IF ReturnRcptLine."Item Rcpt. Entry No." <> 0 THEN`
- codeunit/Codeunit80.txt:3137 [branch] `ELSE BEGIN`
- codeunit/Codeunit80.txt:3143 [data_or_transaction] `ERROR(Text040);`
- codeunit/Codeunit80.txt:3146 [branch] `IF DistributeCharge THEN BEGIN`
- codeunit/Codeunit80.txt:3151 [branch] `REPEAT`
- codeunit/Codeunit80.txt:3155 [branch] `IF Factor < 1 THEN BEGIN`
- codeunit/Codeunit80.txt:3162 [branch] `END ELSE // the last time`
- codeunit/Codeunit80.txt:3166 [branch] `UNTIL TempItemLedgEntry.NEXT = 0;`
- codeunit/Codeunit80.txt:3167 [branch] `END ELSE`

### Codeunit 80 / PostAssocItemJnlLine
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:3215 [state_assignment] `ItemJnlLine.Quantity := QtyToBeShipped;`
- codeunit/Codeunit80.txt:3233 [branch] `IF PurchOrderLine."Prod. Order No." <> '' THEN BEGIN`
- codeunit/Codeunit80.txt:3242 [branch] `IF PurchOrderLine."Job No." = '' THEN BEGIN`
- codeunit/Codeunit80.txt:3247 [branch] `IF ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2) THEN BEGIN`
- codeunit/Codeunit80.txt:3248 [branch] `IF TempHandlingSpecification2.FINDSET THEN`
- codeunit/Codeunit80.txt:3249 [branch] `REPEAT`
- codeunit/Codeunit80.txt:3257 [branch] `IF TempTrackingSpecification.INSERT THEN;`
- codeunit/Codeunit80.txt:3268 [branch] `UNTIL TempHandlingSpecification2.NEXT = 0;`

### Codeunit 80 / UpdateAssocOrder
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:3281 [branch] `IF DropShipPostBuffer.ISEMPTY THEN`
- codeunit/Codeunit80.txt:3285 [branch] `REPEAT`
- codeunit/Codeunit80.txt:3286 [branch] `IF PurchOrderHeader."No." <> DropShipPostBuffer."Order No." THEN BEGIN`
- codeunit/Codeunit80.txt:3303 [branch] `UNTIL DropShipPostBuffer.NEXT = 0;`

### Codeunit 80 / UpdateAssocLines
Source: codeunit/Codeunit80.txt

### Codeunit 80 / FillInvPostingBuffer
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:3341 [branch] `IF SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT" THEN`
- codeunit/Codeunit80.txt:3345 [branch] `ELSE`
- codeunit/Codeunit80.txt:3353 [data_or_transaction] `GenPostingSetup.TESTFIELD("Sales Inv. Disc. Account");`
- codeunit/Codeunit80.txt:3367 [branch] `IF SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT" THEN`
- codeunit/Codeunit80.txt:3371 [branch] `ELSE`
- codeunit/Codeunit80.txt:3379 [data_or_transaction] `GenPostingSetup.TESTFIELD("Sales Line Disc. Account");`
- codeunit/Codeunit80.txt:3397 [branch] `IF (SalesLine.Type = SalesLine.Type::"G/L Account") OR (SalesLine.Type = SalesLine.Type::"Fixed Asset") THEN`
- codeunit/Codeunit80.txt:3404 [branch] `ELSE`
- codeunit/Codeunit80.txt:3405 [branch] `IF SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::"Credit Memo"] THEN BEGIN`
- codeunit/Codeunit80.txt:3406 [data_or_transaction] `GenPostingSetup.TESTFIELD("Sales Credit Memo Account");`
- codeunit/Codeunit80.txt:3413 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:3414 [data_or_transaction] `GenPostingSetup.TESTFIELD("Sales Account");`

### Codeunit 80 / UpdInvPostingBuffer
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:3434 [branch] `IF InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset" THEN BEGIN`
- codeunit/Codeunit80.txt:3437 [branch] `IF ForceGLAccountType THEN BEGIN`
- codeunit/Codeunit80.txt:3443 [branch] `IF SalesLine."Line Discount %" = 100 THEN BEGIN`
- codeunit/Codeunit80.txt:3450 [branch] `IF InvPostingBuffer[2].FIND THEN BEGIN`
- codeunit/Codeunit80.txt:3465 [state_assignment] `InvPostingBuffer[2].Quantity :=`
- codeunit/Codeunit80.txt:3467 [branch] `IF NOT InvPostingBuffer[1]."System-Created Entry" THEN`
- codeunit/Codeunit80.txt:3470 [branch] `END ELSE`
- codeunit/Codeunit80.txt:3473 [branch] `IF RestoreFAType THEN`

### Codeunit 80 / InsertPrepmtAdjInvPostingBuf
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:3483 [branch] `IF "Prepayment Line" THEN`
- codeunit/Codeunit80.txt:3484 [branch] `IF "Prepmt. Amount Inv. (LCY)" <> 0 THEN BEGIN`
- codeunit/Codeunit80.txt:3491 [branch] `END ELSE`
- codeunit/Codeunit80.txt:3492 [branch] `IF ("Prepayment %" = 100) AND ("Prepmt. VAT Amount Inv. (LCY)" <> 0) THEN`

### Codeunit 80 / FillPrepmtAdjInvPostingBuffer
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:3507 [branch] `IF RoundingEntry THEN`
- codeunit/Codeunit80.txt:3509 [branch] `ELSE`
- codeunit/Codeunit80.txt:3518 [branch] `IF InvPostingBuffer[2].FIND THEN BEGIN`
- codeunit/Codeunit80.txt:3523 [branch] `END ELSE`

### Codeunit 80 / GetCurrency
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:3531 [branch] `IF "Currency Code" = '' THEN`
- codeunit/Codeunit80.txt:3533 [branch] `ELSE BEGIN`
- codeunit/Codeunit80.txt:3535 [data_or_transaction] `Currency.TESTFIELD("Amount Rounding Precision");`

### Codeunit 80 / DivideAmount
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:3541 [branch] `IF RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.") THEN`
- codeunit/Codeunit80.txt:3544 [branch] `IF (SalesLineQty = 0) OR ("Unit Price" = 0) THEN BEGIN`
- codeunit/Codeunit80.txt:3551 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:3553 [branch] `IF "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax" THEN`
- codeunit/Codeunit80.txt:3556 [branch] `IF NOT TempVATAmountLineRemainder.FIND THEN BEGIN`
- codeunit/Codeunit80.txt:3561 [branch] `IF SalesLineQty <> Quantity THEN`
- codeunit/Codeunit80.txt:3565 [branch] `IF "Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0) THEN`
- codeunit/Codeunit80.txt:3566 [branch] `IF QtyType = QtyType::Invoicing THEN`
- codeunit/Codeunit80.txt:3568 [branch] `ELSE BEGIN`
- codeunit/Codeunit80.txt:3580 [branch] `IF SalesHeader."Prices Including VAT" THEN BEGIN`
- codeunit/Codeunit80.txt:3586 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:3598 [branch] `IF "Line Discount %" <> 100 THEN`
- codeunit/Codeunit80.txt:3601 [branch] `ELSE`
- codeunit/Codeunit80.txt:3613 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:3614 [branch] `IF "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT" THEN BEGIN`
- codeunit/Codeunit80.txt:3615 [branch] `IF "Line Discount %" <> 100 THEN`
- codeunit/Codeunit80.txt:3617 [branch] `ELSE`
- codeunit/Codeunit80.txt:3621 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:3626 [branch] `IF TempVATAmountLine."VAT Base" = 0 THEN`
- codeunit/Codeunit80.txt:3628 [branch] `ELSE`
- codeunit/Codeunit80.txt:3634 [branch] `IF "Line Discount %" <> 100 THEN`
- codeunit/Codeunit80.txt:3637 [branch] `ELSE`

### Codeunit 80 / RoundAmount
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:3658 [branch] `IF "Units per Parcel" > 0 THEN`
- codeunit/Codeunit80.txt:3666 [branch] `IF SalesHeader."Currency Code" <> '' THEN BEGIN`
- codeunit/Codeunit80.txt:3667 [branch] `IF SalesHeader."Posting Date" = 0D THEN`
- codeunit/Codeunit80.txt:3669 [branch] `ELSE`
- codeunit/Codeunit80.txt:3682 [branch] `IF Type <> Type::" " THEN`
- codeunit/Codeunit80.txt:3683 [branch] `IF ("No." <> '') THEN`
- codeunit/Codeunit80.txt:3696 [branch] `IF NoVAT THEN`
- codeunit/Codeunit80.txt:3698 [branch] `ELSE`

### Codeunit 80 / ReverseAmount
Source: codeunit/Codeunit80.txt

### Codeunit 80 / InvoiceRounding
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:3759 [data_or_transaction] `Currency.TESTFIELD("Invoice Rounding Precision");`
- codeunit/Codeunit80.txt:3768 [branch] `IF InvoiceRoundingAmount <> 0 THEN BEGIN`
- codeunit/Codeunit80.txt:3770 [data_or_transaction] `CustPostingGr.TESTFIELD("Invoice Rounding Account");`
- codeunit/Codeunit80.txt:3775 [branch] `IF UseTempData THEN BEGIN`
- codeunit/Codeunit80.txt:3778 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:3780 [data_or_transaction] `VALIDATE(Type,Type::"G/L Account");`
- codeunit/Codeunit80.txt:3782 [data_or_transaction] `VALIDATE("No.",CustPostingGr."Invoice Rounding Account");`
- codeunit/Codeunit80.txt:3783 [data_or_transaction] `VALIDATE(Quantity,1);`
- codeunit/Codeunit80.txt:3784 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit80.txt:3785 [data_or_transaction] `VALIDATE("Return Qty. to Receive",Quantity)`
- codeunit/Codeunit80.txt:3786 [branch] `ELSE`
- codeunit/Codeunit80.txt:3787 [data_or_transaction] `VALIDATE("Qty. to Ship",Quantity);`
- codeunit/Codeunit80.txt:3788 [branch] `IF SalesHeader."Prices Including VAT" THEN`
- codeunit/Codeunit80.txt:3789 [data_or_transaction] `VALIDATE("Unit Price",InvoiceRoundingAmount)`
- codeunit/Codeunit80.txt:3790 [branch] `ELSE`
- codeunit/Codeunit80.txt:3791 [data_or_transaction] `VALIDATE(`
- codeunit/Codeunit80.txt:3797 [data_or_transaction] `VALIDATE("Amount Including VAT",InvoiceRoundingAmount);`
- codeunit/Codeunit80.txt:3799 [branch] `IF NOT UseTempData THEN`

### Codeunit 80 / IncrAmount
Source: codeunit/Codeunit80.txt

### Codeunit 80 / Increment
Source: codeunit/Codeunit80.txt

### Codeunit 80 / GetSalesLines
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:3844 [branch] `IF QtyType = QtyType::Invoicing THEN BEGIN`
- codeunit/Codeunit80.txt:3848 [branch] `END ELSE`

### Codeunit 80 / GetSalesLinesTemp
Source: codeunit/Codeunit80.txt

### Codeunit 80 / SumSalesLines
Source: codeunit/Codeunit80.txt

### Codeunit 80 / SumSalesLinesTemp
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:3878 [branch] `IF TotalSalesLineLCY.Amount = 0 THEN`
- codeunit/Codeunit80.txt:3880 [branch] `ELSE`
- codeunit/Codeunit80.txt:3883 [branch] `IF TotalSalesLine."VAT %" = 0 THEN`
- codeunit/Codeunit80.txt:3885 [branch] `ELSE`

### Codeunit 80 / SumSalesLines2
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:3905 [data_or_transaction] `OldSalesLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit80.txt:3906 [data_or_transaction] `OldSalesLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit80.txt:3908 [branch] `IF OldSalesLine.FINDSET THEN`
- codeunit/Codeunit80.txt:3909 [branch] `REPEAT`
- codeunit/Codeunit80.txt:3910 [branch] `IF NOT RoundingLineInserted THEN`
- codeunit/Codeunit80.txt:3912 [branch] `CASE QtyType OF`
- codeunit/Codeunit80.txt:3919 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit80.txt:3921 [branch] `ELSE`
- codeunit/Codeunit80.txt:3926 [state_assignment] `SalesLine.Quantity := SalesLineQty;`
- codeunit/Codeunit80.txt:3927 [branch] `IF SalesLineQty <> 0 THEN BEGIN`
- codeunit/Codeunit80.txt:3928 [branch] `IF (SalesLine.Amount <> 0) AND NOT RoundingLineInserted THEN`
- codeunit/Codeunit80.txt:3929 [branch] `IF TotalSalesLine.Amount = 0 THEN`
- codeunit/Codeunit80.txt:3931 [branch] `ELSE`
- codeunit/Codeunit80.txt:3932 [branch] `IF TotalSalesLine."VAT %" <> SalesLine."VAT %" THEN`
- codeunit/Codeunit80.txt:3945 [branch] `IF InsertSalesLine THEN BEGIN`
- codeunit/Codeunit80.txt:3949 [branch] `IF RoundingLineInserted THEN`
- codeunit/Codeunit80.txt:3951 [branch] `ELSE BEGIN`
- codeunit/Codeunit80.txt:3954 [branch] `IF LastLineRetrieved AND SalesSetup."Invoice Rounding" THEN`
- codeunit/Codeunit80.txt:3957 [branch] `UNTIL LastLineRetrieved;`

### Codeunit 80 / GetSalesLineAdjCostLCY
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:3964 [branch] `IF "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] THEN`
- codeunit/Codeunit80.txt:3967 [branch] `CASE TRUE OF`
- codeunit/Codeunit80.txt:3974 [branch] `IF "Qty. to Invoice" > "Qty. to Ship" THEN`
- codeunit/Codeunit80.txt:3980 [branch] `IF "Qty. to Invoice" > "Return Qty. to Receive" THEN`

### Codeunit 80 / TestDeleteHeader
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:3998 [data_or_transaction] `SourceCodeSetup.TESTFIELD("Deleted Document");`
- codeunit/Codeunit80.txt:4001 [branch] `IF ("Shipping No. Series" <> '') AND ("Shipping No." <> '') THEN BEGIN`
- codeunit/Codeunit80.txt:4002 [data_or_transaction] `SalesShptHeader.TRANSFERFIELDS(SalesHeader);`
- codeunit/Codeunit80.txt:4009 [branch] `IF ("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '') THEN BEGIN`
- codeunit/Codeunit80.txt:4010 [data_or_transaction] `ReturnRcptHeader.TRANSFERFIELDS(SalesHeader);`
- codeunit/Codeunit80.txt:4023 [data_or_transaction] `SalesInvHeader.TRANSFERFIELDS(SalesHeader);`
- codeunit/Codeunit80.txt:4024 [branch] `IF "Posting No." <> '' THEN BEGIN  //T30.01`
- codeunit/Codeunit80.txt:4029 [branch] `IF "Document Type" = "Document Type"::Invoice THEN BEGIN`
- codeunit/Codeunit80.txt:4032 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:4049 [data_or_transaction] `SalesCrMemoHeader.TRANSFERFIELDS(SalesHeader);`
- codeunit/Codeunit80.txt:4050 [branch] `IF "Posting No." <> '' THEN`
- codeunit/Codeunit80.txt:4058 [branch] `IF ("Prepayment No. Series" <> '') AND ("Prepayment No." <> '') THEN BEGIN`
- codeunit/Codeunit80.txt:4059 [data_or_transaction] `TESTFIELD("Document Type","Document Type"::Order);`
- codeunit/Codeunit80.txt:4060 [data_or_transaction] `SalesInvHeaderPrePmt.TRANSFERFIELDS(SalesHeader);`
- codeunit/Codeunit80.txt:4072 [branch] `IF ("Prepmt. Cr. Memo No. Series" <> '') AND ("Prepmt. Cr. Memo No." <> '') THEN BEGIN`
- codeunit/Codeunit80.txt:4073 [data_or_transaction] `TESTFIELD("Document Type","Document Type"::Order);`
- codeunit/Codeunit80.txt:4074 [data_or_transaction] `SalesCrMemoHeaderPrePmt.TRANSFERFIELDS(SalesHeader);`

### Codeunit 80 / DeleteHeader
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4093 [branch] `IF SalesShptHeader."No." <> '' THEN BEGIN`
- codeunit/Codeunit80.txt:4102 [branch] `IF ReturnRcptHeader."No." <> '' THEN BEGIN`
- codeunit/Codeunit80.txt:4111 [branch] `IF SalesInvHeader."No." <> '' THEN BEGIN`
- codeunit/Codeunit80.txt:4120 [branch] `IF SalesCrMemoHeader."No." <> '' THEN BEGIN`
- codeunit/Codeunit80.txt:4129 [branch] `IF SalesInvHeaderPrePmt."No." <> '' THEN BEGIN`
- codeunit/Codeunit80.txt:4137 [branch] `IF SalesCrMemoHeaderPrePmt."No." <> '' THEN BEGIN`

### Codeunit 80 / UpdateBlanketOrderLine
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4155 [branch] `IF SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit80.txt:4166 [data_or_transaction] `BlanketOrderSalesLine.TESTFIELD(Type,SalesLine.Type);`
- codeunit/Codeunit80.txt:4167 [data_or_transaction] `BlanketOrderSalesLine.TESTFIELD("No.",SalesLine."No.");`
- codeunit/Codeunit80.txt:4168 [data_or_transaction] `BlanketOrderSalesLine.TESTFIELD("Sell-to Customer No.",SalesLine."Sell-to Customer No.");`
- codeunit/Codeunit80.txt:4171 [branch] `CASE SalesLine."Document Type" OF`
- codeunit/Codeunit80.txt:4179 [branch] `IF Ship AND (SalesLine."Shipment No." = '') THEN BEGIN`
- codeunit/Codeunit80.txt:4187 [branch] `ELSE`
- codeunit/Codeunit80.txt:4201 [branch] `IF Receive AND (SalesLine."Return Receipt No." = '') THEN BEGIN`
- codeunit/Codeunit80.txt:4207 [branch] `ELSE`
- codeunit/Codeunit80.txt:4219 [branch] `IF Invoice THEN BEGIN`
- codeunit/Codeunit80.txt:4225 [branch] `ELSE`
- codeunit/Codeunit80.txt:4238 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit80.txt:4259 [data_or_transaction] `BlanketOrderSalesLine.CALCFIELDS("Reserved Qty. (Base)");`

### Codeunit 80 / CopyCommentLines
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4283 [data_or_transaction] `SalesCommentLine.SETRANGE("Document Type",FromDocumentType);`
- codeunit/Codeunit80.txt:4284 [data_or_transaction] `SalesCommentLine.SETRANGE("No.",FromNumber);`
- codeunit/Codeunit80.txt:4285 [branch] `IF SalesCommentLine.FINDSET THEN`
- codeunit/Codeunit80.txt:4286 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4291 [branch] `UNTIL SalesCommentLine.NEXT = 0;`

### Codeunit 80 / RunGenJnlPostLine
Source: codeunit/Codeunit80.txt

### Codeunit 80 / CheckDim
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4307 [data_or_transaction] `SalesLine2.SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit80.txt:4308 [data_or_transaction] `SalesLine2.SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit80.txt:4309 [data_or_transaction] `SalesLine2.SETFILTER(Type,'<>%1',SalesLine2.Type::" ");`
- codeunit/Codeunit80.txt:4310 [branch] `IF SalesLine2.FINDSET THEN`
- codeunit/Codeunit80.txt:4311 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4318 [branch] `IF SalesHeader."Shortcut Dimension 1 Code" <> SalesLine2."Shortcut Dimension 1 Code" THEN //T28.02 -- DEPARTMENT`
- codeunit/Codeunit80.txt:4319 [data_or_transaction] `ERROR('Check %1 dimension in line no. %2',SalesHeader.FIELDNAME("Shortcut Dimension 1 Code"),SalesLine2."Line No."); //T28.02`
- codeunit/Codeunit80.txt:4321 [branch] `UNTIL SalesLine2.NEXT = 0;`

### Codeunit 80 / CheckDimComb
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4326 [branch] `IF SalesLine."Line No." = 0 THEN`
- codeunit/Codeunit80.txt:4327 [branch] `IF NOT DimMgt.CheckDimIDComb(SalesHeader."Dimension Set ID") THEN`
- codeunit/Codeunit80.txt:4328 [data_or_transaction] `ERROR(`
- codeunit/Codeunit80.txt:4332 [branch] `IF SalesLine."Line No." <> 0 THEN`
- codeunit/Codeunit80.txt:4333 [branch] `IF NOT DimMgt.CheckDimIDComb(SalesLine."Dimension Set ID") THEN`
- codeunit/Codeunit80.txt:4334 [data_or_transaction] `ERROR(`

### Codeunit 80 / CheckDimValuePosting
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4344 [branch] `IF SalesLine2."Line No." = 0 THEN BEGIN`
- codeunit/Codeunit80.txt:4353 [branch] `IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesHeader."Dimension Set ID") THEN`
- codeunit/Codeunit80.txt:4354 [data_or_transaction] `ERROR(`
- codeunit/Codeunit80.txt:4357 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:4362 [branch] `IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesLine2."Dimension Set ID") THEN`
- codeunit/Codeunit80.txt:4363 [data_or_transaction] `ERROR(`

### Codeunit 80 / CopyAprvlToTempApprvl
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4373 [data_or_transaction] `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Sales Header");`
- codeunit/Codeunit80.txt:4374 [data_or_transaction] `ApprovalEntry.SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit80.txt:4375 [data_or_transaction] `ApprovalEntry.SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit80.txt:4376 [branch] `IF ApprovalEntry.FINDSET THEN`
- codeunit/Codeunit80.txt:4377 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4381 [branch] `UNTIL ApprovalEntry.NEXT = 0;`

### Codeunit 80 / DeleteItemChargeAssgnt
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4388 [data_or_transaction] `ItemChargeAssgntSales.SETRANGE("Document Type",SalesLine."Document Type");`
- codeunit/Codeunit80.txt:4389 [data_or_transaction] `ItemChargeAssgntSales.SETRANGE("Document No.",SalesLine."Document No.");`
- codeunit/Codeunit80.txt:4390 [branch] `IF NOT ItemChargeAssgntSales.ISEMPTY THEN`

### Codeunit 80 / UpdateItemChargeAssgnt
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4401 [branch] `IF FINDSET THEN`
- codeunit/Codeunit80.txt:4402 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4409 [branch] `UNTIL NEXT = 0;`

### Codeunit 80 / UpdateSalesOrderChargeAssgnt
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4421 [data_or_transaction] `TempItemChargeAssgntSales.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit80.txt:4422 [data_or_transaction] `TempItemChargeAssgntSales.SETRANGE("Document No.","Document No.");`
- codeunit/Codeunit80.txt:4423 [data_or_transaction] `TempItemChargeAssgntSales.SETRANGE("Document Line No.","Line No.");`
- codeunit/Codeunit80.txt:4425 [branch] `IF TempItemChargeAssgntSales.FINDSET THEN`
- codeunit/Codeunit80.txt:4426 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4427 [branch] `IF TempItemChargeAssgntSales."Applies-to Doc. Type" = "Document Type" THEN BEGIN`
- codeunit/Codeunit80.txt:4437 [branch] `IF SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order THEN BEGIN`
- codeunit/Codeunit80.txt:4441 [data_or_transaction] `ERROR(Text013);`
- codeunit/Codeunit80.txt:4445 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:4449 [data_or_transaction] `ERROR(Text037);`
- codeunit/Codeunit80.txt:4461 [branch] `END ELSE`
- codeunit/Codeunit80.txt:4468 [branch] `UNTIL TempItemChargeAssgntSales.NEXT = 0;`

### Codeunit 80 / UpdateSalesChargeAssgntLines
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4479 [data_or_transaction] `ItemChargeAssgntSales.SETRANGE("Document Type",SalesOrderLine."Document Type");`
- codeunit/Codeunit80.txt:4480 [data_or_transaction] `ItemChargeAssgntSales.SETRANGE("Document No.",SalesOrderLine."Document No.");`
- codeunit/Codeunit80.txt:4481 [data_or_transaction] `ItemChargeAssgntSales.SETRANGE("Document Line No.",SalesOrderLine."Line No.");`
- codeunit/Codeunit80.txt:4482 [data_or_transaction] `ItemChargeAssgntSales.SETRANGE("Applies-to Doc. Type",ApplToDocType);`
- codeunit/Codeunit80.txt:4483 [data_or_transaction] `ItemChargeAssgntSales.SETRANGE("Applies-to Doc. No.",ApplToDocNo);`
- codeunit/Codeunit80.txt:4484 [data_or_transaction] `ItemChargeAssgntSales.SETRANGE("Applies-to Doc. Line No.",ApplToDocLineNo);`
- codeunit/Codeunit80.txt:4485 [branch] `IF ItemChargeAssgntSales.FINDFIRST THEN BEGIN`
- codeunit/Codeunit80.txt:4490 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:4491 [data_or_transaction] `ItemChargeAssgntSales.SETRANGE("Applies-to Doc. Type");`
- codeunit/Codeunit80.txt:4492 [data_or_transaction] `ItemChargeAssgntSales.SETRANGE("Applies-to Doc. No.");`
- codeunit/Codeunit80.txt:4493 [data_or_transaction] `ItemChargeAssgntSales.SETRANGE("Applies-to Doc. Line No.");`
- codeunit/Codeunit80.txt:4497 [data_or_transaction] `TempItemChargeAssgntSales2.SETRANGE("Document Type",TempItemChargeAssgntSales."Document Type");`
- codeunit/Codeunit80.txt:4498 [data_or_transaction] `TempItemChargeAssgntSales2.SETRANGE("Document No.",TempItemChargeAssgntSales."Document No.");`
- codeunit/Codeunit80.txt:4499 [data_or_transaction] `TempItemChargeAssgntSales2.SETRANGE("Document Line No.",TempItemChargeAssgntSales."Document Line No.");`
- codeunit/Codeunit80.txt:4505 [branch] `IF ItemChargeAssgntSales.FINDLAST THEN`
- codeunit/Codeunit80.txt:4508 [branch] `IF SalesOrderLine.Quantity < TotalToAssign THEN`
- codeunit/Codeunit80.txt:4509 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4514 [data_or_transaction, branch] `UNTIL (ItemChargeAssgntSales.NEXT(-1) = 0) OR`

### Codeunit 80 / InsertAssocOrderCharge
Source: codeunit/Codeunit80.txt

### Codeunit 80 / CopyAndCheckItemCharge
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4565 [data_or_transaction] `SalesLine2.SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit80.txt:4566 [data_or_transaction] `SalesLine2.SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit80.txt:4567 [data_or_transaction] `SalesLine2.SETRANGE(Type,SalesLine2.Type::"Charge (Item)");`
- codeunit/Codeunit80.txt:4568 [branch] `IF SalesLine2.ISEMPTY THEN`
- codeunit/Codeunit80.txt:4572 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4574 [data_or_transaction] `ItemChargeAssgntSales.SETRANGE("Document Type",SalesLine2."Document Type");`
- codeunit/Codeunit80.txt:4575 [data_or_transaction] `ItemChargeAssgntSales.SETRANGE("Document No.",SalesLine2."Document No.");`
- codeunit/Codeunit80.txt:4576 [data_or_transaction] `ItemChargeAssgntSales.SETRANGE("Document Line No.",SalesLine2."Line No.");`
- codeunit/Codeunit80.txt:4577 [data_or_transaction] `ItemChargeAssgntSales.SETFILTER("Qty. to Assign",'<>0');`
- codeunit/Codeunit80.txt:4578 [branch] `IF ItemChargeAssgntSales.FINDSET THEN`
- codeunit/Codeunit80.txt:4579 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4583 [branch] `UNTIL ItemChargeAssgntSales.NEXT = 0;`
- codeunit/Codeunit80.txt:4585 [branch] `IF SalesLine2."Qty. to Invoice" <> 0 THEN BEGIN`
- codeunit/Codeunit80.txt:4586 [data_or_transaction] `SalesLine.TESTFIELD("Job No.",'');`
- codeunit/Codeunit80.txt:4587 [data_or_transaction] `SalesLine2.TESTFIELD("Job Contract Entry No.",0);`
- codeunit/Codeunit80.txt:4594 [data_or_transaction] `SalesLine2.TESTFIELD("Line Amount");`
- codeunit/Codeunit80.txt:4596 [branch] `IF NOT SalesHeader.Ship THEN`
- codeunit/Codeunit80.txt:4598 [branch] `IF NOT SalesHeader.Receive THEN`
- codeunit/Codeunit80.txt:4610 [data_or_transaction] `SalesLine2.CALCFIELDS("Qty. to Assign","Qty. Assigned");`
- codeunit/Codeunit80.txt:4614 [data_or_transaction] `ERROR(Text032,`
- codeunit/Codeunit80.txt:4623 [branch] `IF SalesLine2."Qty. to Assign" <> 0 THEN BEGIN`
- codeunit/Codeunit80.txt:4624 [branch] `IF SalesLine2.Quantity = SalesLine2."Quantity Invoiced" THEN BEGIN`
- codeunit/Codeunit80.txt:4625 [data_or_transaction] `TempItemChargeAssgntSales.SETRANGE("Document Line No.",SalesLine2."Line No.");`
- codeunit/Codeunit80.txt:4626 [data_or_transaction] `TempItemChargeAssgntSales.SETRANGE("Applies-to Doc. Type",SalesLine2."Document Type");`
- codeunit/Codeunit80.txt:4627 [branch] `IF TempItemChargeAssgntSales.FINDSET THEN`
- codeunit/Codeunit80.txt:4628 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4633 [branch] `IF SalesLine3.Quantity = SalesLine3."Quantity Invoiced" THEN`
- codeunit/Codeunit80.txt:4634 [data_or_transaction] `ERROR(Text034,SalesLine3.TABLECAPTION,`
- codeunit/Codeunit80.txt:4638 [branch] `UNTIL TempItemChargeAssgntSales.NEXT = 0;`
- codeunit/Codeunit80.txt:4641 [branch] `IF SalesLine2.Quantity <> SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned" THEN`
- codeunit/Codeunit80.txt:4648 [data_or_transaction] `ERROR(Text052,SalesLine2."No.");`
- codeunit/Codeunit80.txt:4652 [data_or_transaction] `TempItemChargeAssgntSales.SETRANGE("Document Line No.",SalesLine2."Line No.");`
- codeunit/Codeunit80.txt:4653 [branch] `IF TempItemChargeAssgntSales.FINDSET THEN`
- codeunit/Codeunit80.txt:4654 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4659 [branch] `ELSE BEGIN`
- codeunit/Codeunit80.txt:4664 [branch] `IF ItemLedgerEntryExist(SalesLine3) THEN`
- codeunit/Codeunit80.txt:4667 [branch] `UNTIL TempItemChargeAssgntSales.NEXT = 0;`
- codeunit/Codeunit80.txt:4669 [branch] `IF QtyNeeded > 0 THEN`
- codeunit/Codeunit80.txt:4670 [data_or_transaction] `ERROR(Text053,SalesLine2."No.");`
- codeunit/Codeunit80.txt:4672 [branch] `UNTIL SalesLine2.NEXT = 0;`
- codeunit/Codeunit80.txt:4675 [branch] `IF AssignError THEN`
- codeunit/Codeunit80.txt:4680 [branch] `ELSE BEGIN`
- codeunit/Codeunit80.txt:4682 [data_or_transaction] `SalesLine2.SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit80.txt:4683 [data_or_transaction] `SalesLine2.SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit80.txt:4684 [data_or_transaction] `SalesLine2.SETFILTER(Type,'%1|%2',SalesLine2.Type::Item,SalesLine2.Type::"Charge (Item)");`
- codeunit/Codeunit80.txt:4685 [branch] `IF SalesLine2.FINDSET THEN`
- codeunit/Codeunit80.txt:4686 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4687 [branch] `IF SalesHeader.Ship OR SalesHeader.Receive THEN`
- codeunit/Codeunit80.txt:4690 [branch] `ELSE`
- codeunit/Codeunit80.txt:4695 [branch] `UNTIL (SalesLine2.NEXT = 0) OR (NOT InvoiceEverything);`
- codeunit/Codeunit80.txt:4698 [branch] `IF InvoiceEverything AND AssignError THEN`
- codeunit/Codeunit80.txt:4699 [data_or_transaction] `ERROR(Text033);`

### Codeunit 80 / ClearItemChargeAssgntFilter
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4704 [data_or_transaction] `TempItemChargeAssgntSales.SETRANGE("Document Line No.");`
- codeunit/Codeunit80.txt:4705 [data_or_transaction] `TempItemChargeAssgntSales.SETRANGE("Applies-to Doc. Type");`
- codeunit/Codeunit80.txt:4706 [data_or_transaction] `TempItemChargeAssgntSales.SETRANGE("Applies-to Doc. No.");`
- codeunit/Codeunit80.txt:4707 [data_or_transaction] `TempItemChargeAssgntSales.SETRANGE("Applies-to Doc. Line No.");`

### Codeunit 80 / GetItemChargeLine
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4724 [branch] `IF NOT SalesHeader.Ship THEN`
- codeunit/Codeunit80.txt:4726 [branch] `IF NOT SalesHeader.Receive THEN`
- codeunit/Codeunit80.txt:4728 [branch] `IF ItemChargeSalesLine."Shipment No." <> '' THEN BEGIN`
- codeunit/Codeunit80.txt:4731 [branch] `END ELSE`
- codeunit/Codeunit80.txt:4733 [branch] `IF ItemChargeSalesLine."Return Receipt No." <> '' THEN BEGIN`
- codeunit/Codeunit80.txt:4736 [branch] `END ELSE`

### Codeunit 80 / OnlyAssgntPosting
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4759 [data_or_transaction] `SalesLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit80.txt:4760 [data_or_transaction] `SalesLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit80.txt:4761 [data_or_transaction] `SalesLine.SETRANGE(Type,SalesLine.Type::"Charge (Item)");`
- codeunit/Codeunit80.txt:4762 [branch] `IF SalesLine.FINDSET THEN`
- codeunit/Codeunit80.txt:4763 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4764 [data_or_transaction] `SalesLine.CALCFIELDS("Qty. Assigned");`
- codeunit/Codeunit80.txt:4765 [branch] `IF SalesLine."Quantity Invoiced" > SalesLine."Qty. Assigned" THEN`
- codeunit/Codeunit80.txt:4767 [branch] `UNTIL SalesLine.NEXT = 0;`
- codeunit/Codeunit80.txt:4769 [branch] `IF QtyLeftToAssign THEN`
- codeunit/Codeunit80.txt:4773 [data_or_transaction] `TempItemChargeAssgntSales.SETFILTER("Applies-to Doc. Type",'<>%1',"Document Type");`
- codeunit/Codeunit80.txt:4774 [data_or_transaction] `SalesLine.SETRANGE(Type);`
- codeunit/Codeunit80.txt:4775 [data_or_transaction] `SalesLine.SETRANGE("Quantity Invoiced");`
- codeunit/Codeunit80.txt:4776 [data_or_transaction] `SalesLine.SETFILTER("Qty. to Assign",'<>0');`
- codeunit/Codeunit80.txt:4777 [branch] `IF SalesLine.FINDSET THEN`
- codeunit/Codeunit80.txt:4778 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4779 [data_or_transaction] `TempItemChargeAssgntSales.SETRANGE("Document Line No.",SalesLine."Line No.");`
- codeunit/Codeunit80.txt:4781 [branch] `UNTIL (SalesLine.NEXT = 0) OR ItemChargeAssgntOnly`
- codeunit/Codeunit80.txt:4782 [branch] `ELSE`

### Codeunit 80 / CalcQtyToInvoice
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4790 [branch] `IF ABS(QtyToHandle) > ABS(QtyToInvoice) THEN`

### Codeunit 80 / CheckWarehouse
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4803 [data_or_transaction] `SalesLine2.SETRANGE(Type,SalesLine2.Type::Item);`
- codeunit/Codeunit80.txt:4804 [data_or_transaction] `SalesLine2.SETRANGE("Drop Shipment",FALSE);`
- codeunit/Codeunit80.txt:4805 [branch] `IF SalesLine2.FINDSET THEN`
- codeunit/Codeunit80.txt:4806 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4808 [branch] `CASE SalesLine2."Document Type" OF`
- codeunit/Codeunit80.txt:4815 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit80.txt:4817 [branch] `ELSE`
- codeunit/Codeunit80.txt:4834 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit80.txt:4836 [branch] `ELSE`
- codeunit/Codeunit80.txt:4848 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit80.txt:4849 [data_or_transaction] `Location.TESTFIELD("Adjustment Bin Code");`
- codeunit/Codeunit80.txt:4851 [branch] `IF ShowError THEN`
- codeunit/Codeunit80.txt:4852 [data_or_transaction] `ERROR(`
- codeunit/Codeunit80.txt:4860 [branch] `UNTIL SalesLine2.NEXT = 0;`

### Codeunit 80 / CreateWhseJnlLine
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4876 [branch] `CASE "Document Type" OF`

### Codeunit 80 / WhseHandlingRequired
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4901 [branch] `IF SalesLine."Location Code" = '' THEN BEGIN`
- codeunit/Codeunit80.txt:4903 [branch] `IF SalesLine."Document Type" = SalesLine."Document Type"::"Return Order" THEN`
- codeunit/Codeunit80.txt:4910 [branch] `IF SalesLine."Document Type" = SalesLine."Document Type"::"Return Order" THEN`

### Codeunit 80 / GetLocation
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4921 [branch] `IF LocationCode = '' THEN`
- codeunit/Codeunit80.txt:4923 [branch] `ELSE`
- codeunit/Codeunit80.txt:4924 [branch] `IF Location.Code <> LocationCode THEN`

### Codeunit 80 / InsertShptEntryRelation
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4933 [branch] `IF TempTrackingSpecificationInv.FINDSET THEN BEGIN`
- codeunit/Codeunit80.txt:4934 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4936 [branch] `IF TempHandlingSpecification.INSERT THEN;`
- codeunit/Codeunit80.txt:4937 [branch] `UNTIL TempTrackingSpecificationInv.NEXT = 0;`
- codeunit/Codeunit80.txt:4942 [branch] `IF TempHandlingSpecification.FINDSET THEN BEGIN`
- codeunit/Codeunit80.txt:4943 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4950 [branch] `UNTIL TempHandlingSpecification.NEXT = 0;`

### Codeunit 80 / InsertReturnEntryRelation
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:4962 [branch] `IF TempTrackingSpecificationInv.FINDSET THEN BEGIN`
- codeunit/Codeunit80.txt:4963 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4965 [branch] `IF TempHandlingSpecification.INSERT THEN;`
- codeunit/Codeunit80.txt:4966 [branch] `UNTIL TempTrackingSpecificationInv.NEXT = 0;`
- codeunit/Codeunit80.txt:4971 [branch] `IF TempHandlingSpecification.FINDSET THEN BEGIN`
- codeunit/Codeunit80.txt:4972 [branch] `REPEAT`
- codeunit/Codeunit80.txt:4979 [branch] `UNTIL TempHandlingSpecification.NEXT = 0;`

### Codeunit 80 / CheckTrackingSpecification
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5015 [data_or_transaction] `SalesLineToCheck.SETRANGE(Type,SalesLineToCheck.Type::Item);`
- codeunit/Codeunit80.txt:5016 [branch] `IF SalesHeader.Ship THEN BEGIN`
- codeunit/Codeunit80.txt:5017 [data_or_transaction] `SalesLineToCheck.SETFILTER("Quantity Shipped",'<>%1',0);`
- codeunit/Codeunit80.txt:5019 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:5020 [data_or_transaction] `SalesLineToCheck.SETFILTER("Return Qty. Received",'<>%1',0);`
- codeunit/Codeunit80.txt:5024 [branch] `IF SalesLineToCheck.FINDSET THEN BEGIN`
- codeunit/Codeunit80.txt:5028 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5031 [branch] `IF Item."Item Tracking Code" <> '' THEN BEGIN`
- codeunit/Codeunit80.txt:5042 [branch] `IF CheckSalesLine THEN`
- codeunit/Codeunit80.txt:5044 [branch] `END ELSE`
- codeunit/Codeunit80.txt:5049 [branch] `IF CheckSalesLine THEN BEGIN`
- codeunit/Codeunit80.txt:5052 [branch] `IF SalesHeader.Ship THEN`
- codeunit/Codeunit80.txt:5054 [branch] `ELSE`
- codeunit/Codeunit80.txt:5056 [branch] `IF TrackingQtyToHandle <> SalesLineQtyToHandle THEN`
- codeunit/Codeunit80.txt:5057 [data_or_transaction] `ERROR(STRSUBSTNO(Text046,ErrorFieldCaption));`
- codeunit/Codeunit80.txt:5059 [branch] `UNTIL SalesLineToCheck.NEXT = 0;`

### Codeunit 80 / GetTrackingQuantities
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5071 [data_or_transaction] `SETRANGE("Source Type",DATABASE::"Sales Line");`
- codeunit/Codeunit80.txt:5072 [data_or_transaction] `SETRANGE("Source Subtype",SalesLine."Document Type");`
- codeunit/Codeunit80.txt:5073 [data_or_transaction] `SETRANGE("Source ID",SalesLine."Document No.");`
- codeunit/Codeunit80.txt:5074 [data_or_transaction] `SETRANGE("Source Batch Name",'');`
- codeunit/Codeunit80.txt:5075 [data_or_transaction] `SETRANGE("Source Prod. Order Line",0);`
- codeunit/Codeunit80.txt:5076 [data_or_transaction] `SETRANGE("Source Ref. No.",SalesLine."Line No.");`
- codeunit/Codeunit80.txt:5082 [data_or_transaction] `SETRANGE("Source ID",SalesLine."Document No.");`
- codeunit/Codeunit80.txt:5083 [data_or_transaction] `SETRANGE("Source Ref. No.",SalesLine."Line No.");`
- codeunit/Codeunit80.txt:5084 [data_or_transaction] `SETRANGE("Source Type",DATABASE::"Sales Line");`
- codeunit/Codeunit80.txt:5085 [data_or_transaction] `SETRANGE("Source Subtype",SalesLine."Document Type");`
- codeunit/Codeunit80.txt:5086 [data_or_transaction] `SETRANGE("Source Batch Name",'');`
- codeunit/Codeunit80.txt:5087 [data_or_transaction] `SETRANGE("Source Prod. Order Line",0);`
- codeunit/Codeunit80.txt:5090 [branch] `CASE FunctionType OF`
- codeunit/Codeunit80.txt:5093 [data_or_transaction] `TrackingSpecification.SETRANGE(Correction,FALSE);`
- codeunit/Codeunit80.txt:5094 [branch] `IF NOT TrackingSpecification.ISEMPTY THEN`
- codeunit/Codeunit80.txt:5096 [data_or_transaction] `ReservEntry.SETFILTER("Serial No.",'<>%1','');`
- codeunit/Codeunit80.txt:5097 [branch] `IF NOT ReservEntry.ISEMPTY THEN`
- codeunit/Codeunit80.txt:5099 [data_or_transaction] `ReservEntry.SETRANGE("Serial No.");`
- codeunit/Codeunit80.txt:5100 [data_or_transaction] `ReservEntry.SETFILTER("Lot No.",'<>%1','');`
- codeunit/Codeunit80.txt:5101 [branch] `IF NOT ReservEntry.ISEMPTY THEN`
- codeunit/Codeunit80.txt:5106 [branch] `IF ReservEntry.FINDSET THEN`
- codeunit/Codeunit80.txt:5107 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5108 [branch] `IF (ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '') THEN`
- codeunit/Codeunit80.txt:5110 [branch] `UNTIL ReservEntry.NEXT = 0;`

### Codeunit 80 / SaveInvoiceSpecification
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5118 [branch] `IF TempInvoicingSpecification.FINDSET THEN BEGIN`
- codeunit/Codeunit80.txt:5119 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5123 [branch] `IF NOT TempTrackingSpecification.INSERT THEN BEGIN`
- codeunit/Codeunit80.txt:5126 [branch] `IF TempInvoicingSpecification."Qty. to Invoice (Base)" = TempInvoicingSpecification."Quantity Invoiced (Base)" THEN`
- codeunit/Codeunit80.txt:5128 [branch] `ELSE`
- codeunit/Codeunit80.txt:5133 [branch] `UNTIL TempInvoicingSpecification.NEXT = 0;`

### Codeunit 80 / InsertTrackingSpecification
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5143 [branch] `IF TempTrackingSpecification.FINDSET THEN BEGIN`
- codeunit/Codeunit80.txt:5144 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5150 [branch] `IF TempTrackingSpecification."Buffer Status" = TempTrackingSpecification."Buffer Status"::MODIFY THEN`
- codeunit/Codeunit80.txt:5152 [branch] `ELSE`
- codeunit/Codeunit80.txt:5154 [branch] `UNTIL TempTrackingSpecification.NEXT = 0;`

### Codeunit 80 / InsertValueEntryRelation
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5166 [branch] `IF TempValueEntryRelation.FINDSET THEN BEGIN`
- codeunit/Codeunit80.txt:5167 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5170 [branch] `UNTIL TempValueEntryRelation.NEXT = 0;`

### Codeunit 80 / PostItemCharge
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5184 [branch] `IF NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN`
- codeunit/Codeunit80.txt:5186 [branch] `ELSE`
- codeunit/Codeunit80.txt:5189 [branch] `IF SalesLineToPost."Currency Code" <> '' THEN`
- codeunit/Codeunit80.txt:5192 [branch] `ELSE`
- codeunit/Codeunit80.txt:5197 [branch] `IF SalesHeader."Currency Code" <> '' THEN`
- codeunit/Codeunit80.txt:5213 [state_assignment] `SalesLine.Quantity := SalesLine.Quantity - QtyToAssign;`
- codeunit/Codeunit80.txt:5215 [branch] `IF SalesHeader."Currency Code" <> '' THEN`

### Codeunit 80 / SaveTempWhseSplitSpec
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5232 [branch] `IF TempHandlingSpecification.FINDSET THEN`
- codeunit/Codeunit80.txt:5233 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5240 [branch] `UNTIL TempHandlingSpecification.NEXT = 0;`

### Codeunit 80 / TransferReservToItemJnlLine
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5246 [branch] `IF QtyToBeShippedBase = 0 THEN`
- codeunit/Codeunit80.txt:5250 [branch] `IF NOT SalesOrderLine."Drop Shipment" THEN`
- codeunit/Codeunit80.txt:5251 [branch] `IF NOT HasSpecificTracking(SalesOrderLine."No.") AND HasInvtPickLine(SalesOrderLine) THEN`
- codeunit/Codeunit80.txt:5258 [branch] `ELSE`
- codeunit/Codeunit80.txt:5261 [branch] `ELSE BEGIN`
- codeunit/Codeunit80.txt:5263 [data_or_transaction] `TempTrackingSpecification2.SETRANGE("Source Type",DATABASE::"Purchase Line");`
- codeunit/Codeunit80.txt:5264 [data_or_transaction] `TempTrackingSpecification2.SETRANGE("Source Subtype",1);`
- codeunit/Codeunit80.txt:5265 [data_or_transaction] `TempTrackingSpecification2.SETRANGE("Source ID",SalesOrderLine."Purchase Order No.");`
- codeunit/Codeunit80.txt:5266 [data_or_transaction] `TempTrackingSpecification2.SETRANGE("Source Batch Name",'');`
- codeunit/Codeunit80.txt:5267 [data_or_transaction] `TempTrackingSpecification2.SETRANGE("Source Prod. Order Line",0);`
- codeunit/Codeunit80.txt:5268 [data_or_transaction] `TempTrackingSpecification2.SETRANGE("Source Ref. No.",SalesOrderLine."Purch. Order Line No.");`
- codeunit/Codeunit80.txt:5269 [branch] `IF TempTrackingSpecification2.ISEMPTY THEN`
- codeunit/Codeunit80.txt:5276 [branch] `ELSE BEGIN`
- codeunit/Codeunit80.txt:5281 [branch] `IF TempTrackingSpecification2."Quantity (Base)" / QtyToBeShippedBase < 0 THEN`
- codeunit/Codeunit80.txt:5282 [data_or_transaction] `ERROR(Text043);`
- codeunit/Codeunit80.txt:5283 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5289 [branch] `UNTIL TempTrackingSpecification2.NEXT = 0;`

### Codeunit 80 / TransferReservFromPurchLine
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5307 [branch] `IF QtyToBeShippedBase = 0 THEN`
- codeunit/Codeunit80.txt:5313 [data_or_transaction] `ReservEntry.SETRANGE("Source ID",SalesLine."Document No.");`
- codeunit/Codeunit80.txt:5314 [data_or_transaction] `ReservEntry.SETRANGE("Source Ref. No.",SalesLine."Line No.");`
- codeunit/Codeunit80.txt:5315 [data_or_transaction] `ReservEntry.SETRANGE("Source Type",DATABASE::"Sales Line");`
- codeunit/Codeunit80.txt:5316 [data_or_transaction] `ReservEntry.SETRANGE("Source Subtype",SalesLine."Document Type");`
- codeunit/Codeunit80.txt:5317 [data_or_transaction] `ReservEntry.SETRANGE("Source Batch Name",'');`
- codeunit/Codeunit80.txt:5318 [data_or_transaction] `ReservEntry.SETRANGE("Source Prod. Order Line",0);`
- codeunit/Codeunit80.txt:5319 [data_or_transaction] `ReservEntry.SETFILTER("Qty. to Handle (Base)",'<>0');`
- codeunit/Codeunit80.txt:5320 [branch] `IF NOT ReservEntry.ISEMPTY THEN`
- codeunit/Codeunit80.txt:5322 [data_or_transaction] `TempTrackingSpecification2.SETFILTER("Qty. to Handle (Base)",'<>0');`
- codeunit/Codeunit80.txt:5323 [branch] `IF TempTrackingSpecification2.ISEMPTY THEN`
- codeunit/Codeunit80.txt:5326 [branch] `ELSE BEGIN`
- codeunit/Codeunit80.txt:5330 [branch] `IF -TempTrackingSpecification2."Quantity (Base)" / QtyToBeShippedBase < 0 THEN`
- codeunit/Codeunit80.txt:5331 [data_or_transaction] `ERROR(Text043);`
- codeunit/Codeunit80.txt:5332 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5339 [branch] `IF RemainingQuantity <> 0 THEN`
- codeunit/Codeunit80.txt:5340 [data_or_transaction] `ERROR(Text044);`
- codeunit/Codeunit80.txt:5341 [branch] `UNTIL TempTrackingSpecification2.NEXT = 0;`

### Codeunit 80 / SetWhseRcptHeader
Source: codeunit/Codeunit80.txt

### Codeunit 80 / SetWhseShptHeader
Source: codeunit/Codeunit80.txt

### Codeunit 80 / CopyPurchCommentLines
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5367 [data_or_transaction] `PurchCommentLine.SETRANGE("Document Type",FromDocumentType);`
- codeunit/Codeunit80.txt:5368 [data_or_transaction] `PurchCommentLine.SETRANGE("No.",FromNumber);`
- codeunit/Codeunit80.txt:5369 [branch] `IF PurchCommentLine.FINDSET THEN`
- codeunit/Codeunit80.txt:5370 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5375 [branch] `UNTIL PurchCommentLine.NEXT = 0;`

### Codeunit 80 / GetItem
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5381 [data_or_transaction] `TESTFIELD(Type,Type::Item);`
- codeunit/Codeunit80.txt:5382 [data_or_transaction] `TESTFIELD("No.");`
- codeunit/Codeunit80.txt:5383 [branch] `IF "No." <> Item."No." THEN`

### Codeunit 80 / GetNextSalesline
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5390 [branch] `IF NOT SalesLinesProcessed THEN`
- codeunit/Codeunit80.txt:5391 [branch] `IF SalesLine.NEXT = 1 THEN`
- codeunit/Codeunit80.txt:5394 [data_or_transaction, branch] `IF TempPrepaymentSalesLine.FIND('-') THEN BEGIN`

### Codeunit 80 / CreatePrepaymentLines
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5417 [data_or_transaction] `SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit80.txt:5418 [data_or_transaction] `SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit80.txt:5419 [data_or_transaction, branch] `IF NOT FIND('+') THEN`
- codeunit/Codeunit80.txt:5422 [data_or_transaction] `SETFILTER(Quantity,'>0');`
- codeunit/Codeunit80.txt:5423 [data_or_transaction] `SETFILTER("Qty. to Invoice",'>0');`
- codeunit/Codeunit80.txt:5425 [data_or_transaction, branch] `IF FIND('-') THEN`
- codeunit/Codeunit80.txt:5426 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5427 [branch] `IF CompleteFunctionality THEN BEGIN`
- codeunit/Codeunit80.txt:5428 [branch] `IF SalesHeader."Document Type" <> SalesHeader."Document Type"::Invoice THEN BEGIN`
- codeunit/Codeunit80.txt:5429 [branch] `IF NOT SalesHeader.Ship AND ("Qty. to Invoice" = Quantity - "Quantity Invoiced") THEN`
- codeunit/Codeunit80.txt:5430 [branch] `IF "Qty. Shipped Not Invoiced" < "Qty. to Invoice" THEN`
- codeunit/Codeunit80.txt:5431 [data_or_transaction] `VALIDATE("Qty. to Invoice","Qty. Shipped Not Invoiced");`
- codeunit/Codeunit80.txt:5434 [branch] `IF "Prepayment %" <> 100 THEN`
- codeunit/Codeunit80.txt:5435 [branch] `CASE TRUE OF`
- codeunit/Codeunit80.txt:5456 [branch] `END ELSE`
- codeunit/Codeunit80.txt:5457 [branch] `IF NOT PrePmtTestRun THEN BEGIN`
- codeunit/Codeunit80.txt:5462 [branch] `IF "Prepmt Amt to Deduct" <> 0 THEN BEGIN`
- codeunit/Codeunit80.txt:5467 [data_or_transaction] `GenPostingSetup.TESTFIELD("Sales Prepayments Account");`
- codeunit/Codeunit80.txt:5471 [branch] `IF SalesHeader."Compress Prepayment" THEN BEGIN`
- codeunit/Codeunit80.txt:5472 [data_or_transaction] `TempPrepmtSalesLine.SETRANGE("No.",GLAcc."No.");`
- codeunit/Codeunit80.txt:5473 [data_or_transaction] `TempPrepmtSalesLine.SETRANGE("Dimension Set ID","Dimension Set ID");`
- codeunit/Codeunit80.txt:5476 [branch] `IF TempLineFound THEN BEGIN`
- codeunit/Codeunit80.txt:5481 [data_or_transaction] `TempPrepmtSalesLine.VALIDATE(`
- codeunit/Codeunit80.txt:5483 [data_or_transaction] `TempPrepmtSalesLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");`
- codeunit/Codeunit80.txt:5485 [branch] `IF "Prepayment %" < TempPrepmtSalesLine."Prepayment %" THEN`
- codeunit/Codeunit80.txt:5488 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:5494 [branch] `IF CompleteFunctionality THEN`
- codeunit/Codeunit80.txt:5495 [data_or_transaction] `TempPrepmtSalesLine.VALIDATE(Type,TempPrepmtSalesLine.Type::"G/L Account")`
- codeunit/Codeunit80.txt:5496 [branch] `ELSE`
- codeunit/Codeunit80.txt:5498 [data_or_transaction] `TempPrepmtSalesLine.VALIDATE("No.",GenPostingSetup."Sales Prepayments Account");`
- codeunit/Codeunit80.txt:5500 [data_or_transaction] `TempPrepmtSalesLine.VALIDATE(Quantity,-1);`
- codeunit/Codeunit80.txt:5504 [data_or_transaction] `TempPrepmtSalesLine.VALIDATE("Unit Price","Prepmt Amt to Deduct");`
- codeunit/Codeunit80.txt:5505 [data_or_transaction] `TempPrepmtSalesLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");`
- codeunit/Codeunit80.txt:5519 [data_or_transaction, branch] `IF TempExtTextLine.FIND('-') THEN`
- codeunit/Codeunit80.txt:5520 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5528 [branch] `UNTIL TempExtTextLine.NEXT = 0;`
- codeunit/Codeunit80.txt:5531 [branch] `UNTIL NEXT = 0`

### Codeunit 80 / InsertedPrepmtVATBaseToDeduct
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5541 [branch] `IF SalesHeader."Prices Including VAT" THEN`
- codeunit/Codeunit80.txt:5549 [branch] `ELSE`
- codeunit/Codeunit80.txt:5554 [branch] `IF "Document Type" = "Document Type"::Order THEN`
- codeunit/Codeunit80.txt:5556 [branch] `ELSE`

### Codeunit 80 / DividePrepmtAmountLCY
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5573 [data_or_transaction] `SETFILTER(Type,'<>%1',Type::" ");`
- codeunit/Codeunit80.txt:5574 [branch] `IF FINDSET THEN`
- codeunit/Codeunit80.txt:5575 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5576 [branch] `IF SalesHeader."Currency Code" <> '' THEN`
- codeunit/Codeunit80.txt:5585 [branch] `ELSE`
- codeunit/Codeunit80.txt:5589 [branch] `UNTIL NEXT = 0;`

### Codeunit 80 / UpdatePrepmtAmountInvBuf
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5599 [data_or_transaction] `SETRANGE("Attached to Line No.",PrepmtSalesLineNo);`
- codeunit/Codeunit80.txt:5600 [data_or_transaction, branch] `IF FINDSET(TRUE) THEN`
- codeunit/Codeunit80.txt:5601 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5605 [branch] `UNTIL NEXT = 0;`

### Codeunit 80 / AdjustPrepmtAmountLCY
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5621 [branch] `IF PrepmtSalesLine."Prepayment Line" THEN BEGIN`
- codeunit/Codeunit80.txt:5627 [data_or_transaction] `SETRANGE("Attached to Line No.",PrepmtSalesLine."Line No.");`
- codeunit/Codeunit80.txt:5628 [data_or_transaction, branch] `IF FINDSET(TRUE) THEN BEGIN`
- codeunit/Codeunit80.txt:5630 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5633 [branch] `IF "Document Type" = "Document Type"::Invoice THEN BEGIN`
- codeunit/Codeunit80.txt:5638 [branch] `IF SalesLine."Qty. to Invoice" <> "Qty. to Invoice" THEN`
- codeunit/Codeunit80.txt:5646 [branch] `IF ("Prepayment %" <> 100) OR IsFinalInvoice THEN`
- codeunit/Codeunit80.txt:5650 [branch] `IF SalesHeader."Prices Including VAT" THEN`
- codeunit/Codeunit80.txt:5651 [branch] `IF (("Prepayment %" <> 100) OR IsFinalInvoice) AND (DeductionFactor = 1) THEN BEGIN`
- codeunit/Codeunit80.txt:5656 [branch] `IF "VAT Calculation Type" <> "VAT Calculation Type"::"Full VAT" THEN`
- codeunit/Codeunit80.txt:5660 [branch] `UNTIL NEXT = 0;`

### Codeunit 80 / CalcPrepmtAmtToDeduct
Source: codeunit/Codeunit80.txt

### Codeunit 80 / GetQtyToInvoice
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5685 [branch] `IF SalesHeader.Ship THEN`
- codeunit/Codeunit80.txt:5687 [branch] `IF "Qty. to Invoice" > AllowedQtyToInvoice THEN`

### Codeunit 80 / GetLineDataFromOrder
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5702 [state_assignment] `Quantity := SalesOrderLine.Quantity;`

### Codeunit 80 / CalcPrepmtRoundingAmounts
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5716 [branch] `IF "VAT Calculation Type" <> "VAT Calculation Type"::"Full VAT" THEN BEGIN`

### Codeunit 80 / UpdatePrepmtSalesLineWithRounding
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5735 [branch] `IF ABS(TotalRoundingAmount[1]) <= GLSetup."Amount Rounding Precision" THEN BEGIN`
- codeunit/Codeunit80.txt:5736 [branch] `IF "Prepayment %" = 100 THEN`
- codeunit/Codeunit80.txt:5743 [branch] `IF (PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0) THEN BEGIN`
- codeunit/Codeunit80.txt:5754 [branch] `IF ("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0) THEN`
- codeunit/Codeunit80.txt:5759 [branch] `IF (PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0) THEN BEGIN`
- codeunit/Codeunit80.txt:5772 [branch] `IF "Currency Code" = '' THEN`

### Codeunit 80 / CalcRoundedAmount
Source: codeunit/Codeunit80.txt

### Codeunit 80 / GetSalesOrderLine
Source: codeunit/Codeunit80.txt

### Codeunit 80 / DecrementPrepmtAmtInvLCY
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5801 [branch] `IF TempPrepmtDeductLCYSalesLine.FIND THEN BEGIN`

### Codeunit 80 / AdjustFinalInvWith100PctPrepmt
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5813 [data_or_transaction] `SETRANGE("Prepayment %",100);`
- codeunit/Codeunit80.txt:5814 [data_or_transaction, branch] `IF FINDSET(TRUE) THEN`
- codeunit/Codeunit80.txt:5815 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5816 [branch] `IF IsFinalInvoice THEN BEGIN`
- codeunit/Codeunit80.txt:5818 [branch] `IF "Document Type" = "Document Type"::Order THEN`
- codeunit/Codeunit80.txt:5820 [branch] `IF DiffToLineDiscAmt <> 0 THEN BEGIN`
- codeunit/Codeunit80.txt:5829 [branch] `UNTIL NEXT = 0;`

### Codeunit 80 / GetPrepmtDiffToLineAmount
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5837 [branch] `IF SalesLine."Prepayment %" = 100 THEN`
- codeunit/Codeunit80.txt:5838 [branch] `IF GET(SalesLine."Document Type",SalesLine."Document No.",SalesLine."Line No.") THEN`

### Codeunit 80 / MergeSaleslines
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5846 [data_or_transaction] `SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit80.txt:5847 [data_or_transaction] `SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit80.txt:5848 [data_or_transaction, branch] `IF FIND('-') THEN`
- codeunit/Codeunit80.txt:5849 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5852 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit80.txt:5855 [data_or_transaction] `SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit80.txt:5856 [data_or_transaction] `SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit80.txt:5857 [data_or_transaction, branch] `IF FIND('-') THEN`
- codeunit/Codeunit80.txt:5858 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5861 [branch] `UNTIL NEXT = 0;`

### Codeunit 80 / PostJobContractLine
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5867 [branch] `IF SalesLine."Job Contract Entry No." = 0 THEN`
- codeunit/Codeunit80.txt:5872 [data_or_transaction] `SalesLine.TESTFIELD("Job Contract Entry No.",0);`
- codeunit/Codeunit80.txt:5874 [data_or_transaction] `SalesLine.TESTFIELD("Job No.");`
- codeunit/Codeunit80.txt:5875 [data_or_transaction] `SalesLine.TESTFIELD("Job Task No.");`
- codeunit/Codeunit80.txt:5877 [branch] `IF SalesHeader."Document Type" = SalesHeader."Document Type"::Invoice THEN`
- codeunit/Codeunit80.txt:5879 [branch] `IF SalesHeader."Document Type" = SalesHeader."Document Type"::"Credit Memo" THEN`

### Codeunit 80 / InsertICGenJnlLine
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5891 [data_or_transaction] `SalesHeader.TESTFIELD("Sell-to IC Partner Code",'');`
- codeunit/Codeunit80.txt:5892 [data_or_transaction] `SalesHeader.TESTFIELD("Bill-to IC Partner Code",'');`
- codeunit/Codeunit80.txt:5893 [data_or_transaction] `SalesLine.TESTFIELD("IC Partner Ref. Type",SalesLine."IC Partner Ref. Type"::"G/L Account");`
- codeunit/Codeunit80.txt:5898 [data_or_transaction] `TempICGenJnlLine.VALIDATE("Posting Date",SalesHeader."Posting Date");`
- codeunit/Codeunit80.txt:5905 [data_or_transaction] `TempICGenJnlLine.VALIDATE("Account Type",TempICGenJnlLine."Account Type"::"IC Partner");`
- codeunit/Codeunit80.txt:5906 [data_or_transaction] `TempICGenJnlLine.VALIDATE("Account No.",SalesLine."IC Partner Code");`
- codeunit/Codeunit80.txt:5916 [data_or_transaction] `TempICGenJnlLine.VALIDATE("Bal. Account Type",TempICGenJnlLine."Bal. Account Type"::"G/L Account");`
- codeunit/Codeunit80.txt:5917 [data_or_transaction] `TempICGenJnlLine.VALIDATE("Bal. Account No.",SalesLine."No.");`
- codeunit/Codeunit80.txt:5921 [data_or_transaction] `Vend.SETRANGE("IC Partner Code",SalesLine."IC Partner Code");`
- codeunit/Codeunit80.txt:5922 [branch] `IF Vend.FINDFIRST THEN BEGIN`
- codeunit/Codeunit80.txt:5923 [data_or_transaction] `TempICGenJnlLine.VALIDATE("Bal. Gen. Bus. Posting Group",Vend."Gen. Bus. Posting Group");`
- codeunit/Codeunit80.txt:5924 [data_or_transaction] `TempICGenJnlLine.VALIDATE("Bal. VAT Bus. Posting Group",Vend."VAT Bus. Posting Group");`
- codeunit/Codeunit80.txt:5926 [data_or_transaction] `TempICGenJnlLine.VALIDATE("Bal. VAT Prod. Posting Group",SalesLine."VAT Prod. Posting Group");`
- codeunit/Codeunit80.txt:5931 [branch] `IF ICPartner."Cost Distribution in LCY" AND (SalesLine."Currency Code" <> '') THEN BEGIN`
- codeunit/Codeunit80.txt:5943 [branch] `ELSE`
- codeunit/Codeunit80.txt:5949 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:5953 [branch] `IF SalesHeader."Document Type" IN [SalesHeader."Document Type"::"Return Order",SalesHeader."Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit80.txt:5955 [branch] `ELSE`
- codeunit/Codeunit80.txt:5958 [branch] `IF TempICGenJnlLine."Bal. VAT %" <> 0 THEN`
- codeunit/Codeunit80.txt:5961 [data_or_transaction] `TempICGenJnlLine.VALIDATE(Amount);`

### Codeunit 80 / PostICGenJnl
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5971 [data_or_transaction] `TempICGenJnlLine.SETFILTER(Amount,'<>%1',0);`
- codeunit/Codeunit80.txt:5972 [data_or_transaction, branch] `IF TempICGenJnlLine.FIND('-') THEN`
- codeunit/Codeunit80.txt:5973 [branch] `REPEAT`
- codeunit/Codeunit80.txt:5976 [branch] `IF TempICGenJnlLine.Amount <> 0 THEN`
- codeunit/Codeunit80.txt:5978 [branch] `UNTIL TempICGenJnlLine.NEXT = 0;`

### Codeunit 80 / TestGetShipmentPPmtAmtToDeduct
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:5989 [data_or_transaction] `SalesLine2.SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit80.txt:5990 [data_or_transaction] `SalesLine2.SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit80.txt:5991 [data_or_transaction] `SalesLine2.SETFILTER(Quantity,'>0');`
- codeunit/Codeunit80.txt:5992 [data_or_transaction] `SalesLine2.SETFILTER("Qty. to Invoice",'>0');`
- codeunit/Codeunit80.txt:5993 [data_or_transaction] `SalesLine2.SETFILTER("Shipment No.",'<>%1','');`
- codeunit/Codeunit80.txt:5994 [data_or_transaction] `SalesLine2.SETFILTER("Prepmt Amt to Deduct",'<>0');`
- codeunit/Codeunit80.txt:5995 [branch] `IF SalesLine2.ISEMPTY THEN`
- codeunit/Codeunit80.txt:5997 [data_or_transaction] `SalesLine2.SETRANGE("Prepmt Amt to Deduct");`
- codeunit/Codeunit80.txt:5999 [branch] `IF SalesLine2.FINDSET THEN`
- codeunit/Codeunit80.txt:6000 [branch] `REPEAT`
- codeunit/Codeunit80.txt:6001 [branch] `IF SalesShptLine.GET(SalesLine2."Shipment No.",SalesLine2."Shipment Line No.") THEN BEGIN`
- codeunit/Codeunit80.txt:6005 [branch] `IF TempSalesShptLine.INSERT THEN;`
- codeunit/Codeunit80.txt:6007 [branch] `IF NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLine."Order Line No.") THEN BEGIN`
- codeunit/Codeunit80.txt:6019 [branch] `UNTIL SalesLine2.NEXT = 0;`
- codeunit/Codeunit80.txt:6021 [branch] `IF TempSalesLine3.FINDSET THEN`
- codeunit/Codeunit80.txt:6022 [branch] `REPEAT`
- codeunit/Codeunit80.txt:6023 [branch] `IF TempSalesShptLine.GET(TempSalesLine3."Shipment No.",TempSalesLine3."Shipment Line No.") THEN BEGIN`
- codeunit/Codeunit80.txt:6024 [branch] `IF SalesLine2.GET(TempSalesLine3."Document Type"::Order,TempSalesShptLine."Order No.",TempSalesShptLine."Order Line No.") THEN`
- codeunit/Codeunit80.txt:6030 [branch] `IF TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct THEN`
- codeunit/Codeunit80.txt:6031 [data_or_transaction] `ERROR(STRSUBSTNO(Text050,SalesLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));`
- codeunit/Codeunit80.txt:6036 [data_or_transaction] `ERROR(STRSUBSTNO(Text051,SalesLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));`
- codeunit/Codeunit80.txt:6039 [branch] `UNTIL TempSalesLine3.NEXT = 0;`

### Codeunit 80 / AdjustInvLineWith100PctPrepmt
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6047 [branch] `IF SalesInvoiceLine."Prepayment %" = 100 THEN BEGIN`
- codeunit/Codeunit80.txt:6050 [branch] `IF TempTotalSalesLine."Qty. to Invoice" = SalesOrderLine.Quantity - SalesOrderLine."Quantity Invoiced" THEN BEGIN`
- codeunit/Codeunit80.txt:6053 [branch] `IF DiffAmtToDeduct <> 0 THEN BEGIN`

### Codeunit 80 / ArchiveUnpostedOrder
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6068 [branch] `IF NOT SalesSetup."Archive Quotes and Orders" THEN`
- codeunit/Codeunit80.txt:6070 [branch] `IF NOT (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order,SalesHeader."Document Type"::"Return Order"]) THEN`
- codeunit/Codeunit80.txt:6073 [data_or_transaction] `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit80.txt:6074 [data_or_transaction] `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit80.txt:6075 [data_or_transaction] `SalesLine.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit80.txt:6076 [branch] `IF SalesHeader."Document Type" = SalesHeader."Document Type"::Order THEN`
- codeunit/Codeunit80.txt:6077 [data_or_transaction] `SalesLine.SETFILTER("Qty. to Ship",'<>0')`
- codeunit/Codeunit80.txt:6078 [branch] `ELSE`
- codeunit/Codeunit80.txt:6079 [data_or_transaction] `SalesLine.SETFILTER("Return Qty. to Receive",'<>0');`
- codeunit/Codeunit80.txt:6080 [branch] `IF NOT SalesLine.ISEMPTY THEN BEGIN`

### Codeunit 80 / SynchBOMSerialNo
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6097 [data_or_transaction, branch] `IF NOT ServItemTmpCmp3.FIND('-') THEN`
- codeunit/Codeunit80.txt:6100 [data_or_transaction, branch] `IF NOT ServItemTmp3.FIND('-') THEN`
- codeunit/Codeunit80.txt:6104 [branch] `REPEAT`
- codeunit/Codeunit80.txt:6108 [branch] `IF TempSalesShipMntLine.INSERT THEN;`
- codeunit/Codeunit80.txt:6109 [branch] `UNTIL ServItemTmp3.NEXT = 0;`
- codeunit/Codeunit80.txt:6111 [data_or_transaction, branch] `IF NOT TempSalesShipMntLine.FIND('-') THEN`
- codeunit/Codeunit80.txt:6118 [branch] `REPEAT`
- codeunit/Codeunit80.txt:6121 [data_or_transaction] `ServItemTmp3.SETRANGE("Sales/Serv. Shpt. Document No.",TempSalesShipMntLine."Document No.");`
- codeunit/Codeunit80.txt:6122 [data_or_transaction] `ServItemTmp3.SETRANGE("Sales/Serv. Shpt. Line No.",TempSalesShipMntLine."Line No.");`
- codeunit/Codeunit80.txt:6123 [data_or_transaction, branch] `IF ServItemTmp3.FIND('-') THEN`
- codeunit/Codeunit80.txt:6124 [branch] `REPEAT`
- codeunit/Codeunit80.txt:6125 [data_or_transaction] `ServItemTmpCmp3.SETRANGE(Active,TRUE);`
- codeunit/Codeunit80.txt:6126 [data_or_transaction] `ServItemTmpCmp3.SETRANGE("Parent Service Item No.",ServItemTmp3."No.");`
- codeunit/Codeunit80.txt:6127 [data_or_transaction, branch] `IF ServItemTmpCmp3.FIND('-') THEN`
- codeunit/Codeunit80.txt:6128 [branch] `REPEAT`
- codeunit/Codeunit80.txt:6132 [branch] `UNTIL ServItemTmpCmp3.NEXT = 0;`
- codeunit/Codeunit80.txt:6133 [branch] `UNTIL ServItemTmp3.NEXT = 0;`
- codeunit/Codeunit80.txt:6134 [data_or_transaction] `ItemLedgEntry.SETRANGE("Document No.",TempSalesShipMntLine."Document No.");`
- codeunit/Codeunit80.txt:6135 [data_or_transaction] `ItemLedgEntry.SETRANGE("Document Type",ItemLedgEntry."Document Type"::"Sales Shipment");`
- codeunit/Codeunit80.txt:6136 [data_or_transaction] `ItemLedgEntry.SETRANGE("Document Line No.",TempSalesShipMntLine."Line No.");`
- codeunit/Codeunit80.txt:6137 [data_or_transaction, branch] `IF ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4.FIND('-') THEN BEGIN`
- codeunit/Codeunit80.txt:6141 [branch] `REPEAT`
- codeunit/Codeunit80.txt:6142 [branch] `IF ItemLedgEntry2."Item No." = ServItemTmpCmp4."No." THEN`
- codeunit/Codeunit80.txt:6144 [branch] `ELSE`
- codeunit/Codeunit80.txt:6145 [branch] `IF ItemLedgEntry2.NEXT = 0 THEN`
- codeunit/Codeunit80.txt:6147 [branch] `UNTIL EndLoop;`
- codeunit/Codeunit80.txt:6148 [data_or_transaction] `ItemLedgEntry2.SETRANGE("Entry No.",ItemLedgEntry2."Entry No.",ItemLedgEntry2."Entry No." + ChildCount - 1);`
- codeunit/Codeunit80.txt:6149 [branch] `IF ItemLedgEntry2.FINDSET THEN`
- codeunit/Codeunit80.txt:6150 [branch] `REPEAT`
- codeunit/Codeunit80.txt:6153 [branch] `UNTIL ItemLedgEntry2.NEXT = 0;`
- codeunit/Codeunit80.txt:6154 [branch] `REPEAT`
- codeunit/Codeunit80.txt:6160 [data_or_transaction] `TempItemLedgEntry2.SETRANGE("Item No.",ServItemCompLocal."No.");`
- codeunit/Codeunit80.txt:6161 [branch] `IF TempItemLedgEntry2.FINDFIRST THEN BEGIN`
- codeunit/Codeunit80.txt:6167 [branch] `UNTIL ServItemTmpCmp4.NEXT = 0;`
- codeunit/Codeunit80.txt:6169 [branch] `UNTIL TempSalesShipMntLine.NEXT = 0;`

### Codeunit 80 / GetGLSetup
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6174 [branch] `IF NOT GLSetupRead THEN`

### Codeunit 80 / LockTables
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6186 [branch] `IF NOT GLSetup.OptimGLEntLockForMultiuserEnv THEN BEGIN`
- codeunit/Codeunit80.txt:6188 [branch] `IF GLEntry.FINDLAST THEN;`

### Codeunit 80 / PostCustomerEntry
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6215 [branch] `IF "Currency Code" = '' THEN`
- codeunit/Codeunit80.txt:6217 [branch] `ELSE`

### Codeunit 80 / UpdateSalesHeader
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6250 [branch] `CASE GenJnlLineDocType OF`

### Codeunit 80 / CaptureOrRefundCreditCardPmnt
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6271 [branch] `IF NOT IsOnlinePayment(SalesHeader) THEN`
- codeunit/Codeunit80.txt:6274 [branch] `IF NOT Invoice THEN`
- codeunit/Codeunit80.txt:6277 [branch] `IF "Document Type" = "Document Type"::"Credit Memo" THEN`

### Codeunit 80 / AuthorizeCreditCard
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6292 [branch] `IF DOPaymentMgt.IsValidPaymentMethod("Payment Method Code") THEN BEGIN`
- codeunit/Codeunit80.txt:6293 [branch] `IF DOPaymentMgt.IsAuthorizationRequired OR AuthorizationRequired THEN`
- codeunit/Codeunit80.txt:6295 [data_or_transaction] `TESTFIELD("Credit Card No.");`

### Codeunit 80 / MAX
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6303 [branch] `IF number1 > number2 THEN`

### Codeunit 80 / PostBalanceEntry
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6327 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit80.txt:6329 [branch] `ELSE`
- codeunit/Codeunit80.txt:6333 [branch] `IF "Bal. Account Type" = "Bal. Account Type"::"Bank Account" THEN`
- codeunit/Codeunit80.txt:6342 [data_or_transaction] `CustLedgEntry.CALCFIELDS(Amount);`
- codeunit/Codeunit80.txt:6343 [branch] `IF CustLedgEntry.Amount = 0 THEN`
- codeunit/Codeunit80.txt:6345 [branch] `ELSE`
- codeunit/Codeunit80.txt:6351 [branch] `IF "Currency Code" = '' THEN`
- codeunit/Codeunit80.txt:6353 [branch] `ELSE`
- codeunit/Codeunit80.txt:6367 [branch] `IF TransactionLogEntryNo <> 0 THEN BEGIN`
- codeunit/Codeunit80.txt:6368 [branch] `CASE "Document Type" OF`

### Codeunit 80 / FindCustLedgEntry
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6381 [data_or_transaction] `CustLedgEntry.SETRANGE("Document Type",DocType);`
- codeunit/Codeunit80.txt:6382 [data_or_transaction] `CustLedgEntry.SETRANGE("Document No.",DocNo);`

### Codeunit 80 / IsOnlinePayment
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6390 [branch] `IF DOPaymentMgt.IsValidPaymentMethod(SalesHeader."Payment Method Code") THEN`

### Codeunit 80 / SortLines
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6398 [branch] `IF GLSetup.OptimGLEntLockForMultiuserEnv THEN`
- codeunit/Codeunit80.txt:6400 [branch] `ELSE`

### Codeunit 80 / IsAuthorized
Source: codeunit/Codeunit80.txt

### Codeunit 80 / ItemLedgerEntryExist
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6413 [branch] `IF SalesHeader.Ship OR SalesHeader.Receive THEN`
- codeunit/Codeunit80.txt:6419 [branch] `ELSE`

### Codeunit 80 / CheckCustBlockage
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6433 [branch] `IF SalesHeader.Receive THEN`
- codeunit/Codeunit80.txt:6435 [branch] `ELSE BEGIN`
- codeunit/Codeunit80.txt:6436 [branch] `IF SalesHeader.Ship AND CheckDocumentType(ExecuteDocCheck) THEN BEGIN`
- codeunit/Codeunit80.txt:6438 [data_or_transaction] `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit80.txt:6439 [data_or_transaction] `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit80.txt:6440 [data_or_transaction] `SalesLine.SETFILTER("Qty. to Ship",'<>0');`
- codeunit/Codeunit80.txt:6441 [data_or_transaction] `SalesLine.SETRANGE("Shipment No.",'');`
- codeunit/Codeunit80.txt:6442 [branch] `IF NOT SalesLine.ISEMPTY THEN`
- codeunit/Codeunit80.txt:6444 [branch] `END ELSE`

### Codeunit 80 / CheckDocumentType
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6451 [branch] `IF ExecuteDocCheck THEN BEGIN`

### Codeunit 80 / UpdateWonOpportunities
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6467 [branch] `IF "Document Type" = "Document Type"::Order THEN BEGIN`
- codeunit/Codeunit80.txt:6470 [data_or_transaction] `Opp.SETRANGE("Sales Document Type",Opp."Sales Document Type"::Order);`
- codeunit/Codeunit80.txt:6471 [data_or_transaction] `Opp.SETRANGE("Sales Document No.","No.");`
- codeunit/Codeunit80.txt:6472 [data_or_transaction] `Opp.SETRANGE(Status,Opp.Status::Won);`
- codeunit/Codeunit80.txt:6473 [branch] `IF Opp.FINDFIRST THEN BEGIN`
- codeunit/Codeunit80.txt:6479 [data_or_transaction] `OpportunityEntry.SETRANGE(Active,TRUE);`
- codeunit/Codeunit80.txt:6480 [data_or_transaction] `OpportunityEntry.SETRANGE("Opportunity No.",Opp."No.");`
- codeunit/Codeunit80.txt:6481 [branch] `IF OpportunityEntry.FINDFIRST THEN BEGIN`

### Codeunit 80 / UpdateQtyToBeInvoiced
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6491 [branch] `IF TrackingSpecificationExists THEN BEGIN`
- codeunit/Codeunit80.txt:6494 [branch] `END ELSE`
- codeunit/Codeunit80.txt:6495 [branch] `IF HasATOShippedNotInvoiced THEN BEGIN`
- codeunit/Codeunit80.txt:6497 [branch] `IF ABS(QtyToBeInvoicedBase) > ABS(RemQtyToBeInvoicedBase) THEN`
- codeunit/Codeunit80.txt:6500 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:6505 [branch] `IF ABS(QtyToBeInvoiced) > ABS(SalesShptLine.Quantity - SalesShptLine."Quantity Invoiced") THEN BEGIN`

### Codeunit 80 / UpdateRemainingQtyToBeInvoiced
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6515 [branch] `IF RemQtyToInvoiceCurrLine < RemQtyToBeInvoiced THEN BEGIN`

### Codeunit 80 / IsEndLoopForShippedNotInvoiced
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6523 [branch] `IF TrackingSpecificationExists THEN`
- codeunit/Codeunit80.txt:6526 [branch] `IF HasATOShippedNotInvoiced THEN BEGIN`
- codeunit/Codeunit80.txt:6528 [branch] `IF NOT HasATOShippedNotInvoiced THEN`

### Codeunit 80 / SetItemEntryRelation
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6538 [branch] `IF TrackingSpecificationExists THEN BEGIN`
- codeunit/Codeunit80.txt:6541 [branch] `END ELSE`
- codeunit/Codeunit80.txt:6542 [branch] `IF HasATOShippedNotInvoiced THEN BEGIN`
- codeunit/Codeunit80.txt:6545 [branch] `END ELSE`

### Codeunit 80 / PostATOAssocItemJnlLine
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6555 [branch] `IF SalesLine."Document Type" = SalesLine."Document Type"::Order THEN BEGIN`
- codeunit/Codeunit80.txt:6558 [branch] `IF ABS(RemQtyToBeInvoiced) >= ABS("Assembled Quantity") THEN BEGIN`
- codeunit/Codeunit80.txt:6567 [branch] `END ELSE BEGIN`
- codeunit/Codeunit80.txt:6568 [branch] `IF RemQtyToBeInvoiced <> 0 THEN`

### Codeunit 80 / GetOpenLinkedATOs
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6598 [data_or_transaction] `SalesLine2.SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit80.txt:6599 [data_or_transaction] `SalesLine2.SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit80.txt:6600 [data_or_transaction, branch] `IF SalesLine2.FIND('-') THEN`
- codeunit/Codeunit80.txt:6601 [branch] `REPEAT`
- codeunit/Codeunit80.txt:6602 [branch] `IF SalesLine2.AsmToOrderExists(AsmHeader) THEN`
- codeunit/Codeunit80.txt:6603 [branch] `IF AsmHeader.Status = AsmHeader.Status::Open THEN BEGIN`
- codeunit/Codeunit80.txt:6604 [data_or_transaction] `TempAsmHeader.TRANSFERFIELDS(AsmHeader);`
- codeunit/Codeunit80.txt:6607 [branch] `UNTIL SalesLine2.NEXT = 0;`

### Codeunit 80 / ReopenAsmOrders
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6614 [data_or_transaction, branch] `IF TempAsmHeader.FIND('-') THEN`
- codeunit/Codeunit80.txt:6615 [branch] `REPEAT`
- codeunit/Codeunit80.txt:6617 [state_assignment] `AsmHeader.Status := AsmHeader.Status::Open;`
- codeunit/Codeunit80.txt:6619 [branch] `UNTIL TempAsmHeader.NEXT = 0;`

### Codeunit 80 / InitPostATO
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6627 [branch] `IF SalesLine.AsmToOrderExists(AsmHeader) THEN BEGIN`
- codeunit/Codeunit80.txt:6635 [branch] `IF NOT HasQtyToAsm(SalesLine,AsmHeader) THEN`

### Codeunit 80 / PostATO
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6651 [branch] `IF SalesLine.AsmToOrderExists(AsmHeader) THEN BEGIN`
- codeunit/Codeunit80.txt:6659 [branch] `IF NOT HasQtyToAsm(SalesLine,AsmHeader) THEN`
- codeunit/Codeunit80.txt:6661 [branch] `IF AsmHeader."Remaining Quantity (Base)" = 0 THEN`

### Codeunit 80 / FinalizePostATO
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6694 [branch] `IF SalesLine.AsmToOrderExists(AsmHeader) THEN BEGIN`
- codeunit/Codeunit80.txt:6702 [data_or_transaction] `AsmHeader.TESTFIELD("Remaining Quantity (Base)",0);`

### Codeunit 80 / CheckATOLink
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6715 [branch] `IF SalesLine."Qty. to Asm. to Order (Base)" = 0 THEN`
- codeunit/Codeunit80.txt:6717 [branch] `IF SalesLine.AsmToOrderExists(AsmHeader) THEN`

### Codeunit 80 / DeleteATOLinks
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6727 [data_or_transaction] `SETRANGE(Type,Type::Sale);`
- codeunit/Codeunit80.txt:6728 [data_or_transaction] `SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit80.txt:6729 [data_or_transaction] `SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit80.txt:6730 [branch] `IF NOT ISEMPTY THEN`

### Codeunit 80 / HasQtyToAsm
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6737 [branch] `IF SalesLine."Qty. to Asm. to Order (Base)" = 0 THEN`
- codeunit/Codeunit80.txt:6739 [branch] `IF SalesLine."Qty. to Ship (Base)" = 0 THEN`
- codeunit/Codeunit80.txt:6741 [branch] `IF AsmHeader."Quantity to Assemble (Base)" = 0 THEN`

### Codeunit 80 / GetATOItemLedgEntriesNotInvoiced
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6753 [branch] `IF PostedATOLink.FindLinksFromSalesLine(SalesLine) THEN`
- codeunit/Codeunit80.txt:6754 [branch] `REPEAT`
- codeunit/Codeunit80.txt:6756 [data_or_transaction] `ItemLedgEntry.SETRANGE("Document Type",ItemLedgEntry."Document Type"::"Sales Shipment");`
- codeunit/Codeunit80.txt:6757 [data_or_transaction] `ItemLedgEntry.SETRANGE("Document No.",PostedATOLink."Document No.");`
- codeunit/Codeunit80.txt:6758 [data_or_transaction] `ItemLedgEntry.SETRANGE("Document Line No.",PostedATOLink."Document Line No.");`
- codeunit/Codeunit80.txt:6759 [data_or_transaction] `ItemLedgEntry.SETRANGE("Assemble to Order",TRUE);`
- codeunit/Codeunit80.txt:6760 [data_or_transaction] `ItemLedgEntry.SETRANGE("Completely Invoiced",FALSE);`
- codeunit/Codeunit80.txt:6761 [branch] `IF ItemLedgEntry.FINDSET THEN`
- codeunit/Codeunit80.txt:6762 [branch] `REPEAT`
- codeunit/Codeunit80.txt:6763 [branch] `IF ItemLedgEntry.Quantity <> ItemLedgEntry."Invoiced Quantity" THEN BEGIN`
- codeunit/Codeunit80.txt:6767 [branch] `UNTIL ItemLedgEntry.NEXT = 0;`
- codeunit/Codeunit80.txt:6768 [branch] `UNTIL PostedATOLink.NEXT = 0;`

### Codeunit 80 / SetWhseJnlRegisterCU
Source: codeunit/Codeunit80.txt

### Codeunit 80 / PostWhseShptLines
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6787 [branch] `IF ATOLineFound THEN`
- codeunit/Codeunit80.txt:6789 [branch] `IF NonATOLineFound THEN`
- codeunit/Codeunit80.txt:6791 [data_or_transaction] `SalesShptLine2.TESTFIELD(Quantity,TotalSalesShptLineQty);`
- codeunit/Codeunit80.txt:6796 [branch] `IF ATOLineFound AND (ATOWhseShptLine."Qty. to Ship (Base)" > 0) THEN`
- codeunit/Codeunit80.txt:6799 [branch] `IF NonATOLineFound AND (NonATOWhseShptLine."Qty. to Ship (Base)" > 0) THEN`

### Codeunit 80 / GetCountryCode
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6808 [branch] `IF SalesLine."Shipment No." <> '' THEN BEGIN`

### Codeunit 80 / GetCountryRegionCode
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6827 [branch] `IF ShipToCode <> '' THEN BEGIN`

### Codeunit 80 / UpdateIncomingDocument
Source: codeunit/Codeunit80.txt

### Codeunit 80 / CheckItemCharge
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6846 [branch] `CASE "Applies-to Doc. Type" OF`
- codeunit/Codeunit80.txt:6857 [data_or_transaction] `ERROR(Text061Err);`
- codeunit/Codeunit80.txt:6868 [data_or_transaction] `ERROR(Text061Err);`

### Codeunit 80 / CheckItemReservDisruption
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6892 [data_or_transaction] `Item.SETFILTER("Location Filter","Location Code");`
- codeunit/Codeunit80.txt:6893 [data_or_transaction] `Item.SETFILTER("Variant Filter","Variant Code");`
- codeunit/Codeunit80.txt:6894 [data_or_transaction] `Item.CALCFIELDS("Reserved Qty. on Inventory","Net Change");`
- codeunit/Codeunit80.txt:6895 [data_or_transaction] `CALCFIELDS("Reserved Qty. (Base)");`
- codeunit/Codeunit80.txt:6907 [data_or_transaction] `ERROR('');`

### Codeunit 80 / InsertTempSKU
Source: codeunit/Codeunit80.txt

### Codeunit 80 / InitProgressWindow
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6925 [branch] `IF SalesHeader.Invoice THEN`
- codeunit/Codeunit80.txt:6932 [branch] `ELSE`

### Codeunit 80 / CheckCertificateOfSupplyStatus
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6945 [branch] `IF SalesShptLine.Quantity <> 0 THEN`

### Codeunit 80 / HasSpecificTracking
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6960 [branch] `IF Item."Item Tracking Code" <> '' THEN BEGIN`

### Codeunit 80 / HasInvtPickLine
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6971 [data_or_transaction] `SETRANGE("Activity Type","Activity Type"::"Invt. Pick");`
- codeunit/Codeunit80.txt:6972 [data_or_transaction] `SETRANGE("Source Type",DATABASE::"Sales Line");`
- codeunit/Codeunit80.txt:6973 [data_or_transaction] `SETRANGE("Source Subtype",SalesLine."Document Type");`
- codeunit/Codeunit80.txt:6974 [data_or_transaction] `SETRANGE("Source No.",SalesLine."Document No.");`
- codeunit/Codeunit80.txt:6975 [data_or_transaction] `SETRANGE("Source Line No.",SalesLine."Line No.");`

### Codeunit 80 / FindTempItemChargeAssgntSales
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:6984 [data_or_transaction] `TempItemChargeAssgntSales.SETRANGE("Document Line No.",SalesLineNo);`

### Codeunit 80 / UpdateInvoicedQtyOnShipmentLine
Source: codeunit/Codeunit80.txt

### Codeunit 80 / ValidateQuantity
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:7008 [branch] `IF STRPOS(PItemNo,'&') > 0 THEN`
- codeunit/Codeunit80.txt:7009 [data_or_transaction] `LItemLedgerEntry.SETFILTER("Item No.",'''+PItemNo+''')`
- codeunit/Codeunit80.txt:7010 [branch] `ELSE`
- codeunit/Codeunit80.txt:7011 [data_or_transaction] `LItemLedgerEntry.SETFILTER("Item No.",PItemNo);`
- codeunit/Codeunit80.txt:7012 [data_or_transaction] `LItemLedgerEntry.SETFILTER("Location Code",PLocationCode);`
- codeunit/Codeunit80.txt:7013 [data_or_transaction] `{LItemLedgerEntry.SETRANGE(Open,TRUE);`
- codeunit/Codeunit80.txt:7014 [data_or_transaction] `LItemLedgerEntry.SETFILTER(Quantity,'>0');}`
- codeunit/Codeunit80.txt:7015 [data_or_transaction, branch] `IF LItemLedgerEntry.FIND('-') THEN`
- codeunit/Codeunit80.txt:7016 [branch] `REPEAT`
- codeunit/Codeunit80.txt:7018 [branch] `UNTIL LItemLedgerEntry.NEXT = 0;`
- codeunit/Codeunit80.txt:7020 [branch] `IF (USERID = 'AD') AND (PItemNo = 'ER 012000') THEN`

### Codeunit 80 / SendEmailFP
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:7053 [branch] `IF StartDate > D THEN BEGIN`
- codeunit/Codeunit80.txt:7056 [data_or_transaction] `SMTPMailSetup.FIND('-');`
- codeunit/Codeunit80.txt:7059 [branch] `IF StartDate = 0D THEN`
- codeunit/Codeunit80.txt:7063 [data_or_transaction] `NoSeriesLine.SETRANGE("Series Code",NoSeriesCode);`
- codeunit/Codeunit80.txt:7064 [data_or_transaction] `NoSeriesLine.SETRANGE("Starting Date",0D,StartDate);`
- codeunit/Codeunit80.txt:7065 [branch] `IF NoSeriesLine.FINDLAST THEN BEGIN`
- codeunit/Codeunit80.txt:7067 [data_or_transaction] `NoSeriesLine.SETRANGE("Starting Date",NoSeriesLine."Starting Date");`
- codeunit/Codeunit80.txt:7068 [data_or_transaction] `NoSeriesLine.SETRANGE("Series Code",NoSeriesCode);`
- codeunit/Codeunit80.txt:7069 [data_or_transaction] `NoSeriesLine.SETRANGE(Open,TRUE);`
- codeunit/Codeunit80.txt:7072 [branch] `IF NoSeriesLine.FINDLAST THEN`
- codeunit/Codeunit80.txt:7077 [branch] `IF MaxNoSeries <> '' THEN`
- codeunit/Codeunit80.txt:7099 [branch] `IF(int_maxseries - int_taxseries) = 5000 THEN BEGIN`
- codeunit/Codeunit80.txt:7108 [data_or_transaction] `NoSeries.SETFILTER(Code, NoSeriesCode);`
- codeunit/Codeunit80.txt:7109 [branch] `IF NoSeries.FINDFIRST THEN`
- codeunit/Codeunit80.txt:7112 [data_or_transaction] `UserSetup.SETFILTER("User ID", NoSeries."User ID (Email Notification)");`
- codeunit/Codeunit80.txt:7113 [branch] `IF UserSetup.FINDFIRST THEN`

### Codeunit 80 / CopyExternalDocumentLine
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:7143 [branch] `IF WMS THEN`
- codeunit/Codeunit80.txt:7144 [data_or_transaction] `ExternalDocumentLine.SETRANGE("Table No.",7320)`
- codeunit/Codeunit80.txt:7145 [branch] `ELSE`
- codeunit/Codeunit80.txt:7146 [data_or_transaction] `ExternalDocumentLine.SETRANGE("Table No.",36);`
- codeunit/Codeunit80.txt:7149 [data_or_transaction] `ExternalDocumentLine.SETRANGE("No.",FromNumber);`
- codeunit/Codeunit80.txt:7150 [data_or_transaction, branch] `IF ExternalDocumentLine.FIND('-') THEN`
- codeunit/Codeunit80.txt:7151 [branch] `REPEAT`
- codeunit/Codeunit80.txt:7158 [branch] `UNTIL ExternalDocumentLine.NEXT = 0;`

### Codeunit 80 / CalcSlsChrgLineAmt
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:7174 [data_or_transaction] `SalesLine.SETRANGE(SalesLine."Document Type", TempSlsHeader."Document Type");`
- codeunit/Codeunit80.txt:7175 [data_or_transaction] `SalesLine.SETFILTER(SalesLine."Document No.", TempSlsHeader."No.");`
- codeunit/Codeunit80.txt:7177 [data_or_transaction] `SalesLine.SETFILTER(SalesLine."No.",'<>%1','');`
- codeunit/Codeunit80.txt:7179 [data_or_transaction, branch] `IF SalesLine.FIND('-') THEN`
- codeunit/Codeunit80.txt:7180 [branch] `REPEAT`
- codeunit/Codeunit80.txt:7186 [branch] `IF SalesLine.Quantity <> 0 THEN`
- codeunit/Codeunit80.txt:7193 [branch] `UNTIL SalesLine.NEXT = 0;`

### Codeunit 80 / UpdateSlsChrgInvAmt
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:7209 [data_or_transaction] `SalesLine.SETRANGE(SalesLine."Document Type", SalesHeader."Document Type");`
- codeunit/Codeunit80.txt:7210 [data_or_transaction] `SalesLine.SETFILTER(SalesLine."Document No.", SalesHeader."No.");`
- codeunit/Codeunit80.txt:7211 [data_or_transaction, branch] `IF SalesLine.FIND('-') THEN`

### Codeunit 80 / SlsChrgLineAmtUpdToSlsChrgAmtHdr
Source: codeunit/Codeunit80.txt

### Codeunit 80 / CalcSlsChrgLineAmt2
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:7242 [data_or_transaction] `SalesLine.SETRANGE(SalesLine."Document Type", RecSlsHeader."Document Type");`
- codeunit/Codeunit80.txt:7243 [data_or_transaction] `SalesLine.SETFILTER(SalesLine."Document No.", RecSlsHeader."No.");`
- codeunit/Codeunit80.txt:7245 [data_or_transaction] `SalesLine.SETFILTER(SalesLine."No.",'<>%1','');`
- codeunit/Codeunit80.txt:7247 [data_or_transaction, branch] `IF SalesLine.FIND('-') THEN`
- codeunit/Codeunit80.txt:7248 [branch] `REPEAT`
- codeunit/Codeunit80.txt:7249 [branch] `IF SalesLine.Quantity * SalesLine."Qty. to Invoice" <> 0 THEN`
- codeunit/Codeunit80.txt:7255 [branch] `UNTIL SalesLine.NEXT = 0;`

### Codeunit 80 / UpdateSlsChrgRemLineAmt
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:7265 [data_or_transaction] `SlsLine.SETRANGE(SlsLine."Document Type", RecSlsHeader."Document Type");`
- codeunit/Codeunit80.txt:7266 [data_or_transaction] `SlsLine.SETFILTER(SlsLine."Document No.", RecSlsHeader."No.");`
- codeunit/Codeunit80.txt:7267 [data_or_transaction] `SlsLine.SETFILTER(SlsLine."Quantity Invoiced", '<>%1', 0);`
- codeunit/Codeunit80.txt:7268 [data_or_transaction, branch] `IF SlsLine.FIND('-') THEN`
- codeunit/Codeunit80.txt:7269 [branch] `REPEAT`
- codeunit/Codeunit80.txt:7273 [branch] `UNTIL SlsLine.NEXT = 0;`

### Codeunit 80 / CalcInsentifTambahanLineAmt
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:7291 [data_or_transaction] `SalesLine.SETRANGE(SalesLine."Document Type", TempSlsHeader."Document Type");`
- codeunit/Codeunit80.txt:7292 [data_or_transaction] `SalesLine.SETFILTER(SalesLine."Document No.", TempSlsHeader."No.");`
- codeunit/Codeunit80.txt:7294 [data_or_transaction] `SalesLine.SETFILTER(SalesLine.Type, '<>%1', SalesLine.Type::" ");`
- codeunit/Codeunit80.txt:7299 [data_or_transaction, branch] `IF SalesLine.FIND('-') THEN`
- codeunit/Codeunit80.txt:7300 [branch] `REPEAT`
- codeunit/Codeunit80.txt:7304 [branch] `IF SalesLine.Quantity <> 0 THEN`
- codeunit/Codeunit80.txt:7311 [data_or_transaction] `SlsInvHeader.SETFILTER(SlsInvHeader."Order No.", TempSlsHeader."No.");`
- codeunit/Codeunit80.txt:7312 [data_or_transaction, branch] `IF SlsInvHeader.FIND('-')THEN`
- codeunit/Codeunit80.txt:7313 [branch] `REPEAT`
- codeunit/Codeunit80.txt:7315 [data_or_transaction] `SlsInvLine.SETFILTER(SlsInvLine."No.", SlsInvHeader."No.");`
- codeunit/Codeunit80.txt:7316 [data_or_transaction] `SlsInvLine.SETRANGE(SlsInvLine.Type, SalesLine.Type);`
- codeunit/Codeunit80.txt:7317 [data_or_transaction] `SlsInvLine.SETFILTER(SlsInvLine."No.", SalesLine."No.");`
- codeunit/Codeunit80.txt:7318 [data_or_transaction] `SlsInvLine.SETRANGE(SlsInvLine."Line No.", SalesLine."Line No.");`
- codeunit/Codeunit80.txt:7319 [data_or_transaction] `SlsInvLine.SETFILTER(SlsInvLine."Insentif Tambahan Inv.Line Amt", '<>%1', 0);`
- codeunit/Codeunit80.txt:7320 [branch] `IF SlsInvLine.FINDFIRST THEN`
- codeunit/Codeunit80.txt:7322 [branch] `UNTIL SlsInvHeader.NEXT = 0;`
- codeunit/Codeunit80.txt:7331 [branch] `UNTIL SalesLine.NEXT = 0;`

### Codeunit 80 / InsentifTmbhnLineAmtUpdToInsentifTmbhnAmtHdr
Source: codeunit/Codeunit80.txt

### Codeunit 80 / CalcInsentifTambahanLineAmt2
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:7360 [data_or_transaction] `SalesLine.SETRANGE(SalesLine."Document Type", RecSlsHeader."Document Type");`
- codeunit/Codeunit80.txt:7361 [data_or_transaction] `SalesLine.SETFILTER(SalesLine."Document No.", RecSlsHeader."No.");`
- codeunit/Codeunit80.txt:7363 [data_or_transaction] `SalesLine.SETFILTER(SalesLine.Type, '<>%1', SalesLine.Type::" ");`
- codeunit/Codeunit80.txt:7365 [data_or_transaction, branch] `IF SalesLine.FIND('-') THEN BEGIN`
- codeunit/Codeunit80.txt:7366 [branch] `REPEAT`
- codeunit/Codeunit80.txt:7367 [branch] `IF SalesLine.Quantity <> 0 THEN`
- codeunit/Codeunit80.txt:7371 [branch] `IF tipe = 2 THEN BEGIN   //MPT - tipe 2 digunakan untuk posting invoic`
- codeunit/Codeunit80.txt:7377 [branch] `UNTIL SalesLine.NEXT = 0;`
- codeunit/Codeunit80.txt:7382 [branch] `IF tipe = 2 THEN BEGIN`

### Codeunit 80 / UpdateInsentifTambahanHdr
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:7400 [data_or_transaction] `SalesLine.SETRANGE(SalesLine."Document Type", SalesHeader."Document Type");`
- codeunit/Codeunit80.txt:7401 [data_or_transaction] `SalesLine.SETFILTER(SalesLine."Document No.", SalesHeader."No.");`
- codeunit/Codeunit80.txt:7403 [data_or_transaction] `SalesLine.SETFILTER(SalesLine.Type, '<>%1', SalesLine.Type::" ");`
- codeunit/Codeunit80.txt:7405 [data_or_transaction, branch] `IF SalesLine.FIND('-') THEN`

### Codeunit 80 / PostInsentifTambahanEntry
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:7440 [branch] `IF "Currency Code" = '' THEN`
- codeunit/Codeunit80.txt:7442 [branch] `ELSE`
- codeunit/Codeunit80.txt:7452 [branch] `IF "Document Type" = "Document Type"::Order THEN`
- codeunit/Codeunit80.txt:7458 [branch] `ELSE`

### Codeunit 80 / PostStampDutyEntry
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:7505 [branch] `IF "Currency Code" = '' THEN`
- codeunit/Codeunit80.txt:7507 [branch] `ELSE`

### Codeunit 80 / InsUpdSalesItemCustRegister
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:7541 [branch] `IF PItemNo = '' THEN`
- codeunit/Codeunit80.txt:7543 [branch] `IF LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate) THEN`
- codeunit/Codeunit80.txt:7545 [branch] `ELSE`
- codeunit/Codeunit80.txt:7548 [branch] `IF LModeInsert THEN`
- codeunit/Codeunit80.txt:7555 [branch] `IF LItem.GET(PItemNo) THEN`
- codeunit/Codeunit80.txt:7560 [branch] `ELSE`
- codeunit/Codeunit80.txt:7561 [branch] `IF LResource.GET(PItemNo) THEN`
- codeunit/Codeunit80.txt:7567 [branch] `CASE PTransaction OF`
- codeunit/Codeunit80.txt:7571 [branch] `IF PLCY THEN`
- codeunit/Codeunit80.txt:7578 [branch] `ELSE`
- codeunit/Codeunit80.txt:7589 [branch] `IF PLCY THEN`
- codeunit/Codeunit80.txt:7596 [branch] `ELSE`
- codeunit/Codeunit80.txt:7607 [branch] `IF PLCY THEN`
- codeunit/Codeunit80.txt:7609 [branch] `ELSE`
- codeunit/Codeunit80.txt:7614 [branch] `IF LModeInsert THEN`
- codeunit/Codeunit80.txt:7616 [branch] `ELSE`

### Codeunit 80 / UpdateSalesInvoiceCreditMemo
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:7648 [branch] `CASE PType OF`
- codeunit/Codeunit80.txt:7651 [branch] `IF LSalesInvHeader.GET(PDocNo) THEN`
- codeunit/Codeunit80.txt:7654 [branch] `IF LSalesInvHeader."Currency Code" <> '' THEN`
- codeunit/Codeunit80.txt:7655 [branch] `IF LSalesInvHeader."Currency Factor" <> 0 THEN`
- codeunit/Codeunit80.txt:7657 [branch] `IF LSalesInvHeader."VAT Bus. Posting Group" = 'TD' THEN`
- codeunit/Codeunit80.txt:7662 [data_or_transaction] `LValEntry.SETFILTER("Document No.",LSalesInvHeader."No.");`
- codeunit/Codeunit80.txt:7664 [data_or_transaction] `LValEntry.SETRANGE("Document Line No.",PLineNo);`
- codeunit/Codeunit80.txt:7665 [data_or_transaction, branch] `IF LValEntry.FIND('-') THEN`
- codeunit/Codeunit80.txt:7666 [branch] `REPEAT`
- codeunit/Codeunit80.txt:7670 [branch] `UNTIL LValEntry.NEXT = 0;`
- codeunit/Codeunit80.txt:7672 [branch] `ELSE`
- codeunit/Codeunit80.txt:7676 [data_or_transaction] `LSalesInvLine.SETFILTER("Document No.",LSalesInvHeader."No.");`
- codeunit/Codeunit80.txt:7677 [data_or_transaction] `LSalesInvLine.SETRANGE("Line No.",PLineNo);`
- codeunit/Codeunit80.txt:7678 [data_or_transaction, branch] `IF LSalesInvLine.FIND('-') THEN`
- codeunit/Codeunit80.txt:7679 [branch] `REPEAT`
- codeunit/Codeunit80.txt:7680 [branch] `CASE LSalesInvLine.Type OF`
- codeunit/Codeunit80.txt:7684 [branch] `IF LCurrRate = 1 THEN`
- codeunit/Codeunit80.txt:7693 [branch] `ELSE`
- codeunit/Codeunit80.txt:7702 [branch] `UNTIL LSalesInvLine.NEXT = 0;`
- codeunit/Codeunit80.txt:7708 [branch] `IF LSalesCrMemoHeader.GET(PDocNo) THEN`
- codeunit/Codeunit80.txt:7711 [branch] `IF LSalesCrMemoHeader."Currency Code" <> '' THEN`
- codeunit/Codeunit80.txt:7712 [branch] `IF LSalesCrMemoHeader."Currency Factor" <> 0 THEN`
- codeunit/Codeunit80.txt:7714 [branch] `IF LSalesCrMemoHeader."Pre-Assigned No." = '' THEN`
- codeunit/Codeunit80.txt:7718 [data_or_transaction] `LSalesCrMemoLine.SETFILTER("Document No.",LSalesCrMemoHeader."No.");`
- codeunit/Codeunit80.txt:7719 [data_or_transaction] `LSalesCrMemoLine.SETRANGE("Line No.",PLineNo);`
- codeunit/Codeunit80.txt:7720 [data_or_transaction, branch] `IF LSalesCrMemoLine.FIND('-') THEN`
- codeunit/Codeunit80.txt:7721 [branch] `REPEAT`
- codeunit/Codeunit80.txt:7722 [branch] `CASE LSalesCrMemoLine.Type OF`
- codeunit/Codeunit80.txt:7726 [branch] `IF LCurrRate = 1 THEN`
- codeunit/Codeunit80.txt:7735 [branch] `ELSE`
- codeunit/Codeunit80.txt:7744 [branch] `UNTIL LSalesCrMemoLine.NEXT = 0;`
- codeunit/Codeunit80.txt:7746 [branch] `ELSE`
- codeunit/Codeunit80.txt:7751 [data_or_transaction] `LValEntry.SETFILTER("Document No.",PDocNo);`
- codeunit/Codeunit80.txt:7753 [data_or_transaction] `LValEntry.SETRANGE("Document Line No.",PLineNo);`
- codeunit/Codeunit80.txt:7754 [data_or_transaction, branch] `IF LValEntry.FIND('-') THEN`
- codeunit/Codeunit80.txt:7755 [branch] `REPEAT`
- codeunit/Codeunit80.txt:7759 [branch] `UNTIL LValEntry.NEXT = 0;`

### Codeunit 80 / CheckDeptMAS
Source: codeunit/Codeunit80.txt
- codeunit/Codeunit80.txt:7772 [branch] `IF sls_header."Document Type" = sls_header."Document Type"::Order THEN`
- codeunit/Codeunit80.txt:7774 [branch] `IF (sls_header."Shortcut Dimension 1 Code" = '') THEN`
- codeunit/Codeunit80.txt:7775 [data_or_transaction] `ERROR('Dept. Code masih kosong');`
- codeunit/Codeunit80.txt:7777 [branch] `IF NOT (sls_header."No." IN ['371-16-01582']) THEN`
- codeunit/Codeunit80.txt:7782 [data_or_transaction] `recSalesHeader.SETFILTER("Responsibility Center",'MAS JKT|KPC DAERAH|HYPER');`
- codeunit/Codeunit80.txt:7783 [data_or_transaction] `recSalesHeader.SETRANGE("Posting Date",0D,DateAkhir);`
- codeunit/Codeunit80.txt:7784 [data_or_transaction] `recSalesHeader.SETFILTER("Shortcut Dimension 1 Code",'%1..%2','401','499');`
- codeunit/Codeunit80.txt:7785 [data_or_transaction] `recSalesHeader.SETRANGE("No.",sls_header."No.");`
- codeunit/Codeunit80.txt:7787 [branch] `IF recSalesHeader.COUNT > 0 THEN`
- codeunit/Codeunit80.txt:7788 [data_or_transaction] `ERROR('Dept Code kepala 4 baru digunakan mulai 2 Jan 2017');`
- codeunit/Codeunit80.txt:7791 [data_or_transaction] `recSalesHeader.SETFILTER("Responsibility Center",'MAS JKT|KPC DAERAH|HYPER|E-COMM');`
- codeunit/Codeunit80.txt:7792 [data_or_transaction] `recSalesHeader.SETRANGE("Posting Date",DateAkhir,DateLama);`
- codeunit/Codeunit80.txt:7793 [data_or_transaction] `recSalesHeader.SETFILTER("Shortcut Dimension 1 Code",'%1..%2','301','399');`
- codeunit/Codeunit80.txt:7794 [data_or_transaction] `recSalesHeader.SETRANGE("No.",sls_header."No.");`
- codeunit/Codeunit80.txt:7796 [branch] `IF recSalesHeader.COUNT > 0 THEN`
- codeunit/Codeunit80.txt:7797 [data_or_transaction] `ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');`

### Codeunit 80 / SetInvBayangan
Source: codeunit/Codeunit80.txt

### Codeunit 5760 / Code
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:62 [data_or_transaction] `SETRANGE("No.","No.");`
- codeunit/Codeunit5760.txt:63 [data_or_transaction] `SETFILTER("Qty. to Receive",'>0');`
- codeunit/Codeunit5760.txt:64 [data_or_transaction, branch] `IF FIND('-') THEN`
- codeunit/Codeunit5760.txt:65 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:66 [data_or_transaction] `TESTFIELD("Unit of Measure Code");`
- codeunit/Codeunit5760.txt:69 [branch] `IF WhseRqst."Document Status" <> WhseRqst."Document Status"::Released THEN`
- codeunit/Codeunit5760.txt:70 [data_or_transaction] `ERROR(Text000,"Source Document","Source No.");`
- codeunit/Codeunit5760.txt:73 [branch] `IF Rec_Loc.Ownership THEN`
- codeunit/Codeunit5760.txt:74 [data_or_transaction] `TESTFIELD(Owner);`
- codeunit/Codeunit5760.txt:76 [branch] `UNTIL NEXT = 0`
- codeunit/Codeunit5760.txt:77 [branch] `ELSE`
- codeunit/Codeunit5760.txt:78 [data_or_transaction] `ERROR(Text001);`
- codeunit/Codeunit5760.txt:86 [data_or_transaction] `WhseRcptHeader.TESTFIELD("Posting Date");`
- codeunit/Codeunit5760.txt:88 [branch] `IF WhseRcptHeader."Receiving No." = '' THEN BEGIN`
- codeunit/Codeunit5760.txt:89 [data_or_transaction] `WhseRcptHeader.TESTFIELD("Receiving No. Series");`
- codeunit/Codeunit5760.txt:99 [data_or_transaction] `FINDSET(TRUE,TRUE);`
- codeunit/Codeunit5760.txt:100 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:101 [data_or_transaction] `SETRANGE("Source Type","Source Type");`
- codeunit/Codeunit5760.txt:102 [data_or_transaction] `SETRANGE("Source Subtype","Source Subtype");`
- codeunit/Codeunit5760.txt:103 [data_or_transaction] `SETRANGE("Source No.","Source No.");`
- codeunit/Codeunit5760.txt:113 [branch] `IF FINDLAST THEN;`
- codeunit/Codeunit5760.txt:114 [data_or_transaction] `SETRANGE("Source Type");`
- codeunit/Codeunit5760.txt:115 [data_or_transaction] `SETRANGE("Source Subtype");`
- codeunit/Codeunit5760.txt:116 [data_or_transaction] `SETRANGE("Source No.");`
- codeunit/Codeunit5760.txt:117 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit5760.txt:121 [branch] `IF PutAwayRequired AND NOT Location."Use Put-away Worksheet" THEN`

### Codeunit 5760 / GetSourceDocument
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:132 [branch] `CASE "Source Type" OF`

### Codeunit 5760 / MakePreliminaryChecks
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:147 [branch] `IF GenJnlCheckLine.DateNotAllowed("Posting Date") THEN`

### Codeunit 5760 / InitSourceDocumentHeader
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:159 [branch] `CASE "Source Type" OF`
- codeunit/Codeunit5760.txt:167 [data_or_transaction] `PurchHeader.VALIDATE("Posting Date",WhseRcptHeader."Posting Date");`
- codeunit/Codeunit5760.txt:172 [branch] `IF WhseRcptHeader."Vendor Shipment No." <> '' THEN BEGIN`
- codeunit/Codeunit5760.txt:176 [branch] `IF ModifyHeader THEN`
- codeunit/Codeunit5760.txt:186 [data_or_transaction] `SalesHeader.VALIDATE("Posting Date",WhseRcptHeader."Posting Date");`
- codeunit/Codeunit5760.txt:190 [branch] `IF WhseRcptHeader."Vendor Shipment No." <> '' THEN BEGIN`
- codeunit/Codeunit5760.txt:194 [branch] `IF ModifyHeader THEN`
- codeunit/Codeunit5760.txt:203 [data_or_transaction] `TransHeader.VALIDATE("Posting Date",WhseRcptHeader."Posting Date");`
- codeunit/Codeunit5760.txt:206 [branch] `IF WhseRcptHeader."Vendor Shipment No." <> '' THEN BEGIN`
- codeunit/Codeunit5760.txt:210 [branch] `IF ModifyHeader THEN`

### Codeunit 5760 / InitSourceDocumentLines
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:226 [branch] `CASE "Source Type" OF`
- codeunit/Codeunit5760.txt:229 [data_or_transaction] `PurchLine.SETRANGE("Document Type","Source Subtype");`
- codeunit/Codeunit5760.txt:230 [data_or_transaction] `PurchLine.SETRANGE("Document No.","Source No.");`
- codeunit/Codeunit5760.txt:231 [data_or_transaction, branch] `IF PurchLine.FIND('-') THEN`
- codeunit/Codeunit5760.txt:232 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:233 [data_or_transaction] `SETRANGE("Source Line No.",PurchLine."Line No.");`
- codeunit/Codeunit5760.txt:234 [branch] `IF FINDFIRST THEN BEGIN`
- codeunit/Codeunit5760.txt:235 [branch] `IF "Source Document" = "Source Document"::"Purchase Order" THEN BEGIN`
- codeunit/Codeunit5760.txt:237 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:238 [data_or_transaction] `PurchLine.VALIDATE("Qty. to Receive","Qty. to Receive")`
- codeunit/Codeunit5760.txt:239 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5760.txt:241 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:242 [data_or_transaction] `PurchLine.VALIDATE("Return Qty. to Ship",-"Qty. to Receive");`
- codeunit/Codeunit5760.txt:244 [branch] `IF PurchLine."Bin Code" <> "Bin Code" THEN BEGIN`
- codeunit/Codeunit5760.txt:248 [branch] `END ELSE`
- codeunit/Codeunit5760.txt:249 [branch] `IF "Source Document" = "Source Document"::"Purchase Order" THEN BEGIN`
- codeunit/Codeunit5760.txt:251 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:252 [data_or_transaction] `PurchLine.VALIDATE("Qty. to Receive",0);`
- codeunit/Codeunit5760.txt:253 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5760.txt:255 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:256 [data_or_transaction] `PurchLine.VALIDATE("Return Qty. to Ship",0);`
- codeunit/Codeunit5760.txt:258 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:260 [branch] `UNTIL PurchLine.NEXT = 0;`
- codeunit/Codeunit5760.txt:264 [data_or_transaction] `SalesLine.SETRANGE("Document Type","Source Subtype");`
- codeunit/Codeunit5760.txt:265 [data_or_transaction] `SalesLine.SETRANGE("Document No.","Source No.");`
- codeunit/Codeunit5760.txt:266 [data_or_transaction, branch] `IF SalesLine.FIND('-') THEN`
- codeunit/Codeunit5760.txt:267 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:268 [data_or_transaction] `SETRANGE("Source Line No.",SalesLine."Line No.");`
- codeunit/Codeunit5760.txt:269 [branch] `IF FINDFIRST THEN BEGIN`
- codeunit/Codeunit5760.txt:270 [branch] `IF "Source Document" = "Source Document"::"Sales Order" THEN BEGIN`
- codeunit/Codeunit5760.txt:272 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:273 [data_or_transaction] `SalesLine.VALIDATE("Qty. to Ship",-"Qty. to Receive");`
- codeunit/Codeunit5760.txt:274 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5760.txt:276 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:277 [data_or_transaction] `SalesLine.VALIDATE("Return Qty. to Receive","Qty. to Receive");`
- codeunit/Codeunit5760.txt:279 [branch] `IF SalesLine."Bin Code" <> "Bin Code" THEN BEGIN`
- codeunit/Codeunit5760.txt:283 [branch] `END ELSE`
- codeunit/Codeunit5760.txt:284 [branch] `IF "Source Document" = "Source Document"::"Sales Order" THEN BEGIN`
- codeunit/Codeunit5760.txt:286 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:287 [data_or_transaction] `SalesLine.VALIDATE("Qty. to Ship",0);`
- codeunit/Codeunit5760.txt:288 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5760.txt:290 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:291 [data_or_transaction] `SalesLine.VALIDATE("Return Qty. to Receive",0);`
- codeunit/Codeunit5760.txt:293 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:295 [branch] `UNTIL SalesLine.NEXT = 0;`
- codeunit/Codeunit5760.txt:299 [data_or_transaction] `TransLine.SETRANGE("Document No.","Source No.");`
- codeunit/Codeunit5760.txt:300 [data_or_transaction] `TransLine.SETRANGE("Derived From Line No.",0);`
- codeunit/Codeunit5760.txt:301 [data_or_transaction, branch] `IF TransLine.FIND('-') THEN`
- codeunit/Codeunit5760.txt:302 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:303 [data_or_transaction] `SETRANGE("Source Line No.",TransLine."Line No.");`
- codeunit/Codeunit5760.txt:304 [branch] `IF FINDFIRST THEN BEGIN`
- codeunit/Codeunit5760.txt:306 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:307 [data_or_transaction] `TransLine.VALIDATE("Qty. to Receive","Qty. to Receive");`
- codeunit/Codeunit5760.txt:308 [branch] `IF TransLine."Transfer-To Bin Code" <> "Bin Code" THEN BEGIN`
- codeunit/Codeunit5760.txt:312 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5760.txt:314 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:315 [data_or_transaction] `TransLine.VALIDATE("Qty. to Receive",0);`
- codeunit/Codeunit5760.txt:317 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5760.txt:319 [branch] `UNTIL TransLine.NEXT = 0;`
- codeunit/Codeunit5760.txt:322 [data_or_transaction] `SETRANGE("Source Line No.");`

### Codeunit 5760 / PostSourceDocument
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:337 [branch] `CASE "Source Type" OF`
- codeunit/Codeunit5760.txt:340 [branch] `IF "Source Document" = "Source Document"::"Purchase Order" THEN`
- codeunit/Codeunit5760.txt:342 [branch] `ELSE`
- codeunit/Codeunit5760.txt:355 [branch] `CASE WhseSetup."Receipt Posting Policy" OF`
- codeunit/Codeunit5760.txt:358 [branch] `IF PurchPost.RUN(PurchHeader) THEN`
- codeunit/Codeunit5760.txt:371 [branch] `IF "Source Document" = "Source Document"::"Sales Order" THEN`
- codeunit/Codeunit5760.txt:373 [branch] `ELSE`
- codeunit/Codeunit5760.txt:378 [branch] `CASE WhseSetup."Receipt Posting Policy" OF`
- codeunit/Codeunit5760.txt:381 [branch] `IF SalesPost.RUN(SalesHeader) THEN`
- codeunit/Codeunit5760.txt:394 [branch] `IF HideValidationDialog THEN`
- codeunit/Codeunit5760.txt:397 [branch] `CASE WhseSetup."Receipt Posting Policy" OF`
- codeunit/Codeunit5760.txt:400 [branch] `IF TransferPostReceipt.RUN(TransHeader) THEN`

### Codeunit 5760 / GetResultMessage
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:420 [branch] `IF CounterPutAways > 0 THEN`

### Codeunit 5760 / PostUpdateWhseDocuments
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:431 [data_or_transaction, branch] `IF FIND('-') THEN BEGIN`
- codeunit/Codeunit5760.txt:432 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:437 [branch] `IF "Qty. Outstanding" = "Qty. to Receive" THEN`
- codeunit/Codeunit5760.txt:439 [branch] `ELSE BEGIN`
- codeunit/Codeunit5760.txt:440 [data_or_transaction] `WhseRcptLine2.VALIDATE("Qty. Received","Qty. Received" + "Qty. to Receive");`
- codeunit/Codeunit5760.txt:441 [data_or_transaction] `WhseRcptLine2.VALIDATE("Qty. Outstanding","Qty. Outstanding" - "Qty. to Receive");`
- codeunit/Codeunit5760.txt:444 [state_assignment] `WhseRcptLine2.Status := WhseRcptLine2.GetLineStatus;`
- codeunit/Codeunit5760.txt:447 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit5760.txt:451 [branch] `IF WhseRcptHeader."Create Posted Header" THEN BEGIN`
- codeunit/Codeunit5760.txt:457 [data_or_transaction] `WhseRcptLine2.SETRANGE("No.",WhseRcptHeader."No.");`
- codeunit/Codeunit5760.txt:458 [branch] `IF WhseRcptLine2.FINDFIRST THEN BEGIN`
- codeunit/Codeunit5760.txt:461 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5760.txt:467 [branch] `IF Location."Require Put-away" THEN BEGIN`
- codeunit/Codeunit5760.txt:473 [branch] `IF WhsePutawayRequest.INSERT THEN;`

### Codeunit 5760 / CreatePostedRcptHeader
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:485 [branch] `IF NOT WhseRcptHeader."Create Posted Header" THEN BEGIN`
- codeunit/Codeunit5760.txt:491 [data_or_transaction] `PostedWhseRcptHeader.TRANSFERFIELDS(WhseRcptHeader);`
- codeunit/Codeunit5760.txt:497 [branch] `IF NOT Location."Require Put-away" THEN`
- codeunit/Codeunit5760.txt:502 [data_or_transaction] `WhseComment.SETRANGE("Table Name",WhseComment."Table Name"::"Whse. Receipt");`
- codeunit/Codeunit5760.txt:503 [data_or_transaction] `WhseComment.SETRANGE(Type,WhseComment.Type::" ");`
- codeunit/Codeunit5760.txt:504 [data_or_transaction] `WhseComment.SETRANGE("No.",WhseRcptHeader."No.");`
- codeunit/Codeunit5760.txt:505 [data_or_transaction, branch] `IF WhseComment.FIND('-') THEN`
- codeunit/Codeunit5760.txt:506 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:512 [branch] `UNTIL WhseComment.NEXT = 0;`

### Codeunit 5760 / CreatePostedRcptLine
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:520 [data_or_transaction] `TRANSFERFIELDS(WhseRcptLine);`
- codeunit/Codeunit5760.txt:522 [state_assignment] `Quantity := WhseRcptLine."Qty. to Receive";`
- codeunit/Codeunit5760.txt:524 [branch] `CASE WhseRcptLine."Source Document" OF`
- codeunit/Codeunit5760.txt:538 [branch] `IF NOT Location."Require Put-away" THEN BEGIN`
- codeunit/Codeunit5760.txt:541 [state_assignment] `Status := Status::"Completely Put Away";`

### Codeunit 5760 / UpdateWhseRcptLineBuf
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:558 [branch] `IF NOT WhseRcptLineBuf.FIND THEN BEGIN`

### Codeunit 5760 / PostWhseJnlLine
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:574 [branch] `IF Location."Bin Mandatory" THEN BEGIN`
- codeunit/Codeunit5760.txt:587 [data_or_transaction, branch] `IF TempWhseJnlLine2.FIND('-') THEN`
- codeunit/Codeunit5760.txt:588 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:590 [branch] `UNTIL TempWhseJnlLine2.NEXT = 0;`

### Codeunit 5760 / InsertWhseItemEntryRelation
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:599 [branch] `IF ItemEntryRelationCreated THEN BEGIN`
- codeunit/Codeunit5760.txt:600 [data_or_transaction, branch] `IF TempWhseItemEntryRelation.FIND('-') THEN BEGIN`
- codeunit/Codeunit5760.txt:601 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:607 [branch] `UNTIL TempWhseItemEntryRelation.NEXT = 0;`
- codeunit/Codeunit5760.txt:613 [data_or_transaction, branch] `IF TempWhseSplitSpecification.FIND('-') THEN`
- codeunit/Codeunit5760.txt:614 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:623 [branch] `UNTIL TempWhseSplitSpecification.NEXT = 0;`

### Codeunit 5760 / GetFirstPutAwayDocument
Source: codeunit/Codeunit5760.txt

### Codeunit 5760 / GetNextPutAwayDocument
Source: codeunit/Codeunit5760.txt

### Codeunit 5760 / InsertTempWhseJnlLine
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:653 [branch] `IF Location."Directed Put-away and Pick" THEN BEGIN`
- codeunit/Codeunit5760.txt:660 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5760.txt:676 [data_or_transaction] `WhseRcptLineRec.SETFILTER(WhseRcptLineRec."No.",PostedWhseRcptLine."Whse. Receipt No.");`
- codeunit/Codeunit5760.txt:677 [data_or_transaction] `WhseRcptLineRec.SETRANGE(WhseRcptLineRec."Line No.",PostedWhseRcptLine."Whse Receipt Line No.");`
- codeunit/Codeunit5760.txt:678 [data_or_transaction, branch] `IF WhseRcptLineRec.FIND('-') THEN`
- codeunit/Codeunit5760.txt:682 [branch] `CASE "Source Document" OF`
- codeunit/Codeunit5760.txt:716 [branch] `IF SNRequired THEN`
- codeunit/Codeunit5760.txt:717 [data_or_transaction] `TESTFIELD("Qty. per Unit of Measure",1);`

### Codeunit 5760 / CreatePutAwayDoc
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:737 [data_or_transaction] `PostedWhseRcptLine.SETRANGE("No.",WhseRcptHeader."Receiving No.");`
- codeunit/Codeunit5760.txt:738 [data_or_transaction, branch] `IF NOT PostedWhseRcptLine.FIND('-') THEN`
- codeunit/Codeunit5760.txt:741 [data_or_transaction, branch] `IF PostedWhseRcptLine.FIND('-') THEN`
- codeunit/Codeunit5760.txt:742 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:747 [branch] `IF WhseSNRequired OR WhseLNRequired THEN`
- codeunit/Codeunit5760.txt:759 [data_or_transaction, branch] `IF TempPostedWhseRcptLine.FIND('-') THEN`
- codeunit/Codeunit5760.txt:760 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:766 [branch] `UNTIL TempPostedWhseRcptLine.NEXT = 0;`
- codeunit/Codeunit5760.txt:767 [branch] `UNTIL PostedWhseRcptLine.NEXT = 0;`
- codeunit/Codeunit5760.txt:768 [branch] `IF GetFirstPutAwayDocument(WhseActivHeader) THEN`
- codeunit/Codeunit5760.txt:769 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:771 [branch] `UNTIL NOT GetNextPutAwayDocument(WhseActivHeader);`

### Codeunit 5760 / GetLocation
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:776 [branch] `IF LocationCode <> Location.Code THEN`
- codeunit/Codeunit5760.txt:777 [branch] `IF NOT Location.GET(LocationCode) THEN;`

### Codeunit 5760 / SetHideValidationDialog
Source: codeunit/Codeunit5760.txt

### Codeunit 5760 / GetItemUnitOfMeasure2
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:790 [branch] `IF NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode) THEN`

### Codeunit 5760 / SetItemEntryRelation
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:796 [data_or_transaction, branch] `IF ItemEntryRelation.FIND('-') THEN BEGIN`
- codeunit/Codeunit5760.txt:798 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:800 [data_or_transaction] `TempWhseItemEntryRelation.TRANSFERFIELDS(ItemEntryRelation);`
- codeunit/Codeunit5760.txt:805 [branch] `UNTIL ItemEntryRelation.NEXT = 0;`

### Codeunit 5760 / PostUpdatePenerimaan
Source: codeunit/Codeunit5760.txt
- codeunit/Codeunit5760.txt:817 [data_or_transaction] `PenerimaanBrgApply.SETFILTER(PenerimaanBrgApply."Whse. Receipt No.", DocNo);`
- codeunit/Codeunit5760.txt:818 [data_or_transaction] `PenerimaanBrgApply.SETRANGE(PenerimaanBrgApply."Whse. Receipt Line No.", LineNo);`
- codeunit/Codeunit5760.txt:819 [data_or_transaction, branch] `IF PenerimaanBrgApply.FIND('-') THEN`
- codeunit/Codeunit5760.txt:820 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:822 [data_or_transaction] `PenerimaanBrgLine.SETFILTER(PenerimaanBrgLine."No.", PenerimaanBrgApply."Penerimaan No.");`
- codeunit/Codeunit5760.txt:823 [data_or_transaction] `PenerimaanBrgLine.SETRANGE(PenerimaanBrgLine."Line No.", PenerimaanBrgApply."Penerimaan Line No.");`
- codeunit/Codeunit5760.txt:824 [data_or_transaction, branch] `IF PenerimaanBrgLine.FIND('-') THEN`
- codeunit/Codeunit5760.txt:826 [data_or_transaction] `PenerimaanBrgLine.VALIDATE(PenerimaanBrgLine."Qty. Applied", PenerimaanBrgLine."Qty. Applied" + PenerimaanBrgApply."Qty. to Apply");`
- codeunit/Codeunit5760.txt:827 [data_or_transaction] `PenerimaanBrgLine.VALIDATE(PenerimaanBrgLine."Qty. On Apply", PenerimaanBrgLine."Qty. On Apply" - PenerimaanBrgApply."Qty. to Apply");`
- codeunit/Codeunit5760.txt:835 [branch] `UNTIL PenerimaanBrgApply.NEXT = 0;`

## Cross-object and local dispatch edges
- Codeunit 80:85 → Codeunit 80.CheckDeptMAS (local)
- Codeunit 80:160 → Codeunit 80.CreatePrepaymentLines (local)
- Codeunit 80:169 → Codeunit 80.CheckCustBlockage (local)
- Codeunit 80:171 → Codeunit 80.CheckCustBlockage (local)
- Codeunit 80:213 → Codeunit 80.CopyAndCheckItemCharge (local)
- Codeunit 80:232 → Codeunit 80.InitPostATO (local)
- Codeunit 80:242 → Codeunit 80.ValidateQuantity (local)
- Codeunit 80:253 → Codeunit 80.CheckTrackingSpecification (local)
- Codeunit 80:255 → Codeunit 80.CheckWarehouse (local)
- Codeunit 80:270 → Codeunit 80.CheckTrackingSpecification (local)
- Codeunit 80:272 → Codeunit 80.CheckWarehouse (local)
- Codeunit 80:282 → Codeunit 80.InitProgressWindow (local)
- Codeunit 80:398 → Codeunit 80.SendEmailFP (local)
- Codeunit 80:419 → "Release Purchase Document" (symbolic_unresolved)
- Codeunit 80:461 → Codeunit 80.AuthorizeCreditCard (local)
- Codeunit 80:668 → Codeunit 80.CopyExternalDocumentLine (local)
- Codeunit 80:670 → Codeunit 80.CopyExternalDocumentLine (local)
- Codeunit 80:702 → Codeunit 80.CopyCommentLines (local)
- Codeunit 80:763 → Codeunit 80.CopyCommentLines (local)
- Codeunit 80:834 → Codeunit 80.UpdateWonOpportunities (local)
- Codeunit 80:841 → Codeunit 80.CopyCommentLines (local)
- Codeunit 80:878 → Codeunit 80.CopyCommentLines (local)
- Codeunit 80:893 → Codeunit 80.UpdateIncomingDocument (local)
- Codeunit 80:905 → Codeunit 80.MergeSaleslines (local)
- Codeunit 80:906 → Codeunit 80.AdjustFinalInvWith100PctPrepmt (local)
- Codeunit 80:911 → Codeunit 80.SortLines (local)
- Codeunit 80:955 → Codeunit 80.PostATO (local)
- Codeunit 80:972 → Codeunit 80.PostJobContractLine (local)
- Codeunit 80:1014 → Codeunit 80.GetItem (local)
- Codeunit 80:1033 → Codeunit 80.DivideAmount (local)
- Codeunit 80:1047 → Codeunit 80.RoundAmount (local)
- Codeunit 80:1050 → Codeunit 80.ReverseAmount (local)
- Codeunit 80:1051 → Codeunit 80.ReverseAmount (local)
- Codeunit 80:1131 → Codeunit 80.PostItemJnlLine (local)
- Codeunit 80:1175 → Codeunit 80.GetATOItemLedgEntriesNotInvoiced (local)
- Codeunit 80:1181 → Codeunit 80.SetItemEntryRelation (local)
- Codeunit 80:1186 → Codeunit 80.UpdateRemainingQtyToBeInvoiced (local)
- Codeunit 80:1199 → Codeunit 80.UpdateQtyToBeInvoiced (local)
- Codeunit 5760:106 → Codeunit 5760.InitSourceDocumentLines (local)
- Codeunit 5760:111 → Codeunit 5760.PostSourceDocument (local)
- Codeunit 5760:119 → Codeunit 5760.GetLocation (local)
- Codeunit 5760:122 → Codeunit 5760.CreatePutAwayDoc (local)
- Codeunit 5760:434 → Codeunit 5760.PostUpdatePenerimaan (local)
- Codeunit 5760:466 → Codeunit 5760.GetLocation (local)
- Codeunit 5760:496 → Codeunit 5760.GetLocation (local)
- Codeunit 5760:517 → Codeunit 5760.UpdateWhseRcptLineBuf (local)
- Codeunit 5760:537 → Codeunit 5760.GetLocation (local)
- Codeunit 5760:550 → Codeunit 5760.PostWhseJnlLine (local)
- Codeunit 5760:571 → Codeunit 5760.GetLocation (local)
- Codeunit 5760:572 → Codeunit 5760.InsertWhseItemEntryRelation (local)
- Codeunit 5760:575 → Codeunit 5760.InsertTempWhseJnlLine (local)
- Codeunit 5760:652 → Codeunit 5760.GetLocation (local)
- Codeunit 5760:657 → Codeunit 5760.GetItemUnitOfMeasure2 (local)
- Codeunit 5760:768 → Codeunit 5760.GetFirstPutAwayDocument (local)
- Codeunit 5760:771 → Codeunit 5760.GetNextPutAwayDocument (local)
- Codeunit 80:2693 → Codeunit 80.GetCountryCode (local)
- Codeunit 80:2835 → Codeunit 80.ShouldPostWhseJnlLine (local)
- Codeunit 80:2836 → Codeunit 80.CreateWhseJnlLine (local)
- Codeunit 80:2845 → Codeunit 80.TransferReservToItemJnlLine (local)
- Codeunit 80:2893 → Codeunit 80.GetItemChargeLine (local)
- Codeunit 80:2899 → Codeunit 80.PostItemChargePerOrder (local)
- Codeunit 80:2913 → Codeunit 80.GetLocation (local)
- Codeunit 80:2945 → Codeunit 80.CalcQtyToInvoice (local)
- Codeunit 80:2948 → Codeunit 80.CalcQtyToInvoice (local)
- Codeunit 80:3096 → Codeunit 80.PostItemCharge (local)
- Codeunit 80:3103 → Codeunit 80.PostItemCharge (local)
- Codeunit 80:3108 → Codeunit 80.PostItemCharge (local)
- Codeunit 80:3156 → Codeunit 80.PostItemCharge (local)
- Codeunit 80:3163 → Codeunit 80.PostItemCharge (local)
- Codeunit 80:3168 → Codeunit 80.PostItemCharge (local)
- Codeunit 80:3243 → Codeunit 80.TransferReservFromPurchLine (local)
- Codeunit 80:3360 → Codeunit 80.UpdInvPostingBuffer (local)
- Codeunit 80:3386 → Codeunit 80.UpdInvPostingBuffer (local)
- Codeunit 80:3422 → Codeunit 80.UpdInvPostingBuffer (local)
- Codeunit 80:3486 → Codeunit 80.FillPrepmtAdjInvPostingBuffer (local)
- Codeunit 80:3487 → Codeunit 80.FillPrepmtAdjInvPostingBuffer (local)
- Codeunit 80:3493 → Codeunit 80.FillPrepmtAdjInvPostingBuffer (local)
- Codeunit 80:3560 → Codeunit 80.GetPrepmtDiffToLineAmount (local)
- Codeunit 80:3653 → Codeunit 80.IncrAmount (local)
- Codeunit 80:3654 → Codeunit 80.Increment (local)
- Codeunit 80:3655 → Codeunit 80.Increment (local)
- Codeunit 80:3656 → Codeunit 80.Increment (local)
- Codeunit 80:3657 → Codeunit 80.Increment (local)
- Codeunit 80:3659 → Codeunit 80.Increment (local)
- Codeunit 80:3731 → Codeunit 80.IncrAmount (local)
- Codeunit 80:3732 → Codeunit 80.Increment (local)
- Codeunit 80:3814 → Codeunit 80.Increment (local)
- Codeunit 80:3815 → Codeunit 80.Increment (local)
- Codeunit 80:3816 → Codeunit 80.Increment (local)
- Codeunit 80:3817 → Codeunit 80.Increment (local)
- Codeunit 80:3818 → Codeunit 80.Increment (local)
- Codeunit 80:3819 → Codeunit 80.Increment (local)
- Codeunit 80:3820 → Codeunit 80.Increment (local)
- Codeunit 80:3821 → Codeunit 80.Increment (local)
- Codeunit 80:3822 → Codeunit 80.Increment (local)
- Codeunit 80:3823 → Codeunit 80.Increment (local)
- Codeunit 80:3824 → Codeunit 80.Increment (local)
- Codeunit 80:3825 → Codeunit 80.Increment (local)
- Codeunit 80:3826 → Codeunit 80.Increment (local)
- Codeunit 80:3827 → Codeunit 80.Increment (local)
- Codeunit 80:3828 → Codeunit 80.Increment (local)
- Codeunit 80:3845 → Codeunit 80.CreatePrepaymentLines (local)
- Codeunit 80:3846 → Codeunit 80.MergeSaleslines (local)
- Codeunit 80:3847 → Codeunit 80.SumSalesLines2 (local)
- Codeunit 80:3849 → Codeunit 80.SumSalesLines2 (local)
- Codeunit 80:3858 → Codeunit 80.SumSalesLines2 (local)
- Codeunit 80:3865 → Codeunit 80.SumSalesLinesTemp (local)
- Codeunit 80:3876 → Codeunit 80.SumSalesLines2 (local)
- Codeunit 80:3925 → Codeunit 80.DivideAmount (local)
- Codeunit 80:3934 → Codeunit 80.RoundAmount (local)
- Codeunit 80:3940 → Codeunit 80.GetSalesLineAdjCostLCY (local)
- Codeunit 80:3952 → Codeunit 80.MAX (local)
- Codeunit 80:3955 → Codeunit 80.InvoiceRounding (local)
- Codeunit 80:4090 → Codeunit 80.TestDeleteHeader (local)
- Codeunit 80:4304 → Codeunit 80.CheckDimValuePosting (local)
- Codeunit 80:4305 → Codeunit 80.CheckDimComb (local)
- Codeunit 80:4316 → Codeunit 80.CheckDimComb (local)
- Codeunit 80:4317 → Codeunit 80.CheckDimValuePosting (local)
- Codeunit 80:4454 → Codeunit 80.UpdateSalesChargeAssgntLines (local)
- Codeunit 80:4462 → Codeunit 80.UpdateSalesChargeAssgntLines (local)
- Codeunit 80:4517 → Codeunit 80.InsertAssocOrderCharge (local)
- Codeunit 80:4664 → Codeunit 80.ItemLedgerEntryExist (local)
- Codeunit 80:4770 → Codeunit 80.CopyAndCheckItemCharge (local)
- Codeunit 80:4807 → Codeunit 80.GetLocation (local)
- Codeunit 80:4909 → Codeunit 80.GetLocation (local)
- Codeunit 80:5030 → Codeunit 80.GetItem (local)
- Codeunit 80:5043 → Codeunit 80.GetTrackingQuantities (local)
- Codeunit 80:5050 → Codeunit 80.GetTrackingQuantities (local)
- Codeunit 80:5220 → Codeunit 80.PostItemJnlLine (local)
- Codeunit 80:5251 → Codeunit 80.HasSpecificTracking (local)
- Codeunit 80:5251 → Codeunit 80.HasInvtPickLine (local)
- Codeunit 80:5458 → Codeunit 80.TestGetShipmentPPmtAmtToDeduct (local)
- Codeunit 80:5479 → Codeunit 80.InsertedPrepmtVATBaseToDeduct (local)
- Codeunit 80:5503 → Codeunit 80.InsertedPrepmtVATBaseToDeduct (local)
- Codeunit 80:5533 → Codeunit 80.DividePrepmtAmountLCY (local)
- Codeunit 80:5555 → Codeunit 80.GetQtyToInvoice (local)
- Codeunit 80:5557 → Codeunit 80.GetLineDataFromOrder (local)
- Codeunit 80:5588 → Codeunit 80.UpdatePrepmtAmountInvBuf (local)
- Codeunit 80:5603 → Codeunit 80.CalcRoundedAmount (local)
- Codeunit 80:5635 → Codeunit 80.GetSalesOrderLine (local)
- Codeunit 80:5639 → Codeunit 80.CalcPrepmtAmtToDeduct (local)
- Codeunit 80:5645 → Codeunit 80.CalcRoundedAmount (local)
- Codeunit 80:5647 → Codeunit 80.CalcPrepmtRoundingAmounts (local)
- Codeunit 80:5664 → Codeunit 80.UpdatePrepmtSalesLineWithRounding (local)
- Codeunit 80:5673 → Codeunit 80.GetQtyToInvoice (local)
- Codeunit 80:5769 → Codeunit 80.Increment (local)
- Codeunit 80:6016 → Codeunit 80.AdjustInvLineWith100PctPrepmt (local)
- Codeunit 80:6253 → Codeunit 80.FindCustLedgEntry (local)
- Codeunit 80:6259 → Codeunit 80.FindCustLedgEntry (local)
- Codeunit 80:6271 → Codeunit 80.IsOnlinePayment (local)
- Codeunit 80:6315 → Codeunit 80.FindCustLedgEntry (local)
- Codeunit 80:6436 → Codeunit 80.CheckDocumentType (local)
- Codeunit 80:6560 → Codeunit 80.PostItemJnlLine (local)
- Codeunit 80:6570 → Codeunit 80.PostItemJnlLine (local)
- Codeunit 80:6579 → Codeunit 80.PostItemJnlLine (local)
- Codeunit 80:6635 → Codeunit 80.HasQtyToAsm (local)
- Codeunit 80:6659 → Codeunit 80.HasQtyToAsm (local)
- Codeunit 80:6793 → Codeunit 80.SaveTempWhseSplitSpec (local)
- Codeunit 80:6811 → Codeunit 80.GetCountryRegionCode (local)
- Codeunit 80:6817 → Codeunit 80.GetCountryRegionCode (local)
- Codeunit 80:6902 → Codeunit 80.InsertTempSKU (local)
- Codeunit 80:7667 → Codeunit 80.InsUpdSalesItemCustRegister (local)
- Codeunit 80:7686 → Codeunit 80.InsUpdSalesItemCustRegister (local)
- Codeunit 80:7695 → Codeunit 80.InsUpdSalesItemCustRegister (local)
- Codeunit 80:7728 → Codeunit 80.InsUpdSalesItemCustRegister (local)
- Codeunit 80:7737 → Codeunit 80.InsUpdSalesItemCustRegister (local)
- Codeunit 80:7756 → Codeunit 80.InsUpdSalesItemCustRegister (local)
- Codeunit 80:7813 → Codeunit 80.ValidateQuantity (local)
- Codeunit 80:7813 → Codeunit 80.SendEmailFP (local)
- Codeunit 80:7813 → Codeunit 80.CopyExternalDocumentLine (local)
- Codeunit 5760:106 → Codeunit 5760.InitSourceDocumentLines (local)
- Codeunit 5760:111 → Codeunit 5760.PostSourceDocument (local)
- Codeunit 5760:119 → Codeunit 5760.GetLocation (local)
- Codeunit 5760:122 → Codeunit 5760.CreatePutAwayDoc (local)
- Codeunit 5760:434 → Codeunit 5760.PostUpdatePenerimaan (local)
- Codeunit 5760:466 → Codeunit 5760.GetLocation (local)
- Codeunit 5760:496 → Codeunit 5760.GetLocation (local)
- Codeunit 5760:517 → Codeunit 5760.UpdateWhseRcptLineBuf (local)
- Codeunit 5760:537 → Codeunit 5760.GetLocation (local)
- Codeunit 5760:550 → Codeunit 5760.PostWhseJnlLine (local)
- Codeunit 5760:571 → Codeunit 5760.GetLocation (local)
- Codeunit 5760:572 → Codeunit 5760.InsertWhseItemEntryRelation (local)
- Codeunit 5760:575 → Codeunit 5760.InsertTempWhseJnlLine (local)
- Codeunit 5760:652 → Codeunit 5760.GetLocation (local)
- Codeunit 5760:657 → Codeunit 5760.GetItemUnitOfMeasure2 (local)
- Codeunit 5760:768 → Codeunit 5760.GetFirstPutAwayDocument (local)
- Codeunit 5760:771 → Codeunit 5760.GetNextPutAwayDocument (local)

## Source traversal limitations
- Traversal truncated: false
- Unresolved targets: 0
- Discovered procedures in loaded objects: 172
- Visited procedures: 172
- Pending nodes at cap: 0
- Source statements line-verified: 1734
- Invalid source evidence: 0
- Variable-typed and event-based dispatch may not resolve statically.

## Coverage metrics
- Source nodes visited: 174
- Source call edges: 187
- Source statements: 1734
- Unresolved source nodes: 0
- Discovered procedures: 172
- Visited procedures: 172
- Pending at cap: 0
- Source lines verified: 1734

# Purchase Return

Status: PARTIAL SOURCE-LEVEL RECONSTRUCTION; full control-flow coverage and runtime verification pending.

## Provenance
Source commit: 5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d
Source ZIP SHA256: d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86
Global fingerprint: 9fe850b617324e1c45a9a997f1acaff553c0acfee077e0494468344452582607
Candidate fingerprint: dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f

## Candidate evidence

### Codeunit 90
Candidate: candidates/Codeunit_90.md
Source object: codeunit/Codeunit90.txt
Candidate SHA256: 20f9a55263e657ff08a869ddd4f3e73b009e1231fa9d60f749beb9382bf2bd49
Trace excerpts (not yet source-line verified):
- > transaction commit, or actual business outcome.
- - Maximum call depth: `5`
- - CALL edges: `1549`
- - Procedures with condition analysis: `956`
- | Call edges | 1549 |
- | Unresolved call targets | 0 |
- | Source effect commit | 14 |
- | Source effect error | 164 |
- ## 3. Procedure call paths
- - Call path: Codeunit 90.AdjustFinalInvWith100PctPrepmt
- - Condition analysis: analyzed
- **Source-level effects by branch**

### Codeunit 5763
Candidate: candidates/Codeunit_5763.md
Source object: codeunit/Codeunit5763.txt
Candidate SHA256: 891be590ec19af7acfd3579e7df9c91573a9664c50d1a0c22f0759dc7e42d0b6
Trace excerpts (not yet source-line verified):
- > transaction commit, or actual business outcome.
- - Maximum call depth: `5`
- - CALL edges: `197`
- - Procedures with condition analysis: `169`
- | Call edges | 197 |
- | Unresolved call targets | 0 |
- | Source effect commit | 3 |
- | Source effect error | 37 |
- ## 3. Procedure call paths
- - Call path: Codeunit 5763.CheckDeptMAS
- - Condition analysis: analyzed
- **Source-level effects by branch**

## Gaps
Missing candidates: none
Branch semantics, ledger effects, document state changes, COMMIT and error paths require original C/AL source-line review.
Static traces do not prove runtime execution.

## Source-level reconstruction
Every statement below is anchored to the original C/AL export. Reachability is static, not runtime execution.

### Codeunit 90 / object scope
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:70 [data_or_transaction] `PurchLine.SETFILTER("Document No.", Rec."No.");`
- codeunit/Codeunit90.txt:71 [branch] `IF PurchLine.FINDFIRST THEN`
- codeunit/Codeunit90.txt:72 [branch] `REPEAT`
- codeunit/Codeunit90.txt:73 [branch] `IF PurchLine."Line Discount %" < 0 THEN`
- codeunit/Codeunit90.txt:74 [data_or_transaction] `ERROR('Line Discount tidak boleh minus');`
- codeunit/Codeunit90.txt:75 [branch] `UNTIL PurchLine.NEXT = 0;`
- codeunit/Codeunit90.txt:80 [branch] `IF PostingDateExists AND (ReplacePostingDate OR ("Posting Date" = 0D)) THEN BEGIN`
- codeunit/Codeunit90.txt:82 [data_or_transaction] `VALIDATE("Currency Code");`
- codeunit/Codeunit90.txt:85 [branch] `IF PostingDateExists AND (ReplaceDocumentDate OR ("Document Date" = 0D)) THEN`
- codeunit/Codeunit90.txt:86 [data_or_transaction] `VALIDATE("Document Date",PostingDate);`
- codeunit/Codeunit90.txt:89 [branch] `IF NOT ("Document Type" IN ["Document Type"::Invoice, "Document Type"::"Credit Memo"]) THEN`
- codeunit/Codeunit90.txt:90 [branch] `IF ("No. Printed" = 0) OR ("On Hold" <> '') THEN`
- codeunit/Codeunit90.txt:91 [data_or_transaction] `ERROR(Text063);`
- codeunit/Codeunit90.txt:100 [data_or_transaction] `Rec_PL.SETRANGE("Document Type", "Document Type");`
- codeunit/Codeunit90.txt:101 [data_or_transaction] `Rec_PL.SETRANGE("Document No.", "No.");`
- codeunit/Codeunit90.txt:102 [data_or_transaction] `Rec_PL.SETRANGE(Type, Rec_PL.Type::Item);`
- codeunit/Codeunit90.txt:103 [data_or_transaction] `Rec_PL.SETFILTER("No.", '<>%1', '');`
- codeunit/Codeunit90.txt:104 [branch] `IF Rec_PL.FINDSET THEN`
- codeunit/Codeunit90.txt:105 [branch] `REPEAT`
- codeunit/Codeunit90.txt:106 [data_or_transaction] `Rec_PL.TESTFIELD("Location Code");`
- codeunit/Codeunit90.txt:107 [branch] `IF Rec_Loc.GET(Rec_PL."Location Code") THEN`
- codeunit/Codeunit90.txt:108 [branch] `IF Rec_Loc.Ownership THEN`
- codeunit/Codeunit90.txt:109 [data_or_transaction] `Rec_PL.TESTFIELD(Owner);`
- codeunit/Codeunit90.txt:110 [branch] `UNTIL Rec_PL.NEXT = 0;`
- codeunit/Codeunit90.txt:112 [data_or_transaction] `TESTFIELD(Status, Status::Released);`
- codeunit/Codeunit90.txt:116 [branch] `IF PurchHeader."Document Type" = PurchHeader."Document Type"::Order THEN`
- codeunit/Codeunit90.txt:118 [branch] `IF PurchHeader."Order Date" > 012616D THEN`
- codeunit/Codeunit90.txt:120 [branch] `IF PurchHeader."Approval Now" <> 'COMPLETED APPROVAL' THEN`
- codeunit/Codeunit90.txt:123 [branch] `IF (PurchHeader."Responsibility Center"='DIVISI III') AND (PurchHeader."Buy-from Vendor No."='101') THEN`
- codeunit/Codeunit90.txt:126 [branch] `ELSE`
- codeunit/Codeunit90.txt:130 [data_or_transaction] `RespCenter.SETFILTER(RespCenter.Code, "Responsibility Center");`
- codeunit/Codeunit90.txt:131 [branch] `IF RespCenter.FINDFIRST THEN`
- codeunit/Codeunit90.txt:133 [branch] `IF RespCenter."Approval PO" THEN`
- codeunit/Codeunit90.txt:136 [data_or_transaction] `VendorRec.SETFILTER(VendorRec."No.","Buy-from Vendor No.");`
- codeunit/Codeunit90.txt:137 [branch] `IF VendorRec.FINDFIRST THEN`
- codeunit/Codeunit90.txt:139 [branch] `IF NOT VendorRec."Not Include Approval PO" THEN`
- codeunit/Codeunit90.txt:140 [data_or_transaction] `ERROR('Status approval belum complete');`
- codeunit/Codeunit90.txt:150 [data_or_transaction] `TESTFIELD("Document Type");`
- codeunit/Codeunit90.txt:151 [data_or_transaction] `TESTFIELD("Buy-from Vendor No.");`
- codeunit/Codeunit90.txt:152 [data_or_transaction] `TESTFIELD("Pay-to Vendor No.");`
- codeunit/Codeunit90.txt:153 [data_or_transaction] `TESTFIELD("Posting Date");`
- codeunit/Codeunit90.txt:154 [data_or_transaction] `TESTFIELD("Document Date");`
- codeunit/Codeunit90.txt:155 [branch] `IF GenJnlCheckLine.DateNotAllowed("Posting Date") THEN`
- codeunit/Codeunit90.txt:158 [branch] `CASE "Document Type" OF`
- codeunit/Codeunit90.txt:177 [branch] `IF NOT (Receive OR Invoice OR Ship) THEN`
- codeunit/Codeunit90.txt:178 [data_or_transaction] `ERROR(`
- codeunit/Codeunit90.txt:185 [branch] `IF Invoice THEN`
- codeunit/Codeunit90.txt:194 [branch] `IF "Pay-to Vendor No." <> "Buy-from Vendor No." THEN BEGIN`
- codeunit/Codeunit90.txt:199 [branch] `IF Invoice AND ("IC Direction" = "IC Direction"::Incoming) THEN BEGIN`
- codeunit/Codeunit90.txt:200 [branch] `IF "Document Type" = "Document Type"::Order THEN BEGIN`
- codeunit/Codeunit90.txt:201 [data_or_transaction] `PurchHeader2.SETRANGE("Document Type","Document Type"::Invoice);`
- codeunit/Codeunit90.txt:202 [data_or_transaction] `PurchHeader2.SETRANGE("Vendor Order No.","Vendor Order No.");`
- codeunit/Codeunit90.txt:203 [branch] `IF PurchHeader2.FINDFIRST THEN`
- codeunit/Codeunit90.txt:204 [branch] `IF NOT CONFIRM(Text052,TRUE,"No.",PurchHeader2."No.") THEN`
- codeunit/Codeunit90.txt:205 [data_or_transaction] `ERROR('');`
- codeunit/Codeunit90.txt:206 [data_or_transaction] `ICInboxPurchHdr.SETRANGE("Document Type","Document Type"::Invoice);`
- codeunit/Codeunit90.txt:207 [data_or_transaction] `ICInboxPurchHdr.SETRANGE("Vendor Order No.","Vendor Order No.");`
- codeunit/Codeunit90.txt:208 [branch] `IF ICInboxPurchHdr.FINDFIRST THEN`
- codeunit/Codeunit90.txt:209 [branch] `IF NOT CONFIRM(Text053,TRUE,"No.",ICInboxPurchHdr."No.") THEN`
- codeunit/Codeunit90.txt:210 [data_or_transaction] `ERROR('');`
- codeunit/Codeunit90.txt:211 [data_or_transaction] `PurchInvHdr.SETRANGE("Vendor Order No.","Vendor Order No.");`
- codeunit/Codeunit90.txt:212 [branch] `IF PurchInvHdr.FINDFIRST THEN`
- codeunit/Codeunit90.txt:213 [branch] `IF NOT CONFIRM(Text054,FALSE,PurchInvHdr."No.","No.") THEN`
- codeunit/Codeunit90.txt:214 [data_or_transaction] `ERROR('');`
- codeunit/Codeunit90.txt:216 [branch] `IF ("Document Type" = "Document Type"::Invoice) AND ("Vendor Order No." <> '') THEN BEGIN`
- codeunit/Codeunit90.txt:217 [data_or_transaction] `PurchHeader2.SETRANGE("Document Type","Document Type"::Order);`
- codeunit/Codeunit90.txt:218 [data_or_transaction] `PurchHeader2.SETRANGE("Vendor Order No.","Vendor Order No.");`
- codeunit/Codeunit90.txt:219 [branch] `IF PurchHeader2.FINDFIRST THEN`
- codeunit/Codeunit90.txt:220 [branch] `IF NOT CONFIRM(Text055,TRUE,PurchHeader2."No.","No.") THEN`
- codeunit/Codeunit90.txt:221 [data_or_transaction] `ERROR('');`
- codeunit/Codeunit90.txt:222 [data_or_transaction] `ICInboxPurchHdr.SETRANGE("Document Type","Document Type"::Order);`
- codeunit/Codeunit90.txt:223 [data_or_transaction] `ICInboxPurchHdr.SETRANGE("Vendor Order No.","Vendor Order No.");`
- codeunit/Codeunit90.txt:224 [branch] `IF ICInboxPurchHdr.FINDFIRST THEN`
- codeunit/Codeunit90.txt:225 [branch] `IF NOT CONFIRM(Text056,TRUE,"No.",ICInboxPurchHdr."No.") THEN`
- codeunit/Codeunit90.txt:226 [data_or_transaction] `ERROR('');`
- codeunit/Codeunit90.txt:227 [data_or_transaction] `PurchInvHdr.SETRANGE("Vendor Order No.","Vendor Order No.");`
- codeunit/Codeunit90.txt:228 [branch] `IF PurchInvHdr.FINDFIRST THEN`
- codeunit/Codeunit90.txt:229 [branch] `IF NOT CONFIRM(Text057,FALSE,PurchInvHdr."No.","No.") THEN`
- codeunit/Codeunit90.txt:230 [data_or_transaction] `ERROR('');`
- codeunit/Codeunit90.txt:234 [branch] `IF Invoice THEN BEGIN`
- codeunit/Codeunit90.txt:236 [data_or_transaction] `PurchLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit90.txt:237 [data_or_transaction] `PurchLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit90.txt:238 [data_or_transaction] `PurchLine.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit90.txt:239 [branch] `IF "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"] THEN`
- codeunit/Codeunit90.txt:240 [data_or_transaction] `PurchLine.SETFILTER("Qty. to Invoice",'<>0');`
- codeunit/Codeunit90.txt:247 [branch] `REPEAT`
- codeunit/Codeunit90.txt:249 [branch] `UNTIL Invoice OR (PurchLine.NEXT = 0);`
- codeunit/Codeunit90.txt:250 [branch] `END ELSE`
- codeunit/Codeunit90.txt:256 [branch] `REPEAT`
- codeunit/Codeunit90.txt:258 [branch] `UNTIL Invoice OR (PurchLine.NEXT = 0);`
- codeunit/Codeunit90.txt:262 [branch] `IF Invoice THEN`
- codeunit/Codeunit90.txt:265 [branch] `IF Invoice AND NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN`
- codeunit/Codeunit90.txt:266 [data_or_transaction] `TESTFIELD("Due Date");`
- codeunit/Codeunit90.txt:268 [branch] `IF Receive THEN BEGIN`
- codeunit/Codeunit90.txt:270 [data_or_transaction] `PurchLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit90.txt:271 [data_or_transaction] `PurchLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit90.txt:272 [data_or_transaction] `PurchLine.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit90.txt:273 [branch] `IF "Document Type" = "Document Type"::Order THEN`
- codeunit/Codeunit90.txt:274 [data_or_transaction] `PurchLine.SETFILTER("Qty. to Receive",'<>0');`
- codeunit/Codeunit90.txt:275 [data_or_transaction] `PurchLine.SETRANGE("Receipt No.",'');`
- codeunit/Codeunit90.txt:280 [branch] `IF Receive THEN`
- codeunit/Codeunit90.txt:282 [branch] `IF Receive AND NOT (WhseReceive OR WhseShip OR InvtPickPutaway) THEN`
- codeunit/Codeunit90.txt:286 [branch] `IF Ship THEN BEGIN`
- codeunit/Codeunit90.txt:288 [data_or_transaction] `PurchLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit90.txt:289 [data_or_transaction] `PurchLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit90.txt:290 [data_or_transaction] `PurchLine.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit90.txt:291 [data_or_transaction] `PurchLine.SETFILTER("Return Qty. to Ship",'<>0');`
- codeunit/Codeunit90.txt:292 [data_or_transaction] `PurchLine.SETRANGE("Return Shipment No.",'');`
- codeunit/Codeunit90.txt:297 [branch] `IF Ship THEN`
- codeunit/Codeunit90.txt:299 [branch] `IF Ship AND NOT (WhseShip OR WhseReceive OR InvtPickPutaway) THEN`
- codeunit/Codeunit90.txt:303 [branch] `IF NOT (Receive OR Invoice OR Ship) THEN`
- codeunit/Codeunit90.txt:304 [branch] `IF NOT OnlyAssgntPosting THEN`
- codeunit/Codeunit90.txt:305 [data_or_transaction] `ERROR(Text001);`
- codeunit/Codeunit90.txt:307 [branch] `IF Invoice THEN BEGIN`
- codeunit/Codeunit90.txt:309 [data_or_transaction] `PurchLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit90.txt:310 [data_or_transaction] `PurchLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit90.txt:311 [data_or_transaction] `PurchLine.SETFILTER("Sales Order Line No.",'<>0');`
- codeunit/Codeunit90.txt:312 [branch] `IF PurchLine.FINDSET THEN`
- codeunit/Codeunit90.txt:313 [branch] `REPEAT`
- codeunit/Codeunit90.txt:322 [data_or_transaction] `ERROR(Text002);`
- codeunit/Codeunit90.txt:332 [data_or_transaction] `ERROR(`
- codeunit/Codeunit90.txt:336 [branch] `UNTIL PurchLine.NEXT = 0;`
- codeunit/Codeunit90.txt:345 [branch] `IF Invoice AND PurchSetup."Ext. Doc. No. Mandatory" THEN`
- codeunit/Codeunit90.txt:346 [branch] `IF "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] THEN`
- codeunit/Codeunit90.txt:347 [data_or_transaction] `TESTFIELD("Vendor Invoice No.")`
- codeunit/Codeunit90.txt:348 [branch] `ELSE`
- codeunit/Codeunit90.txt:349 [data_or_transaction] `TESTFIELD("Vendor Cr. Memo No.");`
- codeunit/Codeunit90.txt:351 [branch] `IF Receive AND ("Receiving No." = '') THEN`
- codeunit/Codeunit90.txt:355 [data_or_transaction] `TESTFIELD("Receiving No. Series");`
- codeunit/Codeunit90.txt:360 [branch] `IF Ship AND ("Return Shipment No." = '') THEN`
- codeunit/Codeunit90.txt:364 [data_or_transaction] `TESTFIELD("Return Shipment No. Series");`
- codeunit/Codeunit90.txt:369 [branch] `IF Invoice AND ("Posting No." = '') THEN BEGIN`
- codeunit/Codeunit90.txt:373 [data_or_transaction] `TESTFIELD("Posting No. Series");`
- codeunit/Codeunit90.txt:382 [branch] `IF NOT ItemChargeAssgntOnly THEN BEGIN`
- codeunit/Codeunit90.txt:384 [data_or_transaction] `PurchLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit90.txt:385 [data_or_transaction] `PurchLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit90.txt:386 [data_or_transaction] `PurchLine.SETFILTER("Sales Order Line No.",'<>0');`
- codeunit/Codeunit90.txt:387 [branch] `IF PurchLine.FINDSET THEN BEGIN`
- codeunit/Codeunit90.txt:389 [branch] `IF Receive THEN`
- codeunit/Codeunit90.txt:390 [branch] `REPEAT`
- codeunit/Codeunit90.txt:391 [branch] `IF SalesOrderHeader."No." <> PurchLine."Sales Order No." THEN BEGIN`
- codeunit/Codeunit90.txt:395 [data_or_transaction] `SalesOrderHeader.TESTFIELD("Bill-to Customer No.");`
- codeunit/Codeunit90.txt:397 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesOrderHeader);`
- codeunit/Codeunit90.txt:398 [branch] `IF SalesOrderHeader."Shipping No." = '' THEN BEGIN`
- codeunit/Codeunit90.txt:399 [data_or_transaction] `SalesOrderHeader.TESTFIELD("Shipping No. Series");`
- codeunit/Codeunit90.txt:406 [branch] `UNTIL PurchLine.NEXT = 0;`
- codeunit/Codeunit90.txt:409 [branch] `IF ModifyHeader THEN BEGIN`
- codeunit/Codeunit90.txt:411 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit90.txt:419 [data_or_transaction] `PurchLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit90.txt:420 [data_or_transaction] `PurchLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit90.txt:430 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit90.txt:433 [branch] `IF (Status = Status::Open) OR (Status = Status::"Pending Prepayment") THEN BEGIN`
- codeunit/Codeunit90.txt:438 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Release Purchase Document",PurchHeader);`
- codeunit/Codeunit90.txt:439 [data_or_transaction] `TESTFIELD(Status,Status::Released);`
- codeunit/Codeunit90.txt:440 [state_assignment] `Status := PrevStatus;`
- codeunit/Codeunit90.txt:445 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit90.txt:446 [state_assignment] `Status := Status::Released;`
- codeunit/Codeunit90.txt:449 [branch] `IF Receive OR Ship THEN`
- codeunit/Codeunit90.txt:450 [data_or_transaction] `ArchiveUnpostedOrder; // has a COMMIT;`
- codeunit/Codeunit90.txt:452 [branch] `IF ("Buy-from IC Partner Code" <> '') AND ICPartner.GET("Buy-from IC Partner Code") THEN`
- codeunit/Codeunit90.txt:453 [data_or_transaction] `ICPartner.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit90.txt:454 [branch] `IF ("Pay-to IC Partner Code" <> '') AND ICPartner.GET("Pay-to IC Partner Code") THEN`
- codeunit/Codeunit90.txt:455 [data_or_transaction] `ICPartner.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit90.txt:463 [branch] `IF "IC Direction" = "IC Direction"::Incoming THEN BEGIN`
- codeunit/Codeunit90.txt:464 [branch] `CASE "Document Type" OF`
- codeunit/Codeunit90.txt:466 [data_or_transaction] `ICHandledInboxTransaction.SETRANGE("Document No.","Vendor Invoice No.");`
- codeunit/Codeunit90.txt:468 [data_or_transaction] `ICHandledInboxTransaction.SETRANGE("Document No.","Vendor Order No.");`
- codeunit/Codeunit90.txt:470 [data_or_transaction] `ICHandledInboxTransaction.SETRANGE("Document No.","Vendor Cr. Memo No.");`
- codeunit/Codeunit90.txt:472 [data_or_transaction] `ICHandledInboxTransaction.SETRANGE("Document No.","Vendor Order No.");`
- codeunit/Codeunit90.txt:475 [data_or_transaction] `ICHandledInboxTransaction.SETRANGE("IC Partner Code",Vendor."IC Partner Code");`
- codeunit/Codeunit90.txt:477 [branch] `IF ICHandledInboxTransaction.FINDFIRST THEN BEGIN`
- codeunit/Codeunit90.txt:478 [state_assignment] `ICHandledInboxTransaction.Status := ICHandledInboxTransaction.Status::Posted;`
- codeunit/Codeunit90.txt:489 [branch] `IF Receive THEN BEGIN`
- codeunit/Codeunit90.txt:493 [branch] `IF DropShipOrder THEN BEGIN`
- codeunit/Codeunit90.txt:500 [data_or_transaction] `PurchRcptHeader.TRANSFERFIELDS(PurchHeader);`
- codeunit/Codeunit90.txt:502 [branch] `IF "Document Type" = "Document Type"::Order THEN BEGIN`
- codeunit/Codeunit90.txt:511 [branch] `IF TempWhseRcptHeader."No." <> '' THEN`
- codeunit/Codeunit90.txt:514 [data_or_transaction] `WhseRcptLineRec.SETFILTER(WhseRcptLineRec."No.", TempWhseRcptHeader."No.");`
- codeunit/Codeunit90.txt:515 [data_or_transaction] `WhseRcptLineRec.SETRANGE(WhseRcptLineRec."Source Document", WhseRcptLineRec."Source Document"::"Purchase Order");`
- codeunit/Codeunit90.txt:516 [data_or_transaction] `WhseRcptLineRec.SETFILTER(WhseRcptLineRec."Source No.", "No.");`
- codeunit/Codeunit90.txt:517 [branch] `IF WhseRcptLineRec.FINDFIRST THEN`
- codeunit/Codeunit90.txt:531 [branch] `IF TempWhseRcptHeader."No." <> '' THEN`
- codeunit/Codeunit90.txt:536 [data_or_transaction] `WhseRcptLineRec.SETFILTER(WhseRcptLineRec."No.", TempWhseRcptHeader."No.");`
- codeunit/Codeunit90.txt:537 [data_or_transaction] `WhseRcptLineRec.SETRANGE(WhseRcptLineRec."Source Document", WhseRcptLineRec."Source Document"::"Purchase Order");`
- codeunit/Codeunit90.txt:538 [data_or_transaction] `WhseRcptLineRec.SETFILTER(WhseRcptLineRec."Source No.", "No.");`
- codeunit/Codeunit90.txt:539 [branch] `IF WhseRcptLineRec.FINDFIRST THEN`
- codeunit/Codeunit90.txt:548 [branch] `ELSE`
- codeunit/Codeunit90.txt:556 [branch] `IF CheckGudangWMS(PurchHeader) THEN`
- codeunit/Codeunit90.txt:569 [branch] `IF PurchSetup."Copy Comments Order to Receipt" THEN BEGIN`
- codeunit/Codeunit90.txt:575 [branch] `IF WhseReceive THEN BEGIN`
- codeunit/Codeunit90.txt:579 [branch] `IF WhseShip THEN BEGIN`
- codeunit/Codeunit90.txt:584 [branch] `IF SalesHeader.GET("Document Type",PurchLine."Sales Order No.") THEN`
- codeunit/Codeunit90.txt:588 [branch] `IF Ship THEN`
- codeunit/Codeunit90.txt:593 [data_or_transaction] `ReturnShptHeader.TRANSFERFIELDS(PurchHeader);`
- codeunit/Codeunit90.txt:595 [branch] `IF "Document Type" = "Document Type"::"Return Order" THEN BEGIN`
- codeunit/Codeunit90.txt:607 [branch] `IF PurchSetup."Copy Cmts Ret.Ord. to Ret.Shpt" THEN BEGIN`
- codeunit/Codeunit90.txt:613 [branch] `IF WhseShip THEN BEGIN`
- codeunit/Codeunit90.txt:617 [branch] `IF WhseReceive THEN BEGIN`
- codeunit/Codeunit90.txt:624 [branch] `IF Invoice THEN`
- codeunit/Codeunit90.txt:625 [branch] `IF "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] THEN BEGIN`
- codeunit/Codeunit90.txt:627 [data_or_transaction] `PurchInvHeader.TRANSFERFIELDS(PurchHeader);`
- codeunit/Codeunit90.txt:628 [branch] `IF "Document Type" = "Document Type"::Order THEN BEGIN`
- codeunit/Codeunit90.txt:634 [branch] `IF WhseRcptHeader."Vendor Invoice No." <> '' THEN`
- codeunit/Codeunit90.txt:636 [branch] `IF WhseRcptHeader."Vendor Tax Invoice No." <> '' THEN                                  // BNY 20.06.14`
- codeunit/Codeunit90.txt:639 [branch] `IF GUIALLOWED THEN`
- codeunit/Codeunit90.txt:641 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:642 [branch] `IF "Posting No." <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:644 [branch] `IF GUIALLOWED THEN`
- codeunit/Codeunit90.txt:663 [branch] `IF PurchSetup."Copy Comments Order to Invoice" THEN BEGIN`
- codeunit/Codeunit90.txt:672 [branch] `IF TempWhseRcptHeader."No." <> '' THEN`
- codeunit/Codeunit90.txt:677 [data_or_transaction] `WhseRcptLineRec.SETFILTER(WhseRcptLineRec."No.", TempWhseRcptHeader."No.");`
- codeunit/Codeunit90.txt:678 [data_or_transaction] `WhseRcptLineRec.SETRANGE(WhseRcptLineRec."Source Document", WhseRcptLineRec."Source Document"::"Purchase Order");`
- codeunit/Codeunit90.txt:679 [data_or_transaction] `WhseRcptLineRec.SETFILTER(WhseRcptLineRec."Source No.", "No.");`
- codeunit/Codeunit90.txt:680 [branch] `IF WhseRcptLineRec.FINDFIRST THEN`
- codeunit/Codeunit90.txt:684 [branch] `ELSE`
- codeunit/Codeunit90.txt:687 [branch] `END ELSE BEGIN // Credit Memo`
- codeunit/Codeunit90.txt:689 [data_or_transaction] `PurchCrMemoHeader.TRANSFERFIELDS(PurchHeader);`
- codeunit/Codeunit90.txt:690 [branch] `IF "Document Type" = "Document Type"::"Return Order" THEN BEGIN`
- codeunit/Codeunit90.txt:695 [branch] `IF GUIALLOWED THEN`
- codeunit/Codeunit90.txt:697 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:700 [branch] `IF "Posting No." <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:702 [branch] `IF GUIALLOWED THEN`
- codeunit/Codeunit90.txt:709 [data_or_transaction] `PurchCrMemoHeader.INSERT(TRUE);`
- codeunit/Codeunit90.txt:713 [branch] `IF PurchSetup."Copy Cmts Ret.Ord. to Cr. Memo" THEN BEGIN`
- codeunit/Codeunit90.txt:732 [data_or_transaction] `PurchLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit90.txt:733 [data_or_transaction] `PurchLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit90.txt:744 [branch] `IF PurchLine.FINDSET THEN`
- codeunit/Codeunit90.txt:745 [branch] `REPEAT`
- codeunit/Codeunit90.txt:746 [branch] `IF PurchLine.Type = PurchLine.Type::Item THEN`
- codeunit/Codeunit90.txt:750 [branch] `IF PurchLine."Job No." <> '' THEN`
- codeunit/Codeunit90.txt:751 [data_or_transaction] `PurchLine.TESTFIELD("Job Task No.");`
- codeunit/Codeunit90.txt:754 [branch] `IF GUIALLOWED THEN`
- codeunit/Codeunit90.txt:756 [branch] `IF PurchLine.Type = PurchLine.Type::"Charge (Item)" THEN BEGIN`
- codeunit/Codeunit90.txt:758 [data_or_transaction] `PurchLine.CALCFIELDS("Qty. to Assign");`
- codeunit/Codeunit90.txt:759 [data_or_transaction] `PurchLine.TESTFIELD("Qty. to Assign");`
- codeunit/Codeunit90.txt:761 [data_or_transaction] `PurchLine.TESTFIELD(Amount);`
- codeunit/Codeunit90.txt:762 [data_or_transaction] `PurchLine.TESTFIELD("Job No.",'');`
- codeunit/Codeunit90.txt:765 [branch] `IF PurchLine.Type = PurchLine.Type::Item THEN`
- codeunit/Codeunit90.txt:768 [branch] `IF PurchLine.Type = PurchLine.Type::"Fixed Asset" THEN BEGIN`
- codeunit/Codeunit90.txt:769 [data_or_transaction] `PurchLine.TESTFIELD("Job No.",'');`
- codeunit/Codeunit90.txt:770 [data_or_transaction] `PurchLine.TESTFIELD("Depreciation Book Code");`
- codeunit/Codeunit90.txt:771 [data_or_transaction] `PurchLine.TESTFIELD("FA Posting Type");`
- codeunit/Codeunit90.txt:774 [data_or_transaction] `FA.TESTFIELD("Budgeted Asset",FALSE);`
- codeunit/Codeunit90.txt:775 [branch] `IF PurchLine."Budgeted FA No." <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:777 [data_or_transaction] `FA.TESTFIELD("Budgeted Asset",TRUE);`
- codeunit/Codeunit90.txt:779 [branch] `IF PurchLine."FA Posting Type" = PurchLine."FA Posting Type"::Maintenance THEN BEGIN`
- codeunit/Codeunit90.txt:780 [data_or_transaction] `PurchLine.TESTFIELD("Insurance No.",'');`
- codeunit/Codeunit90.txt:781 [data_or_transaction, branch] `PurchLine.TESTFIELD("Depr. until FA Posting Date",FALSE);`
- codeunit/Codeunit90.txt:782 [data_or_transaction] `PurchLine.TESTFIELD("Depr. Acquisition Cost",FALSE);`
- codeunit/Codeunit90.txt:783 [data_or_transaction] `DeprBook.TESTFIELD("G/L Integration - Maintenance",TRUE);`
- codeunit/Codeunit90.txt:785 [branch] `IF PurchLine."FA Posting Type" = PurchLine."FA Posting Type"::"Acquisition Cost" THEN BEGIN`
- codeunit/Codeunit90.txt:786 [data_or_transaction] `PurchLine.TESTFIELD("Maintenance Code",'');`
- codeunit/Codeunit90.txt:787 [data_or_transaction] `DeprBook.TESTFIELD("G/L Integration - Acq. Cost",TRUE);`
- codeunit/Codeunit90.txt:789 [branch] `IF PurchLine."Insurance No." <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:791 [data_or_transaction] `FASetup.TESTFIELD("Insurance Depr. Book",PurchLine."Depreciation Book Code");`
- codeunit/Codeunit90.txt:793 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:794 [data_or_transaction] `PurchLine.TESTFIELD("Depreciation Book Code",'');`
- codeunit/Codeunit90.txt:795 [data_or_transaction] `PurchLine.TESTFIELD("FA Posting Type",0);`
- codeunit/Codeunit90.txt:796 [data_or_transaction] `PurchLine.TESTFIELD("Maintenance Code",'');`
- codeunit/Codeunit90.txt:797 [data_or_transaction] `PurchLine.TESTFIELD("Insurance No.",'');`
- codeunit/Codeunit90.txt:798 [data_or_transaction, branch] `PurchLine.TESTFIELD("Depr. until FA Posting Date",FALSE);`
- codeunit/Codeunit90.txt:799 [data_or_transaction] `PurchLine.TESTFIELD("Depr. Acquisition Cost",FALSE);`
- codeunit/Codeunit90.txt:800 [data_or_transaction] `PurchLine.TESTFIELD("Budgeted FA No.",'');`
- codeunit/Codeunit90.txt:801 [data_or_transaction] `PurchLine.TESTFIELD("FA Posting Date",0D);`
- codeunit/Codeunit90.txt:802 [data_or_transaction] `PurchLine.TESTFIELD("Salvage Value",0);`
- codeunit/Codeunit90.txt:803 [data_or_transaction] `PurchLine.TESTFIELD("Duplicate in Depreciation Book",'');`
- codeunit/Codeunit90.txt:804 [data_or_transaction] `PurchLine.TESTFIELD("Use Duplication List",FALSE);`
- codeunit/Codeunit90.txt:807 [branch] `CASE "Document Type" OF`
- codeunit/Codeunit90.txt:809 [data_or_transaction] `PurchLine.TESTFIELD("Return Qty. to Ship",0);`
- codeunit/Codeunit90.txt:812 [branch] `IF PurchLine."Receipt No." = '' THEN`
- codeunit/Codeunit90.txt:813 [data_or_transaction] `PurchLine.TESTFIELD("Qty. to Receive",PurchLine.Quantity);`
- codeunit/Codeunit90.txt:814 [data_or_transaction] `PurchLine.TESTFIELD("Return Qty. to Ship",0);`
- codeunit/Codeunit90.txt:815 [data_or_transaction] `PurchLine.TESTFIELD("Qty. to Invoice",PurchLine.Quantity);`
- codeunit/Codeunit90.txt:818 [data_or_transaction] `PurchLine.TESTFIELD("Qty. to Receive",0);`
- codeunit/Codeunit90.txt:821 [branch] `IF PurchLine."Return Shipment No." = '' THEN`
- codeunit/Codeunit90.txt:822 [data_or_transaction] `PurchLine.TESTFIELD("Return Qty. to Ship",PurchLine.Quantity);`
- codeunit/Codeunit90.txt:823 [data_or_transaction] `PurchLine.TESTFIELD("Qty. to Receive",0);`
- codeunit/Codeunit90.txt:824 [data_or_transaction] `PurchLine.TESTFIELD("Qty. to Invoice",PurchLine.Quantity);`
- codeunit/Codeunit90.txt:828 [branch] `IF NOT (Receive OR RoundingLineInserted) THEN BEGIN`
- codeunit/Codeunit90.txt:833 [branch] `IF NOT (Ship OR RoundingLineInserted) THEN BEGIN`
- codeunit/Codeunit90.txt:838 [branch] `IF ("Document Type" = "Document Type"::Invoice) AND (PurchLine."Receipt No." <> '') THEN BEGIN`
- codeunit/Codeunit90.txt:853 [branch] `IF Invoice THEN BEGIN`
- codeunit/Codeunit90.txt:854 [branch] `IF ABS(PurchLine."Qty. to Invoice") > ABS(PurchLine.MaxQtyToInvoice) THEN`
- codeunit/Codeunit90.txt:856 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:861 [branch] `IF PurchLine."Qty. to Invoice" + PurchLine."Quantity Invoiced" <> PurchLine.Quantity THEN`
- codeunit/Codeunit90.txt:864 [branch] `IF PurchLine.Quantity <> 0 THEN BEGIN`
- codeunit/Codeunit90.txt:865 [data_or_transaction] `PurchLine.TESTFIELD("No.");`
- codeunit/Codeunit90.txt:866 [data_or_transaction] `PurchLine.TESTFIELD(Type);`
- codeunit/Codeunit90.txt:867 [data_or_transaction] `PurchLine.TESTFIELD("Gen. Bus. Posting Group");`
- codeunit/Codeunit90.txt:868 [data_or_transaction] `PurchLine.TESTFIELD("Gen. Prod. Posting Group");`
- codeunit/Codeunit90.txt:870 [branch] `END ELSE`
- codeunit/Codeunit90.txt:871 [data_or_transaction] `PurchLine.TESTFIELD(Amount,0);`
- codeunit/Codeunit90.txt:876 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN BEGIN`
- codeunit/Codeunit90.txt:885 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit90.txt:892 [branch] `IF NOT PurchLine."Prepayment Line" THEN BEGIN`
- codeunit/Codeunit90.txt:893 [branch] `IF Invoice THEN`
- codeunit/Codeunit90.txt:894 [branch] `IF PurchLine."Qty. to Invoice" = 0 THEN`
- codeunit/Codeunit90.txt:896 [branch] `ELSE`
- codeunit/Codeunit90.txt:901 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN BEGIN`
- codeunit/Codeunit90.txt:902 [branch] `IF ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Return Qty. to Ship") THEN BEGIN`
- codeunit/Codeunit90.txt:904 [branch] `CASE "Document Type" OF`
- codeunit/Codeunit90.txt:908 [data_or_transaction] `ReturnShptLine.SETRANGE("Return Order No.",PurchLine."Document No.");`
- codeunit/Codeunit90.txt:909 [data_or_transaction] `ReturnShptLine.SETRANGE("Return Order Line No.",PurchLine."Line No.");`
- codeunit/Codeunit90.txt:913 [data_or_transaction] `ReturnShptLine.SETRANGE("Document No.",PurchLine."Return Shipment No.");`
- codeunit/Codeunit90.txt:914 [data_or_transaction] `ReturnShptLine.SETRANGE("Line No.",PurchLine."Return Shipment Line No.");`
- codeunit/Codeunit90.txt:917 [data_or_transaction] `ReturnShptLine.SETFILTER("Return Qty. Shipped Not Invd.",'<>0');`
- codeunit/Codeunit90.txt:918 [data_or_transaction, branch] `IF ReturnShptLine.FINDSET(TRUE,FALSE) THEN BEGIN`
- codeunit/Codeunit90.txt:920 [branch] `REPEAT`
- codeunit/Codeunit90.txt:921 [branch] `IF TrackingSpecificationExists THEN BEGIN  // Item Tracking`
- codeunit/Codeunit90.txt:924 [branch] `END ELSE`
- codeunit/Codeunit90.txt:926 [data_or_transaction] `ReturnShptLine.TESTFIELD("Buy-from Vendor No.",PurchLine."Buy-from Vendor No.");`
- codeunit/Codeunit90.txt:927 [data_or_transaction] `ReturnShptLine.TESTFIELD(Type,PurchLine.Type);`
- codeunit/Codeunit90.txt:928 [data_or_transaction] `ReturnShptLine.TESTFIELD("No.",PurchLine."No.");`
- codeunit/Codeunit90.txt:929 [data_or_transaction] `ReturnShptLine.TESTFIELD("Gen. Bus. Posting Group",PurchLine."Gen. Bus. Posting Group");`
- codeunit/Codeunit90.txt:930 [data_or_transaction] `ReturnShptLine.TESTFIELD("Gen. Prod. Posting Group",PurchLine."Gen. Prod. Posting Group");`
- codeunit/Codeunit90.txt:931 [data_or_transaction] `ReturnShptLine.TESTFIELD("Job No.",PurchLine."Job No.");`
- codeunit/Codeunit90.txt:932 [data_or_transaction] `ReturnShptLine.TESTFIELD("Unit of Measure Code",PurchLine."Unit of Measure Code");`
- codeunit/Codeunit90.txt:933 [data_or_transaction] `ReturnShptLine.TESTFIELD("Variant Code",PurchLine."Variant Code");`
- codeunit/Codeunit90.txt:934 [data_or_transaction] `ReturnShptLine.TESTFIELD("Prod. Order No.",PurchLine."Prod. Order No.");`
- codeunit/Codeunit90.txt:935 [branch] `IF PurchLine."Qty. to Invoice" * ReturnShptLine.Quantity > 0 THEN`
- codeunit/Codeunit90.txt:937 [branch] `IF TrackingSpecificationExists THEN BEGIN  // Item Tracking`
- codeunit/Codeunit90.txt:940 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:951 [branch] `IF TrackingSpecificationExists THEN`
- codeunit/Codeunit90.txt:965 [branch] `IF PurchLine.Type = PurchLine.Type::Item THEN`
- codeunit/Codeunit90.txt:971 [branch] `IF TrackingSpecificationExists THEN`
- codeunit/Codeunit90.txt:973 [branch] `ELSE`
- codeunit/Codeunit90.txt:976 [branch] `UNTIL EndLoop;`
- codeunit/Codeunit90.txt:977 [branch] `END ELSE`
- codeunit/Codeunit90.txt:978 [data_or_transaction] `ERROR(`
- codeunit/Codeunit90.txt:983 [branch] `IF ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Return Qty. to Ship") THEN BEGIN`
- codeunit/Codeunit90.txt:984 [branch] `IF "Document Type" = "Document Type"::"Credit Memo" THEN`
- codeunit/Codeunit90.txt:985 [data_or_transaction] `ERROR(`
- codeunit/Codeunit90.txt:988 [data_or_transaction] `ERROR(Text040);`
- codeunit/Codeunit90.txt:990 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:991 [branch] `IF ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive") THEN BEGIN`
- codeunit/Codeunit90.txt:993 [branch] `CASE "Document Type" OF`
- codeunit/Codeunit90.txt:997 [data_or_transaction] `PurchRcptLine.SETRANGE("Order No.",PurchLine."Document No.");`
- codeunit/Codeunit90.txt:998 [data_or_transaction] `PurchRcptLine.SETRANGE("Order Line No.",PurchLine."Line No.");`
- codeunit/Codeunit90.txt:1002 [data_or_transaction] `PurchRcptLine.SETRANGE("Document No.",PurchLine."Receipt No.");`
- codeunit/Codeunit90.txt:1003 [data_or_transaction] `PurchRcptLine.SETRANGE("Line No.",PurchLine."Receipt Line No.");`
- codeunit/Codeunit90.txt:1007 [data_or_transaction] `PurchRcptLine.SETFILTER("Qty. Rcd. Not Invoiced",'<>0');`
- codeunit/Codeunit90.txt:1008 [data_or_transaction, branch] `IF PurchRcptLine.FINDSET(TRUE,FALSE) THEN BEGIN`
- codeunit/Codeunit90.txt:1010 [branch] `REPEAT`
- codeunit/Codeunit90.txt:1011 [branch] `IF TrackingSpecificationExists THEN BEGIN`
- codeunit/Codeunit90.txt:1014 [branch] `END ELSE`
- codeunit/Codeunit90.txt:1017 [data_or_transaction] `PurchRcptLine.TESTFIELD("Buy-from Vendor No.",PurchLine."Buy-from Vendor No.");`
- codeunit/Codeunit90.txt:1018 [data_or_transaction] `PurchRcptLine.TESTFIELD(Type,PurchLine.Type);`
- codeunit/Codeunit90.txt:1019 [data_or_transaction] `PurchRcptLine.TESTFIELD("No.",PurchLine."No.");`
- codeunit/Codeunit90.txt:1020 [data_or_transaction] `PurchRcptLine.TESTFIELD("Gen. Bus. Posting Group",PurchLine."Gen. Bus. Posting Group");`
- codeunit/Codeunit90.txt:1021 [data_or_transaction] `PurchRcptLine.TESTFIELD("Gen. Prod. Posting Group",PurchLine."Gen. Prod. Posting Group");`
- codeunit/Codeunit90.txt:1022 [data_or_transaction] `PurchRcptLine.TESTFIELD("Job No.",PurchLine."Job No.");`
- codeunit/Codeunit90.txt:1023 [data_or_transaction] `PurchRcptLine.TESTFIELD("Unit of Measure Code",PurchLine."Unit of Measure Code");`
- codeunit/Codeunit90.txt:1024 [data_or_transaction] `PurchRcptLine.TESTFIELD("Variant Code",PurchLine."Variant Code");`
- codeunit/Codeunit90.txt:1025 [data_or_transaction] `PurchRcptLine.TESTFIELD("Prod. Order No.",PurchLine."Prod. Order No.");`
- codeunit/Codeunit90.txt:1032 [branch] `IF TrackingSpecificationExists THEN`
- codeunit/Codeunit90.txt:1040 [branch] `IF PurchLine.Type = PurchLine.Type::Item THEN`
- codeunit/Codeunit90.txt:1046 [branch] `IF TrackingSpecificationExists THEN`
- codeunit/Codeunit90.txt:1048 [branch] `ELSE`
- codeunit/Codeunit90.txt:1051 [branch] `UNTIL EndLoop;`
- codeunit/Codeunit90.txt:1052 [branch] `END ELSE`
- codeunit/Codeunit90.txt:1053 [data_or_transaction] `ERROR(`
- codeunit/Codeunit90.txt:1058 [branch] `IF ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive") THEN BEGIN`
- codeunit/Codeunit90.txt:1059 [branch] `IF "Document Type" = "Document Type"::Invoice THEN`
- codeunit/Codeunit90.txt:1060 [data_or_transaction] `ERROR(`
- codeunit/Codeunit90.txt:1063 [data_or_transaction] `ERROR(Text014);`
- codeunit/Codeunit90.txt:1067 [branch] `IF TrackingSpecificationExists THEN`
- codeunit/Codeunit90.txt:1071 [branch] `CASE PurchLine.Type OF`
- codeunit/Codeunit90.txt:1073 [branch] `IF (PurchLine."No." <> '') AND NOT PurchLine."System-Created Entry" THEN BEGIN`
- codeunit/Codeunit90.txt:1075 [data_or_transaction] `GLAcc.TESTFIELD("Direct Posting");`
- codeunit/Codeunit90.txt:1076 [branch] `IF (PurchLine."Job No." <> '') AND (PurchLine."Qty. to Invoice" <> 0) THEN BEGIN`
- codeunit/Codeunit90.txt:1080 [branch] `IF (PurchLine."IC Partner Code" <> '') AND Invoice THEN`
- codeunit/Codeunit90.txt:1085 [branch] `IF RemQtyToBeInvoiced <> 0 THEN`
- codeunit/Codeunit90.txt:1092 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN BEGIN`
- codeunit/Codeunit90.txt:1093 [branch] `IF ABS(PurchLine."Return Qty. to Ship") > ABS(RemQtyToBeInvoiced) THEN`
- codeunit/Codeunit90.txt:1100 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:1101 [branch] `IF ABS(PurchLine."Qty. to Receive") > ABS(RemQtyToBeInvoiced) THEN`
- codeunit/Codeunit90.txt:1113 [state_assignment] `DropShptPostBuffer.Quantity := PurchLine."Qty. to Receive";`
- codeunit/Codeunit90.txt:1122 [data_or_transaction] `ERROR(Text015);`
- codeunit/Codeunit90.txt:1124 [branch] `IF Invoice OR ItemChargeAssgntOnly THEN BEGIN`
- codeunit/Codeunit90.txt:1127 [branch] `IF FindTempItemChargeAssgntPurch(PurchaseLineBackup."Line No.") THEN`
- codeunit/Codeunit90.txt:1128 [branch] `REPEAT`
- codeunit/Codeunit90.txt:1129 [branch] `IF ItemChargeAssgntOnly AND (GenJnlLineDocNo = '') THEN`
- codeunit/Codeunit90.txt:1131 [branch] `CASE TempItemChargeAssgntPurch."Applies-to Doc. Type" OF`
- codeunit/Codeunit90.txt:1163 [branch] `UNTIL TempItemChargeAssgntPurch.NEXT = 0;`
- codeunit/Codeunit90.txt:1167 [branch] `IF (PurchLine.Type >= PurchLine.Type::"G/L Account") AND (PurchLine."Qty. to Invoice" <> 0) THEN BEGIN`
- codeunit/Codeunit90.txt:1179 [data_or_transaction] `PurchRcptLine.TRANSFERFIELDS(TempPurchLine);`
- codeunit/Codeunit90.txt:1182 [state_assignment] `PurchRcptLine.Quantity := TempPurchLine."Qty. to Receive";`
- codeunit/Codeunit90.txt:1184 [branch] `IF ABS(TempPurchLine."Qty. to Invoice") > ABS(TempPurchLine."Qty. to Receive") THEN BEGIN`
- codeunit/Codeunit90.txt:1187 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:1193 [branch] `IF "Document Type" = "Document Type"::Order THEN BEGIN`
- codeunit/Codeunit90.txt:1197 [branch] `IF (PurchLine.Type = PurchLine.Type::Item) AND (TempPurchLine."Qty. to Receive" <> 0) THEN BEGIN`
- codeunit/Codeunit90.txt:1198 [branch] `IF WhseReceive THEN BEGIN`

### Codeunit 5763 / object scope
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:73 [data_or_transaction] `SETRANGE("No.","No.");`
- codeunit/Codeunit5763.txt:74 [data_or_transaction] `SETFILTER("Qty. to Ship",'>0');`
- codeunit/Codeunit5763.txt:75 [data_or_transaction, branch] `IF FIND('-') THEN`
- codeunit/Codeunit5763.txt:76 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:77 [data_or_transaction] `TESTFIELD("Unit of Measure Code");`
- codeunit/Codeunit5763.txt:78 [branch] `IF "Shipping Advice" = "Shipping Advice"::Complete THEN`
- codeunit/Codeunit5763.txt:79 [data_or_transaction] `TESTFIELD("Qty. (Base)","Qty. to Ship (Base)" + "Qty. Shipped (Base)");`
- codeunit/Codeunit5763.txt:85 [branch] `IF Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete) THEN`
- codeunit/Codeunit5763.txt:87 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit5763.txt:88 [data_or_transaction] `TESTFIELD("Bin Code");`
- codeunit/Codeunit5763.txt:90 [branch] `IF Location.Ownership THEN`
- codeunit/Codeunit5763.txt:91 [data_or_transaction] `TESTFIELD(Ownership);`
- codeunit/Codeunit5763.txt:93 [branch] `IF NOT "Assemble to Order" THEN`
- codeunit/Codeunit5763.txt:94 [branch] `IF NOT FullATOPosted THEN`
- codeunit/Codeunit5763.txt:95 [data_or_transaction] `ERROR(FullATONotPostedErr,"No.","Line No.");`
- codeunit/Codeunit5763.txt:96 [branch] `UNTIL NEXT = 0`
- codeunit/Codeunit5763.txt:97 [branch] `ELSE`
- codeunit/Codeunit5763.txt:98 [data_or_transaction] `ERROR(Text001);`
- codeunit/Codeunit5763.txt:105 [data_or_transaction] `WhseShptHeader.TESTFIELD("Posting Date");`
- codeunit/Codeunit5763.txt:106 [branch] `IF WhseShptHeader."Shipping No." = '' THEN BEGIN`
- codeunit/Codeunit5763.txt:107 [data_or_transaction] `WhseShptHeader.TESTFIELD("Shipping No. Series");`
- codeunit/Codeunit5763.txt:114 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit5763.txt:117 [data_or_transaction] `FINDSET(TRUE,TRUE);`
- codeunit/Codeunit5763.txt:118 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:119 [data_or_transaction] `SETRANGE("Source Type","Source Type");`
- codeunit/Codeunit5763.txt:120 [data_or_transaction] `SETRANGE("Source Subtype","Source Subtype");`
- codeunit/Codeunit5763.txt:121 [data_or_transaction] `SETRANGE("Source No.","Source No.");`
- codeunit/Codeunit5763.txt:129 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit5763.txt:134 [branch] `IF FINDLAST THEN;`
- codeunit/Codeunit5763.txt:135 [data_or_transaction] `SETRANGE("Source Type");`
- codeunit/Codeunit5763.txt:136 [data_or_transaction] `SETRANGE("Source Subtype");`
- codeunit/Codeunit5763.txt:137 [data_or_transaction] `SETRANGE("Source No.");`
- codeunit/Codeunit5763.txt:138 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit5763.txt:150 [branch] `CASE "Source Type" OF`
- codeunit/Codeunit5763.txt:167 [branch] `IF GenJnlCheckLine.DateNotAllowed("Posting Date") THEN`
- codeunit/Codeunit5763.txt:180 [branch] `CASE "Source Type" OF`
- codeunit/Codeunit5763.txt:188 [data_or_transaction] `SalesHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");`
- codeunit/Codeunit5763.txt:224 [branch] `IF ModifyHeader THEN`
- codeunit/Codeunit5763.txt:234 [data_or_transaction] `PurchHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");`
- codeunit/Codeunit5763.txt:244 [branch] `IF WhseShptHeader."External Document No." <> '' THEN BEGIN`
- codeunit/Codeunit5763.txt:254 [branch] `IF ModifyHeader THEN`
- codeunit/Codeunit5763.txt:263 [data_or_transaction] `TransHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");`
- codeunit/Codeunit5763.txt:272 [branch] `IF WhseShptHeader."External Document No." <> '' THEN BEGIN`
- codeunit/Codeunit5763.txt:296 [branch] `IF ModifyHeader THEN`
- codeunit/Codeunit5763.txt:301 [branch] `IF (ServiceHeader."Posting Date" = 0D) OR (ServiceHeader."Posting Date" <> WhseShptHeader."Posting Date") THEN BEGIN`
- codeunit/Codeunit5763.txt:304 [data_or_transaction] `ServiceHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");`
- codeunit/Codeunit5763.txt:322 [branch] `CASE WhseShptLine2."Source Type" OF`
- codeunit/Codeunit5763.txt:332 [data_or_transaction] `WhseShptLine2.SETRANGE("Source Line No.");`
- codeunit/Codeunit5763.txt:348 [branch] `CASE "Source Type" OF`
- codeunit/Codeunit5763.txt:353 [branch] `IF CustomProcess THEN`
- codeunit/Codeunit5763.txt:354 [branch] `IF NOT (CustomPostingDate = 0D) THEN`
- codeunit/Codeunit5763.txt:358 [branch] `IF SalesHeader.CODJT OR SalesHeader.TTF THEN`
- codeunit/Codeunit5763.txt:360 [branch] `ELSE BEGIN`
- codeunit/Codeunit5763.txt:361 [data_or_transaction] `SalesHeader.VALIDATE("Document Date",SalesHeader.SetDocDate(SalesHeader."Document Date",CustomPostingDate));`
- codeunit/Codeunit5763.txt:366 [branch] `IF "Source Document" = "Source Document"::"Sales Order" THEN`
- codeunit/Codeunit5763.txt:368 [branch] `ELSE`
- codeunit/Codeunit5763.txt:382 [branch] `CASE WhseSetup."Shipment Posting Policy" OF`
- codeunit/Codeunit5763.txt:385 [branch] `IF SalesPost.RUN(SalesHeader) THEN`
- codeunit/Codeunit5763.txt:395 [branch] `IF Print THEN`
- codeunit/Codeunit5763.txt:396 [branch] `IF "Source Document" = "Source Document"::"Sales Order" THEN BEGIN`
- codeunit/Codeunit5763.txt:400 [branch] `IF Invoice THEN BEGIN`
- codeunit/Codeunit5763.txt:410 [branch] `IF "Source Document" = "Source Document"::"Purchase Order" THEN`
- codeunit/Codeunit5763.txt:412 [branch] `ELSE`
- codeunit/Codeunit5763.txt:417 [branch] `CASE WhseSetup."Shipment Posting Policy" OF`
- codeunit/Codeunit5763.txt:420 [branch] `IF PurchPost.RUN(PurchHeader) THEN`
- codeunit/Codeunit5763.txt:430 [branch] `IF Print THEN`
- codeunit/Codeunit5763.txt:431 [branch] `IF "Source Document" = "Source Document"::"Purchase Return Order" THEN BEGIN`
- codeunit/Codeunit5763.txt:435 [branch] `IF Invoice THEN BEGIN`
- codeunit/Codeunit5763.txt:446 [branch] `CASE WhseSetup."Shipment Posting Policy" OF`
- codeunit/Codeunit5763.txt:449 [branch] `IF TransferPostShipment.RUN(TransHeader) THEN`
- codeunit/Codeunit5763.txt:459 [branch] `IF Print THEN BEGIN`
- codeunit/Codeunit5763.txt:469 [branch] `CASE WhseSetup."Shipment Posting Policy" OF`
- codeunit/Codeunit5763.txt:472 [branch] `IF ServicePost.RUN(ServiceHeader) THEN`
- codeunit/Codeunit5763.txt:481 [branch] `IF Print THEN`
- codeunit/Codeunit5763.txt:482 [branch] `IF "Source Document" = "Source Document"::"Service Order" THEN BEGIN`
- codeunit/Codeunit5763.txt:486 [branch] `IF Invoice THEN BEGIN`
- codeunit/Codeunit5763.txt:501 [data_or_transaction] `ReportSelection.SETRANGE(Usage,ReportUsage);`
- codeunit/Codeunit5763.txt:502 [data_or_transaction] `ReportSelection.FIND('-');`
- codeunit/Codeunit5763.txt:503 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:504 [data_or_transaction] `ReportSelection.TESTFIELD("Report ID");`
- codeunit/Codeunit5763.txt:505 [branch] `CASE ReportUsage OF`
- codeunit/Codeunit5763.txt:521 [branch] `UNTIL ReportSelection.NEXT = 0;`
- codeunit/Codeunit5763.txt:534 [data_or_transaction, branch] `IF FIND('-') THEN BEGIN`
- codeunit/Codeunit5763.txt:535 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:537 [branch] `IF "Qty. Outstanding" = "Qty. to Ship" THEN`
- codeunit/Codeunit5763.txt:539 [branch] `ELSE BEGIN`
- codeunit/Codeunit5763.txt:541 [data_or_transaction] `WhseShptLine2.VALIDATE("Qty. Outstanding","Qty. Outstanding" - "Qty. to Ship");`
- codeunit/Codeunit5763.txt:544 [state_assignment] `WhseShptLine2.Status := WhseShptLine2.CalcStatusShptLine;`
- codeunit/Codeunit5763.txt:547 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit5763.txt:551 [data_or_transaction] `WhseShptLine2.SETRANGE("No.",WhseShptHeaderParam."No.");`
- codeunit/Codeunit5763.txt:552 [branch] `IF NOT WhseShptLine2.FINDFIRST THEN BEGIN`
- codeunit/Codeunit5763.txt:555 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:557 [branch] `IF WhseShptHeaderParam."Create Posted Header" THEN BEGIN`
- codeunit/Codeunit5763.txt:571 [branch] `IF CounterSourceDocOK > 0 THEN`
- codeunit/Codeunit5763.txt:573 [branch] `IF CounterSourceDocOK < CounterSourceDocTotal THEN`
- codeunit/Codeunit5763.txt:592 [branch] `IF NOT WhseShptHeader."Create Posted Header" THEN BEGIN`
- codeunit/Codeunit5763.txt:657 [data_or_transaction] `WhseComment.SETRANGE("Table Name",WhseComment."Table Name"::"Whse. Shipment");`
- codeunit/Codeunit5763.txt:658 [data_or_transaction] `WhseComment.SETRANGE(Type,WhseComment.Type::" ");`
- codeunit/Codeunit5763.txt:659 [data_or_transaction] `WhseComment.SETRANGE("No.",WhseShptHeader."No.");`
- codeunit/Codeunit5763.txt:660 [data_or_transaction, branch] `IF WhseComment.FIND('-') THEN`
- codeunit/Codeunit5763.txt:661 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:667 [branch] `UNTIL WhseComment.NEXT = 0;`
- codeunit/Codeunit5763.txt:675 [data_or_transaction] `TRANSFERFIELDS(WhseShptLine);`
- codeunit/Codeunit5763.txt:677 [state_assignment] `Quantity := WhseShptLine."Qty. to Ship";`
- codeunit/Codeunit5763.txt:679 [branch] `IF WhseShptHeader."Shipment Date" <> 0D THEN`
- codeunit/Codeunit5763.txt:686 [branch] `CASE "Source Document" OF`
- codeunit/Codeunit5763.txt:714 [branch] `IF NOT WhseShptLineBuf.FIND THEN BEGIN`
- codeunit/Codeunit5763.txt:728 [branch] `IF Location."Bin Mandatory" THEN BEGIN`
- codeunit/Codeunit5763.txt:733 [data_or_transaction, branch] `IF TempWhseJnlLine2.FIND('-') THEN`
- codeunit/Codeunit5763.txt:734 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:736 [branch] `UNTIL TempWhseJnlLine2.NEXT = 0;`
- codeunit/Codeunit5763.txt:775 [data_or_transaction] `WhseShptLineRec.SETFILTER(WhseShptLineRec."No.",PostedWhseShptLine."Whse. Shipment No.");`
- codeunit/Codeunit5763.txt:776 [data_or_transaction] `WhseShptLineRec.SETRANGE(WhseShptLineRec."Line No.",PostedWhseShptLine."Whse Shipment Line No.");`
- codeunit/Codeunit5763.txt:777 [data_or_transaction, branch] `IF WhseShptLineRec.FIND('-') THEN`
- codeunit/Codeunit5763.txt:781 [branch] `CASE "Source Document" OF`
- codeunit/Codeunit5763.txt:826 [branch] `IF NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode) THEN`
- codeunit/Codeunit5763.txt:832 [branch] `IF LocationCode = '' THEN`
- codeunit/Codeunit5763.txt:834 [branch] `ELSE`
- codeunit/Codeunit5763.txt:835 [branch] `IF LocationCode <> Location.Code THEN`
- codeunit/Codeunit5763.txt:843 [branch] `IF NOT SalesHeader.ISEMPTY THEN BEGIN`
- codeunit/Codeunit5763.txt:844 [branch] `IF DOPaymentMgt.IsValidPaymentMethod(SalesHeader."Payment Method Code") AND DOPaymentMgt.IsAuthorizationRequired THEN`
- codeunit/Codeunit5763.txt:857 [branch] `IF WhseShptLine."Assemble to Order" THEN`
- codeunit/Codeunit5763.txt:860 [branch] `IF NOT (WhseSNRequired OR WhseLNRequired) THEN`
- codeunit/Codeunit5763.txt:864 [data_or_transaction] `ReservationEntry.SETRANGE("Source ID",WhseShptLine."Source No.");`
- codeunit/Codeunit5763.txt:865 [data_or_transaction] `ReservationEntry.SETRANGE("Source Ref. No.",WhseShptLine."Source Line No.");`
- codeunit/Codeunit5763.txt:866 [data_or_transaction] `ReservationEntry.SETRANGE("Source Type",WhseShptLine."Source Type");`
- codeunit/Codeunit5763.txt:867 [data_or_transaction] `ReservationEntry.SETRANGE("Source Subtype",WhseShptLine."Source Subtype");`
- codeunit/Codeunit5763.txt:868 [data_or_transaction, branch] `IF ReservationEntry.FIND('-') THEN`
- codeunit/Codeunit5763.txt:869 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:875 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Serial No.",ReservationEntry."Serial No.");`
- codeunit/Codeunit5763.txt:876 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Lot No.",ReservationEntry."Lot No.");`
- codeunit/Codeunit5763.txt:877 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Source Type",DATABASE::"Warehouse Shipment Line");`
- codeunit/Codeunit5763.txt:878 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Source ID",WhseShptLine."No.");`
- codeunit/Codeunit5763.txt:879 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Source Ref. No.",WhseShptLine."Line No.");`
- codeunit/Codeunit5763.txt:880 [data_or_transaction, branch] `IF WhseItemTrkgLine.FIND('-') THEN`
- codeunit/Codeunit5763.txt:881 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:883 [branch] `UNTIL WhseItemTrkgLine.NEXT = 0;`
- codeunit/Codeunit5763.txt:884 [branch] `IF QtyPickedBase < ABS(ReservationEntry."Qty. to Handle (Base)") THEN`
- codeunit/Codeunit5763.txt:885 [data_or_transaction] `ERROR(Text006,`
- codeunit/Codeunit5763.txt:888 [branch] `UNTIL ReservationEntry.NEXT = 0;`
- codeunit/Codeunit5763.txt:905 [data_or_transaction] `SalesLine.SETRANGE("Document Type","Source Subtype");`
- codeunit/Codeunit5763.txt:906 [data_or_transaction] `SalesLine.SETRANGE("Document No.","Source No.");`
- codeunit/Codeunit5763.txt:907 [data_or_transaction, branch] `IF SalesLine.FIND('-') THEN`
- codeunit/Codeunit5763.txt:908 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:909 [data_or_transaction] `SETRANGE("Source Line No.",SalesLine."Line No.");`
- codeunit/Codeunit5763.txt:910 [data_or_transaction, branch] `IF FIND('-') THEN BEGIN`
- codeunit/Codeunit5763.txt:911 [branch] `IF "Source Document" = "Source Document"::"Sales Order" THEN BEGIN`
- codeunit/Codeunit5763.txt:915 [branch] `IF ATOLineFound THEN BEGIN`
- codeunit/Codeunit5763.txt:919 [branch] `IF NonATOLineFound THEN BEGIN`
- codeunit/Codeunit5763.txt:925 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:926 [data_or_transaction] `SalesLine.VALIDATE("Qty. to Ship",SumOfQtyToShip);`
- codeunit/Codeunit5763.txt:928 [branch] `IF ATOLineFound THEN`
- codeunit/Codeunit5763.txt:930 [branch] `IF Invoice THEN`
- codeunit/Codeunit5763.txt:931 [data_or_transaction] `SalesLine.VALIDATE(`
- codeunit/Codeunit5763.txt:935 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:937 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:938 [data_or_transaction] `SalesLine.VALIDATE("Return Qty. to Receive",-"Qty. to Ship");`
- codeunit/Codeunit5763.txt:939 [branch] `IF Invoice THEN`
- codeunit/Codeunit5763.txt:940 [data_or_transaction] `SalesLine.VALIDATE(`
- codeunit/Codeunit5763.txt:952 [branch] `IF ATOLineFound THEN`
- codeunit/Codeunit5763.txt:953 [branch] `IF AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No.") THEN BEGIN`
- codeunit/Codeunit5763.txt:955 [data_or_transaction] `AsmHeader.MODIFY(TRUE);`
- codeunit/Codeunit5763.txt:958 [branch] `IF SalesLine."Bin Code" <> "Bin Code" THEN BEGIN`
- codeunit/Codeunit5763.txt:961 [branch] `IF ATOLineFound THEN`
- codeunit/Codeunit5763.txt:964 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:972 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:973 [branch] `IF "Source Document" = "Source Document"::"Sales Order" THEN`
- codeunit/Codeunit5763.txt:974 [data_or_transaction] `SalesLine.VALIDATE("Qty. to Ship",0)`
- codeunit/Codeunit5763.txt:975 [branch] `ELSE`
- codeunit/Codeunit5763.txt:976 [data_or_transaction] `SalesLine.VALIDATE("Return Qty. to Receive",0);`
- codeunit/Codeunit5763.txt:977 [data_or_transaction] `SalesLine.VALIDATE("Qty. to Invoice",0);`
- codeunit/Codeunit5763.txt:980 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5763.txt:982 [branch] `UNTIL SalesLine.NEXT = 0;`
- codeunit/Codeunit5763.txt:992 [data_or_transaction] `PurchLine.SETRANGE("Document Type","Source Subtype");`
- codeunit/Codeunit5763.txt:993 [data_or_transaction] `PurchLine.SETRANGE("Document No.","Source No.");`
- codeunit/Codeunit5763.txt:994 [data_or_transaction, branch] `IF PurchLine.FIND('-') THEN`
- codeunit/Codeunit5763.txt:995 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:996 [data_or_transaction] `SETRANGE("Source Line No.",PurchLine."Line No.");`
- codeunit/Codeunit5763.txt:997 [data_or_transaction, branch] `IF FIND('-') THEN BEGIN`
- codeunit/Codeunit5763.txt:998 [branch] `IF "Source Document" = "Source Document"::"Purchase Order" THEN BEGIN`
- codeunit/Codeunit5763.txt:1000 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:1001 [data_or_transaction] `PurchLine.VALIDATE("Qty. to Receive",-"Qty. to Ship");`
- codeunit/Codeunit5763.txt:1002 [branch] `IF Invoice THEN`
- codeunit/Codeunit5763.txt:1003 [data_or_transaction] `PurchLine.VALIDATE(`
- codeunit/Codeunit5763.txt:1007 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:1009 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:1010 [data_or_transaction] `PurchLine.VALIDATE("Return Qty. to Ship","Qty. to Ship");`
- codeunit/Codeunit5763.txt:1011 [branch] `IF Invoice THEN`
- codeunit/Codeunit5763.txt:1012 [data_or_transaction] `PurchLine.VALIDATE(`
- codeunit/Codeunit5763.txt:1024 [branch] `IF PurchLine."Bin Code" <> "Bin Code" THEN BEGIN`
- codeunit/Codeunit5763.txt:1028 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:1033 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:1034 [branch] `IF "Source Document" = "Source Document"::"Purchase Order" THEN`
- codeunit/Codeunit5763.txt:1035 [data_or_transaction] `PurchLine.VALIDATE("Qty. to Receive",0)`
- codeunit/Codeunit5763.txt:1036 [branch] `ELSE`
- codeunit/Codeunit5763.txt:1037 [data_or_transaction] `PurchLine.VALIDATE("Return Qty. to Ship",0);`
- codeunit/Codeunit5763.txt:1038 [data_or_transaction] `PurchLine.VALIDATE("Qty. to Invoice",0);`
- codeunit/Codeunit5763.txt:1041 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5763.txt:1043 [branch] `UNTIL PurchLine.NEXT = 0;`
- codeunit/Codeunit5763.txt:1053 [data_or_transaction] `TransLine.SETRANGE("Document No.","Source No.");`
- codeunit/Codeunit5763.txt:1054 [data_or_transaction] `TransLine.SETRANGE("Derived From Line No.",0);`
- codeunit/Codeunit5763.txt:1055 [data_or_transaction, branch] `IF TransLine.FIND('-') THEN`
- codeunit/Codeunit5763.txt:1056 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:1057 [data_or_transaction] `SETRANGE("Source Line No.",TransLine."Line No.");`
- codeunit/Codeunit5763.txt:1058 [data_or_transaction, branch] `IF FIND('-') THEN BEGIN`
- codeunit/Codeunit5763.txt:1060 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5763.txt:1061 [data_or_transaction] `TransLine.VALIDATE("Qty. to Ship","Qty. to Ship");`
- codeunit/Codeunit5763.txt:1069 [branch] `IF TransLine."Transfer-from Bin Code" <> "Bin Code" THEN BEGIN`
- codeunit/Codeunit5763.txt:1073 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:1075 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:1076 [data_or_transaction] `TransLine.VALIDATE("Qty. to Ship",0);`
- codeunit/Codeunit5763.txt:1077 [data_or_transaction] `TransLine.VALIDATE("Qty. to Receive",0);`
- codeunit/Codeunit5763.txt:1080 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5763.txt:1082 [branch] `UNTIL TransLine.NEXT = 0;`
- codeunit/Codeunit5763.txt:1092 [data_or_transaction] `ServLine.SETRANGE("Document Type","Source Subtype");`
- codeunit/Codeunit5763.txt:1093 [data_or_transaction] `ServLine.SETRANGE("Document No.","Source No.");`
- codeunit/Codeunit5763.txt:1094 [data_or_transaction, branch] `IF ServLine.FIND('-') THEN`
- codeunit/Codeunit5763.txt:1095 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:1096 [data_or_transaction] `SETRANGE("Source Line No.",ServLine."Line No.");  // Whse Shipment Line`
- codeunit/Codeunit5763.txt:1097 [data_or_transaction, branch] `IF FIND('-') THEN BEGIN   // Whse Shipment Line`
- codeunit/Codeunit5763.txt:1098 [branch] `IF "Source Document" = "Source Document"::"Service Order" THEN BEGIN`
- codeunit/Codeunit5763.txt:1100 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:1101 [data_or_transaction] `ServLine.VALIDATE("Qty. to Ship","Qty. to Ship");`
- codeunit/Codeunit5763.txt:1103 [branch] `IF InvoiceService THEN BEGIN`
- codeunit/Codeunit5763.txt:1104 [data_or_transaction] `ServLine.VALIDATE("Qty. to Consume",0);`
- codeunit/Codeunit5763.txt:1105 [data_or_transaction] `ServLine.VALIDATE(`
- codeunit/Codeunit5763.txt:1112 [branch] `IF ServLine."Bin Code" <> "Bin Code" THEN BEGIN`
- codeunit/Codeunit5763.txt:1116 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:1124 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:1125 [branch] `IF "Source Document" = "Source Document"::"Service Order" THEN`
- codeunit/Codeunit5763.txt:1126 [data_or_transaction] `ServLine.VALIDATE("Qty. to Ship",0);`
- codeunit/Codeunit5763.txt:1127 [data_or_transaction] `ServLine.VALIDATE("Qty. to Invoice",0);`
- codeunit/Codeunit5763.txt:1128 [data_or_transaction] `ServLine.VALIDATE("Qty. to Consume",0);`
- codeunit/Codeunit5763.txt:1131 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5763.txt:1133 [branch] `UNTIL ServLine.NEXT = 0;`
- codeunit/Codeunit5763.txt:1139 [branch] `IF (Source = '') OR (Target = Source) THEN`
- codeunit/Codeunit5763.txt:1168 [branch] `IF CustomProcess THEN BEGIN`
- codeunit/Codeunit5763.txt:1169 [branch] `IF NOT (CustomPostingDate = 0D) THEN`
- codeunit/Codeunit5763.txt:1174 [branch] `IF WhseShptHeader.CODJT OR WhseShptHeader.TTF THEN BEGIN`
- codeunit/Codeunit5763.txt:1177 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:1178 [data_or_transaction] `SalesHeader.VALIDATE("Document Date",SalesHeader.SetDocDate(SalesHeader."Document Date",CustomPostingDate));`
- codeunit/Codeunit5763.txt:1184 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:1185 [branch] `IF WhseShptHeader.CODJT OR WhseShptHeader.TTF THEN BEGIN`

### Codeunit 90 / SetPostingDate
Source: codeunit/Codeunit90.txt

### Codeunit 90 / PostItemJnlLine
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:2175 [branch] `IF NOT ItemJnlRollRndg THEN BEGIN`
- codeunit/Codeunit90.txt:2205 [branch] `IF ItemJnlLine."Job No." <> '' THEN`
- codeunit/Codeunit90.txt:2215 [branch] `IF "Prod. Order No." <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:2223 [branch] `IF QtyToBeReceived = 0 THEN BEGIN`
- codeunit/Codeunit90.txt:2224 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit90.txt:2226 [branch] `ELSE`
- codeunit/Codeunit90.txt:2231 [branch] `IF QtyToBeInvoiced <> 0 THEN`
- codeunit/Codeunit90.txt:2233 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:2234 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN BEGIN`
- codeunit/Codeunit90.txt:2239 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:2245 [branch] `IF QtyToBeInvoiced <> 0 THEN BEGIN`
- codeunit/Codeunit90.txt:2248 [branch] `IF ItemJnlLine."Document No." = '' THEN BEGIN`
- codeunit/Codeunit90.txt:2249 [branch] `IF "Document Type" = "Document Type"::"Credit Memo" THEN`
- codeunit/Codeunit90.txt:2251 [branch] `ELSE`
- codeunit/Codeunit90.txt:2260 [state_assignment] `ItemJnlLine.Quantity := QtyToBeReceived;`
- codeunit/Codeunit90.txt:2268 [branch] `IF ItemChargeNo <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:2273 [branch] `IF QtyToBeInvoiced <> 0 THEN BEGIN`
- codeunit/Codeunit90.txt:2274 [branch] `IF (QtyToBeInvoicedBase <> 0) AND (Type = Type::Item)THEN`
- codeunit/Codeunit90.txt:2276 [branch] `ELSE`
- codeunit/Codeunit90.txt:2279 [branch] `IF PurchHeader."Prices Including VAT" THEN`
- codeunit/Codeunit90.txt:2282 [branch] `ELSE`
- codeunit/Codeunit90.txt:2289 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:2290 [branch] `IF PurchHeader."Prices Including VAT" THEN`
- codeunit/Codeunit90.txt:2293 [branch] `ELSE`
- codeunit/Codeunit90.txt:2297 [branch] `IF PurchHeader."Currency Code" <> '' THEN`
- codeunit/Codeunit90.txt:2303 [branch] `ELSE`
- codeunit/Codeunit90.txt:2313 [branch] `IF "Prod. Order No." <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:2329 [branch] `IF Finished THEN`
- codeunit/Codeunit90.txt:2363 [branch] `IF "Job No." <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:2365 [data_or_transaction, branch] `IF ReservationEntry2.FIND('-') THEN`
- codeunit/Codeunit90.txt:2366 [branch] `REPEAT`
- codeunit/Codeunit90.txt:2369 [branch] `UNTIL ReservationEntry2.NEXT = 0;`
- codeunit/Codeunit90.txt:2372 [branch] `IF QtyToBeReceivedBase <> 0 THEN BEGIN`
- codeunit/Codeunit90.txt:2373 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit90.txt:2376 [branch] `ELSE`
- codeunit/Codeunit90.txt:2380 [branch] `IF CheckApplToItemEntry AND (NOT IsServiceItem) THEN`
- codeunit/Codeunit90.txt:2381 [data_or_transaction] `TESTFIELD("Appl.-to Item Entry");`
- codeunit/Codeunit90.txt:2386 [branch] `IF "Job No." <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:2389 [branch] `IF PostJobConsumptionBeforePurch THEN`
- codeunit/Codeunit90.txt:2401 [branch] `IF ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification) THEN BEGIN`
- codeunit/Codeunit90.txt:2402 [branch] `IF ItemJnlLine.Subcontracting THEN`
- codeunit/Codeunit90.txt:2404 [data_or_transaction, branch] `IF TempHandlingSpecification.FIND('-') THEN`
- codeunit/Codeunit90.txt:2405 [branch] `REPEAT`
- codeunit/Codeunit90.txt:2413 [branch] `IF TempTrackingSpecification.INSERT THEN;`
- codeunit/Codeunit90.txt:2414 [branch] `IF QtyToBeInvoiced <> 0 THEN BEGIN`
- codeunit/Codeunit90.txt:2416 [branch] `IF TempTrackingSpecificationInv.INSERT THEN;`
- codeunit/Codeunit90.txt:2418 [branch] `IF PostWhseJnlLine THEN BEGIN`
- codeunit/Codeunit90.txt:2420 [branch] `IF TempWhseTrackingSpecification.INSERT THEN;`
- codeunit/Codeunit90.txt:2422 [branch] `UNTIL TempHandlingSpecification.NEXT = 0;`
- codeunit/Codeunit90.txt:2425 [branch] `IF "Job No." <> '' THEN`
- codeunit/Codeunit90.txt:2426 [branch] `IF NOT PostJobConsumptionBeforePurch THEN`
- codeunit/Codeunit90.txt:2435 [branch] `IF PostWhseJnlLine THEN BEGIN`
- codeunit/Codeunit90.txt:2437 [data_or_transaction, branch] `IF TempWhseJnlLine2.FIND('-') THEN`
- codeunit/Codeunit90.txt:2438 [branch] `REPEAT`
- codeunit/Codeunit90.txt:2439 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit90.txt:2442 [branch] `IF RevertWarehouseEntry(TempWhseJnlLine2,"Job No.",PostJobConsumptionBeforePurch) THEN`
- codeunit/Codeunit90.txt:2444 [branch] `UNTIL TempWhseJnlLine2.NEXT = 0;`
- codeunit/Codeunit90.txt:2448 [branch] `IF (Type = Type::Item) AND PurchHeader.Invoice THEN BEGIN`
- codeunit/Codeunit90.txt:2452 [data_or_transaction] `TempItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Type","Document Type");`
- codeunit/Codeunit90.txt:2453 [data_or_transaction] `TempItemChargeAssgntPurch.SETRANGE("Applies-to Doc. No.","Document No.");`
- codeunit/Codeunit90.txt:2454 [data_or_transaction] `TempItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Line No.","Line No.");`
- codeunit/Codeunit90.txt:2455 [data_or_transaction, branch] `IF TempItemChargeAssgntPurch.FIND('-') THEN`
- codeunit/Codeunit90.txt:2456 [branch] `REPEAT`
- codeunit/Codeunit90.txt:2457 [data_or_transaction] `TESTFIELD("Allow Item Charge Assignment");`
- codeunit/Codeunit90.txt:2459 [data_or_transaction] `ItemChargePurchLine.CALCFIELDS("Qty. Assigned");`
- codeunit/Codeunit90.txt:2467 [branch] `UNTIL TempItemChargeAssgntPurch.NEXT = 0;`

### Codeunit 90 / PostItemChargePerOrder
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:2486 [data_or_transaction] `PurchLine.TESTFIELD("Allow Item Charge Assignment",TRUE);`
- codeunit/Codeunit90.txt:2494 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit90.txt:2497 [branch] `ELSE`
- codeunit/Codeunit90.txt:2500 [branch] `IF ItemJnlLine2."Invoiced Quantity" = 0 THEN BEGIN`
- codeunit/Codeunit90.txt:2505 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit90.txt:2513 [branch] `IF PurchHeader."Currency Code" <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:2518 [branch] `END ELSE`
- codeunit/Codeunit90.txt:2528 [branch] `IF PurchHeader."Currency Code" <> '' THEN`
- codeunit/Codeunit90.txt:2536 [branch] `ELSE`
- codeunit/Codeunit90.txt:2551 [data_or_transaction] `SETRANGE("Source Type",DATABASE::"Purchase Line");`
- codeunit/Codeunit90.txt:2552 [data_or_transaction] `SETRANGE("Source ID",TempItemChargeAssgntPurch."Applies-to Doc. No.");`
- codeunit/Codeunit90.txt:2553 [data_or_transaction] `SETRANGE("Source Ref. No.",TempItemChargeAssgntPurch ."Applies-to Doc. Line No.");`
- codeunit/Codeunit90.txt:2554 [branch] `IF ISEMPTY THEN`
- codeunit/Codeunit90.txt:2556 [branch] `ELSE BEGIN`
- codeunit/Codeunit90.txt:2563 [branch] `IF ("Quantity (Base)" / OriginalQty) > 0 THEN`
- codeunit/Codeunit90.txt:2565 [branch] `ELSE`
- codeunit/Codeunit90.txt:2567 [branch] `REPEAT`
- codeunit/Codeunit90.txt:2569 [branch] `IF ABS("Quantity (Base)") < ABS(NonDistrItemJnlLine."Quantity (Base)") THEN BEGIN`
- codeunit/Codeunit90.txt:2594 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:2610 [branch] `UNTIL NEXT = 0;`

### Codeunit 90 / PostItemChargePerRcpt
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:2632 [data_or_transaction] `ERROR(Text014);`
- codeunit/Codeunit90.txt:2636 [branch] `IF PurchRcptLine."Item Rcpt. Entry No." <> 0 THEN`
- codeunit/Codeunit90.txt:2640 [branch] `ELSE BEGIN`
- codeunit/Codeunit90.txt:2647 [branch] `IF DistributeCharge THEN`
- codeunit/Codeunit90.txt:2648 [branch] `IF TempItemLedgEntry.FINDSET THEN BEGIN`
- codeunit/Codeunit90.txt:2652 [branch] `REPEAT`
- codeunit/Codeunit90.txt:2656 [branch] `IF Factor < 1 THEN BEGIN`
- codeunit/Codeunit90.txt:2663 [branch] `END ELSE // the last time`
- codeunit/Codeunit90.txt:2667 [branch] `UNTIL TempItemLedgEntry.NEXT = 0;`
- codeunit/Codeunit90.txt:2668 [branch] `END ELSE`
- codeunit/Codeunit90.txt:2669 [data_or_transaction] `ERROR(Text042)`
- codeunit/Codeunit90.txt:2670 [branch] `ELSE`

### Codeunit 90 / PostItemChargePerRetShpt
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:2694 [data_or_transaction] `ReturnShptLine.TESTFIELD("Job No.",'');`
- codeunit/Codeunit90.txt:2698 [branch] `IF "Document Type" IN ["Document Type"::"Credit Memo","Document Type"::"Return Order"] THEN`
- codeunit/Codeunit90.txt:2701 [branch] `IF ReturnShptLine."Item Shpt. Entry No." <> 0 THEN`
- codeunit/Codeunit90.txt:2705 [branch] `ELSE BEGIN`
- codeunit/Codeunit90.txt:2712 [branch] `IF DistributeCharge THEN`
- codeunit/Codeunit90.txt:2713 [branch] `IF TempItemLedgEntry.FINDSET THEN BEGIN`
- codeunit/Codeunit90.txt:2717 [branch] `REPEAT`
- codeunit/Codeunit90.txt:2721 [branch] `IF Factor < 1 THEN BEGIN`
- codeunit/Codeunit90.txt:2728 [branch] `END ELSE // the last time`
- codeunit/Codeunit90.txt:2732 [branch] `UNTIL TempItemLedgEntry.NEXT = 0;`
- codeunit/Codeunit90.txt:2733 [branch] `END ELSE`
- codeunit/Codeunit90.txt:2734 [data_or_transaction] `ERROR(Text042)`
- codeunit/Codeunit90.txt:2735 [branch] `ELSE`

### Codeunit 90 / PostItemChargePerTransfer
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:2771 [branch] `IF TransRcptLine."Item Rcpt. Entry No." = 0 THEN`
- codeunit/Codeunit90.txt:2773 [branch] `ELSE BEGIN`
- codeunit/Codeunit90.txt:2775 [branch] `IF PurchHeader."Currency Code" <> '' THEN`
- codeunit/Codeunit90.txt:2780 [branch] `ELSE`
- codeunit/Codeunit90.txt:2796 [data_or_transaction] `ItemApplnEntry.SETRANGE("Outbound Item Entry No.",TransRcptLine."Item Rcpt. Entry No.");`
- codeunit/Codeunit90.txt:2797 [data_or_transaction] `ItemApplnEntry.SETFILTER("Item Ledger Entry No.",'<>%1',TransRcptLine."Item Rcpt. Entry No.");`
- codeunit/Codeunit90.txt:2798 [data_or_transaction] `ItemApplnEntry.SETRANGE("Cost Application",TRUE);`
- codeunit/Codeunit90.txt:2799 [branch] `IF ItemApplnEntry.FINDSET THEN`
- codeunit/Codeunit90.txt:2800 [branch] `REPEAT`
- codeunit/Codeunit90.txt:2824 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit90.txt:2831 [branch] `UNTIL ItemApplnEntry.NEXT = 0;`

### Codeunit 90 / PostItemChargePerITTransfer
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:2851 [branch] `IF TempItemLedgEntry.FINDSET THEN BEGIN`
- codeunit/Codeunit90.txt:2855 [branch] `REPEAT`
- codeunit/Codeunit90.txt:2859 [branch] `IF Factor < 1 THEN BEGIN`
- codeunit/Codeunit90.txt:2866 [branch] `END ELSE // the last time`
- codeunit/Codeunit90.txt:2870 [branch] `UNTIL TempItemLedgEntry.NEXT = 0;`
- codeunit/Codeunit90.txt:2871 [branch] `END ELSE`
- codeunit/Codeunit90.txt:2872 [data_or_transaction] `ERROR(Text042);`

### Codeunit 90 / PostItemChargePerSalesShpt
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:2893 [data_or_transaction] `ERROR(Text042);`
- codeunit/Codeunit90.txt:2894 [data_or_transaction] `SalesShptLine.TESTFIELD("Job No.",'');`
- codeunit/Codeunit90.txt:2898 [branch] `IF SalesShptLine."Item Shpt. Entry No." <> 0 THEN`
- codeunit/Codeunit90.txt:2902 [branch] `ELSE BEGIN`
- codeunit/Codeunit90.txt:2909 [branch] `IF DistributeCharge THEN`
- codeunit/Codeunit90.txt:2910 [branch] `IF TempItemLedgEntry.FINDSET THEN BEGIN`
- codeunit/Codeunit90.txt:2914 [branch] `REPEAT`
- codeunit/Codeunit90.txt:2918 [branch] `IF Factor < 1 THEN BEGIN`
- codeunit/Codeunit90.txt:2925 [branch] `END ELSE // the last time`
- codeunit/Codeunit90.txt:2929 [branch] `UNTIL TempItemLedgEntry.NEXT = 0;`
- codeunit/Codeunit90.txt:2930 [branch] `END ELSE`
- codeunit/Codeunit90.txt:2931 [data_or_transaction] `ERROR(Text042)`
- codeunit/Codeunit90.txt:2932 [branch] `ELSE`

### Codeunit 90 / PostItemChargePerRetRcpt
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:2956 [data_or_transaction] `ERROR(Text042);`
- codeunit/Codeunit90.txt:2957 [data_or_transaction] `ReturnRcptLine.TESTFIELD("Job No.",'');`
- codeunit/Codeunit90.txt:2960 [branch] `IF ReturnRcptLine."Item Rcpt. Entry No." <> 0 THEN`
- codeunit/Codeunit90.txt:2964 [branch] `ELSE BEGIN`
- codeunit/Codeunit90.txt:2971 [branch] `IF DistributeCharge THEN`
- codeunit/Codeunit90.txt:2972 [branch] `IF TempItemLedgEntry.FINDSET THEN BEGIN`
- codeunit/Codeunit90.txt:2976 [branch] `REPEAT`
- codeunit/Codeunit90.txt:2980 [branch] `IF Factor < 1 THEN BEGIN`
- codeunit/Codeunit90.txt:2987 [branch] `END ELSE // the last time`
- codeunit/Codeunit90.txt:2991 [branch] `UNTIL TempItemLedgEntry.NEXT = 0;`
- codeunit/Codeunit90.txt:2992 [branch] `END ELSE`
- codeunit/Codeunit90.txt:2993 [data_or_transaction] `ERROR(Text042)`
- codeunit/Codeunit90.txt:2994 [branch] `ELSE`

### Codeunit 90 / PostAssocItemJnlLine
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:3041 [state_assignment] `ItemJnlLine.Quantity := QtyToBeShipped;`
- codeunit/Codeunit90.txt:3064 [branch] `IF SalesOrderLine."Job Contract Entry No." = 0 THEN BEGIN`
- codeunit/Codeunit90.txt:3068 [branch] `IF ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2) THEN BEGIN`
- codeunit/Codeunit90.txt:3069 [branch] `IF TempHandlingSpecification2.FINDSET THEN`
- codeunit/Codeunit90.txt:3070 [branch] `REPEAT`
- codeunit/Codeunit90.txt:3078 [branch] `IF TempTrackingSpecification.INSERT THEN;`
- codeunit/Codeunit90.txt:3089 [branch] `UNTIL TempHandlingSpecification2.NEXT = 0;`

### Codeunit 90 / UpdateAssocOrder
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:3103 [branch] `IF DropShptPostBuffer.ISEMPTY THEN`
- codeunit/Codeunit90.txt:3106 [branch] `IF DropShptPostBuffer.FINDSET THEN BEGIN`
- codeunit/Codeunit90.txt:3107 [branch] `REPEAT`
- codeunit/Codeunit90.txt:3115 [data_or_transaction] `DropShptPostBuffer.SETRANGE("Order No.",DropShptPostBuffer."Order No.");`
- codeunit/Codeunit90.txt:3116 [branch] `REPEAT`
- codeunit/Codeunit90.txt:3123 [branch] `IF SalesSetup."Default Quantity to Ship" <> SalesSetup."Default Quantity to Ship"::Blank THEN`
- codeunit/Codeunit90.txt:3125 [branch] `ELSE BEGIN`
- codeunit/Codeunit90.txt:3130 [branch] `UNTIL DropShptPostBuffer.NEXT = 0;`
- codeunit/Codeunit90.txt:3131 [data_or_transaction] `DropShptPostBuffer.SETRANGE("Order No.");`
- codeunit/Codeunit90.txt:3132 [branch] `UNTIL DropShptPostBuffer.NEXT = 0;`

### Codeunit 90 / FillInvPostingBuffer
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:3159 [branch] `CASE PurchLine."VAT Calculation Type" OF`
- codeunit/Codeunit90.txt:3170 [branch] `IF NOT PurchLine."Use Tax" THEN // Use Tax is calculated later, based on totals`
- codeunit/Codeunit90.txt:3175 [branch] `ELSE`
- codeunit/Codeunit90.txt:3181 [branch] `IF PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax" THEN`
- codeunit/Codeunit90.txt:3187 [data_or_transaction] `GenPostingSetup.TESTFIELD("Purch. Inv. Disc. Account");`
- codeunit/Codeunit90.txt:3188 [branch] `IF InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset" THEN BEGIN`
- codeunit/Codeunit90.txt:3189 [branch] `IF DeprBook."Subtract Disc. in Purch. Inv." THEN BEGIN`
- codeunit/Codeunit90.txt:3190 [data_or_transaction] `GenPostingSetup.TESTFIELD("Purch. FA Disc. Account");`
- codeunit/Codeunit90.txt:3218 [branch] `END ELSE BEGIN;`
- codeunit/Codeunit90.txt:3233 [branch] `CASE PurchLine."VAT Calculation Type" OF`
- codeunit/Codeunit90.txt:3244 [branch] `IF NOT PurchLine."Use Tax" THEN // Use Tax is calculated later, based on totals`
- codeunit/Codeunit90.txt:3249 [branch] `ELSE`
- codeunit/Codeunit90.txt:3255 [branch] `IF PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax" THEN`
- codeunit/Codeunit90.txt:3261 [data_or_transaction] `GenPostingSetup.TESTFIELD("Purch. Line Disc. Account");`
- codeunit/Codeunit90.txt:3262 [branch] `IF InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset" THEN BEGIN`
- codeunit/Codeunit90.txt:3263 [branch] `IF DeprBook."Subtract Disc. in Purch. Inv." THEN BEGIN`
- codeunit/Codeunit90.txt:3264 [data_or_transaction] `GenPostingSetup.TESTFIELD("Purch. FA Disc. Account");`
- codeunit/Codeunit90.txt:3292 [branch] `END ELSE BEGIN;`
- codeunit/Codeunit90.txt:3304 [branch] `IF PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Reverse Charge VAT" THEN`
- codeunit/Codeunit90.txt:3309 [branch] `ELSE`
- codeunit/Codeunit90.txt:3310 [branch] `IF (NOT PurchLine."Use Tax") OR (PurchLine."VAT Calculation Type" <> PurchLine."VAT Calculation Type"::"Sales Tax") THEN BEGIN`
- codeunit/Codeunit90.txt:3317 [branch] `END ELSE`
- codeunit/Codeunit90.txt:3323 [branch] `IF PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax" THEN`
- codeunit/Codeunit90.txt:3326 [branch] `IF (PurchLine.Type = PurchLine.Type::"G/L Account") OR (PurchLine.Type = PurchLine.Type::"Fixed Asset") THEN`
- codeunit/Codeunit90.txt:3333 [branch] `ELSE`
- codeunit/Codeunit90.txt:3334 [branch] `IF PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit90.txt:3336 [data_or_transaction] `GenPostingSetup.TESTFIELD("Purch. Credit Memo Account");`
- codeunit/Codeunit90.txt:3343 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:3344 [data_or_transaction] `GenPostingSetup.TESTFIELD("Purch. Account");`

### Codeunit 90 / UpdInvPostingBuffer
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:3362 [branch] `IF InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset" THEN BEGIN`
- codeunit/Codeunit90.txt:3366 [branch] `IF PurchLine."Line Discount %" = 100 THEN BEGIN`
- codeunit/Codeunit90.txt:3373 [branch] `IF InvPostingBuffer[2].FIND THEN BEGIN`
- codeunit/Codeunit90.txt:3389 [state_assignment] `InvPostingBuffer[2].Quantity :=`
- codeunit/Codeunit90.txt:3391 [branch] `IF NOT InvPostingBuffer[1]."System-Created Entry" THEN`
- codeunit/Codeunit90.txt:3394 [branch] `END ELSE`

### Codeunit 90 / InsertPrepmtAdjInvPostingBuf
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:3404 [branch] `IF "Prepayment Line" THEN`
- codeunit/Codeunit90.txt:3405 [branch] `IF "Prepmt. Amount Inv. (LCY)" <> 0 THEN BEGIN`
- codeunit/Codeunit90.txt:3412 [branch] `END ELSE`
- codeunit/Codeunit90.txt:3413 [branch] `IF ("Prepayment %" = 100) AND ("Prepmt. VAT Amount Inv. (LCY)" <> 0) THEN`

### Codeunit 90 / FillPrepmtAdjInvPostingBuffer
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:3428 [branch] `IF RoundingEntry THEN`
- codeunit/Codeunit90.txt:3430 [branch] `ELSE`
- codeunit/Codeunit90.txt:3439 [branch] `IF InvPostingBuffer[2].FIND THEN BEGIN`
- codeunit/Codeunit90.txt:3444 [branch] `END ELSE`

### Codeunit 90 / GetCurrency
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:3452 [branch] `IF "Currency Code" = '' THEN`
- codeunit/Codeunit90.txt:3454 [branch] `ELSE BEGIN`
- codeunit/Codeunit90.txt:3456 [data_or_transaction] `Currency.TESTFIELD("Amount Rounding Precision");`

### Codeunit 90 / DivideAmount
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:3462 [branch] `IF RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.") THEN`
- codeunit/Codeunit90.txt:3465 [branch] `IF (PurchLineQty = 0) OR ("Direct Unit Cost" = 0) THEN BEGIN`
- codeunit/Codeunit90.txt:3472 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:3476 [branch] `IF "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax" THEN`
- codeunit/Codeunit90.txt:3479 [branch] `IF NOT TempVATAmountLineRemainder.FIND THEN BEGIN`
- codeunit/Codeunit90.txt:3484 [branch] `IF PurchLineQty <> Quantity THEN`
- codeunit/Codeunit90.txt:3488 [branch] `IF "Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0) THEN`
- codeunit/Codeunit90.txt:3489 [branch] `IF QtyType = QtyType::Invoicing THEN`
- codeunit/Codeunit90.txt:3491 [branch] `ELSE BEGIN`
- codeunit/Codeunit90.txt:3503 [branch] `IF PurchHeader."Prices Including VAT" THEN BEGIN`
- codeunit/Codeunit90.txt:3509 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:3521 [branch] `IF "Line Discount %" <> 100 THEN`
- codeunit/Codeunit90.txt:3524 [branch] `ELSE`
- codeunit/Codeunit90.txt:3536 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:3537 [branch] `IF "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT" THEN BEGIN`
- codeunit/Codeunit90.txt:3538 [branch] `IF "Line Discount %" <> 100 THEN`
- codeunit/Codeunit90.txt:3540 [branch] `ELSE`
- codeunit/Codeunit90.txt:3544 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:3549 [branch] `IF TempVATAmountLine."VAT Base" = 0 THEN`
- codeunit/Codeunit90.txt:3551 [branch] `ELSE`
- codeunit/Codeunit90.txt:3557 [branch] `IF "Line Discount %" <> 100 THEN`
- codeunit/Codeunit90.txt:3560 [branch] `ELSE`

### Codeunit 90 / RoundAmount
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:3581 [branch] `IF "Units per Parcel" > 0 THEN`
- codeunit/Codeunit90.txt:3588 [branch] `IF PurchHeader."Currency Code" <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:3589 [branch] `IF PurchHeader."Posting Date" = 0D THEN`
- codeunit/Codeunit90.txt:3591 [branch] `ELSE`
- codeunit/Codeunit90.txt:3604 [branch] `IF Type <> Type::" " THEN`
- codeunit/Codeunit90.txt:3605 [branch] `IF ("No." <> '') THEN`
- codeunit/Codeunit90.txt:3618 [branch] `IF NoVAT THEN`
- codeunit/Codeunit90.txt:3620 [branch] `ELSE`

### Codeunit 90 / ReverseAmount
Source: codeunit/Codeunit90.txt

### Codeunit 90 / InvoiceRounding
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:3682 [data_or_transaction] `Currency.TESTFIELD("Invoice Rounding Precision");`
- codeunit/Codeunit90.txt:3691 [branch] `IF InvoiceRoundingAmount <> 0 THEN BEGIN`
- codeunit/Codeunit90.txt:3693 [data_or_transaction] `VendPostingGr.TESTFIELD("Invoice Rounding Account");`
- codeunit/Codeunit90.txt:3698 [branch] `IF UseTempData THEN BEGIN`
- codeunit/Codeunit90.txt:3701 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:3703 [data_or_transaction] `VALIDATE(Type,Type::"G/L Account");`
- codeunit/Codeunit90.txt:3705 [data_or_transaction] `VALIDATE("No.",VendPostingGr."Invoice Rounding Account");`
- codeunit/Codeunit90.txt:3706 [data_or_transaction] `VALIDATE(Quantity,1);`
- codeunit/Codeunit90.txt:3707 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit90.txt:3708 [data_or_transaction] `VALIDATE("Return Qty. to Ship",Quantity)`
- codeunit/Codeunit90.txt:3709 [branch] `ELSE`
- codeunit/Codeunit90.txt:3710 [data_or_transaction] `VALIDATE("Qty. to Receive",Quantity);`
- codeunit/Codeunit90.txt:3711 [branch] `IF PurchHeader."Prices Including VAT" THEN`
- codeunit/Codeunit90.txt:3712 [data_or_transaction] `VALIDATE("Direct Unit Cost",InvoiceRoundingAmount)`
- codeunit/Codeunit90.txt:3713 [branch] `ELSE`
- codeunit/Codeunit90.txt:3714 [data_or_transaction] `VALIDATE(`
- codeunit/Codeunit90.txt:3720 [data_or_transaction] `VALIDATE("Amount Including VAT",InvoiceRoundingAmount);`

### Codeunit 90 / IncrAmount
Source: codeunit/Codeunit90.txt

### Codeunit 90 / Increment
Source: codeunit/Codeunit90.txt

### Codeunit 90 / GetPurchLines
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:3764 [branch] `IF QtyType = QtyType::Invoicing THEN BEGIN`
- codeunit/Codeunit90.txt:3768 [branch] `END ELSE`

### Codeunit 90 / SumPurchLines
Source: codeunit/Codeunit90.txt

### Codeunit 90 / SumPurchLinesTemp
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:3789 [branch] `IF TotalPurchLine."VAT %" = 0 THEN`
- codeunit/Codeunit90.txt:3791 [branch] `ELSE`

### Codeunit 90 / SumPurchLines2
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:3809 [data_or_transaction] `OldPurchLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit90.txt:3810 [data_or_transaction] `OldPurchLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit90.txt:3812 [branch] `IF OldPurchLine.FINDSET THEN`
- codeunit/Codeunit90.txt:3813 [branch] `REPEAT`
- codeunit/Codeunit90.txt:3814 [branch] `IF NOT RoundingLineInserted THEN`
- codeunit/Codeunit90.txt:3816 [branch] `CASE QtyType OF`
- codeunit/Codeunit90.txt:3823 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit90.txt:3825 [branch] `ELSE`
- codeunit/Codeunit90.txt:3830 [state_assignment] `PurchLine.Quantity := PurchLineQty;`
- codeunit/Codeunit90.txt:3831 [branch] `IF PurchLineQty <> 0 THEN BEGIN`
- codeunit/Codeunit90.txt:3832 [branch] `IF (PurchLine.Amount <> 0) AND NOT RoundingLineInserted THEN`
- codeunit/Codeunit90.txt:3833 [branch] `IF TotalPurchLine.Amount = 0 THEN`
- codeunit/Codeunit90.txt:3835 [branch] `ELSE`
- codeunit/Codeunit90.txt:3836 [branch] `IF TotalPurchLine."VAT %" <> PurchLine."VAT %" THEN`
- codeunit/Codeunit90.txt:3841 [branch] `IF InsertPurchLine THEN BEGIN`
- codeunit/Codeunit90.txt:3845 [branch] `IF RoundingLineInserted THEN`
- codeunit/Codeunit90.txt:3847 [branch] `ELSE BEGIN`
- codeunit/Codeunit90.txt:3850 [branch] `IF LastLineRetrieved AND PurchSetup."Invoice Rounding" THEN`
- codeunit/Codeunit90.txt:3853 [branch] `UNTIL LastLineRetrieved;`

### Codeunit 90 / TestDeleteHeader
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:3867 [data_or_transaction] `SourceCodeSetup.TESTFIELD("Deleted Document");`
- codeunit/Codeunit90.txt:3870 [branch] `IF ("Receiving No. Series" <> '') AND ("Receiving No." <> '') THEN BEGIN`
- codeunit/Codeunit90.txt:3871 [data_or_transaction] `PurchRcptHeader.TRANSFERFIELDS(PurchHeader);`
- codeunit/Codeunit90.txt:3878 [branch] `IF ("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '') THEN BEGIN`
- codeunit/Codeunit90.txt:3879 [data_or_transaction] `ReturnShptHeader.TRANSFERFIELDS(PurchHeader);`
- codeunit/Codeunit90.txt:3892 [data_or_transaction] `PurchInvHeader.TRANSFERFIELDS(PurchHeader);`
- codeunit/Codeunit90.txt:3893 [branch] `IF "Posting No." <> '' THEN`
- codeunit/Codeunit90.txt:3895 [branch] `IF "Document Type" = "Document Type"::Invoice THEN BEGIN`
- codeunit/Codeunit90.txt:3898 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:3915 [data_or_transaction] `PurchCrMemoHeader.TRANSFERFIELDS(PurchHeader);`
- codeunit/Codeunit90.txt:3916 [branch] `IF "Posting No." <> '' THEN`
- codeunit/Codeunit90.txt:3925 [branch] `IF ("Prepayment No. Series" <> '') AND ("Prepayment No." <> '') THEN BEGIN`
- codeunit/Codeunit90.txt:3926 [data_or_transaction] `TESTFIELD("Document Type","Document Type"::Order);`
- codeunit/Codeunit90.txt:3927 [data_or_transaction] `PurchInvHeaderPrepmt.TRANSFERFIELDS(PurchHeader);`
- codeunit/Codeunit90.txt:3939 [branch] `IF ("Prepmt. Cr. Memo No. Series" <> '') AND ("Prepmt. Cr. Memo No." <> '') THEN BEGIN`
- codeunit/Codeunit90.txt:3940 [data_or_transaction] `TESTFIELD("Document Type","Document Type"::Order);`
- codeunit/Codeunit90.txt:3941 [data_or_transaction] `PurchCrMemoHeaderPrepmt.TRANSFERFIELDS(PurchHeader);`

### Codeunit 90 / DeleteHeader
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:3960 [branch] `IF PurchRcptHeader."No." <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:3969 [branch] `IF ReturnShptHeader."No." <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:3978 [branch] `IF PurchInvHeader."No." <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:3987 [branch] `IF PurchCrMemoHeader."No." <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:3988 [data_or_transaction] `PurchCrMemoHeader.INSERT(TRUE);`
- codeunit/Codeunit90.txt:3996 [branch] `IF PurchInvHeaderPrepmt."No." <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:4004 [branch] `IF PurchCrMemoHeaderPrepmt."No." <> '' THEN BEGIN`

### Codeunit 90 / UpdateBlanketOrderLine
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4021 [branch] `IF PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit90.txt:4032 [data_or_transaction] `BlanketOrderPurchLine.TESTFIELD(Type,PurchLine.Type);`
- codeunit/Codeunit90.txt:4033 [data_or_transaction] `BlanketOrderPurchLine.TESTFIELD("No.",PurchLine."No.");`
- codeunit/Codeunit90.txt:4034 [data_or_transaction] `BlanketOrderPurchLine.TESTFIELD("Buy-from Vendor No.",PurchLine."Buy-from Vendor No.");`
- codeunit/Codeunit90.txt:4037 [branch] `CASE PurchLine."Document Type" OF`
- codeunit/Codeunit90.txt:4045 [branch] `IF Receive AND (PurchLine."Receipt No." = '') THEN BEGIN`
- codeunit/Codeunit90.txt:4051 [branch] `ELSE`
- codeunit/Codeunit90.txt:4063 [branch] `IF Ship AND (PurchLine."Return Shipment No." = '') THEN BEGIN`
- codeunit/Codeunit90.txt:4069 [branch] `ELSE`
- codeunit/Codeunit90.txt:4082 [branch] `IF Invoice THEN BEGIN`
- codeunit/Codeunit90.txt:4088 [branch] `ELSE`
- codeunit/Codeunit90.txt:4101 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit90.txt:4126 [data_or_transaction] `BlanketOrderPurchLine.CALCFIELDS("Reserved Qty. (Base)");`

### Codeunit 90 / UpdatePurchaseHeader
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4149 [branch] `CASE GenJnlLineDocType OF`

### Codeunit 90 / FindVendorLedgerEntry
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4167 [data_or_transaction] `VendorLedgerEntry.SETRANGE("Document Type",DocType);`
- codeunit/Codeunit90.txt:4168 [data_or_transaction] `VendorLedgerEntry.SETRANGE("Document No.",DocNo);`

### Codeunit 90 / CopyCommentLines
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4174 [data_or_transaction] `PurchCommentLine.SETRANGE("Document Type",FromDocumentType);`
- codeunit/Codeunit90.txt:4175 [data_or_transaction] `PurchCommentLine.SETRANGE("No.",FromNumber);`
- codeunit/Codeunit90.txt:4176 [branch] `IF PurchCommentLine.FINDSET THEN`
- codeunit/Codeunit90.txt:4177 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4182 [branch] `UNTIL PurchCommentLine.NEXT = 0;`

### Codeunit 90 / RunGenJnlPostLine
Source: codeunit/Codeunit90.txt

### Codeunit 90 / CheckDim
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4198 [data_or_transaction] `PurchLine2.SETRANGE("Document Type",PurchHeader."Document Type");`
- codeunit/Codeunit90.txt:4199 [data_or_transaction] `PurchLine2.SETRANGE("Document No.",PurchHeader."No.");`
- codeunit/Codeunit90.txt:4200 [data_or_transaction] `PurchLine2.SETFILTER(Type,'<>%1',PurchLine2.Type::" ");`
- codeunit/Codeunit90.txt:4201 [branch] `IF PurchLine2.FINDSET THEN`
- codeunit/Codeunit90.txt:4202 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4210 [branch] `UNTIL PurchLine2.NEXT = 0;`

### Codeunit 90 / CheckDimComb
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4215 [branch] `IF PurchLine."Line No." = 0 THEN`
- codeunit/Codeunit90.txt:4216 [branch] `IF NOT DimMgt.CheckDimIDComb(PurchHeader."Dimension Set ID") THEN`
- codeunit/Codeunit90.txt:4217 [data_or_transaction] `ERROR(`
- codeunit/Codeunit90.txt:4221 [branch] `IF PurchLine."Line No." <> 0 THEN`
- codeunit/Codeunit90.txt:4222 [branch] `IF NOT DimMgt.CheckDimIDComb(PurchLine."Dimension Set ID") THEN`
- codeunit/Codeunit90.txt:4223 [data_or_transaction] `ERROR(`

### Codeunit 90 / CheckDimValuePosting
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4233 [branch] `IF PurchLine2."Line No." = 0 THEN BEGIN`
- codeunit/Codeunit90.txt:4242 [branch] `IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,PurchHeader."Dimension Set ID") THEN`
- codeunit/Codeunit90.txt:4243 [data_or_transaction] `ERROR(`
- codeunit/Codeunit90.txt:4246 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:4253 [branch] `IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,PurchLine2."Dimension Set ID") THEN`
- codeunit/Codeunit90.txt:4254 [data_or_transaction] `ERROR(`

### Codeunit 90 / CopyAprvlToTempApprvl
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4264 [data_or_transaction] `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Purchase Header");`
- codeunit/Codeunit90.txt:4265 [data_or_transaction] `ApprovalEntry.SETRANGE("Document Type",PurchHeader."Document Type");`
- codeunit/Codeunit90.txt:4266 [data_or_transaction] `ApprovalEntry.SETRANGE("Document No.",PurchHeader."No.");`
- codeunit/Codeunit90.txt:4267 [data_or_transaction, branch] `IF ApprovalEntry.FIND('-') THEN`
- codeunit/Codeunit90.txt:4268 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4272 [branch] `UNTIL ApprovalEntry.NEXT = 0;`

### Codeunit 90 / DeleteItemChargeAssgnt
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4279 [data_or_transaction] `ItemChargeAssgntPurch.SETRANGE("Document Type",PurchLine."Document Type");`
- codeunit/Codeunit90.txt:4280 [data_or_transaction] `ItemChargeAssgntPurch.SETRANGE("Document No.",PurchLine."Document No.");`
- codeunit/Codeunit90.txt:4281 [branch] `IF NOT ItemChargeAssgntPurch.ISEMPTY THEN`

### Codeunit 90 / UpdateItemChargeAssgnt
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4292 [branch] `IF FINDSET THEN`
- codeunit/Codeunit90.txt:4293 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4300 [branch] `UNTIL NEXT = 0;`

### Codeunit 90 / UpdatePurchOrderChargeAssgnt
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4312 [data_or_transaction] `TempItemChargeAssgntPurch.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit90.txt:4313 [data_or_transaction] `TempItemChargeAssgntPurch.SETRANGE("Document No.","Document No.");`
- codeunit/Codeunit90.txt:4314 [data_or_transaction] `TempItemChargeAssgntPurch.SETRANGE("Document Line No.","Line No.");`
- codeunit/Codeunit90.txt:4316 [branch] `IF TempItemChargeAssgntPurch.FINDSET THEN`
- codeunit/Codeunit90.txt:4317 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4318 [branch] `IF TempItemChargeAssgntPurch."Applies-to Doc. Type" = "Document Type" THEN BEGIN`
- codeunit/Codeunit90.txt:4328 [branch] `IF PurchLine."Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] THEN BEGIN`
- codeunit/Codeunit90.txt:4332 [data_or_transaction] `ERROR(Text014);`
- codeunit/Codeunit90.txt:4336 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:4340 [data_or_transaction] `ERROR(Text040);`
- codeunit/Codeunit90.txt:4352 [branch] `END ELSE`
- codeunit/Codeunit90.txt:4359 [branch] `UNTIL TempItemChargeAssgntPurch.NEXT = 0;`

### Codeunit 90 / UpdatePurchChargeAssgntLines
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4370 [data_or_transaction] `ItemChargeAssgntPurch.SETRANGE("Document Type",PurchOrderLine."Document Type");`
- codeunit/Codeunit90.txt:4371 [data_or_transaction] `ItemChargeAssgntPurch.SETRANGE("Document No.",PurchOrderLine."Document No.");`
- codeunit/Codeunit90.txt:4372 [data_or_transaction] `ItemChargeAssgntPurch.SETRANGE("Document Line No.",PurchOrderLine."Line No.");`
- codeunit/Codeunit90.txt:4373 [data_or_transaction] `ItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Type",ApplToDocType);`
- codeunit/Codeunit90.txt:4374 [data_or_transaction] `ItemChargeAssgntPurch.SETRANGE("Applies-to Doc. No.",ApplToDocNo);`
- codeunit/Codeunit90.txt:4375 [data_or_transaction] `ItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Line No.",ApplToDocLineNo);`
- codeunit/Codeunit90.txt:4376 [branch] `IF ItemChargeAssgntPurch.FINDFIRST THEN BEGIN`
- codeunit/Codeunit90.txt:4382 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:4383 [data_or_transaction] `ItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Type");`
- codeunit/Codeunit90.txt:4384 [data_or_transaction] `ItemChargeAssgntPurch.SETRANGE("Applies-to Doc. No.");`
- codeunit/Codeunit90.txt:4385 [data_or_transaction] `ItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Line No.");`
- codeunit/Codeunit90.txt:4388 [data_or_transaction] `TempItemChargeAssgntPurch2.SETRANGE("Document Type",TempItemChargeAssgntPurch."Document Type");`
- codeunit/Codeunit90.txt:4389 [data_or_transaction] `TempItemChargeAssgntPurch2.SETRANGE("Document No.",TempItemChargeAssgntPurch."Document No.");`
- codeunit/Codeunit90.txt:4390 [data_or_transaction] `TempItemChargeAssgntPurch2.SETRANGE("Document Line No.",TempItemChargeAssgntPurch."Document Line No.");`
- codeunit/Codeunit90.txt:4396 [branch] `IF ItemChargeAssgntPurch.FINDLAST THEN`
- codeunit/Codeunit90.txt:4399 [branch] `IF PurchOrderLine.Quantity < TotalToAssign THEN`
- codeunit/Codeunit90.txt:4400 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4405 [data_or_transaction, branch] `UNTIL (ItemChargeAssgntPurch.NEXT(-1) = 0) OR`

### Codeunit 90 / InsertAssocOrderCharge
Source: codeunit/Codeunit90.txt

### Codeunit 90 / CopyAndCheckItemCharge
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4456 [data_or_transaction] `PurchLine2.SETRANGE("Document Type",PurchHeader."Document Type");`
- codeunit/Codeunit90.txt:4457 [data_or_transaction] `PurchLine2.SETRANGE("Document No.",PurchHeader."No.");`
- codeunit/Codeunit90.txt:4458 [data_or_transaction] `PurchLine2.SETRANGE(Type,PurchLine2.Type::"Charge (Item)");`
- codeunit/Codeunit90.txt:4459 [branch] `IF PurchLine2.ISEMPTY THEN`
- codeunit/Codeunit90.txt:4463 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4465 [data_or_transaction] `ItemChargeAssgntPurch.SETRANGE("Document Type",PurchLine2."Document Type");`
- codeunit/Codeunit90.txt:4466 [data_or_transaction] `ItemChargeAssgntPurch.SETRANGE("Document No.",PurchLine2."Document No.");`
- codeunit/Codeunit90.txt:4467 [data_or_transaction] `ItemChargeAssgntPurch.SETRANGE("Document Line No.",PurchLine2."Line No.");`
- codeunit/Codeunit90.txt:4468 [data_or_transaction] `ItemChargeAssgntPurch.SETFILTER("Qty. to Assign",'<>0');`
- codeunit/Codeunit90.txt:4469 [branch] `IF ItemChargeAssgntPurch.FINDSET THEN`
- codeunit/Codeunit90.txt:4470 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4474 [branch] `UNTIL ItemChargeAssgntPurch.NEXT = 0;`
- codeunit/Codeunit90.txt:4476 [branch] `IF PurchLine2."Qty. to Invoice" <> 0 THEN BEGIN`
- codeunit/Codeunit90.txt:4477 [data_or_transaction] `PurchLine2.TESTFIELD("Job No.",'');`
- codeunit/Codeunit90.txt:4485 [data_or_transaction] `PurchLine2.TESTFIELD("Line Amount");`
- codeunit/Codeunit90.txt:4487 [branch] `IF NOT PurchHeader.Receive THEN`
- codeunit/Codeunit90.txt:4489 [branch] `IF NOT PurchHeader.Ship THEN`
- codeunit/Codeunit90.txt:4501 [data_or_transaction] `PurchLine2.CALCFIELDS("Qty. to Assign","Qty. Assigned");`
- codeunit/Codeunit90.txt:4505 [data_or_transaction] `ERROR(Text036,`
- codeunit/Codeunit90.txt:4514 [branch] `IF PurchLine2."Qty. to Assign" <> 0 THEN BEGIN`
- codeunit/Codeunit90.txt:4515 [branch] `IF PurchLine2.Quantity = PurchLine2."Quantity Invoiced" THEN BEGIN`
- codeunit/Codeunit90.txt:4516 [data_or_transaction] `TempItemChargeAssgntPurch.SETRANGE("Document Line No.",PurchLine2."Line No.");`
- codeunit/Codeunit90.txt:4517 [data_or_transaction] `TempItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Type",PurchLine2."Document Type");`
- codeunit/Codeunit90.txt:4518 [branch] `IF TempItemChargeAssgntPurch.FINDSET THEN`
- codeunit/Codeunit90.txt:4519 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4524 [branch] `IF PurchLine3.Quantity = PurchLine3."Quantity Invoiced" THEN`
- codeunit/Codeunit90.txt:4525 [data_or_transaction] `ERROR(Text038,PurchLine3.TABLECAPTION,`
- codeunit/Codeunit90.txt:4529 [branch] `UNTIL TempItemChargeAssgntPurch.NEXT = 0;`
- codeunit/Codeunit90.txt:4541 [data_or_transaction] `ERROR(Text059,PurchLine2."No.");`
- codeunit/Codeunit90.txt:4545 [data_or_transaction] `TempItemChargeAssgntPurch.SETRANGE("Document Line No.",PurchLine2."Line No.");`
- codeunit/Codeunit90.txt:4546 [branch] `IF TempItemChargeAssgntPurch.FINDSET THEN`
- codeunit/Codeunit90.txt:4547 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4552 [branch] `ELSE BEGIN`
- codeunit/Codeunit90.txt:4557 [branch] `IF ItemLedgerEntryExist(PurchLine3) THEN`
- codeunit/Codeunit90.txt:4560 [branch] `UNTIL TempItemChargeAssgntPurch.NEXT = 0;`
- codeunit/Codeunit90.txt:4562 [branch] `IF QtyNeeded > 0 THEN`
- codeunit/Codeunit90.txt:4563 [data_or_transaction] `ERROR(Text060,PurchLine2."No.");`
- codeunit/Codeunit90.txt:4565 [branch] `UNTIL PurchLine2.NEXT = 0;`
- codeunit/Codeunit90.txt:4568 [branch] `IF AssignError THEN`
- codeunit/Codeunit90.txt:4573 [branch] `ELSE BEGIN`
- codeunit/Codeunit90.txt:4575 [data_or_transaction] `PurchLine2.SETRANGE("Document Type",PurchHeader."Document Type");`
- codeunit/Codeunit90.txt:4576 [data_or_transaction] `PurchLine2.SETRANGE("Document No.",PurchHeader."No.");`
- codeunit/Codeunit90.txt:4577 [data_or_transaction] `PurchLine2.SETFILTER(Type,'%1|%2',PurchLine2.Type::Item,PurchLine2.Type::"Charge (Item)");`
- codeunit/Codeunit90.txt:4578 [branch] `IF PurchLine2.FINDSET THEN`
- codeunit/Codeunit90.txt:4579 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4580 [branch] `IF PurchHeader.Ship OR PurchHeader.Receive THEN`
- codeunit/Codeunit90.txt:4583 [branch] `ELSE`
- codeunit/Codeunit90.txt:4588 [branch] `UNTIL (PurchLine2.NEXT = 0) OR (NOT InvoiceEverything);`
- codeunit/Codeunit90.txt:4591 [branch] `IF InvoiceEverything AND AssignError THEN`
- codeunit/Codeunit90.txt:4592 [data_or_transaction] `ERROR(Text037);`

### Codeunit 90 / ClearItemChargeAssgntFilter
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4597 [data_or_transaction] `TempItemChargeAssgntPurch.SETRANGE("Document Line No.");`
- codeunit/Codeunit90.txt:4598 [data_or_transaction] `TempItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Type");`
- codeunit/Codeunit90.txt:4599 [data_or_transaction] `TempItemChargeAssgntPurch.SETRANGE("Applies-to Doc. No.");`
- codeunit/Codeunit90.txt:4600 [data_or_transaction] `TempItemChargeAssgntPurch.SETRANGE("Applies-to Doc. Line No.");`

### Codeunit 90 / GetItemChargeLine
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4612 [branch] `IF NOT PurchHeader.Receive THEN`
- codeunit/Codeunit90.txt:4614 [branch] `IF NOT PurchHeader.Ship THEN`

### Codeunit 90 / OnlyAssgntPosting
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4637 [data_or_transaction] `PurchLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit90.txt:4638 [data_or_transaction] `PurchLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit90.txt:4639 [data_or_transaction] `PurchLine.SETRANGE(Type,PurchLine.Type::"Charge (Item)");`
- codeunit/Codeunit90.txt:4640 [branch] `IF PurchLine.FINDSET THEN`
- codeunit/Codeunit90.txt:4641 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4642 [data_or_transaction] `PurchLine.CALCFIELDS("Qty. Assigned");`
- codeunit/Codeunit90.txt:4643 [branch] `IF PurchLine."Quantity Invoiced" > PurchLine."Qty. Assigned" THEN`
- codeunit/Codeunit90.txt:4645 [branch] `UNTIL PurchLine.NEXT = 0;`
- codeunit/Codeunit90.txt:4647 [branch] `IF QtyLeftToAssign THEN`
- codeunit/Codeunit90.txt:4651 [data_or_transaction] `TempItemChargeAssgntPurch.SETFILTER("Applies-to Doc. Type",'<>%1',"Document Type");`
- codeunit/Codeunit90.txt:4652 [data_or_transaction] `PurchLine.SETRANGE(Type);`
- codeunit/Codeunit90.txt:4653 [data_or_transaction] `PurchLine.SETRANGE("Quantity Invoiced");`
- codeunit/Codeunit90.txt:4654 [data_or_transaction] `PurchLine.SETFILTER("Qty. to Assign",'<>0');`
- codeunit/Codeunit90.txt:4655 [branch] `IF PurchLine.FINDSET THEN`
- codeunit/Codeunit90.txt:4656 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4657 [data_or_transaction] `TempItemChargeAssgntPurch.SETRANGE("Document Line No.",PurchLine."Line No.");`
- codeunit/Codeunit90.txt:4658 [branch] `IF TempItemChargeAssgntPurch.FINDFIRST THEN`
- codeunit/Codeunit90.txt:4660 [branch] `UNTIL (PurchLine.NEXT = 0) OR ItemChargeAssgntOnly`
- codeunit/Codeunit90.txt:4661 [branch] `ELSE`

### Codeunit 90 / CalcQtyToInvoice
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4669 [branch] `IF ABS(QtyToHandle) > ABS(QtyToInvoice) THEN`

### Codeunit 90 / GetGLSetup
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4677 [branch] `IF NOT GLSetupRead THEN`

### Codeunit 90 / CheckWarehouse
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4689 [branch] `IF PurchLine2."Prod. Order No." <> '' THEN`
- codeunit/Codeunit90.txt:4691 [data_or_transaction] `PurchLine2.SETRANGE(Type,PurchLine2.Type::Item);`
- codeunit/Codeunit90.txt:4692 [data_or_transaction] `PurchLine2.SETRANGE("Drop Shipment",FALSE);`
- codeunit/Codeunit90.txt:4693 [branch] `IF PurchLine2.FINDSET THEN`
- codeunit/Codeunit90.txt:4694 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4696 [branch] `CASE PurchLine2."Document Type" OF`
- codeunit/Codeunit90.txt:4703 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit90.txt:4705 [branch] `ELSE`
- codeunit/Codeunit90.txt:4722 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit90.txt:4724 [branch] `ELSE`
- codeunit/Codeunit90.txt:4736 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit90.txt:4737 [data_or_transaction] `Location.TESTFIELD("Adjustment Bin Code");`
- codeunit/Codeunit90.txt:4739 [branch] `IF ShowError THEN`
- codeunit/Codeunit90.txt:4740 [data_or_transaction] `ERROR(`
- codeunit/Codeunit90.txt:4748 [branch] `UNTIL PurchLine2.NEXT = 0;`

### Codeunit 90 / CreateWhseJnlLine
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4764 [branch] `CASE "Document Type" OF`

### Codeunit 90 / WhseHandlingRequired
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4789 [branch] `IF PurchLine."Location Code" = '' THEN BEGIN`
- codeunit/Codeunit90.txt:4791 [branch] `IF PurchLine."Document Type" = PurchLine."Document Type"::"Return Order" THEN`
- codeunit/Codeunit90.txt:4798 [branch] `IF PurchLine."Document Type" = PurchLine."Document Type"::"Return Order" THEN`

### Codeunit 90 / GetLocation
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4809 [branch] `IF LocationCode = '' THEN`
- codeunit/Codeunit90.txt:4811 [branch] `ELSE`
- codeunit/Codeunit90.txt:4812 [branch] `IF Location.Code <> LocationCode THEN`

### Codeunit 90 / InsertRcptEntryRelation
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4821 [branch] `IF TempTrackingSpecificationInv.FINDSET THEN BEGIN`
- codeunit/Codeunit90.txt:4822 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4824 [branch] `IF TempHandlingSpecification.INSERT THEN;`
- codeunit/Codeunit90.txt:4825 [branch] `UNTIL TempTrackingSpecificationInv.NEXT = 0;`
- codeunit/Codeunit90.txt:4830 [branch] `IF TempHandlingSpecification.FINDSET THEN BEGIN`
- codeunit/Codeunit90.txt:4831 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4838 [branch] `UNTIL TempHandlingSpecification.NEXT = 0;`

### Codeunit 90 / InsertReturnEntryRelation
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4850 [branch] `IF TempTrackingSpecificationInv.FINDSET THEN BEGIN`
- codeunit/Codeunit90.txt:4851 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4853 [branch] `IF TempHandlingSpecification.INSERT THEN;`
- codeunit/Codeunit90.txt:4854 [branch] `UNTIL TempTrackingSpecificationInv.NEXT = 0;`
- codeunit/Codeunit90.txt:4859 [branch] `IF TempHandlingSpecification.FINDSET THEN BEGIN`
- codeunit/Codeunit90.txt:4860 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4867 [branch] `UNTIL TempHandlingSpecification.NEXT = 0;`

### Codeunit 90 / CheckTrackingSpecification
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4904 [data_or_transaction] `PurchLineToCheck.SETRANGE(Type,PurchLineToCheck.Type::Item);`
- codeunit/Codeunit90.txt:4905 [branch] `IF PurchHeader.Receive THEN BEGIN`
- codeunit/Codeunit90.txt:4906 [data_or_transaction] `PurchLineToCheck.SETFILTER("Quantity Received",'<>%1',0);`
- codeunit/Codeunit90.txt:4908 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:4909 [data_or_transaction] `PurchLineToCheck.SETFILTER("Return Qty. Shipped",'<>%1',0);`
- codeunit/Codeunit90.txt:4913 [branch] `IF PurchLineToCheck.FINDSET THEN BEGIN`
- codeunit/Codeunit90.txt:4917 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4920 [branch] `IF Item."Item Tracking Code" <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:4931 [branch] `IF CheckPurchLine THEN`
- codeunit/Codeunit90.txt:4933 [branch] `END ELSE`
- codeunit/Codeunit90.txt:4938 [branch] `IF CheckPurchLine THEN BEGIN`
- codeunit/Codeunit90.txt:4941 [branch] `IF PurchHeader.Receive THEN`
- codeunit/Codeunit90.txt:4943 [branch] `ELSE`
- codeunit/Codeunit90.txt:4945 [branch] `IF TrackingQtyToHandle <> PurchLineQtyToHandle THEN`
- codeunit/Codeunit90.txt:4946 [data_or_transaction] `ERROR(STRSUBSTNO(Text046,ErrorFieldCaption));`
- codeunit/Codeunit90.txt:4948 [branch] `UNTIL PurchLineToCheck.NEXT = 0;`

### Codeunit 90 / GetTrackingQuantities
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:4960 [data_or_transaction] `SETRANGE("Source Type",DATABASE::"Purchase Line");`
- codeunit/Codeunit90.txt:4961 [data_or_transaction] `SETRANGE("Source Subtype",PurchLine."Document Type");`
- codeunit/Codeunit90.txt:4962 [data_or_transaction] `SETRANGE("Source ID",PurchLine."Document No.");`
- codeunit/Codeunit90.txt:4963 [data_or_transaction] `SETRANGE("Source Batch Name",'');`
- codeunit/Codeunit90.txt:4964 [data_or_transaction] `SETRANGE("Source Prod. Order Line",0);`
- codeunit/Codeunit90.txt:4965 [data_or_transaction] `SETRANGE("Source Ref. No.",PurchLine."Line No.");`
- codeunit/Codeunit90.txt:4971 [data_or_transaction] `SETRANGE("Source ID",PurchLine."Document No.");`
- codeunit/Codeunit90.txt:4972 [data_or_transaction] `SETRANGE("Source Ref. No.",PurchLine."Line No.");`
- codeunit/Codeunit90.txt:4973 [data_or_transaction] `SETRANGE("Source Type",DATABASE::"Purchase Line");`
- codeunit/Codeunit90.txt:4974 [data_or_transaction] `SETRANGE("Source Subtype",PurchLine."Document Type");`
- codeunit/Codeunit90.txt:4975 [data_or_transaction] `SETRANGE("Source Batch Name",'');`
- codeunit/Codeunit90.txt:4976 [data_or_transaction] `SETRANGE("Source Prod. Order Line",0);`
- codeunit/Codeunit90.txt:4979 [branch] `CASE FunctionType OF`
- codeunit/Codeunit90.txt:4982 [data_or_transaction] `TrackingSpecification.SETRANGE(Correction,FALSE);`
- codeunit/Codeunit90.txt:4983 [branch] `IF NOT TrackingSpecification.ISEMPTY THEN`
- codeunit/Codeunit90.txt:4985 [data_or_transaction] `ReservEntry.SETFILTER("Serial No.",'<>%1','');`
- codeunit/Codeunit90.txt:4986 [branch] `IF NOT ReservEntry.ISEMPTY THEN`
- codeunit/Codeunit90.txt:4988 [data_or_transaction] `ReservEntry.SETRANGE("Serial No.");`
- codeunit/Codeunit90.txt:4989 [data_or_transaction] `ReservEntry.SETFILTER("Lot No.",'<>%1','');`
- codeunit/Codeunit90.txt:4990 [branch] `IF NOT ReservEntry.ISEMPTY THEN`
- codeunit/Codeunit90.txt:4995 [branch] `IF ReservEntry.FINDSET THEN`
- codeunit/Codeunit90.txt:4996 [branch] `REPEAT`
- codeunit/Codeunit90.txt:4997 [branch] `IF (ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '') THEN`
- codeunit/Codeunit90.txt:4999 [branch] `UNTIL ReservEntry.NEXT = 0;`

### Codeunit 90 / SaveInvoiceSpecification
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5007 [branch] `IF TempInvoicingSpecification.FINDSET THEN BEGIN`
- codeunit/Codeunit90.txt:5008 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5012 [branch] `IF NOT TempTrackingSpecification.INSERT THEN BEGIN`
- codeunit/Codeunit90.txt:5015 [branch] `IF TempInvoicingSpecification."Qty. to Invoice (Base)" = TempInvoicingSpecification."Quantity Invoiced (Base)" THEN`
- codeunit/Codeunit90.txt:5017 [branch] `ELSE`
- codeunit/Codeunit90.txt:5022 [branch] `UNTIL TempInvoicingSpecification.NEXT = 0;`

### Codeunit 90 / InsertTrackingSpecification
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5032 [branch] `IF TempTrackingSpecification.FINDSET THEN BEGIN`
- codeunit/Codeunit90.txt:5033 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5039 [branch] `IF TempTrackingSpecification."Buffer Status" = TempTrackingSpecification."Buffer Status"::MODIFY THEN`
- codeunit/Codeunit90.txt:5041 [branch] `ELSE`
- codeunit/Codeunit90.txt:5043 [branch] `UNTIL TempTrackingSpecification.NEXT = 0;`

### Codeunit 90 / CalcBaseQty
Source: codeunit/Codeunit90.txt

### Codeunit 90 / InsertValueEntryRelation
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5064 [branch] `IF TempValueEntryRelation.FINDSET THEN BEGIN`
- codeunit/Codeunit90.txt:5065 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5068 [branch] `UNTIL TempValueEntryRelation.NEXT = 0;`

### Codeunit 90 / PostItemCharge
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5087 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit90.txt:5090 [branch] `IF PurchLineToPost."Currency Code" <> '' THEN`
- codeunit/Codeunit90.txt:5093 [branch] `ELSE`
- codeunit/Codeunit90.txt:5098 [branch] `IF PurchHeader."Currency Code" <> '' THEN`
- codeunit/Codeunit90.txt:5104 [branch] `IF PurchHeader."Currency Code" <> '' THEN`
- codeunit/Codeunit90.txt:5124 [state_assignment] `PurchLine.Quantity := PurchLine.Quantity - QtyToAssign;`

### Codeunit 90 / SaveTempWhseSplitSpec
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5137 [branch] `IF TempHandlingSpecification.FINDSET THEN`
- codeunit/Codeunit90.txt:5138 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5145 [branch] `UNTIL TempHandlingSpecification.NEXT = 0;`

### Codeunit 90 / TransferReservToItemJnlLine
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5155 [branch] `IF QtyToBeShippedBase = 0 THEN`
- codeunit/Codeunit90.txt:5158 [branch] `IF NOT ApplySpecificItemTracking THEN`
- codeunit/Codeunit90.txt:5161 [branch] `ELSE BEGIN`
- codeunit/Codeunit90.txt:5163 [data_or_transaction] `TempTrackingSpecification.SETRANGE("Source Type",DATABASE::"Purchase Line");`
- codeunit/Codeunit90.txt:5164 [data_or_transaction] `TempTrackingSpecification.SETRANGE("Source Subtype",PurchLine."Document Type");`
- codeunit/Codeunit90.txt:5165 [data_or_transaction] `TempTrackingSpecification.SETRANGE("Source ID",PurchLine."Document No.");`
- codeunit/Codeunit90.txt:5166 [data_or_transaction] `TempTrackingSpecification.SETRANGE("Source Batch Name",'');`
- codeunit/Codeunit90.txt:5167 [data_or_transaction] `TempTrackingSpecification.SETRANGE("Source Prod. Order Line",0);`
- codeunit/Codeunit90.txt:5168 [data_or_transaction] `TempTrackingSpecification.SETRANGE("Source Ref. No.",PurchLine."Line No.");`
- codeunit/Codeunit90.txt:5169 [branch] `IF TempTrackingSpecification.ISEMPTY THEN`
- codeunit/Codeunit90.txt:5172 [branch] `ELSE BEGIN`
- codeunit/Codeunit90.txt:5176 [branch] `IF TempTrackingSpecification."Quantity (Base)" / QtyToBeShippedBase < 0 THEN`
- codeunit/Codeunit90.txt:5177 [data_or_transaction] `ERROR(Text043);`
- codeunit/Codeunit90.txt:5178 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5185 [branch] `IF RemainingQuantity <> 0 THEN`
- codeunit/Codeunit90.txt:5186 [data_or_transaction] `ERROR(Text044);`
- codeunit/Codeunit90.txt:5187 [branch] `UNTIL TempTrackingSpecification.NEXT = 0;`

### Codeunit 90 / SetWhseRcptHeader
Source: codeunit/Codeunit90.txt

### Codeunit 90 / SetWhseShptHeader
Source: codeunit/Codeunit90.txt

### Codeunit 90 / CopySalesCommentLines
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5214 [data_or_transaction] `SalesCommentLine.SETRANGE("Document Type",FromDocumentType);`
- codeunit/Codeunit90.txt:5215 [data_or_transaction] `SalesCommentLine.SETRANGE("No.",FromNumber);`
- codeunit/Codeunit90.txt:5216 [branch] `IF SalesCommentLine.FINDSET THEN`
- codeunit/Codeunit90.txt:5217 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5222 [branch] `UNTIL SalesCommentLine.NEXT = 0;`

### Codeunit 90 / GetNextPurchline
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5227 [branch] `IF NOT PurchaseLinesProcessed THEN`
- codeunit/Codeunit90.txt:5228 [branch] `IF PurchLine.NEXT = 1 THEN`
- codeunit/Codeunit90.txt:5231 [data_or_transaction, branch] `IF TempPrepmtPurchLine.FIND('-') THEN BEGIN`

### Codeunit 90 / CreatePrepmtLines
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5254 [data_or_transaction] `SETRANGE("Document Type",PurchHeader."Document Type");`
- codeunit/Codeunit90.txt:5255 [data_or_transaction] `SETRANGE("Document No.",PurchHeader."No.");`
- codeunit/Codeunit90.txt:5256 [data_or_transaction, branch] `IF NOT FIND('+') THEN`
- codeunit/Codeunit90.txt:5259 [data_or_transaction] `SETFILTER(Quantity,'>0');`
- codeunit/Codeunit90.txt:5260 [data_or_transaction] `SETFILTER("Qty. to Invoice",'>0');`
- codeunit/Codeunit90.txt:5261 [data_or_transaction, branch] `IF FIND('-') THEN`
- codeunit/Codeunit90.txt:5262 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5263 [branch] `IF CompleteFunctionality THEN BEGIN`
- codeunit/Codeunit90.txt:5264 [branch] `IF PurchHeader."Document Type" <> PurchHeader."Document Type"::Invoice THEN BEGIN`
- codeunit/Codeunit90.txt:5265 [branch] `IF NOT PurchHeader.Receive AND ("Qty. to Invoice" = Quantity - "Quantity Invoiced") THEN`
- codeunit/Codeunit90.txt:5266 [branch] `IF "Qty. Rcd. Not Invoiced" < "Qty. to Invoice" THEN`
- codeunit/Codeunit90.txt:5267 [data_or_transaction] `VALIDATE("Qty. to Invoice","Qty. Rcd. Not Invoiced");`
- codeunit/Codeunit90.txt:5270 [branch] `IF "Prepayment %" <> 100 THEN`
- codeunit/Codeunit90.txt:5271 [branch] `CASE TRUE OF`
- codeunit/Codeunit90.txt:5295 [branch] `END ELSE`
- codeunit/Codeunit90.txt:5296 [branch] `IF NOT PrePmtTestRun THEN BEGIN`
- codeunit/Codeunit90.txt:5302 [branch] `IF "Prepmt Amt to Deduct" <> 0 THEN BEGIN`
- codeunit/Codeunit90.txt:5307 [data_or_transaction] `GenPostingSetup.TESTFIELD("Purch. Prepayments Account");`
- codeunit/Codeunit90.txt:5311 [branch] `IF PurchHeader."Compress Prepayment" THEN BEGIN`
- codeunit/Codeunit90.txt:5312 [data_or_transaction] `TempPrepmtPurchLine.SETRANGE("No.",GLAcc."No.");`
- codeunit/Codeunit90.txt:5313 [data_or_transaction] `TempPrepmtPurchLine.SETRANGE("Job No.","Job No.");`
- codeunit/Codeunit90.txt:5314 [data_or_transaction] `TempPrepmtPurchLine.SETRANGE("Dimension Set ID","Dimension Set ID");`
- codeunit/Codeunit90.txt:5317 [branch] `IF TempLineFound THEN BEGIN`
- codeunit/Codeunit90.txt:5322 [data_or_transaction] `TempPrepmtPurchLine.VALIDATE(`
- codeunit/Codeunit90.txt:5324 [data_or_transaction] `TempPrepmtPurchLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");`
- codeunit/Codeunit90.txt:5326 [branch] `IF "Prepayment %" < TempPrepmtPurchLine."Prepayment %" THEN`
- codeunit/Codeunit90.txt:5329 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:5335 [branch] `IF CompleteFunctionality THEN`
- codeunit/Codeunit90.txt:5336 [data_or_transaction] `TempPrepmtPurchLine.VALIDATE(Type,TempPrepmtPurchLine.Type::"G/L Account")`
- codeunit/Codeunit90.txt:5337 [branch] `ELSE`
- codeunit/Codeunit90.txt:5339 [data_or_transaction] `TempPrepmtPurchLine.VALIDATE("No.",GenPostingSetup."Purch. Prepayments Account");`
- codeunit/Codeunit90.txt:5340 [data_or_transaction] `TempPrepmtPurchLine.VALIDATE(Quantity,-1);`
- codeunit/Codeunit90.txt:5344 [data_or_transaction] `TempPrepmtPurchLine.VALIDATE("Direct Unit Cost","Prepmt Amt to Deduct");`
- codeunit/Codeunit90.txt:5345 [data_or_transaction] `TempPrepmtPurchLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");`
- codeunit/Codeunit90.txt:5362 [data_or_transaction, branch] `IF TempExtTextLine.FIND('-') THEN`
- codeunit/Codeunit90.txt:5363 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5371 [branch] `UNTIL TempExtTextLine.NEXT = 0;`
- codeunit/Codeunit90.txt:5374 [branch] `UNTIL NEXT = 0`

### Codeunit 90 / InsertedPrepmtVATBaseToDeduct
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5384 [branch] `IF PurchHeader."Prices Including VAT" THEN`
- codeunit/Codeunit90.txt:5392 [branch] `ELSE`
- codeunit/Codeunit90.txt:5397 [branch] `IF "Document Type" = "Document Type"::Order THEN`
- codeunit/Codeunit90.txt:5399 [branch] `ELSE`

### Codeunit 90 / DividePrepmtAmountLCY
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5416 [data_or_transaction] `SETFILTER(Type,'<>%1',Type::" ");`
- codeunit/Codeunit90.txt:5417 [branch] `IF FINDSET THEN`
- codeunit/Codeunit90.txt:5418 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5419 [branch] `IF PurchHeader."Currency Code" <> '' THEN`
- codeunit/Codeunit90.txt:5428 [branch] `ELSE`
- codeunit/Codeunit90.txt:5432 [branch] `UNTIL NEXT = 0;`

### Codeunit 90 / UpdatePrepmtAmountInvBuf
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5442 [data_or_transaction] `SETRANGE("Attached to Line No.",PrepmtSalesLineNo);`
- codeunit/Codeunit90.txt:5443 [data_or_transaction, branch] `IF FINDSET(TRUE) THEN`
- codeunit/Codeunit90.txt:5444 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5448 [branch] `UNTIL NEXT = 0;`

### Codeunit 90 / AdjustPrepmtAmountLCY
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5464 [branch] `IF PrepmtPurchLine."Prepayment Line" THEN BEGIN`
- codeunit/Codeunit90.txt:5470 [data_or_transaction] `SETRANGE("Attached to Line No.",PrepmtPurchLine."Line No.");`
- codeunit/Codeunit90.txt:5471 [data_or_transaction, branch] `IF FINDSET(TRUE) THEN BEGIN`
- codeunit/Codeunit90.txt:5473 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5476 [branch] `IF "Document Type" = "Document Type"::Invoice THEN BEGIN`
- codeunit/Codeunit90.txt:5481 [branch] `IF PurchLine."Qty. to Invoice" <> "Qty. to Invoice" THEN`
- codeunit/Codeunit90.txt:5489 [branch] `IF ("Prepayment %" <> 100) OR IsFinalInvoice THEN`
- codeunit/Codeunit90.txt:5493 [branch] `IF PurchHeader."Prices Including VAT" THEN`
- codeunit/Codeunit90.txt:5494 [branch] `IF (("Prepayment %" <> 100) OR IsFinalInvoice) AND (DeductionFactor = 1) THEN BEGIN`
- codeunit/Codeunit90.txt:5499 [branch] `IF "VAT Calculation Type" <> "VAT Calculation Type"::"Full VAT" THEN`
- codeunit/Codeunit90.txt:5503 [branch] `UNTIL NEXT = 0;`

### Codeunit 90 / CalcPrepmtAmtToDeduct
Source: codeunit/Codeunit90.txt

### Codeunit 90 / GetQtyToInvoice
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5528 [branch] `IF PurchHeader.Receive THEN`
- codeunit/Codeunit90.txt:5530 [branch] `IF "Qty. to Invoice" > AllowedQtyToInvoice THEN`

### Codeunit 90 / GetLineDataFromOrder
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5545 [state_assignment] `Quantity := PurchOrderLine.Quantity;`

### Codeunit 90 / CalcPrepmtRoundingAmounts
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5559 [branch] `IF "VAT Calculation Type" <> "VAT Calculation Type"::"Full VAT" THEN BEGIN`

### Codeunit 90 / UpdatePrepmtPurchLineWithRounding
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5578 [branch] `IF ABS(TotalRoundingAmount[1]) <= GLSetup."Amount Rounding Precision" THEN BEGIN`
- codeunit/Codeunit90.txt:5579 [branch] `IF "Prepayment %" = 100 THEN`
- codeunit/Codeunit90.txt:5586 [branch] `IF (PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0) THEN BEGIN`
- codeunit/Codeunit90.txt:5597 [branch] `IF ("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0) THEN`
- codeunit/Codeunit90.txt:5602 [branch] `IF (PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0) THEN BEGIN`
- codeunit/Codeunit90.txt:5615 [branch] `IF "Currency Code" = '' THEN`

### Codeunit 90 / CalcRoundedAmount
Source: codeunit/Codeunit90.txt

### Codeunit 90 / GetPurchOrderLine
Source: codeunit/Codeunit90.txt

### Codeunit 90 / DecrementPrepmtAmtInvLCY
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5644 [branch] `IF TempPrepmtDeductLCYPurchLine.FIND THEN BEGIN`

### Codeunit 90 / AdjustFinalInvWith100PctPrepmt
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5656 [data_or_transaction] `SETRANGE("Prepayment %",100);`
- codeunit/Codeunit90.txt:5657 [data_or_transaction, branch] `IF FINDSET(TRUE) THEN`
- codeunit/Codeunit90.txt:5658 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5659 [branch] `IF IsFinalInvoice THEN BEGIN`
- codeunit/Codeunit90.txt:5661 [branch] `IF "Document Type" = "Document Type"::Order THEN`
- codeunit/Codeunit90.txt:5663 [branch] `IF DiffToLineDiscAmt <> 0 THEN BEGIN`
- codeunit/Codeunit90.txt:5672 [branch] `UNTIL NEXT = 0;`

### Codeunit 90 / GetPrepmtDiffToLineAmount
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5680 [branch] `IF PurchLine."Prepayment %" = 100 THEN`
- codeunit/Codeunit90.txt:5681 [branch] `IF GET(PurchLine."Document Type",PurchLine."Document No.",PurchLine."Line No.") THEN`

### Codeunit 90 / MergePurchLines
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5689 [data_or_transaction] `SETRANGE("Document Type",PurchHeader."Document Type");`
- codeunit/Codeunit90.txt:5690 [data_or_transaction] `SETRANGE("Document No.",PurchHeader."No.");`
- codeunit/Codeunit90.txt:5691 [data_or_transaction, branch] `IF FIND('-') THEN`
- codeunit/Codeunit90.txt:5692 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5695 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit90.txt:5698 [data_or_transaction] `SETRANGE("Document Type",PurchHeader."Document Type");`
- codeunit/Codeunit90.txt:5699 [data_or_transaction] `SETRANGE("Document No.",PurchHeader."No.");`
- codeunit/Codeunit90.txt:5700 [data_or_transaction, branch] `IF FIND('-') THEN`
- codeunit/Codeunit90.txt:5701 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5704 [branch] `UNTIL NEXT = 0;`

### Codeunit 90 / InsertICGenJnlLine
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5715 [data_or_transaction] `PurchHeader.TESTFIELD("Buy-from IC Partner Code",'');`
- codeunit/Codeunit90.txt:5716 [data_or_transaction] `PurchHeader.TESTFIELD("Pay-to IC Partner Code",'');`
- codeunit/Codeunit90.txt:5717 [data_or_transaction] `PurchLine.TESTFIELD("IC Partner Ref. Type",PurchLine."IC Partner Ref. Type"::"G/L Account");`
- codeunit/Codeunit90.txt:5722 [data_or_transaction] `TempICGenJnlLine.VALIDATE("Posting Date",PurchHeader."Posting Date");`
- codeunit/Codeunit90.txt:5729 [data_or_transaction] `TempICGenJnlLine.VALIDATE("Account Type",TempICGenJnlLine."Account Type"::"IC Partner");`
- codeunit/Codeunit90.txt:5730 [data_or_transaction] `TempICGenJnlLine.VALIDATE("Account No.",PurchLine."IC Partner Code");`
- codeunit/Codeunit90.txt:5740 [data_or_transaction] `TempICGenJnlLine.VALIDATE("Bal. Account Type",TempICGenJnlLine."Bal. Account Type"::"G/L Account");`
- codeunit/Codeunit90.txt:5741 [data_or_transaction] `TempICGenJnlLine.VALIDATE("Bal. Account No.",PurchLine."No.");`
- codeunit/Codeunit90.txt:5745 [data_or_transaction] `Cust.SETRANGE("IC Partner Code",PurchLine."IC Partner Code");`
- codeunit/Codeunit90.txt:5746 [branch] `IF Cust.FINDFIRST THEN BEGIN`
- codeunit/Codeunit90.txt:5747 [data_or_transaction] `TempICGenJnlLine.VALIDATE("Bal. Gen. Bus. Posting Group",Cust."Gen. Bus. Posting Group");`
- codeunit/Codeunit90.txt:5748 [data_or_transaction] `TempICGenJnlLine.VALIDATE("Bal. VAT Bus. Posting Group",Cust."VAT Bus. Posting Group");`
- codeunit/Codeunit90.txt:5750 [data_or_transaction] `TempICGenJnlLine.VALIDATE("Bal. VAT Prod. Posting Group",PurchLine."VAT Prod. Posting Group");`
- codeunit/Codeunit90.txt:5755 [branch] `IF ICPartner."Cost Distribution in LCY" AND (PurchLine."Currency Code" <> '') THEN BEGIN`
- codeunit/Codeunit90.txt:5767 [branch] `ELSE`
- codeunit/Codeunit90.txt:5773 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:5781 [branch] `ELSE`
- codeunit/Codeunit90.txt:5784 [branch] `IF TempICGenJnlLine."Bal. VAT %" <> 0 THEN`
- codeunit/Codeunit90.txt:5787 [data_or_transaction] `TempICGenJnlLine.VALIDATE(Amount);`

### Codeunit 90 / PostICGenJnl
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5796 [data_or_transaction, branch] `IF TempICGenJnlLine.FIND('-') THEN`
- codeunit/Codeunit90.txt:5797 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5800 [branch] `IF TempICGenJnlLine.Amount <> 0 THEN`
- codeunit/Codeunit90.txt:5802 [branch] `UNTIL TempICGenJnlLine.NEXT = 0;`

### Codeunit 90 / TestGetRcptPPmtAmtToDeduct
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5813 [data_or_transaction] `PurchLine2.SETRANGE("Document Type",PurchHeader."Document Type");`
- codeunit/Codeunit90.txt:5814 [data_or_transaction] `PurchLine2.SETRANGE("Document No.",PurchHeader."No.");`
- codeunit/Codeunit90.txt:5815 [data_or_transaction] `PurchLine2.SETFILTER(Quantity,'>0');`
- codeunit/Codeunit90.txt:5816 [data_or_transaction] `PurchLine2.SETFILTER("Qty. to Invoice",'>0');`
- codeunit/Codeunit90.txt:5817 [data_or_transaction] `PurchLine2.SETFILTER("Receipt No.",'<>%1','');`
- codeunit/Codeunit90.txt:5818 [data_or_transaction] `PurchLine2.SETFILTER("Prepmt Amt to Deduct",'<>0');`
- codeunit/Codeunit90.txt:5819 [branch] `IF PurchLine2.ISEMPTY THEN`
- codeunit/Codeunit90.txt:5821 [data_or_transaction] `PurchLine2.SETRANGE("Prepmt Amt to Deduct");`
- codeunit/Codeunit90.txt:5823 [branch] `IF PurchLine2.FINDSET THEN`
- codeunit/Codeunit90.txt:5824 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5825 [branch] `IF PurchRcptLine.GET(PurchLine2."Receipt No.",PurchLine2."Receipt Line No.") THEN BEGIN`
- codeunit/Codeunit90.txt:5829 [branch] `IF TempPurchRcptLine.INSERT THEN;`
- codeunit/Codeunit90.txt:5844 [branch] `UNTIL PurchLine2.NEXT = 0;`
- codeunit/Codeunit90.txt:5846 [branch] `IF TempPurchLine3.FINDSET THEN`
- codeunit/Codeunit90.txt:5847 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5848 [branch] `IF TempPurchRcptLine.GET(TempPurchLine3."Receipt No.",TempPurchLine3."Receipt Line No.") THEN BEGIN`
- codeunit/Codeunit90.txt:5849 [branch] `IF PurchLine2.GET(TempPurchLine3."Document Type"::Order,TempPurchRcptLine."Order No.",TempPurchRcptLine."Order Line No.") THEN`
- codeunit/Codeunit90.txt:5855 [branch] `IF TempTotalPurchLine."Prepmt Amt to Deduct" > MaxAmtToDeduct THEN`
- codeunit/Codeunit90.txt:5856 [data_or_transaction] `ERROR(STRSUBSTNO(Text050,PurchLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));`
- codeunit/Codeunit90.txt:5861 [data_or_transaction] `ERROR(STRSUBSTNO(Text051,PurchLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));`
- codeunit/Codeunit90.txt:5864 [branch] `UNTIL TempPurchLine3.NEXT = 0;`

### Codeunit 90 / AdjustInvLineWith100PctPrepmt
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5872 [branch] `IF PurchInvoiceLine."Prepayment %" = 100 THEN BEGIN`
- codeunit/Codeunit90.txt:5875 [branch] `IF TempTotalPurchLine."Qty. to Invoice" = PurchOrderLine.Quantity - PurchOrderLine."Quantity Invoiced" THEN BEGIN`
- codeunit/Codeunit90.txt:5878 [branch] `IF DiffAmtToDeduct <> 0 THEN BEGIN`

### Codeunit 90 / ArchiveUnpostedOrder
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5893 [branch] `IF NOT PurchSetup."Archive Quotes and Orders" THEN`
- codeunit/Codeunit90.txt:5895 [branch] `IF NOT (PurchHeader."Document Type" IN [PurchHeader."Document Type"::Order,PurchHeader."Document Type"::"Return Order"]) THEN`
- codeunit/Codeunit90.txt:5898 [data_or_transaction] `PurchLine.SETRANGE("Document Type",PurchHeader."Document Type");`
- codeunit/Codeunit90.txt:5899 [data_or_transaction] `PurchLine.SETRANGE("Document No.",PurchHeader."No.");`
- codeunit/Codeunit90.txt:5900 [data_or_transaction] `PurchLine.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit90.txt:5901 [branch] `IF PurchHeader."Document Type" = PurchHeader."Document Type"::Order THEN`
- codeunit/Codeunit90.txt:5902 [data_or_transaction] `PurchLine.SETFILTER("Qty. to Receive",'<>0')`
- codeunit/Codeunit90.txt:5903 [branch] `ELSE`
- codeunit/Codeunit90.txt:5904 [data_or_transaction] `PurchLine.SETFILTER("Return Qty. to Ship",'<>0');`
- codeunit/Codeunit90.txt:5905 [branch] `IF NOT PurchLine.ISEMPTY THEN BEGIN`
- codeunit/Codeunit90.txt:5907 [data_or_transaction] `COMMIT;`

### Codeunit 90 / PostItemJrnlLineJobConsumption
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5916 [branch] `IF "Job No." <> '' THEN BEGIN`
- codeunit/Codeunit90.txt:5920 [branch] `IF PurchHeader.Invoice THEN BEGIN`
- codeunit/Codeunit90.txt:5922 [data_or_transaction] `ItemLedgEntry.SETRANGE("Document No.",ReturnShptLine."Document No.");`
- codeunit/Codeunit90.txt:5923 [data_or_transaction] `ItemLedgEntry.SETRANGE("Item No.",ReturnShptLine."No.");`
- codeunit/Codeunit90.txt:5924 [data_or_transaction] `ItemLedgEntry.SETRANGE("Entry Type",ItemLedgEntry."Entry Type"::"Negative Adjmt.");`
- codeunit/Codeunit90.txt:5925 [data_or_transaction] `ItemLedgEntry.SETRANGE("Completely Invoiced",FALSE);`
- codeunit/Codeunit90.txt:5926 [branch] `IF ItemLedgEntry.FINDFIRST THEN`
- codeunit/Codeunit90.txt:5931 [branch] `IF "Quantity Received" <> 0 THEN`
- codeunit/Codeunit90.txt:5934 [branch] `IF QtyToBeReceived <> 0 THEN BEGIN`
- codeunit/Codeunit90.txt:5937 [data_or_transaction, branch] `IF ReservationEntry3.FIND('-') THEN BEGIN`
- codeunit/Codeunit90.txt:5938 [data_or_transaction, branch] `IF ReservationEntry2.FIND('+') THEN`
- codeunit/Codeunit90.txt:5940 [branch] `ELSE`
- codeunit/Codeunit90.txt:5942 [branch] `REPEAT`
- codeunit/Codeunit90.txt:5945 [branch] `IF ReservationEntry2.Positive THEN`
- codeunit/Codeunit90.txt:5947 [branch] `ELSE`
- codeunit/Codeunit90.txt:5952 [state_assignment] `ReservationEntry2.Quantity := ReservationEntry2.Quantity * -1;`
- codeunit/Codeunit90.txt:5957 [branch] `UNTIL ReservationEntry3.NEXT = 0;`
- codeunit/Codeunit90.txt:5958 [branch] `IF QtyToBeReceivedBase <> 0 THEN`
- codeunit/Codeunit90.txt:5959 [branch] `IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN`
- codeunit/Codeunit90.txt:5961 [branch] `ELSE`
- codeunit/Codeunit90.txt:5968 [branch] `IF QtyToBeInvoiced <> 0 THEN BEGIN`

### Codeunit 90 / GetNextItemLedgEntryNo
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5981 [data_or_transaction] `SETRANGE("Inbound Item Entry No.",ItemJnlLine."Item Shpt. Entry No.");`
- codeunit/Codeunit90.txt:5982 [branch] `IF FINDLAST THEN`

### Codeunit 90 / ItemLedgerEntryExist
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:5991 [branch] `IF PurchHeader.Receive OR PurchHeader.Ship THEN`
- codeunit/Codeunit90.txt:5997 [branch] `ELSE`

### Codeunit 90 / LockTables
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6011 [branch] `IF NOT GLSetup.OptimGLEntLockForMultiuserEnv THEN BEGIN`
- codeunit/Codeunit90.txt:6013 [branch] `IF GLEntry.FINDLAST THEN;`

### Codeunit 90 / MAX
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6019 [branch] `IF number1 > number2 THEN`

### Codeunit 90 / SortLines
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6027 [branch] `IF GLSetup.OptimGLEntLockForMultiuserEnv THEN`
- codeunit/Codeunit90.txt:6029 [branch] `ELSE`

### Codeunit 90 / CreateJobPurchLine
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6036 [branch] `IF PricesIncludingVAT THEN`
- codeunit/Codeunit90.txt:6037 [branch] `IF JobPurchLine2."VAT Calculation Type" = JobPurchLine2."VAT Calculation Type"::"Full VAT" THEN`
- codeunit/Codeunit90.txt:6039 [branch] `ELSE`

### Codeunit 90 / RevertWarehouseEntry
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6045 [branch] `IF PostJobConsumptionBeforePurch OR (JobNo = '') OR PositiveWhseEntrycreated THEN`
- codeunit/Codeunit90.txt:6049 [state_assignment] `Quantity := -Quantity;`

### Codeunit 90 / CreatePositiveEntry
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6059 [branch] `IF PostJobConsumptionBeforePurch OR (JobNo <> '') THEN BEGIN`
- codeunit/Codeunit90.txt:6061 [state_assignment] `Quantity := -Quantity;`

### Codeunit 90 / UpdateIncomingDocument
Source: codeunit/Codeunit90.txt

### Codeunit 90 / CheckItemCharge
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6084 [branch] `CASE "Applies-to Doc. Type" OF`
- codeunit/Codeunit90.txt:6095 [data_or_transaction] `ERROR(Text062Err);`
- codeunit/Codeunit90.txt:6106 [data_or_transaction] `ERROR(Text062Err);`

### Codeunit 90 / InitProgressWindow
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6112 [branch] `IF PurchHeader.Invoice THEN`
- codeunit/Codeunit90.txt:6119 [branch] `ELSE`

### Codeunit 90 / UpdateQtyPerUnitOfMeasure
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6131 [branch] `IF PurchLine."Qty. per Unit of Measure" = 0 THEN`
- codeunit/Codeunit90.txt:6137 [branch] `ELSE`

### Codeunit 90 / UpdateQtyToBeInvoiced
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6143 [branch] `IF PurchLine."Qty. to Invoice" * PurchRcptLine.Quantity < 0 THEN`
- codeunit/Codeunit90.txt:6145 [branch] `IF TrackingSpecificationExists THEN BEGIN`
- codeunit/Codeunit90.txt:6148 [branch] `END ELSE BEGIN`
- codeunit/Codeunit90.txt:6152 [branch] `IF ABS(QtyToBeInvoiced) > ABS(PurchRcptLine.Quantity - PurchRcptLine."Quantity Invoiced") THEN BEGIN`

### Codeunit 90 / UpdateRemainingQtyToBeInvoiced
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6162 [branch] `IF RemQtyToInvoiceCurrLine > RemQtyToBeInvoiced THEN BEGIN`

### Codeunit 90 / GetCountryCode
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6172 [branch] `IF SalesLine."Shipment No." <> '' THEN BEGIN`

### Codeunit 90 / GetCountryRegionCode
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6191 [branch] `IF ShipToCode <> '' THEN BEGIN`

### Codeunit 90 / CheckItemReservDisruption
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6219 [data_or_transaction] `Item.SETFILTER("Location Filter","Location Code");`
- codeunit/Codeunit90.txt:6220 [data_or_transaction] `Item.SETFILTER("Variant Filter","Variant Code");`
- codeunit/Codeunit90.txt:6221 [data_or_transaction] `Item.CALCFIELDS("Reserved Qty. on Inventory","Net Change");`
- codeunit/Codeunit90.txt:6222 [data_or_transaction] `CALCFIELDS("Reserved Qty. (Base)");`
- codeunit/Codeunit90.txt:6234 [data_or_transaction] `ERROR('');`

### Codeunit 90 / InsertTempSKU
Source: codeunit/Codeunit90.txt

### Codeunit 90 / InsertInvoiceOrCrMemoLine
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6254 [branch] `IF "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] THEN BEGIN`
- codeunit/Codeunit90.txt:6256 [data_or_transaction] `PurchInvLine.TRANSFERFIELDS(TempPurchLine);`
- codeunit/Codeunit90.txt:6259 [state_assignment] `PurchInvLine.Quantity := TempPurchLine."Qty. to Invoice";`
- codeunit/Codeunit90.txt:6263 [branch] `END ELSE BEGIN // Credit Memo`
- codeunit/Codeunit90.txt:6265 [data_or_transaction] `PurchCrMemoLine.TRANSFERFIELDS(TempPurchLine);`
- codeunit/Codeunit90.txt:6268 [state_assignment] `PurchCrMemoLine.Quantity := TempPurchLine."Qty. to Invoice";`

### Codeunit 90 / DeleteReservationEntryRelateJobNo
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6279 [branch] `IF JobNo = '' THEN`
- codeunit/Codeunit90.txt:6283 [data_or_transaction] `SETRANGE("Source ID",DocumentNo);`
- codeunit/Codeunit90.txt:6284 [data_or_transaction] `SETRANGE("Source Ref. No.",LineNo);`
- codeunit/Codeunit90.txt:6285 [data_or_transaction] `SETRANGE("Source Type",DATABASE::"Purchase Line");`
- codeunit/Codeunit90.txt:6286 [data_or_transaction] `SETRANGE("Source Subtype",DocumentType);`
- codeunit/Codeunit90.txt:6287 [data_or_transaction] `SETRANGE("Reservation Status","Reservation Status"::Surplus);`
- codeunit/Codeunit90.txt:6288 [branch] `IF DocumentType = PurchLine."Document Type"::Order THEN`
- codeunit/Codeunit90.txt:6289 [data_or_transaction] `SETRANGE(Positive,FALSE);`
- codeunit/Codeunit90.txt:6290 [branch] `IF DocumentType = PurchLine."Document Type"::"Return Order" THEN`
- codeunit/Codeunit90.txt:6291 [data_or_transaction] `SETRANGE(Positive,TRUE);`
- codeunit/Codeunit90.txt:6292 [data_or_transaction] `DELETEALL(TRUE);`

### Codeunit 90 / UpdatePurchLineDimSetIDFromAppliedEntry
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6304 [branch] `IF "Appl.-to Item Entry" <> 0 THEN BEGIN`

### Codeunit 90 / CheckCertificateOfSupplyStatus
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6318 [branch] `IF ReturnShptLine.Quantity <> 0 THEN`

### Codeunit 90 / CheckSalesCertificateOfSupplyStatus
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6332 [branch] `IF SalesShptLine.Quantity <> 0 THEN`

### Codeunit 90 / GetSign
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6343 [branch] `IF Value > 0 THEN`

### Codeunit 90 / FindTempItemChargeAssgntPurch
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6353 [data_or_transaction] `TempItemChargeAssgntPurch.SETRANGE("Document Line No.",PurchLineNo);`

### Codeunit 90 / UpdateInvoicedQtyOnPurchRcptLine
Source: codeunit/Codeunit90.txt

### Codeunit 90 / CheckGudangWMS
Source: codeunit/Codeunit90.txt
- codeunit/Codeunit90.txt:6373 [data_or_transaction] `CekPurchLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit90.txt:6374 [data_or_transaction] `CekPurchLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit90.txt:6375 [data_or_transaction] `CekPurchLine.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit90.txt:6376 [data_or_transaction] `CekPurchLine.SETFILTER("Location Code",'<>PLG&<>CKG&<>STR&<>DSBYW&<>DJGJW&<>DMKSW&<>GNP');`
- codeunit/Codeunit90.txt:6377 [branch] `IF "Document Type" = "Document Type"::Order THEN`
- codeunit/Codeunit90.txt:6378 [data_or_transaction] `CekPurchLine.SETFILTER("Qty. to Receive",'<>0');`
- codeunit/Codeunit90.txt:6379 [data_or_transaction] `CekPurchLine.SETRANGE("Receipt No.",'');`
- codeunit/Codeunit90.txt:6381 [branch] `IF(UPPERCASE(USERID) = 'DATASCRIP\ARI_FERDIAN') THEN BEGIN`

### Codeunit 70 / object scope
Source: codeunit/Codeunit70.txt
- codeunit/Codeunit70.txt:48 [data_or_transaction] `PurchHeader.TESTFIELD("Vendor Posting Group");`
- codeunit/Codeunit70.txt:52 [data_or_transaction] `PurchLine2.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit70.txt:53 [data_or_transaction] `PurchLine2.SETRANGE("Document No.","Document No.");`
- codeunit/Codeunit70.txt:54 [data_or_transaction] `PurchLine2.SETFILTER(Type,'<>0');`
- codeunit/Codeunit70.txt:55 [data_or_transaction] `PurchLine2.SETRANGE("System-Created Entry",TRUE);`
- codeunit/Codeunit70.txt:56 [data_or_transaction] `PurchLine2.SETRANGE(Type,PurchLine2.Type::"G/L Account");`
- codeunit/Codeunit70.txt:57 [data_or_transaction] `PurchLine2.SETRANGE("No.",VendPostingGr."Service Charge Acc.");`
- codeunit/Codeunit70.txt:58 [data_or_transaction, branch] `IF PurchLine2.FINDSET(TRUE,FALSE) THEN`
- codeunit/Codeunit70.txt:59 [branch] `REPEAT`
- codeunit/Codeunit70.txt:60 [data_or_transaction] `PurchLine2.VALIDATE("Direct Unit Cost",0);`
- codeunit/Codeunit70.txt:64 [branch] `UNTIL PurchLine2.NEXT = 0;`
- codeunit/Codeunit70.txt:67 [data_or_transaction] `PurchLine2.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit70.txt:68 [data_or_transaction] `PurchLine2.SETRANGE("Document No.","Document No.");`
- codeunit/Codeunit70.txt:69 [data_or_transaction] `PurchLine2.SETFILTER(Type,'<>0');`
- codeunit/Codeunit70.txt:70 [data_or_transaction, branch] `IF PurchLine2.FIND('-') THEN;`
- codeunit/Codeunit70.txt:79 [branch] `IF NOT TemporaryHeader THEN`
- codeunit/Codeunit70.txt:82 [branch] `IF PurchHeader."Posting Date" = 0D THEN`
- codeunit/Codeunit70.txt:84 [branch] `ELSE`
- codeunit/Codeunit70.txt:90 [branch] `IF VendInvDisc."Service Charge" <> 0 THEN BEGIN`
- codeunit/Codeunit70.txt:91 [data_or_transaction] `VendPostingGr.TESTFIELD("Service Charge Acc.");`
- codeunit/Codeunit70.txt:92 [branch] `IF PurchHeader."Currency Code" = '' THEN`
- codeunit/Codeunit70.txt:94 [branch] `ELSE`
- codeunit/Codeunit70.txt:96 [branch] `IF TemporaryHeader THEN`
- codeunit/Codeunit70.txt:98 [branch] `IF NOT TempServiceChargeLine.ISEMPTY THEN BEGIN`
- codeunit/Codeunit70.txt:101 [branch] `IF PurchHeader."Prices Including VAT" THEN`
- codeunit/Codeunit70.txt:102 [data_or_transaction] `PurchLine2.VALIDATE(`
- codeunit/Codeunit70.txt:107 [branch] `ELSE`
- codeunit/Codeunit70.txt:108 [data_or_transaction] `PurchLine2.VALIDATE("Direct Unit Cost",VendInvDisc."Service Charge");`
- codeunit/Codeunit70.txt:110 [branch] `END ELSE BEGIN`
- codeunit/Codeunit70.txt:112 [data_or_transaction] `PurchLine2.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit70.txt:113 [data_or_transaction] `PurchLine2.SETRANGE("Document No.","Document No.");`
- codeunit/Codeunit70.txt:114 [data_or_transaction] `PurchLine2.FIND('+');`
- codeunit/Codeunit70.txt:116 [branch] `IF TemporaryHeader THEN`
- codeunit/Codeunit70.txt:120 [data_or_transaction] `PurchLine2.VALIDATE("No.",VendPostingGr."Service Charge Acc.");`
- codeunit/Codeunit70.txt:122 [data_or_transaction] `PurchLine2.VALIDATE(Quantity,1);`
- codeunit/Codeunit70.txt:126 [data_or_transaction] `PurchLine2.VALIDATE("Return Qty. to Ship",PurchLine2.Quantity)`
- codeunit/Codeunit70.txt:127 [branch] `ELSE`
- codeunit/Codeunit70.txt:128 [data_or_transaction] `PurchLine2.VALIDATE("Qty. to Receive",PurchLine2.Quantity);`
- codeunit/Codeunit70.txt:129 [branch] `IF PurchHeader."Prices Including VAT" THEN`
- codeunit/Codeunit70.txt:130 [data_or_transaction] `PurchLine2.VALIDATE(`
- codeunit/Codeunit70.txt:135 [branch] `ELSE`
- codeunit/Codeunit70.txt:136 [data_or_transaction] `PurchLine2.VALIDATE("Direct Unit Cost",VendInvDisc."Service Charge");`
- codeunit/Codeunit70.txt:141 [branch] `END ELSE`
- codeunit/Codeunit70.txt:142 [data_or_transaction, branch] `IF TempServiceChargeLine.FINDSET(FALSE,FALSE) THEN`
- codeunit/Codeunit70.txt:143 [branch] `REPEAT`
- codeunit/Codeunit70.txt:144 [branch] `IF (TempServiceChargeLine."Receipt No." = '') AND (TempServiceChargeLine."Qty. Rcd. Not Invoiced (Base)" = 0) THEN BEGIN`
- codeunit/Codeunit70.txt:146 [data_or_transaction] `PurchLine2.DELETE(TRUE);`
- codeunit/Codeunit70.txt:148 [branch] `UNTIL TempServiceChargeLine.NEXT = 0;`
- codeunit/Codeunit70.txt:150 [branch] `IF VendInvDiscRecExists(PurchHeader."Invoice Disc. Code") THEN BEGIN`
- codeunit/Codeunit70.txt:151 [branch] `IF InvDiscBase <> ChargeBase THEN`
- codeunit/Codeunit70.txt:157 [branch] `IF NOT TemporaryHeader THEN`
- codeunit/Codeunit70.txt:174 [data_or_transaction] `VendInvDisc.SETRANGE(Code,InvDiscCode);`
- codeunit/Codeunit70.txt:183 [branch] `IF NOT PurchSetup."Calc. Inv. Discount" THEN`

### Codeunit 5763 / Code
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:73 [data_or_transaction] `SETRANGE("No.","No.");`
- codeunit/Codeunit5763.txt:74 [data_or_transaction] `SETFILTER("Qty. to Ship",'>0');`
- codeunit/Codeunit5763.txt:75 [data_or_transaction, branch] `IF FIND('-') THEN`
- codeunit/Codeunit5763.txt:76 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:77 [data_or_transaction] `TESTFIELD("Unit of Measure Code");`
- codeunit/Codeunit5763.txt:78 [branch] `IF "Shipping Advice" = "Shipping Advice"::Complete THEN`
- codeunit/Codeunit5763.txt:79 [data_or_transaction] `TESTFIELD("Qty. (Base)","Qty. to Ship (Base)" + "Qty. Shipped (Base)");`
- codeunit/Codeunit5763.txt:85 [branch] `IF Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete) THEN`
- codeunit/Codeunit5763.txt:87 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit5763.txt:88 [data_or_transaction] `TESTFIELD("Bin Code");`
- codeunit/Codeunit5763.txt:90 [branch] `IF Location.Ownership THEN`
- codeunit/Codeunit5763.txt:91 [data_or_transaction] `TESTFIELD(Ownership);`
- codeunit/Codeunit5763.txt:93 [branch] `IF NOT "Assemble to Order" THEN`
- codeunit/Codeunit5763.txt:94 [branch] `IF NOT FullATOPosted THEN`
- codeunit/Codeunit5763.txt:95 [data_or_transaction] `ERROR(FullATONotPostedErr,"No.","Line No.");`
- codeunit/Codeunit5763.txt:96 [branch] `UNTIL NEXT = 0`
- codeunit/Codeunit5763.txt:97 [branch] `ELSE`
- codeunit/Codeunit5763.txt:98 [data_or_transaction] `ERROR(Text001);`
- codeunit/Codeunit5763.txt:105 [data_or_transaction] `WhseShptHeader.TESTFIELD("Posting Date");`
- codeunit/Codeunit5763.txt:106 [branch] `IF WhseShptHeader."Shipping No." = '' THEN BEGIN`
- codeunit/Codeunit5763.txt:107 [data_or_transaction] `WhseShptHeader.TESTFIELD("Shipping No. Series");`
- codeunit/Codeunit5763.txt:114 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit5763.txt:117 [data_or_transaction] `FINDSET(TRUE,TRUE);`
- codeunit/Codeunit5763.txt:118 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:119 [data_or_transaction] `SETRANGE("Source Type","Source Type");`
- codeunit/Codeunit5763.txt:120 [data_or_transaction] `SETRANGE("Source Subtype","Source Subtype");`
- codeunit/Codeunit5763.txt:121 [data_or_transaction] `SETRANGE("Source No.","Source No.");`
- codeunit/Codeunit5763.txt:129 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit5763.txt:134 [branch] `IF FINDLAST THEN;`
- codeunit/Codeunit5763.txt:135 [data_or_transaction] `SETRANGE("Source Type");`
- codeunit/Codeunit5763.txt:136 [data_or_transaction] `SETRANGE("Source Subtype");`
- codeunit/Codeunit5763.txt:137 [data_or_transaction] `SETRANGE("Source No.");`
- codeunit/Codeunit5763.txt:138 [branch] `UNTIL NEXT = 0;`

### Codeunit 5763 / GetSourceDocument
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:150 [branch] `CASE "Source Type" OF`

### Codeunit 5763 / MakePreliminaryChecks
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:167 [branch] `IF GenJnlCheckLine.DateNotAllowed("Posting Date") THEN`

### Codeunit 5763 / InitSourceDocumentHeader
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:180 [branch] `CASE "Source Type" OF`
- codeunit/Codeunit5763.txt:188 [data_or_transaction] `SalesHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");`
- codeunit/Codeunit5763.txt:224 [branch] `IF ModifyHeader THEN`
- codeunit/Codeunit5763.txt:234 [data_or_transaction] `PurchHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");`
- codeunit/Codeunit5763.txt:244 [branch] `IF WhseShptHeader."External Document No." <> '' THEN BEGIN`
- codeunit/Codeunit5763.txt:254 [branch] `IF ModifyHeader THEN`
- codeunit/Codeunit5763.txt:263 [data_or_transaction] `TransHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");`
- codeunit/Codeunit5763.txt:272 [branch] `IF WhseShptHeader."External Document No." <> '' THEN BEGIN`
- codeunit/Codeunit5763.txt:296 [branch] `IF ModifyHeader THEN`
- codeunit/Codeunit5763.txt:301 [branch] `IF (ServiceHeader."Posting Date" = 0D) OR (ServiceHeader."Posting Date" <> WhseShptHeader."Posting Date") THEN BEGIN`
- codeunit/Codeunit5763.txt:304 [data_or_transaction] `ServiceHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");`

### Codeunit 5763 / InitSourceDocumentLines
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:322 [branch] `CASE WhseShptLine2."Source Type" OF`
- codeunit/Codeunit5763.txt:332 [data_or_transaction] `WhseShptLine2.SETRANGE("Source Line No.");`

### Codeunit 5763 / PostSourceDocument
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:348 [branch] `CASE "Source Type" OF`
- codeunit/Codeunit5763.txt:353 [branch] `IF CustomProcess THEN`
- codeunit/Codeunit5763.txt:354 [branch] `IF NOT (CustomPostingDate = 0D) THEN`
- codeunit/Codeunit5763.txt:358 [branch] `IF SalesHeader.CODJT OR SalesHeader.TTF THEN`
- codeunit/Codeunit5763.txt:360 [branch] `ELSE BEGIN`
- codeunit/Codeunit5763.txt:361 [data_or_transaction] `SalesHeader.VALIDATE("Document Date",SalesHeader.SetDocDate(SalesHeader."Document Date",CustomPostingDate));`
- codeunit/Codeunit5763.txt:366 [branch] `IF "Source Document" = "Source Document"::"Sales Order" THEN`
- codeunit/Codeunit5763.txt:368 [branch] `ELSE`
- codeunit/Codeunit5763.txt:382 [branch] `CASE WhseSetup."Shipment Posting Policy" OF`
- codeunit/Codeunit5763.txt:385 [branch] `IF SalesPost.RUN(SalesHeader) THEN`
- codeunit/Codeunit5763.txt:395 [branch] `IF Print THEN`
- codeunit/Codeunit5763.txt:396 [branch] `IF "Source Document" = "Source Document"::"Sales Order" THEN BEGIN`
- codeunit/Codeunit5763.txt:400 [branch] `IF Invoice THEN BEGIN`
- codeunit/Codeunit5763.txt:410 [branch] `IF "Source Document" = "Source Document"::"Purchase Order" THEN`
- codeunit/Codeunit5763.txt:412 [branch] `ELSE`
- codeunit/Codeunit5763.txt:417 [branch] `CASE WhseSetup."Shipment Posting Policy" OF`
- codeunit/Codeunit5763.txt:420 [branch] `IF PurchPost.RUN(PurchHeader) THEN`
- codeunit/Codeunit5763.txt:430 [branch] `IF Print THEN`
- codeunit/Codeunit5763.txt:431 [branch] `IF "Source Document" = "Source Document"::"Purchase Return Order" THEN BEGIN`
- codeunit/Codeunit5763.txt:435 [branch] `IF Invoice THEN BEGIN`
- codeunit/Codeunit5763.txt:446 [branch] `CASE WhseSetup."Shipment Posting Policy" OF`
- codeunit/Codeunit5763.txt:449 [branch] `IF TransferPostShipment.RUN(TransHeader) THEN`
- codeunit/Codeunit5763.txt:459 [branch] `IF Print THEN BEGIN`
- codeunit/Codeunit5763.txt:469 [branch] `CASE WhseSetup."Shipment Posting Policy" OF`
- codeunit/Codeunit5763.txt:472 [branch] `IF ServicePost.RUN(ServiceHeader) THEN`
- codeunit/Codeunit5763.txt:481 [branch] `IF Print THEN`
- codeunit/Codeunit5763.txt:482 [branch] `IF "Source Document" = "Source Document"::"Service Order" THEN BEGIN`
- codeunit/Codeunit5763.txt:486 [branch] `IF Invoice THEN BEGIN`

### Codeunit 5763 / PrintReport
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:501 [data_or_transaction] `ReportSelection.SETRANGE(Usage,ReportUsage);`
- codeunit/Codeunit5763.txt:502 [data_or_transaction] `ReportSelection.FIND('-');`
- codeunit/Codeunit5763.txt:503 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:504 [data_or_transaction] `ReportSelection.TESTFIELD("Report ID");`
- codeunit/Codeunit5763.txt:505 [branch] `CASE ReportUsage OF`
- codeunit/Codeunit5763.txt:521 [branch] `UNTIL ReportSelection.NEXT = 0;`

### Codeunit 5763 / SetPrint
Source: codeunit/Codeunit5763.txt

### Codeunit 5763 / PostUpdateWhseDocuments
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:534 [data_or_transaction, branch] `IF FIND('-') THEN BEGIN`
- codeunit/Codeunit5763.txt:535 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:537 [branch] `IF "Qty. Outstanding" = "Qty. to Ship" THEN`
- codeunit/Codeunit5763.txt:539 [branch] `ELSE BEGIN`
- codeunit/Codeunit5763.txt:541 [data_or_transaction] `WhseShptLine2.VALIDATE("Qty. Outstanding","Qty. Outstanding" - "Qty. to Ship");`
- codeunit/Codeunit5763.txt:544 [state_assignment] `WhseShptLine2.Status := WhseShptLine2.CalcStatusShptLine;`
- codeunit/Codeunit5763.txt:547 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit5763.txt:551 [data_or_transaction] `WhseShptLine2.SETRANGE("No.",WhseShptHeaderParam."No.");`
- codeunit/Codeunit5763.txt:552 [branch] `IF NOT WhseShptLine2.FINDFIRST THEN BEGIN`
- codeunit/Codeunit5763.txt:555 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:557 [branch] `IF WhseShptHeaderParam."Create Posted Header" THEN BEGIN`

### Codeunit 5763 / GetResultMessage
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:571 [branch] `IF CounterSourceDocOK > 0 THEN`
- codeunit/Codeunit5763.txt:573 [branch] `IF CounterSourceDocOK < CounterSourceDocTotal THEN`

### Codeunit 5763 / SetPostingSettings
Source: codeunit/Codeunit5763.txt

### Codeunit 5763 / CreatePostedShptHeader
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:592 [branch] `IF NOT WhseShptHeader."Create Posted Header" THEN BEGIN`
- codeunit/Codeunit5763.txt:657 [data_or_transaction] `WhseComment.SETRANGE("Table Name",WhseComment."Table Name"::"Whse. Shipment");`
- codeunit/Codeunit5763.txt:658 [data_or_transaction] `WhseComment.SETRANGE(Type,WhseComment.Type::" ");`
- codeunit/Codeunit5763.txt:659 [data_or_transaction] `WhseComment.SETRANGE("No.",WhseShptHeader."No.");`
- codeunit/Codeunit5763.txt:660 [data_or_transaction, branch] `IF WhseComment.FIND('-') THEN`
- codeunit/Codeunit5763.txt:661 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:667 [branch] `UNTIL WhseComment.NEXT = 0;`

### Codeunit 5763 / CreatePostedShptLine
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:675 [data_or_transaction] `TRANSFERFIELDS(WhseShptLine);`
- codeunit/Codeunit5763.txt:677 [state_assignment] `Quantity := WhseShptLine."Qty. to Ship";`
- codeunit/Codeunit5763.txt:679 [branch] `IF WhseShptHeader."Shipment Date" <> 0D THEN`
- codeunit/Codeunit5763.txt:686 [branch] `CASE "Source Document" OF`

### Codeunit 5763 / UpdateWhseShptLineBuf
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:714 [branch] `IF NOT WhseShptLineBuf.FIND THEN BEGIN`

### Codeunit 5763 / PostWhseJnlLine
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:728 [branch] `IF Location."Bin Mandatory" THEN BEGIN`
- codeunit/Codeunit5763.txt:733 [data_or_transaction, branch] `IF TempWhseJnlLine2.FIND('-') THEN`
- codeunit/Codeunit5763.txt:734 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:736 [branch] `UNTIL TempWhseJnlLine2.NEXT = 0;`

### Codeunit 5763 / CreateWhseJnlLine
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:775 [data_or_transaction] `WhseShptLineRec.SETFILTER(WhseShptLineRec."No.",PostedWhseShptLine."Whse. Shipment No.");`
- codeunit/Codeunit5763.txt:776 [data_or_transaction] `WhseShptLineRec.SETRANGE(WhseShptLineRec."Line No.",PostedWhseShptLine."Whse Shipment Line No.");`
- codeunit/Codeunit5763.txt:777 [data_or_transaction, branch] `IF WhseShptLineRec.FIND('-') THEN`
- codeunit/Codeunit5763.txt:781 [branch] `CASE "Source Document" OF`

### Codeunit 5763 / GetItemUnitOfMeasure2
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:826 [branch] `IF NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode) THEN`

### Codeunit 5763 / GetLocation
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:832 [branch] `IF LocationCode = '' THEN`
- codeunit/Codeunit5763.txt:834 [branch] `ELSE`
- codeunit/Codeunit5763.txt:835 [branch] `IF LocationCode <> Location.Code THEN`

### Codeunit 5763 / EnsureAuthorization
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:843 [branch] `IF NOT SalesHeader.ISEMPTY THEN BEGIN`
- codeunit/Codeunit5763.txt:844 [branch] `IF DOPaymentMgt.IsValidPaymentMethod(SalesHeader."Payment Method Code") AND DOPaymentMgt.IsAuthorizationRequired THEN`

### Codeunit 5763 / CheckItemTrkgPicked
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:857 [branch] `IF WhseShptLine."Assemble to Order" THEN`
- codeunit/Codeunit5763.txt:860 [branch] `IF NOT (WhseSNRequired OR WhseLNRequired) THEN`
- codeunit/Codeunit5763.txt:864 [data_or_transaction] `ReservationEntry.SETRANGE("Source ID",WhseShptLine."Source No.");`
- codeunit/Codeunit5763.txt:865 [data_or_transaction] `ReservationEntry.SETRANGE("Source Ref. No.",WhseShptLine."Source Line No.");`
- codeunit/Codeunit5763.txt:866 [data_or_transaction] `ReservationEntry.SETRANGE("Source Type",WhseShptLine."Source Type");`
- codeunit/Codeunit5763.txt:867 [data_or_transaction] `ReservationEntry.SETRANGE("Source Subtype",WhseShptLine."Source Subtype");`
- codeunit/Codeunit5763.txt:868 [data_or_transaction, branch] `IF ReservationEntry.FIND('-') THEN`
- codeunit/Codeunit5763.txt:869 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:875 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Serial No.",ReservationEntry."Serial No.");`
- codeunit/Codeunit5763.txt:876 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Lot No.",ReservationEntry."Lot No.");`
- codeunit/Codeunit5763.txt:877 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Source Type",DATABASE::"Warehouse Shipment Line");`
- codeunit/Codeunit5763.txt:878 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Source ID",WhseShptLine."No.");`
- codeunit/Codeunit5763.txt:879 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Source Ref. No.",WhseShptLine."Line No.");`
- codeunit/Codeunit5763.txt:880 [data_or_transaction, branch] `IF WhseItemTrkgLine.FIND('-') THEN`
- codeunit/Codeunit5763.txt:881 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:883 [branch] `UNTIL WhseItemTrkgLine.NEXT = 0;`
- codeunit/Codeunit5763.txt:884 [branch] `IF QtyPickedBase < ABS(ReservationEntry."Qty. to Handle (Base)") THEN`
- codeunit/Codeunit5763.txt:885 [data_or_transaction] `ERROR(Text006,`
- codeunit/Codeunit5763.txt:888 [branch] `UNTIL ReservationEntry.NEXT = 0;`

### Codeunit 5763 / HandleSalesLine
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:905 [data_or_transaction] `SalesLine.SETRANGE("Document Type","Source Subtype");`
- codeunit/Codeunit5763.txt:906 [data_or_transaction] `SalesLine.SETRANGE("Document No.","Source No.");`
- codeunit/Codeunit5763.txt:907 [data_or_transaction, branch] `IF SalesLine.FIND('-') THEN`
- codeunit/Codeunit5763.txt:908 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:909 [data_or_transaction] `SETRANGE("Source Line No.",SalesLine."Line No.");`
- codeunit/Codeunit5763.txt:910 [data_or_transaction, branch] `IF FIND('-') THEN BEGIN`
- codeunit/Codeunit5763.txt:911 [branch] `IF "Source Document" = "Source Document"::"Sales Order" THEN BEGIN`
- codeunit/Codeunit5763.txt:915 [branch] `IF ATOLineFound THEN BEGIN`
- codeunit/Codeunit5763.txt:919 [branch] `IF NonATOLineFound THEN BEGIN`
- codeunit/Codeunit5763.txt:925 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:926 [data_or_transaction] `SalesLine.VALIDATE("Qty. to Ship",SumOfQtyToShip);`
- codeunit/Codeunit5763.txt:928 [branch] `IF ATOLineFound THEN`
- codeunit/Codeunit5763.txt:930 [branch] `IF Invoice THEN`
- codeunit/Codeunit5763.txt:931 [data_or_transaction] `SalesLine.VALIDATE(`
- codeunit/Codeunit5763.txt:935 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:937 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:938 [data_or_transaction] `SalesLine.VALIDATE("Return Qty. to Receive",-"Qty. to Ship");`
- codeunit/Codeunit5763.txt:939 [branch] `IF Invoice THEN`
- codeunit/Codeunit5763.txt:940 [data_or_transaction] `SalesLine.VALIDATE(`
- codeunit/Codeunit5763.txt:952 [branch] `IF ATOLineFound THEN`
- codeunit/Codeunit5763.txt:953 [branch] `IF AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No.") THEN BEGIN`
- codeunit/Codeunit5763.txt:955 [data_or_transaction] `AsmHeader.MODIFY(TRUE);`
- codeunit/Codeunit5763.txt:958 [branch] `IF SalesLine."Bin Code" <> "Bin Code" THEN BEGIN`
- codeunit/Codeunit5763.txt:961 [branch] `IF ATOLineFound THEN`
- codeunit/Codeunit5763.txt:964 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:972 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:973 [branch] `IF "Source Document" = "Source Document"::"Sales Order" THEN`
- codeunit/Codeunit5763.txt:974 [data_or_transaction] `SalesLine.VALIDATE("Qty. to Ship",0)`
- codeunit/Codeunit5763.txt:975 [branch] `ELSE`
- codeunit/Codeunit5763.txt:976 [data_or_transaction] `SalesLine.VALIDATE("Return Qty. to Receive",0);`
- codeunit/Codeunit5763.txt:977 [data_or_transaction] `SalesLine.VALIDATE("Qty. to Invoice",0);`
- codeunit/Codeunit5763.txt:980 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5763.txt:982 [branch] `UNTIL SalesLine.NEXT = 0;`

### Codeunit 5763 / HandlePurchaseLine
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:992 [data_or_transaction] `PurchLine.SETRANGE("Document Type","Source Subtype");`
- codeunit/Codeunit5763.txt:993 [data_or_transaction] `PurchLine.SETRANGE("Document No.","Source No.");`
- codeunit/Codeunit5763.txt:994 [data_or_transaction, branch] `IF PurchLine.FIND('-') THEN`
- codeunit/Codeunit5763.txt:995 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:996 [data_or_transaction] `SETRANGE("Source Line No.",PurchLine."Line No.");`
- codeunit/Codeunit5763.txt:997 [data_or_transaction, branch] `IF FIND('-') THEN BEGIN`
- codeunit/Codeunit5763.txt:998 [branch] `IF "Source Document" = "Source Document"::"Purchase Order" THEN BEGIN`
- codeunit/Codeunit5763.txt:1000 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:1001 [data_or_transaction] `PurchLine.VALIDATE("Qty. to Receive",-"Qty. to Ship");`
- codeunit/Codeunit5763.txt:1002 [branch] `IF Invoice THEN`
- codeunit/Codeunit5763.txt:1003 [data_or_transaction] `PurchLine.VALIDATE(`
- codeunit/Codeunit5763.txt:1007 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:1009 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:1010 [data_or_transaction] `PurchLine.VALIDATE("Return Qty. to Ship","Qty. to Ship");`
- codeunit/Codeunit5763.txt:1011 [branch] `IF Invoice THEN`
- codeunit/Codeunit5763.txt:1012 [data_or_transaction] `PurchLine.VALIDATE(`
- codeunit/Codeunit5763.txt:1024 [branch] `IF PurchLine."Bin Code" <> "Bin Code" THEN BEGIN`
- codeunit/Codeunit5763.txt:1028 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:1033 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:1034 [branch] `IF "Source Document" = "Source Document"::"Purchase Order" THEN`
- codeunit/Codeunit5763.txt:1035 [data_or_transaction] `PurchLine.VALIDATE("Qty. to Receive",0)`
- codeunit/Codeunit5763.txt:1036 [branch] `ELSE`
- codeunit/Codeunit5763.txt:1037 [data_or_transaction] `PurchLine.VALIDATE("Return Qty. to Ship",0);`
- codeunit/Codeunit5763.txt:1038 [data_or_transaction] `PurchLine.VALIDATE("Qty. to Invoice",0);`
- codeunit/Codeunit5763.txt:1041 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5763.txt:1043 [branch] `UNTIL PurchLine.NEXT = 0;`

### Codeunit 5763 / HandleTransferLine
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:1053 [data_or_transaction] `TransLine.SETRANGE("Document No.","Source No.");`
- codeunit/Codeunit5763.txt:1054 [data_or_transaction] `TransLine.SETRANGE("Derived From Line No.",0);`
- codeunit/Codeunit5763.txt:1055 [data_or_transaction, branch] `IF TransLine.FIND('-') THEN`
- codeunit/Codeunit5763.txt:1056 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:1057 [data_or_transaction] `SETRANGE("Source Line No.",TransLine."Line No.");`
- codeunit/Codeunit5763.txt:1058 [data_or_transaction, branch] `IF FIND('-') THEN BEGIN`
- codeunit/Codeunit5763.txt:1060 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5763.txt:1061 [data_or_transaction] `TransLine.VALIDATE("Qty. to Ship","Qty. to Ship");`
- codeunit/Codeunit5763.txt:1069 [branch] `IF TransLine."Transfer-from Bin Code" <> "Bin Code" THEN BEGIN`
- codeunit/Codeunit5763.txt:1073 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:1075 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:1076 [data_or_transaction] `TransLine.VALIDATE("Qty. to Ship",0);`
- codeunit/Codeunit5763.txt:1077 [data_or_transaction] `TransLine.VALIDATE("Qty. to Receive",0);`
- codeunit/Codeunit5763.txt:1080 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5763.txt:1082 [branch] `UNTIL TransLine.NEXT = 0;`

### Codeunit 5763 / HandleServiceLine
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:1092 [data_or_transaction] `ServLine.SETRANGE("Document Type","Source Subtype");`
- codeunit/Codeunit5763.txt:1093 [data_or_transaction] `ServLine.SETRANGE("Document No.","Source No.");`
- codeunit/Codeunit5763.txt:1094 [data_or_transaction, branch] `IF ServLine.FIND('-') THEN`
- codeunit/Codeunit5763.txt:1095 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:1096 [data_or_transaction] `SETRANGE("Source Line No.",ServLine."Line No.");  // Whse Shipment Line`
- codeunit/Codeunit5763.txt:1097 [data_or_transaction, branch] `IF FIND('-') THEN BEGIN   // Whse Shipment Line`
- codeunit/Codeunit5763.txt:1098 [branch] `IF "Source Document" = "Source Document"::"Service Order" THEN BEGIN`
- codeunit/Codeunit5763.txt:1100 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:1101 [data_or_transaction] `ServLine.VALIDATE("Qty. to Ship","Qty. to Ship");`
- codeunit/Codeunit5763.txt:1103 [branch] `IF InvoiceService THEN BEGIN`
- codeunit/Codeunit5763.txt:1104 [data_or_transaction] `ServLine.VALIDATE("Qty. to Consume",0);`
- codeunit/Codeunit5763.txt:1105 [data_or_transaction] `ServLine.VALIDATE(`
- codeunit/Codeunit5763.txt:1112 [branch] `IF ServLine."Bin Code" <> "Bin Code" THEN BEGIN`
- codeunit/Codeunit5763.txt:1116 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:1124 [branch] `IF ModifyLine THEN BEGIN`
- codeunit/Codeunit5763.txt:1125 [branch] `IF "Source Document" = "Source Document"::"Service Order" THEN`
- codeunit/Codeunit5763.txt:1126 [data_or_transaction] `ServLine.VALIDATE("Qty. to Ship",0);`
- codeunit/Codeunit5763.txt:1127 [data_or_transaction] `ServLine.VALIDATE("Qty. to Invoice",0);`
- codeunit/Codeunit5763.txt:1128 [data_or_transaction] `ServLine.VALIDATE("Qty. to Consume",0);`
- codeunit/Codeunit5763.txt:1131 [branch] `IF ModifyLine THEN`
- codeunit/Codeunit5763.txt:1133 [branch] `UNTIL ServLine.NEXT = 0;`

### Codeunit 5763 / ModifyIfDifferent
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:1139 [branch] `IF (Source = '') OR (Target = Source) THEN`

### Codeunit 5763 / SetWhseJnlRegisterCU
Source: codeunit/Codeunit5763.txt

### Codeunit 5763 / SetCustomProcess
Source: codeunit/Codeunit5763.txt

### Codeunit 5763 / SetSkipOpenDoc
Source: codeunit/Codeunit5763.txt

### Codeunit 5763 / UpdatePostingDateBatch
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:1168 [branch] `IF CustomProcess THEN BEGIN`
- codeunit/Codeunit5763.txt:1169 [branch] `IF NOT (CustomPostingDate = 0D) THEN`
- codeunit/Codeunit5763.txt:1174 [branch] `IF WhseShptHeader.CODJT OR WhseShptHeader.TTF THEN BEGIN`
- codeunit/Codeunit5763.txt:1177 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:1178 [data_or_transaction] `SalesHeader.VALIDATE("Document Date",SalesHeader.SetDocDate(SalesHeader."Document Date",CustomPostingDate));`
- codeunit/Codeunit5763.txt:1184 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5763.txt:1185 [branch] `IF WhseShptHeader.CODJT OR WhseShptHeader.TTF THEN BEGIN`

### Codeunit 5763 / CheckDeptMAS
Source: codeunit/Codeunit5763.txt
- codeunit/Codeunit5763.txt:1205 [data_or_transaction] `whs_header.SETFILTER("Source Department Code",'%1','');`
- codeunit/Codeunit5763.txt:1206 [data_or_transaction] `whs_header.SETRANGE("No.",whs_line."No.");`
- codeunit/Codeunit5763.txt:1208 [branch] `IF whs_header.COUNT > 0 THEN`
- codeunit/Codeunit5763.txt:1209 [data_or_transaction] `ERROR('Dept Code masih kosong');`
- codeunit/Codeunit5763.txt:1212 [data_or_transaction] `whs_header.SETFILTER("Source Responsibility Center",'MAS JKT|KPC DAERAH|HYPER');`
- codeunit/Codeunit5763.txt:1213 [data_or_transaction] `whs_header.SETRANGE("Posting Date",0D,DateAkhir);`
- codeunit/Codeunit5763.txt:1214 [data_or_transaction] `whs_header.SETFILTER("Source Department Code",'%1..%2','401','499');`
- codeunit/Codeunit5763.txt:1215 [data_or_transaction] `whs_header.SETRANGE("No.",whs_line."No.");`
- codeunit/Codeunit5763.txt:1217 [branch] `IF whs_header.COUNT > 0 THEN`
- codeunit/Codeunit5763.txt:1218 [data_or_transaction] `ERROR('Dept Code kepala 4 baru digunakan mulai 2 Jan 2017');`
- codeunit/Codeunit5763.txt:1221 [data_or_transaction] `whs_header.SETFILTER("Source Responsibility Center",'MAS JKT|KPC DAERAH|HYPER|E-COMM');`
- codeunit/Codeunit5763.txt:1222 [data_or_transaction] `whs_header.SETRANGE("Posting Date",DateAkhir,DateLama);`
- codeunit/Codeunit5763.txt:1223 [data_or_transaction] `whs_header.SETFILTER("Source Department Code",'%1..%2','301','399');`
- codeunit/Codeunit5763.txt:1224 [data_or_transaction] `whs_header.SETRANGE("No.",whs_line."No.");`
- codeunit/Codeunit5763.txt:1226 [branch] `IF whs_header.COUNT > 0 THEN`
- codeunit/Codeunit5763.txt:1227 [data_or_transaction] `ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');`

### Codeunit 7301 / object scope
Source: codeunit/Codeunit7301.txt
- codeunit/Codeunit7301.txt:42 [branch] `IF ("Qty. (Absolute)" = 0) AND ("Qty. (Base)" = 0) AND (NOT "Phys. Inventory") THEN`
- codeunit/Codeunit7301.txt:45 [branch] `IF WhseEntryNo = 0 THEN BEGIN`
- codeunit/Codeunit7301.txt:47 [branch] `IF GlobalWhseEntry.FINDLAST THEN`
- codeunit/Codeunit7301.txt:51 [branch] `IF "From Bin Code" <> '' THEN BEGIN`
- codeunit/Codeunit7301.txt:53 [branch] `IF "To Bin Code" <> '' THEN BEGIN`
- codeunit/Codeunit7301.txt:58 [branch] `END ELSE`
- codeunit/Codeunit7301.txt:78 [branch] `IF "Entry Type" <> "Entry Type"::Movement THEN BEGIN`
- codeunit/Codeunit7301.txt:79 [branch] `IF Sign >= 0 THEN`
- codeunit/Codeunit7301.txt:81 [branch] `ELSE`
- codeunit/Codeunit7301.txt:83 [branch] `END ELSE`
- codeunit/Codeunit7301.txt:99 [branch] `IF Location."Directed Put-away and Pick" THEN BEGIN`
- codeunit/Codeunit7301.txt:100 [state_assignment] `WhseEntry.Quantity := "Qty. (Absolute)" * Sign;`
- codeunit/Codeunit7301.txt:103 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7301.txt:104 [state_assignment] `WhseEntry.Quantity := "Qty. (Absolute, Base)" * Sign;`
- codeunit/Codeunit7301.txt:127 [branch] `IF OnMovement AND ("Entry Type" = "Entry Type"::Movement) THEN BEGIN`
- codeunit/Codeunit7301.txt:128 [branch] `IF "New Serial No." <> '' THEN`
- codeunit/Codeunit7301.txt:130 [branch] `IF "New Lot No." <> '' THEN`
- codeunit/Codeunit7301.txt:132 [branch] `IF ("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::Movement) THEN`
- codeunit/Codeunit7301.txt:142 [branch] `IF Sign > 0 THEN BEGIN`
- codeunit/Codeunit7301.txt:143 [branch] `IF BinCode <> Location."Adjustment Bin Code" THEN BEGIN`
- codeunit/Codeunit7301.txt:148 [branch] `ELSE`
- codeunit/Codeunit7301.txt:149 [branch] `IF Location."Default Bin Selection" = Location."Default Bin Selection"::"Last-Used Bin" THEN`
- codeunit/Codeunit7301.txt:152 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7301.txt:153 [branch] `IF BinCode <> Location."Adjustment Bin Code" THEN`
- codeunit/Codeunit7301.txt:171 [branch] `IF WhseLNRequired THEN`
- codeunit/Codeunit7301.txt:172 [data_or_transaction] `FromBinContent.SETRANGE("Lot No. Filter","Lot No.");`
- codeunit/Codeunit7301.txt:173 [branch] `IF WhseSNRequired THEN`
- codeunit/Codeunit7301.txt:174 [data_or_transaction] `FromBinContent.SETRANGE("Serial No. Filter","Serial No.");`
- codeunit/Codeunit7301.txt:176 [data_or_transaction] `FromBinContent.CALCFIELDS("Quantity (Base)","Positive Adjmt. Qty. (Base)","Put-away Quantity (Base)");`
- codeunit/Codeunit7301.txt:177 [branch] `IF FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0 THEN BEGIN`
- codeunit/Codeunit7301.txt:180 [data_or_transaction] `WhseEntry2.SETRANGE("Item No.","Item No.");`
- codeunit/Codeunit7301.txt:181 [data_or_transaction] `WhseEntry2.SETRANGE("Bin Code","Bin Code");`
- codeunit/Codeunit7301.txt:182 [data_or_transaction] `WhseEntry2.SETRANGE("Location Code","Location Code");`
- codeunit/Codeunit7301.txt:183 [data_or_transaction] `WhseEntry2.SETRANGE("Variant Code","Variant Code");`
- codeunit/Codeunit7301.txt:184 [data_or_transaction] `WhseEntry2.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- codeunit/Codeunit7301.txt:185 [branch] `IF WhseLNRequired THEN`
- codeunit/Codeunit7301.txt:186 [data_or_transaction] `WhseEntry2.SETRANGE("Lot No.","Lot No.");`
- codeunit/Codeunit7301.txt:187 [branch] `IF WhseSNRequired THEN`
- codeunit/Codeunit7301.txt:188 [data_or_transaction] `WhseEntry2.SETRANGE("Serial No.","Serial No.");`
- codeunit/Codeunit7301.txt:192 [branch] `IF WhseEntry2."Qty. (Base)" + "Qty. (Base)" <> 0 THEN`
- codeunit/Codeunit7301.txt:195 [data_or_transaction] `FromBinContent.SETRANGE("Lot No. Filter");`
- codeunit/Codeunit7301.txt:196 [data_or_transaction] `FromBinContent.SETRANGE("Serial No. Filter");`
- codeunit/Codeunit7301.txt:197 [data_or_transaction] `FromBinContent.CALCFIELDS("Quantity (Base)");`
- codeunit/Codeunit7301.txt:198 [branch] `IF FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0 THEN`
- codeunit/Codeunit7301.txt:204 [branch] `END ELSE`
- codeunit/Codeunit7301.txt:205 [branch] `IF FromBinContent."Quantity (Base)" + "Qty. (Base)" < 0 THEN BEGIN`
- codeunit/Codeunit7301.txt:206 [data_or_transaction] `FromBinContent.CALCFIELDS(Quantity);`
- codeunit/Codeunit7301.txt:207 [branch] `IF FromBinContent.Quantity + Quantity = 0 THEN`
- codeunit/Codeunit7301.txt:209 [branch] `ELSE`
- codeunit/Codeunit7301.txt:228 [state_assignment] `WhseJnlLine2.Quantity := 0;`
- codeunit/Codeunit7301.txt:230 [branch] `IF WhseEntry2."Qty. (Base)" > ABS("Qty. (Base)") THEN BEGIN`
- codeunit/Codeunit7301.txt:233 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7301.txt:258 [branch] `IF ItemTrackingCode.GET(Item."Item Tracking Code") THEN`
- codeunit/Codeunit7301.txt:264 [branch] `IF WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.") THEN`
- codeunit/Codeunit7301.txt:265 [data_or_transaction] `ERROR(Text001,"Serial No.");`
- codeunit/Codeunit7301.txt:270 [data_or_transaction] `TESTFIELD("Expiration Date");`
- codeunit/Codeunit7301.txt:272 [branch] `IF (ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate) THEN`
- codeunit/Codeunit7301.txt:273 [data_or_transaction] `TESTFIELD("Expiration Date",ExistingExpDate)`
- codeunit/Codeunit7301.txt:278 [branch] `IF Quantity > 0 THEN BEGIN`
- codeunit/Codeunit7301.txt:279 [branch] `IF Bin.Empty THEN BEGIN`
- codeunit/Codeunit7301.txt:283 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7301.txt:285 [data_or_transaction] `WhseEntry2.SETRANGE("Bin Code","Bin Code");`
- codeunit/Codeunit7301.txt:286 [data_or_transaction] `WhseEntry2.SETRANGE("Location Code","Location Code");`
- codeunit/Codeunit7301.txt:288 [branch] `IF WhseEntry2."Qty. (Base)" = 0 THEN BEGIN`
- codeunit/Codeunit7301.txt:289 [branch] `IF NOT Bin.Empty THEN BEGIN`
- codeunit/Codeunit7301.txt:293 [branch] `END ELSE`
- codeunit/Codeunit7301.txt:294 [branch] `IF Bin.Empty THEN BEGIN`
- codeunit/Codeunit7301.txt:324 [branch] `IF WhseIntegrationMgt.IsOpenShopFloorBin("Location Code","Bin Code") THEN BEGIN`
- codeunit/Codeunit7301.txt:327 [branch] `END ELSE`
- codeunit/Codeunit7301.txt:329 [branch] `IF NOT Location."Directed Put-away and Pick" THEN BEGIN`
- codeunit/Codeunit7301.txt:330 [branch] `IF WMSMgt.CheckDefaultBin("Item No.","Variant Code","Location Code","Bin Code") THEN BEGIN`
- codeunit/Codeunit7301.txt:331 [branch] `IF Location."Default Bin Selection" = Location."Default Bin Selection"::"Last-Used Bin" THEN BEGIN`
- codeunit/Codeunit7301.txt:335 [branch] `END ELSE`
- codeunit/Codeunit7301.txt:355 [data_or_transaction] `BinContent.SETRANGE(Default,TRUE);`
- codeunit/Codeunit7301.txt:356 [data_or_transaction] `BinContent.SETRANGE("Location Code",LocationCode);`
- codeunit/Codeunit7301.txt:357 [data_or_transaction] `BinContent.SETRANGE("Item No.",ItemNo);`
- codeunit/Codeunit7301.txt:358 [data_or_transaction] `BinContent.SETRANGE("Variant Code",VariantCode);`
- codeunit/Codeunit7301.txt:359 [branch] `IF BinContent.FINDFIRST THEN`
- codeunit/Codeunit7301.txt:360 [branch] `IF BinContent."Bin Code" <> BinCode THEN BEGIN`
- codeunit/Codeunit7301.txt:365 [branch] `IF BinContent."Bin Code" <> BinCode THEN BEGIN`
- codeunit/Codeunit7301.txt:366 [data_or_transaction] `BinContent2.SETRANGE("Location Code",LocationCode);`
- codeunit/Codeunit7301.txt:367 [data_or_transaction] `BinContent2.SETRANGE("Item No.",ItemNo);`
- codeunit/Codeunit7301.txt:368 [data_or_transaction] `BinContent2.SETRANGE("Variant Code",VariantCode);`
- codeunit/Codeunit7301.txt:369 [data_or_transaction] `BinContent2.SETRANGE("Bin Code",BinCode);`
- codeunit/Codeunit7301.txt:381 [data_or_transaction] `BinContent.SETRANGE(Default,TRUE);`
- codeunit/Codeunit7301.txt:382 [data_or_transaction] `BinContent.SETRANGE("Location Code",LocationCode);`
- codeunit/Codeunit7301.txt:383 [data_or_transaction] `BinContent.SETRANGE("Item No.",ItemNo);`
- codeunit/Codeunit7301.txt:384 [data_or_transaction] `BinContent.SETRANGE("Variant Code",VariantCode);`
- codeunit/Codeunit7301.txt:385 [branch] `IF BinContent.FINDFIRST THEN BEGIN`
- codeunit/Codeunit7301.txt:394 [branch] `IF WhseReg."No." = 0 THEN BEGIN`
- codeunit/Codeunit7301.txt:396 [data_or_transaction, branch] `IF WhseReg.FIND('+') THEN`
- codeunit/Codeunit7301.txt:398 [branch] `ELSE`
- codeunit/Codeunit7301.txt:408 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7301.txt:413 [branch] `IF WhseEntryNo > WhseReg."To Entry No." THEN`
- codeunit/Codeunit7301.txt:429 [branch] `IF Location.Code <> LocationCode THEN`
- codeunit/Codeunit7301.txt:436 [branch] `IF Item.Description = Description2 THEN`
- codeunit/Codeunit7301.txt:443 [branch] `IF Item."No." <> ItemNo THEN`

### Codeunit 70 / CalculateInvoiceDiscount
Source: codeunit/Codeunit70.txt
- codeunit/Codeunit70.txt:48 [data_or_transaction] `PurchHeader.TESTFIELD("Vendor Posting Group");`
- codeunit/Codeunit70.txt:52 [data_or_transaction] `PurchLine2.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit70.txt:53 [data_or_transaction] `PurchLine2.SETRANGE("Document No.","Document No.");`
- codeunit/Codeunit70.txt:54 [data_or_transaction] `PurchLine2.SETFILTER(Type,'<>0');`
- codeunit/Codeunit70.txt:55 [data_or_transaction] `PurchLine2.SETRANGE("System-Created Entry",TRUE);`
- codeunit/Codeunit70.txt:56 [data_or_transaction] `PurchLine2.SETRANGE(Type,PurchLine2.Type::"G/L Account");`
- codeunit/Codeunit70.txt:57 [data_or_transaction] `PurchLine2.SETRANGE("No.",VendPostingGr."Service Charge Acc.");`
- codeunit/Codeunit70.txt:58 [data_or_transaction, branch] `IF PurchLine2.FINDSET(TRUE,FALSE) THEN`
- codeunit/Codeunit70.txt:59 [branch] `REPEAT`
- codeunit/Codeunit70.txt:60 [data_or_transaction] `PurchLine2.VALIDATE("Direct Unit Cost",0);`
- codeunit/Codeunit70.txt:64 [branch] `UNTIL PurchLine2.NEXT = 0;`
- codeunit/Codeunit70.txt:67 [data_or_transaction] `PurchLine2.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit70.txt:68 [data_or_transaction] `PurchLine2.SETRANGE("Document No.","Document No.");`
- codeunit/Codeunit70.txt:69 [data_or_transaction] `PurchLine2.SETFILTER(Type,'<>0');`
- codeunit/Codeunit70.txt:70 [data_or_transaction, branch] `IF PurchLine2.FIND('-') THEN;`
- codeunit/Codeunit70.txt:79 [branch] `IF NOT TemporaryHeader THEN`
- codeunit/Codeunit70.txt:82 [branch] `IF PurchHeader."Posting Date" = 0D THEN`
- codeunit/Codeunit70.txt:84 [branch] `ELSE`
- codeunit/Codeunit70.txt:90 [branch] `IF VendInvDisc."Service Charge" <> 0 THEN BEGIN`
- codeunit/Codeunit70.txt:91 [data_or_transaction] `VendPostingGr.TESTFIELD("Service Charge Acc.");`
- codeunit/Codeunit70.txt:92 [branch] `IF PurchHeader."Currency Code" = '' THEN`
- codeunit/Codeunit70.txt:94 [branch] `ELSE`
- codeunit/Codeunit70.txt:96 [branch] `IF TemporaryHeader THEN`
- codeunit/Codeunit70.txt:98 [branch] `IF NOT TempServiceChargeLine.ISEMPTY THEN BEGIN`
- codeunit/Codeunit70.txt:101 [branch] `IF PurchHeader."Prices Including VAT" THEN`
- codeunit/Codeunit70.txt:102 [data_or_transaction] `PurchLine2.VALIDATE(`
- codeunit/Codeunit70.txt:107 [branch] `ELSE`
- codeunit/Codeunit70.txt:108 [data_or_transaction] `PurchLine2.VALIDATE("Direct Unit Cost",VendInvDisc."Service Charge");`
- codeunit/Codeunit70.txt:110 [branch] `END ELSE BEGIN`
- codeunit/Codeunit70.txt:112 [data_or_transaction] `PurchLine2.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit70.txt:113 [data_or_transaction] `PurchLine2.SETRANGE("Document No.","Document No.");`
- codeunit/Codeunit70.txt:114 [data_or_transaction] `PurchLine2.FIND('+');`
- codeunit/Codeunit70.txt:116 [branch] `IF TemporaryHeader THEN`
- codeunit/Codeunit70.txt:120 [data_or_transaction] `PurchLine2.VALIDATE("No.",VendPostingGr."Service Charge Acc.");`
- codeunit/Codeunit70.txt:122 [data_or_transaction] `PurchLine2.VALIDATE(Quantity,1);`
- codeunit/Codeunit70.txt:126 [data_or_transaction] `PurchLine2.VALIDATE("Return Qty. to Ship",PurchLine2.Quantity)`
- codeunit/Codeunit70.txt:127 [branch] `ELSE`
- codeunit/Codeunit70.txt:128 [data_or_transaction] `PurchLine2.VALIDATE("Qty. to Receive",PurchLine2.Quantity);`
- codeunit/Codeunit70.txt:129 [branch] `IF PurchHeader."Prices Including VAT" THEN`
- codeunit/Codeunit70.txt:130 [data_or_transaction] `PurchLine2.VALIDATE(`
- codeunit/Codeunit70.txt:135 [branch] `ELSE`
- codeunit/Codeunit70.txt:136 [data_or_transaction] `PurchLine2.VALIDATE("Direct Unit Cost",VendInvDisc."Service Charge");`
- codeunit/Codeunit70.txt:141 [branch] `END ELSE`
- codeunit/Codeunit70.txt:142 [data_or_transaction, branch] `IF TempServiceChargeLine.FINDSET(FALSE,FALSE) THEN`
- codeunit/Codeunit70.txt:143 [branch] `REPEAT`
- codeunit/Codeunit70.txt:144 [branch] `IF (TempServiceChargeLine."Receipt No." = '') AND (TempServiceChargeLine."Qty. Rcd. Not Invoiced (Base)" = 0) THEN BEGIN`
- codeunit/Codeunit70.txt:146 [data_or_transaction] `PurchLine2.DELETE(TRUE);`
- codeunit/Codeunit70.txt:148 [branch] `UNTIL TempServiceChargeLine.NEXT = 0;`
- codeunit/Codeunit70.txt:150 [branch] `IF VendInvDiscRecExists(PurchHeader."Invoice Disc. Code") THEN BEGIN`
- codeunit/Codeunit70.txt:151 [branch] `IF InvDiscBase <> ChargeBase THEN`
- codeunit/Codeunit70.txt:157 [branch] `IF NOT TemporaryHeader THEN`

### Codeunit 70 / VendInvDiscRecExists
Source: codeunit/Codeunit70.txt
- codeunit/Codeunit70.txt:174 [data_or_transaction] `VendInvDisc.SETRANGE(Code,InvDiscCode);`

### Codeunit 70 / CalculateIncDiscForHeader
Source: codeunit/Codeunit70.txt
- codeunit/Codeunit70.txt:183 [branch] `IF NOT PurchSetup."Calc. Inv. Discount" THEN`

### Codeunit 7301 / Code
Source: codeunit/Codeunit7301.txt
- codeunit/Codeunit7301.txt:42 [branch] `IF ("Qty. (Absolute)" = 0) AND ("Qty. (Base)" = 0) AND (NOT "Phys. Inventory") THEN`
- codeunit/Codeunit7301.txt:45 [branch] `IF WhseEntryNo = 0 THEN BEGIN`
- codeunit/Codeunit7301.txt:47 [branch] `IF GlobalWhseEntry.FINDLAST THEN`
- codeunit/Codeunit7301.txt:51 [branch] `IF "From Bin Code" <> '' THEN BEGIN`
- codeunit/Codeunit7301.txt:53 [branch] `IF "To Bin Code" <> '' THEN BEGIN`
- codeunit/Codeunit7301.txt:58 [branch] `END ELSE`

### Codeunit 7301 / InitWhseEntry
Source: codeunit/Codeunit7301.txt
- codeunit/Codeunit7301.txt:78 [branch] `IF "Entry Type" <> "Entry Type"::Movement THEN BEGIN`
- codeunit/Codeunit7301.txt:79 [branch] `IF Sign >= 0 THEN`
- codeunit/Codeunit7301.txt:81 [branch] `ELSE`
- codeunit/Codeunit7301.txt:83 [branch] `END ELSE`
- codeunit/Codeunit7301.txt:99 [branch] `IF Location."Directed Put-away and Pick" THEN BEGIN`
- codeunit/Codeunit7301.txt:100 [state_assignment] `WhseEntry.Quantity := "Qty. (Absolute)" * Sign;`
- codeunit/Codeunit7301.txt:103 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7301.txt:104 [state_assignment] `WhseEntry.Quantity := "Qty. (Absolute, Base)" * Sign;`
- codeunit/Codeunit7301.txt:127 [branch] `IF OnMovement AND ("Entry Type" = "Entry Type"::Movement) THEN BEGIN`
- codeunit/Codeunit7301.txt:128 [branch] `IF "New Serial No." <> '' THEN`
- codeunit/Codeunit7301.txt:130 [branch] `IF "New Lot No." <> '' THEN`
- codeunit/Codeunit7301.txt:132 [branch] `IF ("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::Movement) THEN`
- codeunit/Codeunit7301.txt:142 [branch] `IF Sign > 0 THEN BEGIN`
- codeunit/Codeunit7301.txt:143 [branch] `IF BinCode <> Location."Adjustment Bin Code" THEN BEGIN`
- codeunit/Codeunit7301.txt:148 [branch] `ELSE`
- codeunit/Codeunit7301.txt:149 [branch] `IF Location."Default Bin Selection" = Location."Default Bin Selection"::"Last-Used Bin" THEN`
- codeunit/Codeunit7301.txt:152 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7301.txt:153 [branch] `IF BinCode <> Location."Adjustment Bin Code" THEN`

### Codeunit 7301 / DeleteFromBinContent
Source: codeunit/Codeunit7301.txt
- codeunit/Codeunit7301.txt:171 [branch] `IF WhseLNRequired THEN`
- codeunit/Codeunit7301.txt:172 [data_or_transaction] `FromBinContent.SETRANGE("Lot No. Filter","Lot No.");`
- codeunit/Codeunit7301.txt:173 [branch] `IF WhseSNRequired THEN`
- codeunit/Codeunit7301.txt:174 [data_or_transaction] `FromBinContent.SETRANGE("Serial No. Filter","Serial No.");`
- codeunit/Codeunit7301.txt:176 [data_or_transaction] `FromBinContent.CALCFIELDS("Quantity (Base)","Positive Adjmt. Qty. (Base)","Put-away Quantity (Base)");`
- codeunit/Codeunit7301.txt:177 [branch] `IF FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0 THEN BEGIN`
- codeunit/Codeunit7301.txt:180 [data_or_transaction] `WhseEntry2.SETRANGE("Item No.","Item No.");`
- codeunit/Codeunit7301.txt:181 [data_or_transaction] `WhseEntry2.SETRANGE("Bin Code","Bin Code");`
- codeunit/Codeunit7301.txt:182 [data_or_transaction] `WhseEntry2.SETRANGE("Location Code","Location Code");`
- codeunit/Codeunit7301.txt:183 [data_or_transaction] `WhseEntry2.SETRANGE("Variant Code","Variant Code");`
- codeunit/Codeunit7301.txt:184 [data_or_transaction] `WhseEntry2.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- codeunit/Codeunit7301.txt:185 [branch] `IF WhseLNRequired THEN`
- codeunit/Codeunit7301.txt:186 [data_or_transaction] `WhseEntry2.SETRANGE("Lot No.","Lot No.");`
- codeunit/Codeunit7301.txt:187 [branch] `IF WhseSNRequired THEN`
- codeunit/Codeunit7301.txt:188 [data_or_transaction] `WhseEntry2.SETRANGE("Serial No.","Serial No.");`
- codeunit/Codeunit7301.txt:192 [branch] `IF WhseEntry2."Qty. (Base)" + "Qty. (Base)" <> 0 THEN`
- codeunit/Codeunit7301.txt:195 [data_or_transaction] `FromBinContent.SETRANGE("Lot No. Filter");`
- codeunit/Codeunit7301.txt:196 [data_or_transaction] `FromBinContent.SETRANGE("Serial No. Filter");`
- codeunit/Codeunit7301.txt:197 [data_or_transaction] `FromBinContent.CALCFIELDS("Quantity (Base)");`
- codeunit/Codeunit7301.txt:198 [branch] `IF FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0 THEN`
- codeunit/Codeunit7301.txt:204 [branch] `END ELSE`
- codeunit/Codeunit7301.txt:205 [branch] `IF FromBinContent."Quantity (Base)" + "Qty. (Base)" < 0 THEN BEGIN`
- codeunit/Codeunit7301.txt:206 [data_or_transaction] `FromBinContent.CALCFIELDS(Quantity);`
- codeunit/Codeunit7301.txt:207 [branch] `IF FromBinContent.Quantity + Quantity = 0 THEN`
- codeunit/Codeunit7301.txt:209 [branch] `ELSE`

### Codeunit 7301 / RegisterRoundResidual
Source: codeunit/Codeunit7301.txt
- codeunit/Codeunit7301.txt:228 [state_assignment] `WhseJnlLine2.Quantity := 0;`
- codeunit/Codeunit7301.txt:230 [branch] `IF WhseEntry2."Qty. (Base)" > ABS("Qty. (Base)") THEN BEGIN`
- codeunit/Codeunit7301.txt:233 [branch] `END ELSE BEGIN`

### Codeunit 7301 / InsertWhseEntry
Source: codeunit/Codeunit7301.txt
- codeunit/Codeunit7301.txt:258 [branch] `IF ItemTrackingCode.GET(Item."Item Tracking Code") THEN`
- codeunit/Codeunit7301.txt:264 [branch] `IF WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.") THEN`
- codeunit/Codeunit7301.txt:265 [data_or_transaction] `ERROR(Text001,"Serial No.");`
- codeunit/Codeunit7301.txt:270 [data_or_transaction] `TESTFIELD("Expiration Date");`
- codeunit/Codeunit7301.txt:272 [branch] `IF (ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate) THEN`
- codeunit/Codeunit7301.txt:273 [data_or_transaction] `TESTFIELD("Expiration Date",ExistingExpDate)`
- codeunit/Codeunit7301.txt:278 [branch] `IF Quantity > 0 THEN BEGIN`
- codeunit/Codeunit7301.txt:279 [branch] `IF Bin.Empty THEN BEGIN`
- codeunit/Codeunit7301.txt:283 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7301.txt:285 [data_or_transaction] `WhseEntry2.SETRANGE("Bin Code","Bin Code");`
- codeunit/Codeunit7301.txt:286 [data_or_transaction] `WhseEntry2.SETRANGE("Location Code","Location Code");`
- codeunit/Codeunit7301.txt:288 [branch] `IF WhseEntry2."Qty. (Base)" = 0 THEN BEGIN`
- codeunit/Codeunit7301.txt:289 [branch] `IF NOT Bin.Empty THEN BEGIN`
- codeunit/Codeunit7301.txt:293 [branch] `END ELSE`
- codeunit/Codeunit7301.txt:294 [branch] `IF Bin.Empty THEN BEGIN`

### Codeunit 7301 / InsertToBinContent
Source: codeunit/Codeunit7301.txt
- codeunit/Codeunit7301.txt:324 [branch] `IF WhseIntegrationMgt.IsOpenShopFloorBin("Location Code","Bin Code") THEN BEGIN`
- codeunit/Codeunit7301.txt:327 [branch] `END ELSE`
- codeunit/Codeunit7301.txt:329 [branch] `IF NOT Location."Directed Put-away and Pick" THEN BEGIN`
- codeunit/Codeunit7301.txt:330 [branch] `IF WMSMgt.CheckDefaultBin("Item No.","Variant Code","Location Code","Bin Code") THEN BEGIN`
- codeunit/Codeunit7301.txt:331 [branch] `IF Location."Default Bin Selection" = Location."Default Bin Selection"::"Last-Used Bin" THEN BEGIN`
- codeunit/Codeunit7301.txt:335 [branch] `END ELSE`

### Codeunit 7301 / UpdateDefaultBinContent
Source: codeunit/Codeunit7301.txt
- codeunit/Codeunit7301.txt:355 [data_or_transaction] `BinContent.SETRANGE(Default,TRUE);`
- codeunit/Codeunit7301.txt:356 [data_or_transaction] `BinContent.SETRANGE("Location Code",LocationCode);`
- codeunit/Codeunit7301.txt:357 [data_or_transaction] `BinContent.SETRANGE("Item No.",ItemNo);`
- codeunit/Codeunit7301.txt:358 [data_or_transaction] `BinContent.SETRANGE("Variant Code",VariantCode);`
- codeunit/Codeunit7301.txt:359 [branch] `IF BinContent.FINDFIRST THEN`
- codeunit/Codeunit7301.txt:360 [branch] `IF BinContent."Bin Code" <> BinCode THEN BEGIN`
- codeunit/Codeunit7301.txt:365 [branch] `IF BinContent."Bin Code" <> BinCode THEN BEGIN`
- codeunit/Codeunit7301.txt:366 [data_or_transaction] `BinContent2.SETRANGE("Location Code",LocationCode);`
- codeunit/Codeunit7301.txt:367 [data_or_transaction] `BinContent2.SETRANGE("Item No.",ItemNo);`
- codeunit/Codeunit7301.txt:368 [data_or_transaction] `BinContent2.SETRANGE("Variant Code",VariantCode);`
- codeunit/Codeunit7301.txt:369 [data_or_transaction] `BinContent2.SETRANGE("Bin Code",BinCode);`

### Codeunit 7301 / DeleteDefaultBinContent
Source: codeunit/Codeunit7301.txt
- codeunit/Codeunit7301.txt:381 [data_or_transaction] `BinContent.SETRANGE(Default,TRUE);`
- codeunit/Codeunit7301.txt:382 [data_or_transaction] `BinContent.SETRANGE("Location Code",LocationCode);`
- codeunit/Codeunit7301.txt:383 [data_or_transaction] `BinContent.SETRANGE("Item No.",ItemNo);`
- codeunit/Codeunit7301.txt:384 [data_or_transaction] `BinContent.SETRANGE("Variant Code",VariantCode);`
- codeunit/Codeunit7301.txt:385 [branch] `IF BinContent.FINDFIRST THEN BEGIN`

### Codeunit 7301 / InsertWhseReg
Source: codeunit/Codeunit7301.txt
- codeunit/Codeunit7301.txt:394 [branch] `IF WhseReg."No." = 0 THEN BEGIN`
- codeunit/Codeunit7301.txt:396 [data_or_transaction, branch] `IF WhseReg.FIND('+') THEN`
- codeunit/Codeunit7301.txt:398 [branch] `ELSE`
- codeunit/Codeunit7301.txt:408 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7301.txt:413 [branch] `IF WhseEntryNo > WhseReg."To Entry No." THEN`

### Codeunit 7301 / GetBin
Source: codeunit/Codeunit7301.txt

### Codeunit 7301 / GetLocation
Source: codeunit/Codeunit7301.txt
- codeunit/Codeunit7301.txt:429 [branch] `IF Location.Code <> LocationCode THEN`

### Codeunit 7301 / GetItemDescription
Source: codeunit/Codeunit7301.txt
- codeunit/Codeunit7301.txt:436 [branch] `IF Item.Description = Description2 THEN`

### Codeunit 7301 / GetItem
Source: codeunit/Codeunit7301.txt
- codeunit/Codeunit7301.txt:443 [branch] `IF Item."No." <> ItemNo THEN`

### Codeunit 7301 / SetWhseRegister
Source: codeunit/Codeunit7301.txt

### Codeunit 7301 / GetWhseRegister
Source: codeunit/Codeunit7301.txt

## Conditional structure (static AST, not runtime reachability)
- Codeunit 90 / PostItemJnlLine: IF=43, CASE=0, diagnostics=[]
- Codeunit 90 / PostItemChargePerOrder: IF=8, CASE=0, diagnostics=[]
- Codeunit 90 / PostItemChargePerRcpt: IF=5, CASE=0, diagnostics=[]
- Codeunit 90 / PostItemChargePerRetShpt: IF=4, CASE=0, diagnostics=[]
- Codeunit 90 / PostItemChargePerTransfer: IF=4, CASE=0, diagnostics=[]
- Codeunit 90 / PostItemChargePerITTransfer: IF=2, CASE=0, diagnostics=[]
- Codeunit 90 / PostItemChargePerSalesShpt: IF=5, CASE=0, diagnostics=[]
- Codeunit 90 / PostItemChargePerRetRcpt: IF=5, CASE=0, diagnostics=[]
- Codeunit 90 / PostAssocItemJnlLine: IF=4, CASE=0, diagnostics=[]
- Codeunit 90 / UpdateAssocOrder: IF=3, CASE=0, diagnostics=[]
- Codeunit 90 / FillInvPostingBuffer: IF=18, CASE=2, diagnostics=[]
- Codeunit 90 / UpdInvPostingBuffer: IF=4, CASE=0, diagnostics=[]
- Codeunit 90 / InsertPrepmtAdjInvPostingBuf: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / FillPrepmtAdjInvPostingBuffer: IF=2, CASE=0, diagnostics=[]
- Codeunit 90 / DivideAmount: IF=13, CASE=0, diagnostics=[]
- Codeunit 90 / RoundAmount: IF=6, CASE=0, diagnostics=[]
- Codeunit 90 / InvoiceRounding: IF=4, CASE=0, diagnostics=[]
- Codeunit 90 / GetPurchLines: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / SumPurchLinesTemp: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / SumPurchLines2: IF=9, CASE=1, diagnostics=[]
- Codeunit 90 / TestDeleteHeader: IF=9, CASE=0, diagnostics=[]
- Codeunit 90 / DeleteHeader: IF=6, CASE=0, diagnostics=[]
- Codeunit 90 / UpdateBlanketOrderLine: IF=13, CASE=1, diagnostics=[]
- Codeunit 90 / UpdatePurchaseHeader: IF=0, CASE=1, diagnostics=[]
- Codeunit 90 / CopyCommentLines: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / CheckDim: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / CheckDimComb: IF=4, CASE=0, diagnostics=[]
- Codeunit 90 / CheckDimValuePosting: IF=3, CASE=0, diagnostics=[]
- Codeunit 90 / CopyAprvlToTempApprvl: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / DeleteItemChargeAssgnt: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / UpdateItemChargeAssgnt: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / UpdatePurchOrderChargeAssgnt: IF=5, CASE=0, diagnostics=[]
- Codeunit 90 / UpdatePurchChargeAssgntLines: IF=3, CASE=0, diagnostics=[]
- Codeunit 90 / CopyAndCheckItemCharge: IF=22, CASE=0, diagnostics=[]
- Codeunit 90 / GetItemChargeLine: IF=3, CASE=0, diagnostics=[]
- Codeunit 90 / OnlyAssgntPosting: IF=5, CASE=0, diagnostics=[]
- Codeunit 90 / CalcQtyToInvoice: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / GetGLSetup: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / CheckWarehouse: IF=10, CASE=1, diagnostics=[]
- Codeunit 90 / CreateWhseJnlLine: IF=0, CASE=1, diagnostics=[]
- Codeunit 90 / WhseHandlingRequired: IF=4, CASE=0, diagnostics=[]
- Codeunit 90 / GetLocation: IF=2, CASE=0, diagnostics=[]
- Codeunit 90 / InsertRcptEntryRelation: IF=3, CASE=0, diagnostics=[]
- Codeunit 90 / InsertReturnEntryRelation: IF=3, CASE=0, diagnostics=[]
- Codeunit 90 / CheckTrackingSpecification: IF=8, CASE=0, diagnostics=[]
- Codeunit 90 / GetTrackingQuantities: IF=4, CASE=1, diagnostics=[]
- Codeunit 90 / SaveInvoiceSpecification: IF=3, CASE=0, diagnostics=[]
- Codeunit 90 / InsertTrackingSpecification: IF=2, CASE=0, diagnostics=[]
- Codeunit 90 / InsertValueEntryRelation: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / PostItemCharge: IF=4, CASE=0, diagnostics=[]
- Codeunit 90 / SaveTempWhseSplitSpec: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / TransferReservToItemJnlLine: IF=5, CASE=0, diagnostics=[]
- Codeunit 90 / CopySalesCommentLines: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / GetNextPurchline: IF=3, CASE=0, diagnostics=[]
- Codeunit 90 / CreatePrepmtLines: IF=11, CASE=1, diagnostics=[]
- Codeunit 90 / InsertedPrepmtVATBaseToDeduct: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / DividePrepmtAmountLCY: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / UpdatePrepmtAmountInvBuf: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / AdjustPrepmtAmountLCY: IF=8, CASE=0, diagnostics=[]
- Codeunit 90 / GetQtyToInvoice: IF=2, CASE=0, diagnostics=[]
- Codeunit 90 / UpdatePrepmtPurchLineWithRounding: IF=7, CASE=0, diagnostics=[]
- Codeunit 90 / DecrementPrepmtAmtInvLCY: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / AdjustFinalInvWith100PctPrepmt: IF=3, CASE=0, diagnostics=[]
- Codeunit 90 / MergePurchLines: IF=2, CASE=0, diagnostics=[]
- Codeunit 90 / InsertICGenJnlLine: IF=5, CASE=0, diagnostics=[]
- Codeunit 90 / PostICGenJnl: IF=2, CASE=0, diagnostics=[]
- Codeunit 90 / TestGetRcptPPmtAmtToDeduct: IF=7, CASE=0, diagnostics=[]
- Codeunit 90 / AdjustInvLineWith100PctPrepmt: IF=3, CASE=0, diagnostics=[]
- Codeunit 90 / ArchiveUnpostedOrder: IF=4, CASE=0, diagnostics=[]
- Codeunit 90 / PostItemJrnlLineJobConsumption: IF=10, CASE=0, diagnostics=[]
- Codeunit 90 / GetNextItemLedgEntryNo: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / ItemLedgerEntryExist: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / LockTables: IF=2, CASE=0, diagnostics=[]
- Codeunit 90 / MAX: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / SortLines: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / CreateJobPurchLine: IF=2, CASE=0, diagnostics=[]
- Codeunit 90 / RevertWarehouseEntry: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / CreatePositiveEntry: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / InitProgressWindow: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / UpdateQtyPerUnitOfMeasure: IF=2, CASE=0, diagnostics=[]
- Codeunit 90 / UpdateQtyToBeInvoiced: IF=3, CASE=0, diagnostics=[]
- Codeunit 90 / UpdateRemainingQtyToBeInvoiced: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / GetCountryCode: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / GetCountryRegionCode: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / CheckItemReservDisruption: IF=3, CASE=0, diagnostics=[]
- Codeunit 90 / DeleteReservationEntryRelateJobNo: IF=3, CASE=0, diagnostics=[]
- Codeunit 90 / CheckCertificateOfSupplyStatus: IF=2, CASE=0, diagnostics=[]
- Codeunit 90 / CheckSalesCertificateOfSupplyStatus: IF=2, CASE=0, diagnostics=[]
- Codeunit 90 / GetSign: IF=1, CASE=0, diagnostics=[]
- Codeunit 90 / CheckGudangWMS: IF=2, CASE=0, diagnostics=[]
- Codeunit 5763 / Code: IF=9, CASE=0, diagnostics=[]
- Codeunit 5763 / InitSourceDocumentHeader: IF=17, CASE=0, diagnostics=[]
- Codeunit 5763 / InitSourceDocumentLines: IF=0, CASE=1, diagnostics=[]
- Codeunit 5763 / PostSourceDocument: IF=16, CASE=5, diagnostics=[]
- Codeunit 5763 / PrintReport: IF=0, CASE=1, diagnostics=[]
- Codeunit 5763 / PostUpdateWhseDocuments: IF=3, CASE=0, diagnostics=[]
- Codeunit 5763 / GetResultMessage: IF=2, CASE=0, diagnostics=[]
- Codeunit 5763 / CreatePostedShptHeader: IF=2, CASE=0, diagnostics=[]
- Codeunit 5763 / CreatePostedShptLine: IF=1, CASE=1, diagnostics=[]
- Codeunit 5763 / UpdateWhseShptLineBuf: IF=1, CASE=0, diagnostics=[]
- Codeunit 5763 / PostWhseJnlLine: IF=2, CASE=0, diagnostics=[]
- Codeunit 5763 / CreateWhseJnlLine: IF=1, CASE=1, diagnostics=[]
- Codeunit 5763 / GetItemUnitOfMeasure2: IF=2, CASE=0, diagnostics=[]
- Codeunit 5763 / GetLocation: IF=2, CASE=0, diagnostics=[]
- Codeunit 5763 / EnsureAuthorization: IF=2, CASE=0, diagnostics=[]
- Codeunit 5763 / CheckItemTrkgPicked: IF=5, CASE=0, diagnostics=[]
- Codeunit 5763 / HandleSalesLine: IF=18, CASE=0, diagnostics=[]
- Codeunit 5763 / HandlePurchaseLine: IF=12, CASE=0, diagnostics=[]
- Codeunit 5763 / HandleTransferLine: IF=7, CASE=0, diagnostics=[]
- Codeunit 5763 / HandleServiceLine: IF=9, CASE=0, diagnostics=[]
- Codeunit 5763 / ModifyIfDifferent: IF=1, CASE=0, diagnostics=[]
- Codeunit 5763 / UpdatePostingDateBatch: IF=4, CASE=0, diagnostics=[]
- Codeunit 5763 / CheckDeptMAS: IF=3, CASE=0, diagnostics=[]
- Codeunit 70 / CalculateInvoiceDiscount: IF=16, CASE=0, diagnostics=[]
- Codeunit 70 / CalculateIncDiscForHeader: IF=1, CASE=0, diagnostics=[]
- Codeunit 7301 / Code: IF=4, CASE=0, diagnostics=[]
- Codeunit 7301 / InitWhseEntry: IF=12, CASE=0, diagnostics=[]
- Codeunit 7301 / DeleteFromBinContent: IF=10, CASE=0, diagnostics=[]
- Codeunit 7301 / RegisterRoundResidual: IF=1, CASE=0, diagnostics=[]
- Codeunit 7301 / InsertWhseEntry: IF=10, CASE=0, diagnostics=[]
- Codeunit 7301 / InsertToBinContent: IF=4, CASE=0, diagnostics=[]
- Codeunit 7301 / UpdateDefaultBinContent: IF=3, CASE=0, diagnostics=[]
- Codeunit 7301 / DeleteDefaultBinContent: IF=1, CASE=0, diagnostics=[]
- Codeunit 7301 / InsertWhseReg: IF=3, CASE=0, diagnostics=[]
- Codeunit 7301 / GetBin: IF=1, CASE=0, diagnostics=[]
- Codeunit 7301 / GetLocation: IF=1, CASE=0, diagnostics=[]
- Codeunit 7301 / GetItemDescription: IF=1, CASE=0, diagnostics=[]
- Codeunit 7301 / GetItem: IF=1, CASE=0, diagnostics=[]

## Typed record operations (explicit receivers only)
- codeunit/Codeunit90.txt:106 Rec_PL.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:109 Rec_PL.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:395 SalesOrderHeader.TESTFIELD => Table 36 (typed_record)
- codeunit/Codeunit90.txt:399 SalesOrderHeader.TESTFIELD => Table 36 (typed_record)
- codeunit/Codeunit90.txt:453 ICPartner.TESTFIELD => Table 413 (typed_record)
- codeunit/Codeunit90.txt:455 ICPartner.TESTFIELD => Table 413 (typed_record)
- codeunit/Codeunit90.txt:709 PurchCrMemoHeader.INSERT => Table 124 (typed_record)
- codeunit/Codeunit90.txt:751 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:759 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:761 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:762 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:769 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:770 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:771 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:774 FA.TESTFIELD => Table 5600 (typed_record)
- codeunit/Codeunit90.txt:777 FA.TESTFIELD => Table 5600 (typed_record)
- codeunit/Codeunit90.txt:780 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:781 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:782 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:783 DeprBook.TESTFIELD => Table 5611 (typed_record)
- codeunit/Codeunit90.txt:786 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:787 DeprBook.TESTFIELD => Table 5611 (typed_record)
- codeunit/Codeunit90.txt:791 FASetup.TESTFIELD => Table 5603 (typed_record)
- codeunit/Codeunit90.txt:794 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:795 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:796 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:797 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:798 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:799 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:800 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:801 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:802 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:803 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:804 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:809 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:813 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:814 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:815 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:818 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:822 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:823 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:824 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:865 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:866 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:867 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:868 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:871 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:926 ReturnShptLine.TESTFIELD => Table 6651 (typed_record)
- codeunit/Codeunit90.txt:927 ReturnShptLine.TESTFIELD => Table 6651 (typed_record)
- codeunit/Codeunit90.txt:928 ReturnShptLine.TESTFIELD => Table 6651 (typed_record)
- codeunit/Codeunit90.txt:929 ReturnShptLine.TESTFIELD => Table 6651 (typed_record)
- codeunit/Codeunit90.txt:930 ReturnShptLine.TESTFIELD => Table 6651 (typed_record)
- codeunit/Codeunit90.txt:931 ReturnShptLine.TESTFIELD => Table 6651 (typed_record)
- codeunit/Codeunit90.txt:932 ReturnShptLine.TESTFIELD => Table 6651 (typed_record)
- codeunit/Codeunit90.txt:933 ReturnShptLine.TESTFIELD => Table 6651 (typed_record)
- codeunit/Codeunit90.txt:934 ReturnShptLine.TESTFIELD => Table 6651 (typed_record)
- codeunit/Codeunit90.txt:1017 PurchRcptLine.TESTFIELD => Table 121 (typed_record)
- codeunit/Codeunit90.txt:1018 PurchRcptLine.TESTFIELD => Table 121 (typed_record)
- codeunit/Codeunit90.txt:1019 PurchRcptLine.TESTFIELD => Table 121 (typed_record)
- codeunit/Codeunit90.txt:1020 PurchRcptLine.TESTFIELD => Table 121 (typed_record)
- codeunit/Codeunit90.txt:1021 PurchRcptLine.TESTFIELD => Table 121 (typed_record)
- codeunit/Codeunit90.txt:1022 PurchRcptLine.TESTFIELD => Table 121 (typed_record)
- codeunit/Codeunit90.txt:1023 PurchRcptLine.TESTFIELD => Table 121 (typed_record)
- codeunit/Codeunit90.txt:1024 PurchRcptLine.TESTFIELD => Table 121 (typed_record)
- codeunit/Codeunit90.txt:1025 PurchRcptLine.TESTFIELD => Table 121 (typed_record)
- codeunit/Codeunit90.txt:1075 GLAcc.TESTFIELD => Table 15 (typed_record)
- codeunit/Codeunit5763.txt:105 WhseShptHeader.TESTFIELD => Table 7320 (typed_record)
- codeunit/Codeunit5763.txt:107 WhseShptHeader.TESTFIELD => Table 7320 (typed_record)
- codeunit/Codeunit5763.txt:188 SalesHeader.VALIDATE => Table 36 (typed_record)
- codeunit/Codeunit5763.txt:234 PurchHeader.VALIDATE => Table 38 (typed_record)
- codeunit/Codeunit5763.txt:263 TransHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit5763.txt:304 ServiceHeader.VALIDATE => Table 5900 (typed_record)
- codeunit/Codeunit5763.txt:361 SalesHeader.VALIDATE => Table 36 (typed_record)
- codeunit/Codeunit5763.txt:504 ReportSelection.TESTFIELD => Table 77 (typed_record)
- codeunit/Codeunit5763.txt:541 WhseShptLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:926 SalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:931 SalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:938 SalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:940 SalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:955 AsmHeader.MODIFY => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:974 SalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:976 SalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:977 SalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:1001 PurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:1003 PurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:1010 PurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:1012 PurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:1035 PurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:1037 PurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:1038 PurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:1061 TransLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:1076 TransLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:1077 TransLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:1101 ServLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:1104 ServLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:1105 ServLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:1126 ServLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:1127 ServLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:1128 ServLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:1178 SalesHeader.VALIDATE => Table 36 (typed_record)
- codeunit/Codeunit90.txt:2486 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:2694 ReturnShptLine.TESTFIELD => Table 6651 (typed_record)
- codeunit/Codeunit90.txt:2894 SalesShptLine.TESTFIELD => Table 111 (typed_record)
- codeunit/Codeunit90.txt:2957 ReturnRcptLine.TESTFIELD => Table 6661 (typed_record)
- codeunit/Codeunit90.txt:3187 GenPostingSetup.TESTFIELD => Table 252 (typed_record)
- codeunit/Codeunit90.txt:3190 GenPostingSetup.TESTFIELD => Table 252 (typed_record)
- codeunit/Codeunit90.txt:3261 GenPostingSetup.TESTFIELD => Table 252 (typed_record)
- codeunit/Codeunit90.txt:3264 GenPostingSetup.TESTFIELD => Table 252 (typed_record)
- codeunit/Codeunit90.txt:3336 GenPostingSetup.TESTFIELD => Table 252 (typed_record)
- codeunit/Codeunit90.txt:3344 GenPostingSetup.TESTFIELD => Table 252 (typed_record)
- codeunit/Codeunit90.txt:3456 Currency.TESTFIELD => Table 4 (typed_record)
- codeunit/Codeunit90.txt:3682 Currency.TESTFIELD => Table 4 (typed_record)
- codeunit/Codeunit90.txt:3693 VendPostingGr.TESTFIELD => Table 93 (typed_record)
- codeunit/Codeunit90.txt:3867 SourceCodeSetup.TESTFIELD => Table 242 (typed_record)
- codeunit/Codeunit90.txt:3988 PurchCrMemoHeader.INSERT => Table 124 (typed_record)
- codeunit/Codeunit90.txt:4032 BlanketOrderPurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:4033 BlanketOrderPurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:4034 BlanketOrderPurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:4477 PurchLine2.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:4485 PurchLine2.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:4737 Location.TESTFIELD => Table 14 (typed_record)
- codeunit/Codeunit90.txt:5307 GenPostingSetup.TESTFIELD => Table 252 (typed_record)
- codeunit/Codeunit90.txt:5322 TempPrepmtPurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5324 TempPrepmtPurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5336 TempPrepmtPurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5339 TempPrepmtPurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5340 TempPrepmtPurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5344 TempPrepmtPurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5345 TempPrepmtPurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5715 PurchHeader.TESTFIELD => Table 38 (typed_record)
- codeunit/Codeunit90.txt:5716 PurchHeader.TESTFIELD => Table 38 (typed_record)
- codeunit/Codeunit90.txt:5717 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:5722 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5729 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5730 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5740 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5741 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5747 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5748 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5750 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5787 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:48 PurchHeader.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:60 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:91 VendPostingGr.TESTFIELD => Table 93 (typed_record)
- codeunit/Codeunit70.txt:102 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:108 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:120 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:122 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:126 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:128 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:130 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:136 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:146 PurchLine2.DELETE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:105 WhseShptHeader.TESTFIELD => Table 7320 (typed_record)
- codeunit/Codeunit5763.txt:107 WhseShptHeader.TESTFIELD => Table 7320 (typed_record)
- codeunit/Codeunit5763.txt:188 SalesHeader.VALIDATE => Table 36 (typed_record)
- codeunit/Codeunit5763.txt:234 PurchHeader.VALIDATE => Table 38 (typed_record)
- codeunit/Codeunit5763.txt:263 TransHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit5763.txt:304 ServiceHeader.VALIDATE => Table 5900 (typed_record)
- codeunit/Codeunit5763.txt:361 SalesHeader.VALIDATE => Table 36 (typed_record)
- codeunit/Codeunit5763.txt:504 ReportSelection.TESTFIELD => Table 77 (typed_record)
- codeunit/Codeunit5763.txt:541 WhseShptLine2.VALIDATE => Table 7321 (typed_record)
- codeunit/Codeunit5763.txt:926 SalesLine.VALIDATE => Table 37 (typed_record)
- codeunit/Codeunit5763.txt:931 SalesLine.VALIDATE => Table 37 (typed_record)
- codeunit/Codeunit5763.txt:938 SalesLine.VALIDATE => Table 37 (typed_record)
- codeunit/Codeunit5763.txt:940 SalesLine.VALIDATE => Table 37 (typed_record)
- codeunit/Codeunit5763.txt:955 AsmHeader.MODIFY => Table 900 (typed_record)
- codeunit/Codeunit5763.txt:974 SalesLine.VALIDATE => Table 37 (typed_record)
- codeunit/Codeunit5763.txt:976 SalesLine.VALIDATE => Table 37 (typed_record)
- codeunit/Codeunit5763.txt:977 SalesLine.VALIDATE => Table 37 (typed_record)
- codeunit/Codeunit5763.txt:1001 PurchLine.VALIDATE => Table 39 (typed_record)
- codeunit/Codeunit5763.txt:1003 PurchLine.VALIDATE => Table 39 (typed_record)
- codeunit/Codeunit5763.txt:1010 PurchLine.VALIDATE => Table 39 (typed_record)
- codeunit/Codeunit5763.txt:1012 PurchLine.VALIDATE => Table 39 (typed_record)
- codeunit/Codeunit5763.txt:1035 PurchLine.VALIDATE => Table 39 (typed_record)
- codeunit/Codeunit5763.txt:1037 PurchLine.VALIDATE => Table 39 (typed_record)
- codeunit/Codeunit5763.txt:1038 PurchLine.VALIDATE => Table 39 (typed_record)
- codeunit/Codeunit5763.txt:1061 TransLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit5763.txt:1076 TransLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit5763.txt:1077 TransLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit5763.txt:1101 ServLine.VALIDATE => Table 5902 (typed_record)
- codeunit/Codeunit5763.txt:1104 ServLine.VALIDATE => Table 5902 (typed_record)
- codeunit/Codeunit5763.txt:1105 ServLine.VALIDATE => Table 5902 (typed_record)
- codeunit/Codeunit5763.txt:1126 ServLine.VALIDATE => Table 5902 (typed_record)
- codeunit/Codeunit5763.txt:1127 ServLine.VALIDATE => Table 5902 (typed_record)
- codeunit/Codeunit5763.txt:1128 ServLine.VALIDATE => Table 5902 (typed_record)
- codeunit/Codeunit5763.txt:1178 SalesHeader.VALIDATE => Table 36 (typed_record)
- codeunit/Codeunit70.txt:48 PurchHeader.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:60 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:91 VendPostingGr.TESTFIELD => Table 93 (typed_record)
- codeunit/Codeunit70.txt:102 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:108 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:120 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:122 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:126 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:128 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:130 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:136 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:146 PurchLine2.DELETE => None (unresolved_record_receiver)

## Branch-associated source effects (static containment, not executed paths)
- codeunit/Codeunit90.txt:2381 [if_true @2380] CheckApplToItemEntry AND (NOT IsServiceItem) => TESTFIELD("Appl.-to Item Entry");
- codeunit/Codeunit90.txt:2457 [if_true @2455] TempItemChargeAssgntPurch.FIND('-') => TESTFIELD("Allow Item Charge Assignment");
- codeunit/Codeunit90.txt:2632 [if_true @2629] NOT PurchRcptLine.GET(
           TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAssg => ERROR(Text014);
- codeunit/Codeunit90.txt:2669 [if_false @2648] TempItemLedgEntry.FINDSET => ERROR(Text042)
- codeunit/Codeunit90.txt:2734 [if_false @2713] TempItemLedgEntry.FINDSET => ERROR(Text042)
- codeunit/Codeunit90.txt:2872 [if_false @2851] TempItemLedgEntry.FINDSET => ERROR(Text042);
- codeunit/Codeunit90.txt:2893 [if_true @2890] NOT SalesShptLine.GET(
           TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAssg => ERROR(Text042);
- codeunit/Codeunit90.txt:2931 [if_false @2910] TempItemLedgEntry.FINDSET => ERROR(Text042)
- codeunit/Codeunit90.txt:2956 [if_true @2953] NOT ReturnRcptLine.GET(
           TempItemChargeAssgntPurch."Applies-to Doc. No.",TempItemChargeAss => ERROR(Text042);
- codeunit/Codeunit90.txt:2993 [if_false @2972] TempItemLedgEntry.FINDSET => ERROR(Text042)
- codeunit/Codeunit90.txt:3187 [if_true @3184] (InvPostingBuffer[1].Amount <> 0) OR
           (InvPostingBuffer[1]."Amount (ACY)" <> 0) => GenPostingSetup.TESTFIELD("Purch. Inv. Disc. Account");
- codeunit/Codeunit90.txt:3190 [if_true @3189] DeprBook."Subtract Disc. in Purch. Inv." => GenPostingSetup.TESTFIELD("Purch. FA Disc. Account");
- codeunit/Codeunit90.txt:3261 [if_true @3258] (InvPostingBuffer[1].Amount <> 0) OR
           (InvPostingBuffer[1]."Amount (ACY)" <> 0) => GenPostingSetup.TESTFIELD("Purch. Line Disc. Account");
- codeunit/Codeunit90.txt:3264 [if_true @3263] DeprBook."Subtract Disc. in Purch. Inv." => GenPostingSetup.TESTFIELD("Purch. FA Disc. Account");
- codeunit/Codeunit90.txt:3336 [if_true @3334] PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::" => GenPostingSetup.TESTFIELD("Purch. Credit Memo Account");
- codeunit/Codeunit90.txt:3344 [if_false @3334] PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::" => GenPostingSetup.TESTFIELD("Purch. Account");
- codeunit/Codeunit90.txt:3389 [if_true @3373] InvPostingBuffer[2].FIND => InvPostingBuffer[2].Quantity :=
- codeunit/Codeunit90.txt:3693 [if_true @3691] InvoiceRoundingAmount <> 0 => VendPostingGr.TESTFIELD("Invoice Rounding Account");
- codeunit/Codeunit90.txt:3703 [if_false @3698] UseTempData => VALIDATE(Type,Type::"G/L Account");
- codeunit/Codeunit90.txt:3705 [if_true @3691] InvoiceRoundingAmount <> 0 => VALIDATE("No.",VendPostingGr."Invoice Rounding Account");
- codeunit/Codeunit90.txt:3706 [if_true @3691] InvoiceRoundingAmount <> 0 => VALIDATE(Quantity,1);
- codeunit/Codeunit90.txt:3708 [if_true @3707] "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] => VALIDATE("Return Qty. to Ship",Quantity)
- codeunit/Codeunit90.txt:3710 [if_false @3707] "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] => VALIDATE("Qty. to Receive",Quantity);
- codeunit/Codeunit90.txt:3712 [if_true @3711] PurchHeader."Prices Including VAT" => VALIDATE("Direct Unit Cost",InvoiceRoundingAmount)
- codeunit/Codeunit90.txt:3714 [if_false @3711] PurchHeader."Prices Including VAT" => VALIDATE(
- codeunit/Codeunit90.txt:3720 [if_true @3691] InvoiceRoundingAmount <> 0 => VALIDATE("Amount Including VAT",InvoiceRoundingAmount);
- codeunit/Codeunit90.txt:3926 [if_true @3925] ("Prepayment No. Series" <> '') AND ("Prepayment No." <> '') => TESTFIELD("Document Type","Document Type"::Order);
- codeunit/Codeunit90.txt:3940 [if_true @3939] ("Prepmt. Cr. Memo No. Series" <> '') AND ("Prepmt. Cr. Memo No." <> '') => TESTFIELD("Document Type","Document Type"::Order);
- codeunit/Codeunit90.txt:3988 [if_true @3987] PurchCrMemoHeader."No." <> '' => PurchCrMemoHeader.INSERT(TRUE);
- codeunit/Codeunit90.txt:4032 [if_true @4028] BlanketOrderPurchLine.GET(
             BlanketOrderPurchLine."Document Type"::"Blanket Order",Purch => BlanketOrderPurchLine.TESTFIELD(Type,PurchLine.Type);
- codeunit/Codeunit90.txt:4033 [if_true @4028] BlanketOrderPurchLine.GET(
             BlanketOrderPurchLine."Document Type"::"Blanket Order",Purch => BlanketOrderPurchLine.TESTFIELD("No.",PurchLine."No.");
- codeunit/Codeunit90.txt:4034 [if_true @4028] BlanketOrderPurchLine.GET(
             BlanketOrderPurchLine."Document Type"::"Blanket Order",Purch => BlanketOrderPurchLine.TESTFIELD("Buy-from Vendor No.",PurchLine."Buy-from Vendor No.");
- codeunit/Codeunit90.txt:4217 [if_true @4216] NOT DimMgt.CheckDimIDComb(PurchHeader."Dimension Set ID") => ERROR(
- codeunit/Codeunit90.txt:4223 [if_true @4222] NOT DimMgt.CheckDimIDComb(PurchLine."Dimension Set ID") => ERROR(
- codeunit/Codeunit90.txt:4243 [if_true @4242] NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,PurchHeader."Dimension Set ID") => ERROR(
- codeunit/Codeunit90.txt:4254 [if_true @4253] NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,PurchLine2."Dimension Set ID") => ERROR(
- codeunit/Codeunit90.txt:4332 [if_true @4329] NOT
                     PurchRcptLine.GET(PurchOrderInvLine2."Receipt No.",PurchOrderInvLine2."Rece => ERROR(Text014);
- codeunit/Codeunit90.txt:4340 [if_true @4337] NOT
                     ReturnShptLine.GET(PurchOrderInvLine2."Return Shipment No.",PurchOrderInvLi => ERROR(Text040);
- codeunit/Codeunit90.txt:4477 [if_true @4476] PurchLine2."Qty. to Invoice" <> 0 => PurchLine2.TESTFIELD("Job No.",'');
- codeunit/Codeunit90.txt:4485 [if_true @4478] PurchHeader.Invoice AND
             (PurchLine2."Qty. to Receive" + PurchLine2."Return Qty. to Ship => PurchLine2.TESTFIELD("Line Amount");
- codeunit/Codeunit90.txt:4505 [if_true @4502] ABS(PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") >
             ABS(PurchLine2."Qty. to => ERROR(Text036,
- codeunit/Codeunit90.txt:4525 [if_true @4524] PurchLine3.Quantity = PurchLine3."Quantity Invoiced" => ERROR(Text038,PurchLine3.TABLECAPTION,
- codeunit/Codeunit90.txt:4541 [if_true @4538] (PurchLine2."Qty. to Assign" + PurchLine2."Qty. Assigned") <
             (PurchLine2."Qty. to Invoi => ERROR(Text059,PurchLine2."No.");
- codeunit/Codeunit90.txt:4563 [if_true @4562] QtyNeeded > 0 => ERROR(Text060,PurchLine2."No.");
- codeunit/Codeunit90.txt:4592 [if_true @4591] InvoiceEverything AND AssignError => ERROR(Text037);
- codeunit/Codeunit90.txt:4737 [if_true @4736] Location."Directed Put-away and Pick" => Location.TESTFIELD("Adjustment Bin Code");
- codeunit/Codeunit90.txt:4740 [if_true @4739] ShowError => ERROR(
- codeunit/Codeunit90.txt:4946 [if_true @4945] TrackingQtyToHandle <> PurchLineQtyToHandle => ERROR(STRSUBSTNO(Text046,ErrorFieldCaption));
- codeunit/Codeunit90.txt:5177 [if_true @5176] TempTrackingSpecification."Quantity (Base)" / QtyToBeShippedBase < 0 => ERROR(Text043);
- codeunit/Codeunit90.txt:5186 [if_true @5185] RemainingQuantity <> 0 => ERROR(Text044);
- codeunit/Codeunit90.txt:5267 [if_true @5261] FIND('-') => VALIDATE("Qty. to Invoice","Qty. Rcd. Not Invoiced");
- codeunit/Codeunit90.txt:5307 [if_true @5303] ("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen.  => GenPostingSetup.TESTFIELD("Purch. Prepayments Account");
- codeunit/Codeunit90.txt:5322 [if_true @5317] TempLineFound => TempPrepmtPurchLine.VALIDATE(
- codeunit/Codeunit90.txt:5324 [if_true @5317] TempLineFound => TempPrepmtPurchLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");
- codeunit/Codeunit90.txt:5336 [if_true @5335] CompleteFunctionality => TempPrepmtPurchLine.VALIDATE(Type,TempPrepmtPurchLine.Type::"G/L Account")
- codeunit/Codeunit90.txt:5339 [if_false @5317] TempLineFound => TempPrepmtPurchLine.VALIDATE("No.",GenPostingSetup."Purch. Prepayments Account");
- codeunit/Codeunit90.txt:5340 [if_false @5317] TempLineFound => TempPrepmtPurchLine.VALIDATE(Quantity,-1);
- codeunit/Codeunit90.txt:5344 [if_false @5317] TempLineFound => TempPrepmtPurchLine.VALIDATE("Direct Unit Cost","Prepmt Amt to Deduct");
- codeunit/Codeunit90.txt:5345 [if_false @5317] TempLineFound => TempPrepmtPurchLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");
- codeunit/Codeunit90.txt:5747 [if_true @5746] Cust.FINDFIRST => TempICGenJnlLine.VALIDATE("Bal. Gen. Bus. Posting Group",Cust."Gen. Bus. Posting Group");
- codeunit/Codeunit90.txt:5748 [if_true @5746] Cust.FINDFIRST => TempICGenJnlLine.VALIDATE("Bal. VAT Bus. Posting Group",Cust."VAT Bus. Posting Group");
- codeunit/Codeunit90.txt:5856 [if_true @5855] TempTotalPurchLine."Prepmt Amt to Deduct" > MaxAmtToDeduct => ERROR(STRSUBSTNO(Text050,PurchLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));
- codeunit/Codeunit90.txt:5861 [if_true @5858] (TempTotalPurchLine."Qty. to Invoice" = PurchLine2.Quantity - PurchLine2."Quantity Invoiced") AND
   => ERROR(STRSUBSTNO(Text051,PurchLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));
- codeunit/Codeunit90.txt:5907 [if_true @5905] NOT PurchLine.ISEMPTY => COMMIT;
- codeunit/Codeunit90.txt:5952 [if_true @5937] ReservationEntry3.FIND('-') => ReservationEntry2.Quantity := ReservationEntry2.Quantity * -1;
- codeunit/Codeunit90.txt:6061 [if_true @6059] PostJobConsumptionBeforePurch OR (JobNo <> '') => Quantity := -Quantity;
- codeunit/Codeunit90.txt:6234 [if_true @6230] NOT CONFIRM(
               Text061Qst,FALSE,FIELDCAPTION("No."),Item."No.",FIELDCAPTION("Location C => ERROR('');
- codeunit/Codeunit5763.txt:77 [if_true @75] FIND('-') => TESTFIELD("Unit of Measure Code");
- codeunit/Codeunit5763.txt:79 [if_true @78] "Shipping Advice" = "Shipping Advice"::Complete => TESTFIELD("Qty. (Base)","Qty. to Ship (Base)" + "Qty. Shipped (Base)");
- codeunit/Codeunit5763.txt:88 [if_true @87] Location."Bin Mandatory" => TESTFIELD("Bin Code");
- codeunit/Codeunit5763.txt:91 [if_true @90] Location.Ownership => TESTFIELD(Ownership);
- codeunit/Codeunit5763.txt:95 [if_true @94] NOT FullATOPosted => ERROR(FullATONotPostedErr,"No.","Line No.");
- codeunit/Codeunit5763.txt:107 [if_true @106] WhseShptHeader."Shipping No." = '' => WhseShptHeader.TESTFIELD("Shipping No. Series");
- codeunit/Codeunit5763.txt:361 [case_arm @348] "Source Type" = DATABASE::"Sales Line" => SalesHeader.VALIDATE("Document Date",SalesHeader.SetDocDate(SalesHeader."Document Date",CustomPostingDate));
- codeunit/Codeunit5763.txt:541 [if_false @537] "Qty. Outstanding" = "Qty. to Ship" => WhseShptLine2.VALIDATE("Qty. Outstanding","Qty. Outstanding" - "Qty. to Ship");
- codeunit/Codeunit5763.txt:544 [if_false @537] "Qty. Outstanding" = "Qty. to Ship" => WhseShptLine2.Status := WhseShptLine2.CalcStatusShptLine;
- codeunit/Codeunit5763.txt:885 [if_true @884] QtyPickedBase < ABS(ReservationEntry."Qty. to Handle (Base)") => ERROR(Text006,
- codeunit/Codeunit5763.txt:926 [if_true @925] ModifyLine => SalesLine.VALIDATE("Qty. to Ship",SumOfQtyToShip);
- codeunit/Codeunit5763.txt:931 [if_true @930] Invoice => SalesLine.VALIDATE(
- codeunit/Codeunit5763.txt:938 [if_true @937] ModifyLine => SalesLine.VALIDATE("Return Qty. to Receive",-"Qty. to Ship");
- codeunit/Codeunit5763.txt:940 [if_true @939] Invoice => SalesLine.VALIDATE(
- codeunit/Codeunit5763.txt:955 [if_true @952] ATOLineFound => AsmHeader.MODIFY(TRUE);
- codeunit/Codeunit5763.txt:974 [if_true @973] "Source Document" = "Source Document"::"Sales Order" => SalesLine.VALIDATE("Qty. to Ship",0)
- codeunit/Codeunit5763.txt:976 [if_false @973] "Source Document" = "Source Document"::"Sales Order" => SalesLine.VALIDATE("Return Qty. to Receive",0);
- codeunit/Codeunit5763.txt:977 [if_true @972] ModifyLine => SalesLine.VALIDATE("Qty. to Invoice",0);
- codeunit/Codeunit5763.txt:1001 [if_true @1000] ModifyLine => PurchLine.VALIDATE("Qty. to Receive",-"Qty. to Ship");
- codeunit/Codeunit5763.txt:1003 [if_true @1002] Invoice => PurchLine.VALIDATE(
- codeunit/Codeunit5763.txt:1010 [if_true @1009] ModifyLine => PurchLine.VALIDATE("Return Qty. to Ship","Qty. to Ship");
- codeunit/Codeunit5763.txt:1012 [if_true @1011] Invoice => PurchLine.VALIDATE(
- codeunit/Codeunit5763.txt:1035 [if_true @1034] "Source Document" = "Source Document"::"Purchase Order" => PurchLine.VALIDATE("Qty. to Receive",0)
- codeunit/Codeunit5763.txt:1037 [if_false @1034] "Source Document" = "Source Document"::"Purchase Order" => PurchLine.VALIDATE("Return Qty. to Ship",0);
- codeunit/Codeunit5763.txt:1038 [if_true @1033] ModifyLine => PurchLine.VALIDATE("Qty. to Invoice",0);
- codeunit/Codeunit5763.txt:1061 [if_true @1060] ModifyLine => TransLine.VALIDATE("Qty. to Ship","Qty. to Ship");
- codeunit/Codeunit5763.txt:1076 [if_true @1075] ModifyLine => TransLine.VALIDATE("Qty. to Ship",0);
- codeunit/Codeunit5763.txt:1077 [if_true @1075] ModifyLine => TransLine.VALIDATE("Qty. to Receive",0);
- codeunit/Codeunit5763.txt:1101 [if_true @1100] ModifyLine => ServLine.VALIDATE("Qty. to Ship","Qty. to Ship");
- codeunit/Codeunit5763.txt:1104 [if_true @1103] InvoiceService => ServLine.VALIDATE("Qty. to Consume",0);
- codeunit/Codeunit5763.txt:1105 [if_true @1103] InvoiceService => ServLine.VALIDATE(
- codeunit/Codeunit5763.txt:1126 [if_true @1125] "Source Document" = "Source Document"::"Service Order" => ServLine.VALIDATE("Qty. to Ship",0);
- codeunit/Codeunit5763.txt:1127 [if_true @1124] ModifyLine => ServLine.VALIDATE("Qty. to Invoice",0);
- codeunit/Codeunit5763.txt:1128 [if_true @1124] ModifyLine => ServLine.VALIDATE("Qty. to Consume",0);
- codeunit/Codeunit5763.txt:1178 [if_false @1174] WhseShptHeader.CODJT OR WhseShptHeader.TTF => SalesHeader.VALIDATE("Document Date",SalesHeader.SetDocDate(SalesHeader."Document Date",CustomPostingDate));
- codeunit/Codeunit5763.txt:1209 [if_true @1208] whs_header.COUNT > 0 => ERROR('Dept Code masih kosong');
- codeunit/Codeunit5763.txt:1218 [if_true @1217] whs_header.COUNT > 0 => ERROR('Dept Code kepala 4 baru digunakan mulai 2 Jan 2017');
- codeunit/Codeunit5763.txt:1227 [if_true @1226] whs_header.COUNT > 0 => ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');
- codeunit/Codeunit70.txt:60 [if_true @58] PurchLine2.FINDSET(TRUE,FALSE) => PurchLine2.VALIDATE("Direct Unit Cost",0);
- codeunit/Codeunit70.txt:91 [if_true @90] VendInvDisc."Service Charge" <> 0 => VendPostingGr.TESTFIELD("Service Charge Acc.");
- codeunit/Codeunit70.txt:102 [if_true @101] PurchHeader."Prices Including VAT" => PurchLine2.VALIDATE(
- codeunit/Codeunit70.txt:108 [if_false @101] PurchHeader."Prices Including VAT" => PurchLine2.VALIDATE("Direct Unit Cost",VendInvDisc."Service Charge");
- codeunit/Codeunit70.txt:120 [if_false @98] NOT TempServiceChargeLine.ISEMPTY => PurchLine2.VALIDATE("No.",VendPostingGr."Service Charge Acc.");
- codeunit/Codeunit70.txt:122 [if_false @98] NOT TempServiceChargeLine.ISEMPTY => PurchLine2.VALIDATE(Quantity,1);
- codeunit/Codeunit70.txt:126 [if_true @123] PurchLine2."Document Type" IN
               [PurchLine2."Document Type"::"Return Order",PurchLine2. => PurchLine2.VALIDATE("Return Qty. to Ship",PurchLine2.Quantity)
- codeunit/Codeunit70.txt:128 [if_false @123] PurchLine2."Document Type" IN
               [PurchLine2."Document Type"::"Return Order",PurchLine2. => PurchLine2.VALIDATE("Qty. to Receive",PurchLine2.Quantity);
- codeunit/Codeunit70.txt:130 [if_true @129] PurchHeader."Prices Including VAT" => PurchLine2.VALIDATE(
- codeunit/Codeunit70.txt:136 [if_false @129] PurchHeader."Prices Including VAT" => PurchLine2.VALIDATE("Direct Unit Cost",VendInvDisc."Service Charge");
- codeunit/Codeunit7301.txt:100 [if_true @99] Location."Directed Put-away and Pick" => WhseEntry.Quantity := "Qty. (Absolute)" * Sign;
- codeunit/Codeunit7301.txt:104 [if_false @99] Location."Directed Put-away and Pick" => WhseEntry.Quantity := "Qty. (Absolute, Base)" * Sign;
- codeunit/Codeunit7301.txt:265 [if_true @264] WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.") => ERROR(Text001,"Serial No.");
- codeunit/Codeunit7301.txt:270 [if_true @267] ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt.") => TESTFIELD("Expiration Date");
- codeunit/Codeunit7301.txt:273 [if_true @272] (ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate) => TESTFIELD("Expiration Date",ExistingExpDate)

## Procedure-local source order (not runtime execution order)
### Codeunit 90 / PostItemJnlLine
Source: codeunit/Codeunit90.txt
- L2175 [conditional_branch] IF NOT ItemJnlRollRndg THEN BEGIN
- L2205 [conditional_branch] IF ItemJnlLine."Job No." <> '' THEN
- L2215 [conditional_branch] IF "Prod. Order No." <> '' THEN BEGIN
- L2223 [conditional_branch] IF QtyToBeReceived = 0 THEN BEGIN
- L2224 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L2226 [conditional_branch] ELSE
- L2231 [conditional_branch] IF QtyToBeInvoiced <> 0 THEN
- L2233 [conditional_branch] END ELSE BEGIN
- L2234 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN BEGIN
- L2239 [conditional_branch] END ELSE BEGIN
- L2245 [conditional_branch] IF QtyToBeInvoiced <> 0 THEN BEGIN
- L2248 [conditional_branch] IF ItemJnlLine."Document No." = '' THEN BEGIN
- L2249 [conditional_branch] IF "Document Type" = "Document Type"::"Credit Memo" THEN
- L2251 [conditional_branch] ELSE
- L2260 [state_transition] ItemJnlLine.Quantity := QtyToBeReceived;
- L2268 [conditional_branch] IF ItemChargeNo <> '' THEN BEGIN
- L2273 [conditional_branch] IF QtyToBeInvoiced <> 0 THEN BEGIN
- L2274 [conditional_branch] IF (QtyToBeInvoicedBase <> 0) AND (Type = Type::Item)THEN
- L2276 [conditional_branch] ELSE
- L2279 [conditional_branch] IF PurchHeader."Prices Including VAT" THEN
- L2282 [conditional_branch] ELSE
- L2289 [conditional_branch] END ELSE BEGIN
- L2290 [conditional_branch] IF PurchHeader."Prices Including VAT" THEN
- L2293 [conditional_branch] ELSE
- L2297 [conditional_branch] IF PurchHeader."Currency Code" <> '' THEN
- L2303 [conditional_branch] ELSE
- L2313 [conditional_branch] IF "Prod. Order No." <> '' THEN BEGIN
- L2329 [conditional_branch] IF Finished THEN
- L2363 [conditional_branch] IF "Job No." <> '' THEN BEGIN
- L2365 [conditional_branch] IF ReservationEntry2.FIND('-') THEN
- L2372 [conditional_branch] IF QtyToBeReceivedBase <> 0 THEN BEGIN
- L2373 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L2376 [conditional_branch] ELSE
- L2380 [conditional_branch] IF CheckApplToItemEntry AND (NOT IsServiceItem) THEN
- L2381 [validation] TESTFIELD("Appl.-to Item Entry");
- L2386 [conditional_branch] IF "Job No." <> '' THEN BEGIN
- L2389 [conditional_branch] IF PostJobConsumptionBeforePurch THEN
- L2401 [conditional_branch] IF ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification) THEN BEGIN
- L2402 [conditional_branch] IF ItemJnlLine.Subcontracting THEN
- L2404 [conditional_branch] IF TempHandlingSpecification.FIND('-') THEN
- L2413 [conditional_branch] IF TempTrackingSpecification.INSERT THEN;
- L2414 [conditional_branch] IF QtyToBeInvoiced <> 0 THEN BEGIN
- L2416 [conditional_branch] IF TempTrackingSpecificationInv.INSERT THEN;
- L2418 [conditional_branch] IF PostWhseJnlLine THEN BEGIN
- L2420 [conditional_branch] IF TempWhseTrackingSpecification.INSERT THEN;
- L2425 [conditional_branch] IF "Job No." <> '' THEN
- L2426 [conditional_branch] IF NOT PostJobConsumptionBeforePurch THEN
- L2435 [conditional_branch] IF PostWhseJnlLine THEN BEGIN
- L2437 [conditional_branch] IF TempWhseJnlLine2.FIND('-') THEN
- L2439 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L2442 [conditional_branch] IF RevertWarehouseEntry(TempWhseJnlLine2,"Job No.",PostJobConsumptionBeforePurch) THEN
- L2448 [conditional_branch] IF (Type = Type::Item) AND PurchHeader.Invoice THEN BEGIN
- L2455 [conditional_branch] IF TempItemChargeAssgntPurch.FIND('-') THEN
- L2457 [validation] TESTFIELD("Allow Item Charge Assignment");

### Codeunit 90 / PostItemChargePerOrder
Source: codeunit/Codeunit90.txt
- L2486 [validation] PurchLine.TESTFIELD("Allow Item Charge Assignment",TRUE);
- L2494 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L2497 [conditional_branch] ELSE
- L2500 [conditional_branch] IF ItemJnlLine2."Invoiced Quantity" = 0 THEN BEGIN
- L2505 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L2513 [conditional_branch] IF PurchHeader."Currency Code" <> '' THEN BEGIN
- L2518 [conditional_branch] END ELSE
- L2528 [conditional_branch] IF PurchHeader."Currency Code" <> '' THEN
- L2536 [conditional_branch] ELSE
- L2554 [conditional_branch] IF ISEMPTY THEN
- L2556 [conditional_branch] ELSE BEGIN
- L2563 [conditional_branch] IF ("Quantity (Base)" / OriginalQty) > 0 THEN
- L2565 [conditional_branch] ELSE
- L2569 [conditional_branch] IF ABS("Quantity (Base)") < ABS(NonDistrItemJnlLine."Quantity (Base)") THEN BEGIN
- L2594 [conditional_branch] END ELSE BEGIN

### Codeunit 90 / PostItemChargePerRcpt
Source: codeunit/Codeunit90.txt
- L2632 [validation] ERROR(Text014);
- L2636 [conditional_branch] IF PurchRcptLine."Item Rcpt. Entry No." <> 0 THEN
- L2640 [conditional_branch] ELSE BEGIN
- L2647 [conditional_branch] IF DistributeCharge THEN
- L2648 [conditional_branch] IF TempItemLedgEntry.FINDSET THEN BEGIN
- L2656 [conditional_branch] IF Factor < 1 THEN BEGIN
- L2663 [conditional_branch] END ELSE // the last time
- L2668 [conditional_branch] END ELSE
- L2669 [validation] ERROR(Text042)
- L2670 [conditional_branch] ELSE

### Codeunit 90 / PostItemChargePerRetShpt
Source: codeunit/Codeunit90.txt
- L2694 [validation] ReturnShptLine.TESTFIELD("Job No.",'');
- L2698 [conditional_branch] IF "Document Type" IN ["Document Type"::"Credit Memo","Document Type"::"Return Order"] THEN
- L2701 [conditional_branch] IF ReturnShptLine."Item Shpt. Entry No." <> 0 THEN
- L2705 [conditional_branch] ELSE BEGIN
- L2712 [conditional_branch] IF DistributeCharge THEN
- L2713 [conditional_branch] IF TempItemLedgEntry.FINDSET THEN BEGIN
- L2721 [conditional_branch] IF Factor < 1 THEN BEGIN
- L2728 [conditional_branch] END ELSE // the last time
- L2733 [conditional_branch] END ELSE
- L2734 [validation] ERROR(Text042)
- L2735 [conditional_branch] ELSE

### Codeunit 90 / PostItemChargePerTransfer
Source: codeunit/Codeunit90.txt
- L2771 [conditional_branch] IF TransRcptLine."Item Rcpt. Entry No." = 0 THEN
- L2773 [conditional_branch] ELSE BEGIN
- L2775 [conditional_branch] IF PurchHeader."Currency Code" <> '' THEN
- L2780 [conditional_branch] ELSE
- L2797 [ledger_reference] ItemApplnEntry.SETFILTER("Item Ledger Entry No.",'<>%1',TransRcptLine."Item Rcpt. Entry No.");
- L2799 [conditional_branch] IF ItemApplnEntry.FINDSET THEN
- L2824 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN

### Codeunit 90 / PostItemChargePerITTransfer
Source: codeunit/Codeunit90.txt
- L2851 [conditional_branch] IF TempItemLedgEntry.FINDSET THEN BEGIN
- L2859 [conditional_branch] IF Factor < 1 THEN BEGIN
- L2866 [conditional_branch] END ELSE // the last time
- L2871 [conditional_branch] END ELSE
- L2872 [validation] ERROR(Text042);

### Codeunit 90 / PostItemChargePerSalesShpt
Source: codeunit/Codeunit90.txt
- L2893 [validation] ERROR(Text042);
- L2894 [validation] SalesShptLine.TESTFIELD("Job No.",'');
- L2898 [conditional_branch] IF SalesShptLine."Item Shpt. Entry No." <> 0 THEN
- L2902 [conditional_branch] ELSE BEGIN
- L2909 [conditional_branch] IF DistributeCharge THEN
- L2910 [conditional_branch] IF TempItemLedgEntry.FINDSET THEN BEGIN
- L2918 [conditional_branch] IF Factor < 1 THEN BEGIN
- L2925 [conditional_branch] END ELSE // the last time
- L2930 [conditional_branch] END ELSE
- L2931 [validation] ERROR(Text042)
- L2932 [conditional_branch] ELSE

### Codeunit 90 / PostItemChargePerRetRcpt
Source: codeunit/Codeunit90.txt
- L2956 [validation] ERROR(Text042);
- L2957 [validation] ReturnRcptLine.TESTFIELD("Job No.",'');
- L2960 [conditional_branch] IF ReturnRcptLine."Item Rcpt. Entry No." <> 0 THEN
- L2964 [conditional_branch] ELSE BEGIN
- L2971 [conditional_branch] IF DistributeCharge THEN
- L2972 [conditional_branch] IF TempItemLedgEntry.FINDSET THEN BEGIN
- L2980 [conditional_branch] IF Factor < 1 THEN BEGIN
- L2987 [conditional_branch] END ELSE // the last time
- L2992 [conditional_branch] END ELSE
- L2993 [validation] ERROR(Text042)
- L2994 [conditional_branch] ELSE

### Codeunit 90 / PostAssocItemJnlLine
Source: codeunit/Codeunit90.txt
- L3041 [state_transition] ItemJnlLine.Quantity := QtyToBeShipped;
- L3064 [conditional_branch] IF SalesOrderLine."Job Contract Entry No." = 0 THEN BEGIN
- L3068 [conditional_branch] IF ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2) THEN BEGIN
- L3069 [conditional_branch] IF TempHandlingSpecification2.FINDSET THEN
- L3078 [conditional_branch] IF TempTrackingSpecification.INSERT THEN;

### Codeunit 90 / UpdateAssocOrder
Source: codeunit/Codeunit90.txt
- L3103 [conditional_branch] IF DropShptPostBuffer.ISEMPTY THEN
- L3106 [conditional_branch] IF DropShptPostBuffer.FINDSET THEN BEGIN
- L3123 [conditional_branch] IF SalesSetup."Default Quantity to Ship" <> SalesSetup."Default Quantity to Ship"::Blank THEN
- L3125 [conditional_branch] ELSE BEGIN

### Codeunit 90 / FillInvPostingBuffer
Source: codeunit/Codeunit90.txt
- L3159 [conditional_branch] CASE PurchLine."VAT Calculation Type" OF
- L3170 [conditional_branch] IF NOT PurchLine."Use Tax" THEN // Use Tax is calculated later, based on totals
- L3175 [conditional_branch] ELSE
- L3181 [conditional_branch] IF PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax" THEN
- L3187 [validation] GenPostingSetup.TESTFIELD("Purch. Inv. Disc. Account");
- L3188 [conditional_branch] IF InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset" THEN BEGIN
- L3189 [conditional_branch] IF DeprBook."Subtract Disc. in Purch. Inv." THEN BEGIN
- L3190 [validation] GenPostingSetup.TESTFIELD("Purch. FA Disc. Account");
- L3218 [conditional_branch] END ELSE BEGIN;
- L3233 [conditional_branch] CASE PurchLine."VAT Calculation Type" OF
- L3244 [conditional_branch] IF NOT PurchLine."Use Tax" THEN // Use Tax is calculated later, based on totals
- L3249 [conditional_branch] ELSE
- L3255 [conditional_branch] IF PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax" THEN
- L3261 [validation] GenPostingSetup.TESTFIELD("Purch. Line Disc. Account");
- L3262 [conditional_branch] IF InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset" THEN BEGIN
- L3263 [conditional_branch] IF DeprBook."Subtract Disc. in Purch. Inv." THEN BEGIN
- L3264 [validation] GenPostingSetup.TESTFIELD("Purch. FA Disc. Account");
- L3292 [conditional_branch] END ELSE BEGIN;
- L3304 [conditional_branch] IF PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Reverse Charge VAT" THEN
- L3309 [conditional_branch] ELSE
- L3310 [conditional_branch] IF (NOT PurchLine."Use Tax") OR (PurchLine."VAT Calculation Type" <> PurchLine."VAT Calculation Type"::"Sales Tax") THEN BEGIN
- L3317 [conditional_branch] END ELSE
- L3323 [conditional_branch] IF PurchLine."VAT Calculation Type" = PurchLine."VAT Calculation Type"::"Sales Tax" THEN
- L3326 [conditional_branch] IF (PurchLine.Type = PurchLine.Type::"G/L Account") OR (PurchLine.Type = PurchLine.Type::"Fixed Asset") THEN
- L3333 [conditional_branch] ELSE
- L3334 [conditional_branch] IF PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::"Credit Memo"] THEN
- L3336 [validation] GenPostingSetup.TESTFIELD("Purch. Credit Memo Account");
- L3343 [conditional_branch] END ELSE BEGIN
- L3344 [validation] GenPostingSetup.TESTFIELD("Purch. Account");

### Codeunit 90 / UpdInvPostingBuffer
Source: codeunit/Codeunit90.txt
- L3362 [conditional_branch] IF InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset" THEN BEGIN
- L3366 [conditional_branch] IF PurchLine."Line Discount %" = 100 THEN BEGIN
- L3373 [conditional_branch] IF InvPostingBuffer[2].FIND THEN BEGIN
- L3389 [state_transition] InvPostingBuffer[2].Quantity :=
- L3391 [conditional_branch] IF NOT InvPostingBuffer[1]."System-Created Entry" THEN
- L3394 [conditional_branch] END ELSE

### Codeunit 90 / InsertPrepmtAdjInvPostingBuf
Source: codeunit/Codeunit90.txt
- L3404 [conditional_branch] IF "Prepayment Line" THEN
- L3405 [conditional_branch] IF "Prepmt. Amount Inv. (LCY)" <> 0 THEN BEGIN
- L3412 [conditional_branch] END ELSE
- L3413 [conditional_branch] IF ("Prepayment %" = 100) AND ("Prepmt. VAT Amount Inv. (LCY)" <> 0) THEN

### Codeunit 90 / FillPrepmtAdjInvPostingBuffer
Source: codeunit/Codeunit90.txt
- L3428 [conditional_branch] IF RoundingEntry THEN
- L3430 [conditional_branch] ELSE
- L3439 [conditional_branch] IF InvPostingBuffer[2].FIND THEN BEGIN
- L3444 [conditional_branch] END ELSE

### Codeunit 90 / GetCurrency
Source: codeunit/Codeunit90.txt
- L3452 [conditional_branch] IF "Currency Code" = '' THEN
- L3454 [conditional_branch] ELSE BEGIN
- L3456 [validation] Currency.TESTFIELD("Amount Rounding Precision");

### Codeunit 90 / DivideAmount
Source: codeunit/Codeunit90.txt
- L3462 [conditional_branch] IF RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.") THEN
- L3465 [conditional_branch] IF (PurchLineQty = 0) OR ("Direct Unit Cost" = 0) THEN BEGIN
- L3472 [conditional_branch] END ELSE BEGIN
- L3476 [conditional_branch] IF "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax" THEN
- L3479 [conditional_branch] IF NOT TempVATAmountLineRemainder.FIND THEN BEGIN
- L3484 [conditional_branch] IF PurchLineQty <> Quantity THEN
- L3488 [conditional_branch] IF "Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0) THEN
- L3489 [conditional_branch] IF QtyType = QtyType::Invoicing THEN
- L3491 [conditional_branch] ELSE BEGIN
- L3503 [conditional_branch] IF PurchHeader."Prices Including VAT" THEN BEGIN
- L3509 [conditional_branch] END ELSE BEGIN
- L3521 [conditional_branch] IF "Line Discount %" <> 100 THEN
- L3524 [conditional_branch] ELSE
- L3536 [conditional_branch] END ELSE BEGIN
- L3537 [conditional_branch] IF "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT" THEN BEGIN
- L3538 [conditional_branch] IF "Line Discount %" <> 100 THEN
- L3540 [conditional_branch] ELSE
- L3544 [conditional_branch] END ELSE BEGIN
- L3549 [conditional_branch] IF TempVATAmountLine."VAT Base" = 0 THEN
- L3551 [conditional_branch] ELSE
- L3557 [conditional_branch] IF "Line Discount %" <> 100 THEN
- L3560 [conditional_branch] ELSE

### Codeunit 90 / RoundAmount
Source: codeunit/Codeunit90.txt
- L3581 [conditional_branch] IF "Units per Parcel" > 0 THEN
- L3588 [conditional_branch] IF PurchHeader."Currency Code" <> '' THEN BEGIN
- L3589 [conditional_branch] IF PurchHeader."Posting Date" = 0D THEN
- L3591 [conditional_branch] ELSE
- L3604 [conditional_branch] IF Type <> Type::" " THEN
- L3605 [conditional_branch] IF ("No." <> '') THEN
- L3618 [conditional_branch] IF NoVAT THEN
- L3620 [conditional_branch] ELSE

### Codeunit 90 / InvoiceRounding
Source: codeunit/Codeunit90.txt
- L3682 [validation] Currency.TESTFIELD("Invoice Rounding Precision");
- L3691 [conditional_branch] IF InvoiceRoundingAmount <> 0 THEN BEGIN
- L3693 [validation] VendPostingGr.TESTFIELD("Invoice Rounding Account");
- L3698 [conditional_branch] IF UseTempData THEN BEGIN
- L3701 [conditional_branch] END ELSE BEGIN
- L3703 [record_update] VALIDATE(Type,Type::"G/L Account");
- L3705 [record_update] VALIDATE("No.",VendPostingGr."Invoice Rounding Account");
- L3706 [record_update] VALIDATE(Quantity,1);
- L3707 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L3708 [record_update] VALIDATE("Return Qty. to Ship",Quantity)
- L3709 [conditional_branch] ELSE
- L3710 [record_update] VALIDATE("Qty. to Receive",Quantity);
- L3711 [conditional_branch] IF PurchHeader."Prices Including VAT" THEN
- L3712 [record_update] VALIDATE("Direct Unit Cost",InvoiceRoundingAmount)
- L3713 [conditional_branch] ELSE
- L3714 [record_update] VALIDATE(
- L3720 [record_update] VALIDATE("Amount Including VAT",InvoiceRoundingAmount);

### Codeunit 90 / GetPurchLines
Source: codeunit/Codeunit90.txt
- L3764 [conditional_branch] IF QtyType = QtyType::Invoicing THEN BEGIN
- L3768 [conditional_branch] END ELSE

### Codeunit 90 / SumPurchLinesTemp
Source: codeunit/Codeunit90.txt
- L3789 [conditional_branch] IF TotalPurchLine."VAT %" = 0 THEN
- L3791 [conditional_branch] ELSE

### Codeunit 90 / SumPurchLines2
Source: codeunit/Codeunit90.txt
- L3812 [conditional_branch] IF OldPurchLine.FINDSET THEN
- L3814 [conditional_branch] IF NOT RoundingLineInserted THEN
- L3816 [conditional_branch] CASE QtyType OF
- L3823 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L3825 [conditional_branch] ELSE
- L3830 [state_transition] PurchLine.Quantity := PurchLineQty;
- L3831 [conditional_branch] IF PurchLineQty <> 0 THEN BEGIN
- L3832 [conditional_branch] IF (PurchLine.Amount <> 0) AND NOT RoundingLineInserted THEN
- L3833 [conditional_branch] IF TotalPurchLine.Amount = 0 THEN
- L3835 [conditional_branch] ELSE
- L3836 [conditional_branch] IF TotalPurchLine."VAT %" <> PurchLine."VAT %" THEN
- L3841 [conditional_branch] IF InsertPurchLine THEN BEGIN
- L3845 [conditional_branch] IF RoundingLineInserted THEN
- L3847 [conditional_branch] ELSE BEGIN
- L3850 [conditional_branch] IF LastLineRetrieved AND PurchSetup."Invoice Rounding" THEN

### Codeunit 90 / TestDeleteHeader
Source: codeunit/Codeunit90.txt
- L3867 [validation] SourceCodeSetup.TESTFIELD("Deleted Document");
- L3870 [conditional_branch] IF ("Receiving No. Series" <> '') AND ("Receiving No." <> '') THEN BEGIN
- L3878 [conditional_branch] IF ("Return Shipment No. Series" <> '') AND ("Return Shipment No." <> '') THEN BEGIN
- L3893 [conditional_branch] IF "Posting No." <> '' THEN
- L3895 [conditional_branch] IF "Document Type" = "Document Type"::Invoice THEN BEGIN
- L3898 [conditional_branch] END ELSE BEGIN
- L3916 [conditional_branch] IF "Posting No." <> '' THEN
- L3925 [conditional_branch] IF ("Prepayment No. Series" <> '') AND ("Prepayment No." <> '') THEN BEGIN
- L3926 [validation] TESTFIELD("Document Type","Document Type"::Order);
- L3939 [conditional_branch] IF ("Prepmt. Cr. Memo No. Series" <> '') AND ("Prepmt. Cr. Memo No." <> '') THEN BEGIN
- L3940 [validation] TESTFIELD("Document Type","Document Type"::Order);

### Codeunit 90 / DeleteHeader
Source: codeunit/Codeunit90.txt
- L3960 [conditional_branch] IF PurchRcptHeader."No." <> '' THEN BEGIN
- L3969 [conditional_branch] IF ReturnShptHeader."No." <> '' THEN BEGIN
- L3978 [conditional_branch] IF PurchInvHeader."No." <> '' THEN BEGIN
- L3987 [conditional_branch] IF PurchCrMemoHeader."No." <> '' THEN BEGIN
- L3988 [record_insert] PurchCrMemoHeader.INSERT(TRUE);
- L3996 [conditional_branch] IF PurchInvHeaderPrepmt."No." <> '' THEN BEGIN
- L4004 [conditional_branch] IF PurchCrMemoHeaderPrepmt."No." <> '' THEN BEGIN

### Codeunit 90 / UpdateBlanketOrderLine
Source: codeunit/Codeunit90.txt
- L4021 [conditional_branch] IF PurchLine."Document Type" IN [PurchLine."Document Type"::"Return Order",PurchLine."Document Type"::"Credit Memo"] THEN
- L4032 [validation] BlanketOrderPurchLine.TESTFIELD(Type,PurchLine.Type);
- L4033 [validation] BlanketOrderPurchLine.TESTFIELD("No.",PurchLine."No.");
- L4034 [validation] BlanketOrderPurchLine.TESTFIELD("Buy-from Vendor No.",PurchLine."Buy-from Vendor No.");
- L4037 [conditional_branch] CASE PurchLine."Document Type" OF
- L4045 [conditional_branch] IF Receive AND (PurchLine."Receipt No." = '') THEN BEGIN
- L4051 [conditional_branch] ELSE
- L4063 [conditional_branch] IF Ship AND (PurchLine."Return Shipment No." = '') THEN BEGIN
- L4069 [conditional_branch] ELSE
- L4082 [conditional_branch] IF Invoice THEN BEGIN
- L4088 [conditional_branch] ELSE
- L4101 [conditional_branch] IF ModifyLine THEN BEGIN

### Codeunit 90 / UpdatePurchaseHeader
Source: codeunit/Codeunit90.txt
- L4149 [conditional_branch] CASE GenJnlLineDocType OF

### Codeunit 90 / CopyCommentLines
Source: codeunit/Codeunit90.txt
- L4176 [conditional_branch] IF PurchCommentLine.FINDSET THEN

### Codeunit 90 / CheckDim
Source: codeunit/Codeunit90.txt
- L4201 [conditional_branch] IF PurchLine2.FINDSET THEN

### Codeunit 90 / CheckDimComb
Source: codeunit/Codeunit90.txt
- L4215 [conditional_branch] IF PurchLine."Line No." = 0 THEN
- L4216 [conditional_branch] IF NOT DimMgt.CheckDimIDComb(PurchHeader."Dimension Set ID") THEN
- L4217 [validation] ERROR(
- L4221 [conditional_branch] IF PurchLine."Line No." <> 0 THEN
- L4222 [conditional_branch] IF NOT DimMgt.CheckDimIDComb(PurchLine."Dimension Set ID") THEN
- L4223 [validation] ERROR(

### Codeunit 90 / CheckDimValuePosting
Source: codeunit/Codeunit90.txt
- L4233 [conditional_branch] IF PurchLine2."Line No." = 0 THEN BEGIN
- L4242 [conditional_branch] IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,PurchHeader."Dimension Set ID") THEN
- L4243 [validation] ERROR(
- L4246 [conditional_branch] END ELSE BEGIN
- L4253 [conditional_branch] IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,PurchLine2."Dimension Set ID") THEN
- L4254 [validation] ERROR(

### Codeunit 90 / CopyAprvlToTempApprvl
Source: codeunit/Codeunit90.txt
- L4267 [conditional_branch] IF ApprovalEntry.FIND('-') THEN

### Codeunit 90 / DeleteItemChargeAssgnt
Source: codeunit/Codeunit90.txt
- L4281 [conditional_branch] IF NOT ItemChargeAssgntPurch.ISEMPTY THEN

### Codeunit 90 / UpdateItemChargeAssgnt
Source: codeunit/Codeunit90.txt
- L4292 [conditional_branch] IF FINDSET THEN

### Codeunit 90 / UpdatePurchOrderChargeAssgnt
Source: codeunit/Codeunit90.txt
- L4316 [conditional_branch] IF TempItemChargeAssgntPurch.FINDSET THEN
- L4318 [conditional_branch] IF TempItemChargeAssgntPurch."Applies-to Doc. Type" = "Document Type" THEN BEGIN
- L4328 [conditional_branch] IF PurchLine."Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] THEN BEGIN
- L4332 [validation] ERROR(Text014);
- L4336 [conditional_branch] END ELSE BEGIN
- L4340 [validation] ERROR(Text040);
- L4352 [conditional_branch] END ELSE

### Codeunit 90 / UpdatePurchChargeAssgntLines
Source: codeunit/Codeunit90.txt
- L4376 [conditional_branch] IF ItemChargeAssgntPurch.FINDFIRST THEN BEGIN
- L4382 [conditional_branch] END ELSE BEGIN
- L4396 [conditional_branch] IF ItemChargeAssgntPurch.FINDLAST THEN
- L4399 [conditional_branch] IF PurchOrderLine.Quantity < TotalToAssign THEN

### Codeunit 90 / CopyAndCheckItemCharge
Source: codeunit/Codeunit90.txt
- L4459 [conditional_branch] IF PurchLine2.ISEMPTY THEN
- L4469 [conditional_branch] IF ItemChargeAssgntPurch.FINDSET THEN
- L4476 [conditional_branch] IF PurchLine2."Qty. to Invoice" <> 0 THEN BEGIN
- L4477 [validation] PurchLine2.TESTFIELD("Job No.",'');
- L4485 [validation] PurchLine2.TESTFIELD("Line Amount");
- L4487 [conditional_branch] IF NOT PurchHeader.Receive THEN
- L4489 [conditional_branch] IF NOT PurchHeader.Ship THEN
- L4505 [validation] ERROR(Text036,
- L4514 [conditional_branch] IF PurchLine2."Qty. to Assign" <> 0 THEN BEGIN
- L4515 [conditional_branch] IF PurchLine2.Quantity = PurchLine2."Quantity Invoiced" THEN BEGIN
- L4518 [conditional_branch] IF TempItemChargeAssgntPurch.FINDSET THEN
- L4524 [conditional_branch] IF PurchLine3.Quantity = PurchLine3."Quantity Invoiced" THEN
- L4525 [validation] ERROR(Text038,PurchLine3.TABLECAPTION,
- L4541 [validation] ERROR(Text059,PurchLine2."No.");
- L4546 [conditional_branch] IF TempItemChargeAssgntPurch.FINDSET THEN
- L4552 [conditional_branch] ELSE BEGIN
- L4557 [conditional_branch] IF ItemLedgerEntryExist(PurchLine3) THEN
- L4562 [conditional_branch] IF QtyNeeded > 0 THEN
- L4563 [validation] ERROR(Text060,PurchLine2."No.");
- L4568 [conditional_branch] IF AssignError THEN
- L4573 [conditional_branch] ELSE BEGIN
- L4578 [conditional_branch] IF PurchLine2.FINDSET THEN
- L4580 [conditional_branch] IF PurchHeader.Ship OR PurchHeader.Receive THEN
- L4583 [conditional_branch] ELSE
- L4591 [conditional_branch] IF InvoiceEverything AND AssignError THEN
- L4592 [validation] ERROR(Text037);

### Codeunit 90 / GetItemChargeLine
Source: codeunit/Codeunit90.txt
- L4612 [conditional_branch] IF NOT PurchHeader.Receive THEN
- L4614 [conditional_branch] IF NOT PurchHeader.Ship THEN

### Codeunit 90 / OnlyAssgntPosting
Source: codeunit/Codeunit90.txt
- L4640 [conditional_branch] IF PurchLine.FINDSET THEN
- L4643 [conditional_branch] IF PurchLine."Quantity Invoiced" > PurchLine."Qty. Assigned" THEN
- L4647 [conditional_branch] IF QtyLeftToAssign THEN
- L4655 [conditional_branch] IF PurchLine.FINDSET THEN
- L4658 [conditional_branch] IF TempItemChargeAssgntPurch.FINDFIRST THEN
- L4661 [conditional_branch] ELSE

### Codeunit 90 / CalcQtyToInvoice
Source: codeunit/Codeunit90.txt
- L4669 [conditional_branch] IF ABS(QtyToHandle) > ABS(QtyToInvoice) THEN

### Codeunit 90 / GetGLSetup
Source: codeunit/Codeunit90.txt
- L4677 [conditional_branch] IF NOT GLSetupRead THEN

### Codeunit 90 / CheckWarehouse
Source: codeunit/Codeunit90.txt
- L4689 [conditional_branch] IF PurchLine2."Prod. Order No." <> '' THEN
- L4693 [conditional_branch] IF PurchLine2.FINDSET THEN
- L4696 [conditional_branch] CASE PurchLine2."Document Type" OF
- L4703 [conditional_branch] IF Location."Directed Put-away and Pick" THEN
- L4705 [conditional_branch] ELSE
- L4722 [conditional_branch] IF Location."Directed Put-away and Pick" THEN
- L4724 [conditional_branch] ELSE
- L4736 [conditional_branch] IF Location."Directed Put-away and Pick" THEN
- L4737 [validation] Location.TESTFIELD("Adjustment Bin Code");
- L4739 [conditional_branch] IF ShowError THEN
- L4740 [validation] ERROR(

### Codeunit 90 / CreateWhseJnlLine
Source: codeunit/Codeunit90.txt
- L4764 [conditional_branch] CASE "Document Type" OF

### Codeunit 90 / WhseHandlingRequired
Source: codeunit/Codeunit90.txt
- L4789 [conditional_branch] IF PurchLine."Location Code" = '' THEN BEGIN
- L4791 [conditional_branch] IF PurchLine."Document Type" = PurchLine."Document Type"::"Return Order" THEN
- L4798 [conditional_branch] IF PurchLine."Document Type" = PurchLine."Document Type"::"Return Order" THEN

### Codeunit 90 / GetLocation
Source: codeunit/Codeunit90.txt
- L4809 [conditional_branch] IF LocationCode = '' THEN
- L4811 [conditional_branch] ELSE
- L4812 [conditional_branch] IF Location.Code <> LocationCode THEN

### Codeunit 90 / InsertRcptEntryRelation
Source: codeunit/Codeunit90.txt
- L4821 [conditional_branch] IF TempTrackingSpecificationInv.FINDSET THEN BEGIN
- L4824 [conditional_branch] IF TempHandlingSpecification.INSERT THEN;
- L4830 [conditional_branch] IF TempHandlingSpecification.FINDSET THEN BEGIN

### Codeunit 90 / InsertReturnEntryRelation
Source: codeunit/Codeunit90.txt
- L4850 [conditional_branch] IF TempTrackingSpecificationInv.FINDSET THEN BEGIN
- L4853 [conditional_branch] IF TempHandlingSpecification.INSERT THEN;
- L4859 [conditional_branch] IF TempHandlingSpecification.FINDSET THEN BEGIN

### Codeunit 90 / CheckTrackingSpecification
Source: codeunit/Codeunit90.txt
- L4905 [conditional_branch] IF PurchHeader.Receive THEN BEGIN
- L4908 [conditional_branch] END ELSE BEGIN
- L4913 [conditional_branch] IF PurchLineToCheck.FINDSET THEN BEGIN
- L4920 [conditional_branch] IF Item."Item Tracking Code" <> '' THEN BEGIN
- L4931 [conditional_branch] IF CheckPurchLine THEN
- L4933 [conditional_branch] END ELSE
- L4938 [conditional_branch] IF CheckPurchLine THEN BEGIN
- L4941 [conditional_branch] IF PurchHeader.Receive THEN
- L4943 [conditional_branch] ELSE
- L4945 [conditional_branch] IF TrackingQtyToHandle <> PurchLineQtyToHandle THEN
- L4946 [validation] ERROR(STRSUBSTNO(Text046,ErrorFieldCaption));

### Codeunit 90 / GetTrackingQuantities
Source: codeunit/Codeunit90.txt
- L4979 [conditional_branch] CASE FunctionType OF
- L4983 [conditional_branch] IF NOT TrackingSpecification.ISEMPTY THEN
- L4986 [conditional_branch] IF NOT ReservEntry.ISEMPTY THEN
- L4990 [conditional_branch] IF NOT ReservEntry.ISEMPTY THEN
- L4995 [conditional_branch] IF ReservEntry.FINDSET THEN
- L4997 [conditional_branch] IF (ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '') THEN

### Codeunit 90 / SaveInvoiceSpecification
Source: codeunit/Codeunit90.txt
- L5007 [conditional_branch] IF TempInvoicingSpecification.FINDSET THEN BEGIN
- L5012 [conditional_branch] IF NOT TempTrackingSpecification.INSERT THEN BEGIN
- L5015 [conditional_branch] IF TempInvoicingSpecification."Qty. to Invoice (Base)" = TempInvoicingSpecification."Quantity Invoiced (Base)" THEN
- L5017 [conditional_branch] ELSE

### Codeunit 90 / InsertTrackingSpecification
Source: codeunit/Codeunit90.txt
- L5032 [conditional_branch] IF TempTrackingSpecification.FINDSET THEN BEGIN
- L5039 [conditional_branch] IF TempTrackingSpecification."Buffer Status" = TempTrackingSpecification."Buffer Status"::MODIFY THEN
- L5041 [conditional_branch] ELSE

### Codeunit 90 / InsertValueEntryRelation
Source: codeunit/Codeunit90.txt
- L5064 [conditional_branch] IF TempValueEntryRelation.FINDSET THEN BEGIN

### Codeunit 90 / PostItemCharge
Source: codeunit/Codeunit90.txt
- L5087 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L5090 [conditional_branch] IF PurchLineToPost."Currency Code" <> '' THEN
- L5093 [conditional_branch] ELSE
- L5098 [conditional_branch] IF PurchHeader."Currency Code" <> '' THEN
- L5104 [conditional_branch] IF PurchHeader."Currency Code" <> '' THEN
- L5124 [state_transition] PurchLine.Quantity := PurchLine.Quantity - QtyToAssign;

### Codeunit 90 / SaveTempWhseSplitSpec
Source: codeunit/Codeunit90.txt
- L5137 [conditional_branch] IF TempHandlingSpecification.FINDSET THEN

### Codeunit 90 / TransferReservToItemJnlLine
Source: codeunit/Codeunit90.txt
- L5155 [conditional_branch] IF QtyToBeShippedBase = 0 THEN
- L5158 [conditional_branch] IF NOT ApplySpecificItemTracking THEN
- L5161 [conditional_branch] ELSE BEGIN
- L5169 [conditional_branch] IF TempTrackingSpecification.ISEMPTY THEN
- L5172 [conditional_branch] ELSE BEGIN
- L5176 [conditional_branch] IF TempTrackingSpecification."Quantity (Base)" / QtyToBeShippedBase < 0 THEN
- L5177 [validation] ERROR(Text043);
- L5185 [conditional_branch] IF RemainingQuantity <> 0 THEN
- L5186 [validation] ERROR(Text044);

### Codeunit 90 / CopySalesCommentLines
Source: codeunit/Codeunit90.txt
- L5216 [conditional_branch] IF SalesCommentLine.FINDSET THEN

### Codeunit 90 / GetNextPurchline
Source: codeunit/Codeunit90.txt
- L5227 [conditional_branch] IF NOT PurchaseLinesProcessed THEN
- L5228 [conditional_branch] IF PurchLine.NEXT = 1 THEN
- L5231 [conditional_branch] IF TempPrepmtPurchLine.FIND('-') THEN BEGIN

### Codeunit 90 / CreatePrepmtLines
Source: codeunit/Codeunit90.txt
- L5256 [conditional_branch] IF NOT FIND('+') THEN
- L5261 [conditional_branch] IF FIND('-') THEN
- L5263 [conditional_branch] IF CompleteFunctionality THEN BEGIN
- L5264 [conditional_branch] IF PurchHeader."Document Type" <> PurchHeader."Document Type"::Invoice THEN BEGIN
- L5265 [conditional_branch] IF NOT PurchHeader.Receive AND ("Qty. to Invoice" = Quantity - "Quantity Invoiced") THEN
- L5266 [conditional_branch] IF "Qty. Rcd. Not Invoiced" < "Qty. to Invoice" THEN
- L5267 [record_update] VALIDATE("Qty. to Invoice","Qty. Rcd. Not Invoiced");
- L5270 [conditional_branch] IF "Prepayment %" <> 100 THEN
- L5271 [conditional_branch] CASE TRUE OF
- L5295 [conditional_branch] END ELSE
- L5296 [conditional_branch] IF NOT PrePmtTestRun THEN BEGIN
- L5302 [conditional_branch] IF "Prepmt Amt to Deduct" <> 0 THEN BEGIN
- L5307 [validation] GenPostingSetup.TESTFIELD("Purch. Prepayments Account");
- L5311 [conditional_branch] IF PurchHeader."Compress Prepayment" THEN BEGIN
- L5317 [conditional_branch] IF TempLineFound THEN BEGIN
- L5322 [record_update] TempPrepmtPurchLine.VALIDATE(
- L5324 [record_update] TempPrepmtPurchLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");
- L5326 [conditional_branch] IF "Prepayment %" < TempPrepmtPurchLine."Prepayment %" THEN
- L5329 [conditional_branch] END ELSE BEGIN
- L5335 [conditional_branch] IF CompleteFunctionality THEN
- L5336 [record_update] TempPrepmtPurchLine.VALIDATE(Type,TempPrepmtPurchLine.Type::"G/L Account")
- L5337 [conditional_branch] ELSE
- L5339 [record_update] TempPrepmtPurchLine.VALIDATE("No.",GenPostingSetup."Purch. Prepayments Account");
- L5340 [record_update] TempPrepmtPurchLine.VALIDATE(Quantity,-1);
- L5344 [record_update] TempPrepmtPurchLine.VALIDATE("Direct Unit Cost","Prepmt Amt to Deduct");
- L5345 [record_update] TempPrepmtPurchLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");
- L5362 [conditional_branch] IF TempExtTextLine.FIND('-') THEN

### Codeunit 90 / InsertedPrepmtVATBaseToDeduct
Source: codeunit/Codeunit90.txt
- L5384 [conditional_branch] IF PurchHeader."Prices Including VAT" THEN
- L5392 [conditional_branch] ELSE
- L5397 [conditional_branch] IF "Document Type" = "Document Type"::Order THEN
- L5399 [conditional_branch] ELSE

### Codeunit 90 / DividePrepmtAmountLCY
Source: codeunit/Codeunit90.txt
- L5417 [conditional_branch] IF FINDSET THEN
- L5419 [conditional_branch] IF PurchHeader."Currency Code" <> '' THEN
- L5428 [conditional_branch] ELSE

### Codeunit 90 / UpdatePrepmtAmountInvBuf
Source: codeunit/Codeunit90.txt
- L5443 [conditional_branch] IF FINDSET(TRUE) THEN

### Codeunit 90 / AdjustPrepmtAmountLCY
Source: codeunit/Codeunit90.txt
- L5464 [conditional_branch] IF PrepmtPurchLine."Prepayment Line" THEN BEGIN
- L5471 [conditional_branch] IF FINDSET(TRUE) THEN BEGIN
- L5476 [conditional_branch] IF "Document Type" = "Document Type"::Invoice THEN BEGIN
- L5481 [conditional_branch] IF PurchLine."Qty. to Invoice" <> "Qty. to Invoice" THEN
- L5489 [conditional_branch] IF ("Prepayment %" <> 100) OR IsFinalInvoice THEN
- L5493 [conditional_branch] IF PurchHeader."Prices Including VAT" THEN
- L5494 [conditional_branch] IF (("Prepayment %" <> 100) OR IsFinalInvoice) AND (DeductionFactor = 1) THEN BEGIN
- L5499 [conditional_branch] IF "VAT Calculation Type" <> "VAT Calculation Type"::"Full VAT" THEN

### Codeunit 90 / GetQtyToInvoice
Source: codeunit/Codeunit90.txt
- L5528 [conditional_branch] IF PurchHeader.Receive THEN
- L5530 [conditional_branch] IF "Qty. to Invoice" > AllowedQtyToInvoice THEN

### Codeunit 90 / GetLineDataFromOrder
Source: codeunit/Codeunit90.txt
- L5545 [state_transition] Quantity := PurchOrderLine.Quantity;

### Codeunit 90 / CalcPrepmtRoundingAmounts
Source: codeunit/Codeunit90.txt
- L5559 [conditional_branch] IF "VAT Calculation Type" <> "VAT Calculation Type"::"Full VAT" THEN BEGIN

### Codeunit 90 / UpdatePrepmtPurchLineWithRounding
Source: codeunit/Codeunit90.txt
- L5578 [conditional_branch] IF ABS(TotalRoundingAmount[1]) <= GLSetup."Amount Rounding Precision" THEN BEGIN
- L5579 [conditional_branch] IF "Prepayment %" = 100 THEN
- L5586 [conditional_branch] IF (PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0) THEN BEGIN
- L5597 [conditional_branch] IF ("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0) THEN
- L5602 [conditional_branch] IF (PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0) THEN BEGIN
- L5615 [conditional_branch] IF "Currency Code" = '' THEN

### Codeunit 90 / DecrementPrepmtAmtInvLCY
Source: codeunit/Codeunit90.txt
- L5644 [conditional_branch] IF TempPrepmtDeductLCYPurchLine.FIND THEN BEGIN

### Codeunit 90 / AdjustFinalInvWith100PctPrepmt
Source: codeunit/Codeunit90.txt
- L5657 [conditional_branch] IF FINDSET(TRUE) THEN
- L5659 [conditional_branch] IF IsFinalInvoice THEN BEGIN
- L5661 [conditional_branch] IF "Document Type" = "Document Type"::Order THEN
- L5663 [conditional_branch] IF DiffToLineDiscAmt <> 0 THEN BEGIN

### Codeunit 90 / GetPrepmtDiffToLineAmount
Source: codeunit/Codeunit90.txt
- L5680 [conditional_branch] IF PurchLine."Prepayment %" = 100 THEN
- L5681 [conditional_branch] IF GET(PurchLine."Document Type",PurchLine."Document No.",PurchLine."Line No.") THEN

### Codeunit 90 / MergePurchLines
Source: codeunit/Codeunit90.txt
- L5691 [conditional_branch] IF FIND('-') THEN
- L5700 [conditional_branch] IF FIND('-') THEN

### Codeunit 90 / InsertICGenJnlLine
Source: codeunit/Codeunit90.txt
- L5715 [validation] PurchHeader.TESTFIELD("Buy-from IC Partner Code",'');
- L5716 [validation] PurchHeader.TESTFIELD("Pay-to IC Partner Code",'');
- L5717 [validation] PurchLine.TESTFIELD("IC Partner Ref. Type",PurchLine."IC Partner Ref. Type"::"G/L Account");
- L5722 [record_update] TempICGenJnlLine.VALIDATE("Posting Date",PurchHeader."Posting Date");
- L5729 [record_update] TempICGenJnlLine.VALIDATE("Account Type",TempICGenJnlLine."Account Type"::"IC Partner");
- L5730 [record_update] TempICGenJnlLine.VALIDATE("Account No.",PurchLine."IC Partner Code");
- L5740 [record_update] TempICGenJnlLine.VALIDATE("Bal. Account Type",TempICGenJnlLine."Bal. Account Type"::"G/L Account");
- L5741 [record_update] TempICGenJnlLine.VALIDATE("Bal. Account No.",PurchLine."No.");
- L5746 [conditional_branch] IF Cust.FINDFIRST THEN BEGIN
- L5747 [record_update] TempICGenJnlLine.VALIDATE("Bal. Gen. Bus. Posting Group",Cust."Gen. Bus. Posting Group");
- L5748 [record_update] TempICGenJnlLine.VALIDATE("Bal. VAT Bus. Posting Group",Cust."VAT Bus. Posting Group");
- L5750 [record_update] TempICGenJnlLine.VALIDATE("Bal. VAT Prod. Posting Group",PurchLine."VAT Prod. Posting Group");
- L5755 [conditional_branch] IF ICPartner."Cost Distribution in LCY" AND (PurchLine."Currency Code" <> '') THEN BEGIN
- L5767 [conditional_branch] ELSE
- L5773 [conditional_branch] END ELSE BEGIN
- L5781 [conditional_branch] ELSE
- L5784 [conditional_branch] IF TempICGenJnlLine."Bal. VAT %" <> 0 THEN
- L5787 [record_update] TempICGenJnlLine.VALIDATE(Amount);

### Codeunit 90 / PostICGenJnl
Source: codeunit/Codeunit90.txt
- L5796 [conditional_branch] IF TempICGenJnlLine.FIND('-') THEN
- L5800 [conditional_branch] IF TempICGenJnlLine.Amount <> 0 THEN

### Codeunit 90 / TestGetRcptPPmtAmtToDeduct
Source: codeunit/Codeunit90.txt
- L5819 [conditional_branch] IF PurchLine2.ISEMPTY THEN
- L5823 [conditional_branch] IF PurchLine2.FINDSET THEN
- L5825 [conditional_branch] IF PurchRcptLine.GET(PurchLine2."Receipt No.",PurchLine2."Receipt Line No.") THEN BEGIN
- L5829 [conditional_branch] IF TempPurchRcptLine.INSERT THEN;
- L5846 [conditional_branch] IF TempPurchLine3.FINDSET THEN
- L5848 [conditional_branch] IF TempPurchRcptLine.GET(TempPurchLine3."Receipt No.",TempPurchLine3."Receipt Line No.") THEN BEGIN
- L5849 [conditional_branch] IF PurchLine2.GET(TempPurchLine3."Document Type"::Order,TempPurchRcptLine."Order No.",TempPurchRcptLine."Order Line No.") THEN
- L5855 [conditional_branch] IF TempTotalPurchLine."Prepmt Amt to Deduct" > MaxAmtToDeduct THEN
- L5856 [validation] ERROR(STRSUBSTNO(Text050,PurchLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));
- L5861 [validation] ERROR(STRSUBSTNO(Text051,PurchLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));

### Codeunit 90 / AdjustInvLineWith100PctPrepmt
Source: codeunit/Codeunit90.txt
- L5872 [conditional_branch] IF PurchInvoiceLine."Prepayment %" = 100 THEN BEGIN
- L5875 [conditional_branch] IF TempTotalPurchLine."Qty. to Invoice" = PurchOrderLine.Quantity - PurchOrderLine."Quantity Invoiced" THEN BEGIN
- L5878 [conditional_branch] IF DiffAmtToDeduct <> 0 THEN BEGIN

### Codeunit 90 / ArchiveUnpostedOrder
Source: codeunit/Codeunit90.txt
- L5893 [conditional_branch] IF NOT PurchSetup."Archive Quotes and Orders" THEN
- L5895 [conditional_branch] IF NOT (PurchHeader."Document Type" IN [PurchHeader."Document Type"::Order,PurchHeader."Document Type"::"Return Order"]) THEN
- L5901 [conditional_branch] IF PurchHeader."Document Type" = PurchHeader."Document Type"::Order THEN
- L5903 [conditional_branch] ELSE
- L5905 [conditional_branch] IF NOT PurchLine.ISEMPTY THEN BEGIN
- L5907 [transaction_boundary] COMMIT;

### Codeunit 90 / PostItemJrnlLineJobConsumption
Source: codeunit/Codeunit90.txt
- L5916 [conditional_branch] IF "Job No." <> '' THEN BEGIN
- L5920 [conditional_branch] IF PurchHeader.Invoice THEN BEGIN
- L5926 [conditional_branch] IF ItemLedgEntry.FINDFIRST THEN
- L5931 [conditional_branch] IF "Quantity Received" <> 0 THEN
- L5934 [conditional_branch] IF QtyToBeReceived <> 0 THEN BEGIN
- L5937 [conditional_branch] IF ReservationEntry3.FIND('-') THEN BEGIN
- L5938 [conditional_branch] IF ReservationEntry2.FIND('+') THEN
- L5940 [conditional_branch] ELSE
- L5945 [conditional_branch] IF ReservationEntry2.Positive THEN
- L5947 [conditional_branch] ELSE
- L5952 [state_transition] ReservationEntry2.Quantity := ReservationEntry2.Quantity * -1;
- L5958 [conditional_branch] IF QtyToBeReceivedBase <> 0 THEN
- L5959 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L5961 [conditional_branch] ELSE
- L5968 [conditional_branch] IF QtyToBeInvoiced <> 0 THEN BEGIN

### Codeunit 90 / GetNextItemLedgEntryNo
Source: codeunit/Codeunit90.txt
- L5982 [conditional_branch] IF FINDLAST THEN

### Codeunit 90 / ItemLedgerEntryExist
Source: codeunit/Codeunit90.txt
- L5991 [conditional_branch] IF PurchHeader.Receive OR PurchHeader.Ship THEN
- L5997 [conditional_branch] ELSE

### Codeunit 90 / LockTables
Source: codeunit/Codeunit90.txt
- L6011 [conditional_branch] IF NOT GLSetup.OptimGLEntLockForMultiuserEnv THEN BEGIN
- L6013 [conditional_branch] IF GLEntry.FINDLAST THEN;

### Codeunit 90 / MAX
Source: codeunit/Codeunit90.txt
- L6019 [conditional_branch] IF number1 > number2 THEN

### Codeunit 90 / SortLines
Source: codeunit/Codeunit90.txt
- L6027 [conditional_branch] IF GLSetup.OptimGLEntLockForMultiuserEnv THEN
- L6029 [conditional_branch] ELSE

### Codeunit 90 / CreateJobPurchLine
Source: codeunit/Codeunit90.txt
- L6036 [conditional_branch] IF PricesIncludingVAT THEN
- L6037 [conditional_branch] IF JobPurchLine2."VAT Calculation Type" = JobPurchLine2."VAT Calculation Type"::"Full VAT" THEN
- L6039 [conditional_branch] ELSE

### Codeunit 90 / RevertWarehouseEntry
Source: codeunit/Codeunit90.txt
- L6045 [conditional_branch] IF PostJobConsumptionBeforePurch OR (JobNo = '') OR PositiveWhseEntrycreated THEN
- L6049 [state_transition] Quantity := -Quantity;

### Codeunit 90 / CreatePositiveEntry
Source: codeunit/Codeunit90.txt
- L6059 [conditional_branch] IF PostJobConsumptionBeforePurch OR (JobNo <> '') THEN BEGIN
- L6061 [state_transition] Quantity := -Quantity;

### Codeunit 90 / CheckItemCharge
Source: codeunit/Codeunit90.txt
- L6084 [conditional_branch] CASE "Applies-to Doc. Type" OF
- L6095 [validation] ERROR(Text062Err);
- L6106 [validation] ERROR(Text062Err);

### Codeunit 90 / InitProgressWindow
Source: codeunit/Codeunit90.txt
- L6112 [conditional_branch] IF PurchHeader.Invoice THEN
- L6119 [conditional_branch] ELSE

### Codeunit 90 / UpdateQtyPerUnitOfMeasure
Source: codeunit/Codeunit90.txt
- L6131 [conditional_branch] IF PurchLine."Qty. per Unit of Measure" = 0 THEN
- L6137 [conditional_branch] ELSE

### Codeunit 90 / UpdateQtyToBeInvoiced
Source: codeunit/Codeunit90.txt
- L6143 [conditional_branch] IF PurchLine."Qty. to Invoice" * PurchRcptLine.Quantity < 0 THEN
- L6145 [conditional_branch] IF TrackingSpecificationExists THEN BEGIN
- L6148 [conditional_branch] END ELSE BEGIN
- L6152 [conditional_branch] IF ABS(QtyToBeInvoiced) > ABS(PurchRcptLine.Quantity - PurchRcptLine."Quantity Invoiced") THEN BEGIN

### Codeunit 90 / UpdateRemainingQtyToBeInvoiced
Source: codeunit/Codeunit90.txt
- L6162 [conditional_branch] IF RemQtyToInvoiceCurrLine > RemQtyToBeInvoiced THEN BEGIN

### Codeunit 90 / GetCountryCode
Source: codeunit/Codeunit90.txt
- L6172 [conditional_branch] IF SalesLine."Shipment No." <> '' THEN BEGIN

### Codeunit 90 / GetCountryRegionCode
Source: codeunit/Codeunit90.txt
- L6191 [conditional_branch] IF ShipToCode <> '' THEN BEGIN

### Codeunit 90 / CheckItemReservDisruption
Source: codeunit/Codeunit90.txt
- L6234 [validation] ERROR('');

### Codeunit 90 / InsertInvoiceOrCrMemoLine
Source: codeunit/Codeunit90.txt
- L6254 [conditional_branch] IF "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] THEN BEGIN
- L6259 [state_transition] PurchInvLine.Quantity := TempPurchLine."Qty. to Invoice";
- L6263 [conditional_branch] END ELSE BEGIN // Credit Memo
- L6268 [state_transition] PurchCrMemoLine.Quantity := TempPurchLine."Qty. to Invoice";

### Codeunit 90 / DeleteReservationEntryRelateJobNo
Source: codeunit/Codeunit90.txt
- L6279 [conditional_branch] IF JobNo = '' THEN
- L6288 [conditional_branch] IF DocumentType = PurchLine."Document Type"::Order THEN
- L6290 [conditional_branch] IF DocumentType = PurchLine."Document Type"::"Return Order" THEN
- L6292 [record_delete] DELETEALL(TRUE);

### Codeunit 90 / UpdatePurchLineDimSetIDFromAppliedEntry
Source: codeunit/Codeunit90.txt
- L6304 [conditional_branch] IF "Appl.-to Item Entry" <> 0 THEN BEGIN

### Codeunit 90 / CheckCertificateOfSupplyStatus
Source: codeunit/Codeunit90.txt
- L6318 [conditional_branch] IF ReturnShptLine.Quantity <> 0 THEN

### Codeunit 90 / CheckSalesCertificateOfSupplyStatus
Source: codeunit/Codeunit90.txt
- L6332 [conditional_branch] IF SalesShptLine.Quantity <> 0 THEN

### Codeunit 90 / GetSign
Source: codeunit/Codeunit90.txt
- L6343 [conditional_branch] IF Value > 0 THEN

### Codeunit 90 / CheckGudangWMS
Source: codeunit/Codeunit90.txt
- L6377 [conditional_branch] IF "Document Type" = "Document Type"::Order THEN
- L6381 [conditional_branch] IF(UPPERCASE(USERID) = 'DATASCRIP\ARI_FERDIAN') THEN BEGIN

### Codeunit 5763 / Code
Source: codeunit/Codeunit5763.txt
- L75 [conditional_branch] IF FIND('-') THEN
- L77 [validation] TESTFIELD("Unit of Measure Code");
- L78 [conditional_branch] IF "Shipping Advice" = "Shipping Advice"::Complete THEN
- L79 [validation] TESTFIELD("Qty. (Base)","Qty. to Ship (Base)" + "Qty. Shipped (Base)");
- L85 [conditional_branch] IF Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete) THEN
- L87 [conditional_branch] IF Location."Bin Mandatory" THEN
- L88 [validation] TESTFIELD("Bin Code");
- L90 [conditional_branch] IF Location.Ownership THEN
- L91 [validation] TESTFIELD(Ownership);
- L93 [conditional_branch] IF NOT "Assemble to Order" THEN
- L94 [conditional_branch] IF NOT FullATOPosted THEN
- L95 [validation] ERROR(FullATONotPostedErr,"No.","Line No.");
- L97 [conditional_branch] ELSE
- L98 [validation] ERROR(Text001);
- L105 [validation] WhseShptHeader.TESTFIELD("Posting Date");
- L106 [conditional_branch] IF WhseShptHeader."Shipping No." = '' THEN BEGIN
- L107 [validation] WhseShptHeader.TESTFIELD("Shipping No. Series");
- L114 [transaction_boundary] COMMIT;
- L129 [transaction_boundary] COMMIT;
- L134 [conditional_branch] IF FINDLAST THEN;

### Codeunit 5763 / GetSourceDocument
Source: codeunit/Codeunit5763.txt
- L150 [conditional_branch] CASE "Source Type" OF

### Codeunit 5763 / MakePreliminaryChecks
Source: codeunit/Codeunit5763.txt
- L167 [conditional_branch] IF GenJnlCheckLine.DateNotAllowed("Posting Date") THEN

### Codeunit 5763 / InitSourceDocumentHeader
Source: codeunit/Codeunit5763.txt
- L180 [conditional_branch] CASE "Source Type" OF
- L188 [record_update] SalesHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");
- L224 [conditional_branch] IF ModifyHeader THEN
- L234 [record_update] PurchHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");
- L244 [conditional_branch] IF WhseShptHeader."External Document No." <> '' THEN BEGIN
- L254 [conditional_branch] IF ModifyHeader THEN
- L263 [record_update] TransHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");
- L272 [conditional_branch] IF WhseShptHeader."External Document No." <> '' THEN BEGIN
- L296 [conditional_branch] IF ModifyHeader THEN
- L301 [conditional_branch] IF (ServiceHeader."Posting Date" = 0D) OR (ServiceHeader."Posting Date" <> WhseShptHeader."Posting Date") THEN BEGIN
- L304 [record_update] ServiceHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");

### Codeunit 5763 / InitSourceDocumentLines
Source: codeunit/Codeunit5763.txt
- L322 [conditional_branch] CASE WhseShptLine2."Source Type" OF

### Codeunit 5763 / PostSourceDocument
Source: codeunit/Codeunit5763.txt
- L348 [conditional_branch] CASE "Source Type" OF
- L353 [conditional_branch] IF CustomProcess THEN
- L354 [conditional_branch] IF NOT (CustomPostingDate = 0D) THEN
- L358 [conditional_branch] IF SalesHeader.CODJT OR SalesHeader.TTF THEN
- L360 [conditional_branch] ELSE BEGIN
- L361 [record_update] SalesHeader.VALIDATE("Document Date",SalesHeader.SetDocDate(SalesHeader."Document Date",CustomPostingDate));
- L366 [conditional_branch] IF "Source Document" = "Source Document"::"Sales Order" THEN
- L368 [conditional_branch] ELSE
- L382 [conditional_branch] CASE WhseSetup."Shipment Posting Policy" OF
- L385 [conditional_branch] IF SalesPost.RUN(SalesHeader) THEN
- L395 [conditional_branch] IF Print THEN
- L396 [conditional_branch] IF "Source Document" = "Source Document"::"Sales Order" THEN BEGIN
- L400 [conditional_branch] IF Invoice THEN BEGIN
- L410 [conditional_branch] IF "Source Document" = "Source Document"::"Purchase Order" THEN
- L412 [conditional_branch] ELSE
- L417 [conditional_branch] CASE WhseSetup."Shipment Posting Policy" OF
- L420 [conditional_branch] IF PurchPost.RUN(PurchHeader) THEN
- L430 [conditional_branch] IF Print THEN
- L431 [conditional_branch] IF "Source Document" = "Source Document"::"Purchase Return Order" THEN BEGIN
- L435 [conditional_branch] IF Invoice THEN BEGIN
- L446 [conditional_branch] CASE WhseSetup."Shipment Posting Policy" OF
- L449 [conditional_branch] IF TransferPostShipment.RUN(TransHeader) THEN
- L459 [conditional_branch] IF Print THEN BEGIN
- L469 [conditional_branch] CASE WhseSetup."Shipment Posting Policy" OF
- L472 [conditional_branch] IF ServicePost.RUN(ServiceHeader) THEN
- L481 [conditional_branch] IF Print THEN
- L482 [conditional_branch] IF "Source Document" = "Source Document"::"Service Order" THEN BEGIN
- L486 [conditional_branch] IF Invoice THEN BEGIN

### Codeunit 5763 / PrintReport
Source: codeunit/Codeunit5763.txt
- L504 [validation] ReportSelection.TESTFIELD("Report ID");
- L505 [conditional_branch] CASE ReportUsage OF

### Codeunit 5763 / PostUpdateWhseDocuments
Source: codeunit/Codeunit5763.txt
- L534 [conditional_branch] IF FIND('-') THEN BEGIN
- L537 [conditional_branch] IF "Qty. Outstanding" = "Qty. to Ship" THEN
- L539 [conditional_branch] ELSE BEGIN
- L541 [record_update] WhseShptLine2.VALIDATE("Qty. Outstanding","Qty. Outstanding" - "Qty. to Ship");
- L544 [state_transition] WhseShptLine2.Status := WhseShptLine2.CalcStatusShptLine;
- L552 [conditional_branch] IF NOT WhseShptLine2.FINDFIRST THEN BEGIN
- L555 [conditional_branch] END ELSE BEGIN
- L557 [conditional_branch] IF WhseShptHeaderParam."Create Posted Header" THEN BEGIN

### Codeunit 5763 / GetResultMessage
Source: codeunit/Codeunit5763.txt
- L571 [conditional_branch] IF CounterSourceDocOK > 0 THEN
- L573 [conditional_branch] IF CounterSourceDocOK < CounterSourceDocTotal THEN

### Codeunit 5763 / CreatePostedShptHeader
Source: codeunit/Codeunit5763.txt
- L592 [conditional_branch] IF NOT WhseShptHeader."Create Posted Header" THEN BEGIN
- L660 [conditional_branch] IF WhseComment.FIND('-') THEN

### Codeunit 5763 / CreatePostedShptLine
Source: codeunit/Codeunit5763.txt
- L677 [state_transition] Quantity := WhseShptLine."Qty. to Ship";
- L679 [conditional_branch] IF WhseShptHeader."Shipment Date" <> 0D THEN
- L686 [conditional_branch] CASE "Source Document" OF

### Codeunit 5763 / UpdateWhseShptLineBuf
Source: codeunit/Codeunit5763.txt
- L714 [conditional_branch] IF NOT WhseShptLineBuf.FIND THEN BEGIN

### Codeunit 5763 / PostWhseJnlLine
Source: codeunit/Codeunit5763.txt
- L728 [conditional_branch] IF Location."Bin Mandatory" THEN BEGIN
- L733 [conditional_branch] IF TempWhseJnlLine2.FIND('-') THEN

### Codeunit 5763 / CreateWhseJnlLine
Source: codeunit/Codeunit5763.txt
- L777 [conditional_branch] IF WhseShptLineRec.FIND('-') THEN
- L781 [conditional_branch] CASE "Source Document" OF

### Codeunit 5763 / GetItemUnitOfMeasure2
Source: codeunit/Codeunit5763.txt
- L826 [conditional_branch] IF NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode) THEN

### Codeunit 5763 / GetLocation
Source: codeunit/Codeunit5763.txt
- L832 [conditional_branch] IF LocationCode = '' THEN
- L834 [conditional_branch] ELSE
- L835 [conditional_branch] IF LocationCode <> Location.Code THEN

### Codeunit 5763 / EnsureAuthorization
Source: codeunit/Codeunit5763.txt
- L843 [conditional_branch] IF NOT SalesHeader.ISEMPTY THEN BEGIN
- L844 [conditional_branch] IF DOPaymentMgt.IsValidPaymentMethod(SalesHeader."Payment Method Code") AND DOPaymentMgt.IsAuthorizationRequired THEN

### Codeunit 5763 / CheckItemTrkgPicked
Source: codeunit/Codeunit5763.txt
- L857 [conditional_branch] IF WhseShptLine."Assemble to Order" THEN
- L860 [conditional_branch] IF NOT (WhseSNRequired OR WhseLNRequired) THEN
- L868 [conditional_branch] IF ReservationEntry.FIND('-') THEN
- L880 [conditional_branch] IF WhseItemTrkgLine.FIND('-') THEN
- L884 [conditional_branch] IF QtyPickedBase < ABS(ReservationEntry."Qty. to Handle (Base)") THEN
- L885 [validation] ERROR(Text006,

### Codeunit 5763 / HandleSalesLine
Source: codeunit/Codeunit5763.txt
- L907 [conditional_branch] IF SalesLine.FIND('-') THEN
- L910 [conditional_branch] IF FIND('-') THEN BEGIN
- L911 [conditional_branch] IF "Source Document" = "Source Document"::"Sales Order" THEN BEGIN
- L915 [conditional_branch] IF ATOLineFound THEN BEGIN
- L919 [conditional_branch] IF NonATOLineFound THEN BEGIN
- L925 [conditional_branch] IF ModifyLine THEN BEGIN
- L926 [record_update] SalesLine.VALIDATE("Qty. to Ship",SumOfQtyToShip);
- L928 [conditional_branch] IF ATOLineFound THEN
- L930 [conditional_branch] IF Invoice THEN
- L931 [record_update] SalesLine.VALIDATE(
- L935 [conditional_branch] END ELSE BEGIN
- L937 [conditional_branch] IF ModifyLine THEN BEGIN
- L938 [record_update] SalesLine.VALIDATE("Return Qty. to Receive",-"Qty. to Ship");
- L939 [conditional_branch] IF Invoice THEN
- L940 [record_update] SalesLine.VALIDATE(
- L952 [conditional_branch] IF ATOLineFound THEN
- L953 [conditional_branch] IF AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No.") THEN BEGIN
- L955 [record_update] AsmHeader.MODIFY(TRUE);
- L958 [conditional_branch] IF SalesLine."Bin Code" <> "Bin Code" THEN BEGIN
- L961 [conditional_branch] IF ATOLineFound THEN
- L964 [conditional_branch] END ELSE BEGIN
- L972 [conditional_branch] IF ModifyLine THEN BEGIN
- L973 [conditional_branch] IF "Source Document" = "Source Document"::"Sales Order" THEN
- L974 [record_update] SalesLine.VALIDATE("Qty. to Ship",0)
- L975 [conditional_branch] ELSE
- L976 [record_update] SalesLine.VALIDATE("Return Qty. to Receive",0);
- L977 [record_update] SalesLine.VALIDATE("Qty. to Invoice",0);
- L980 [conditional_branch] IF ModifyLine THEN

### Codeunit 5763 / HandlePurchaseLine
Source: codeunit/Codeunit5763.txt
- L994 [conditional_branch] IF PurchLine.FIND('-') THEN
- L997 [conditional_branch] IF FIND('-') THEN BEGIN
- L998 [conditional_branch] IF "Source Document" = "Source Document"::"Purchase Order" THEN BEGIN
- L1000 [conditional_branch] IF ModifyLine THEN BEGIN
- L1001 [record_update] PurchLine.VALIDATE("Qty. to Receive",-"Qty. to Ship");
- L1002 [conditional_branch] IF Invoice THEN
- L1003 [record_update] PurchLine.VALIDATE(
- L1007 [conditional_branch] END ELSE BEGIN
- L1009 [conditional_branch] IF ModifyLine THEN BEGIN
- L1010 [record_update] PurchLine.VALIDATE("Return Qty. to Ship","Qty. to Ship");
- L1011 [conditional_branch] IF Invoice THEN
- L1012 [record_update] PurchLine.VALIDATE(
- L1024 [conditional_branch] IF PurchLine."Bin Code" <> "Bin Code" THEN BEGIN
- L1028 [conditional_branch] END ELSE BEGIN
- L1033 [conditional_branch] IF ModifyLine THEN BEGIN
- L1034 [conditional_branch] IF "Source Document" = "Source Document"::"Purchase Order" THEN
- L1035 [record_update] PurchLine.VALIDATE("Qty. to Receive",0)
- L1036 [conditional_branch] ELSE
- L1037 [record_update] PurchLine.VALIDATE("Return Qty. to Ship",0);
- L1038 [record_update] PurchLine.VALIDATE("Qty. to Invoice",0);
- L1041 [conditional_branch] IF ModifyLine THEN

### Codeunit 5763 / HandleTransferLine
Source: codeunit/Codeunit5763.txt
- L1055 [conditional_branch] IF TransLine.FIND('-') THEN
- L1058 [conditional_branch] IF FIND('-') THEN BEGIN
- L1060 [conditional_branch] IF ModifyLine THEN
- L1061 [record_update] TransLine.VALIDATE("Qty. to Ship","Qty. to Ship");
- L1069 [conditional_branch] IF TransLine."Transfer-from Bin Code" <> "Bin Code" THEN BEGIN
- L1073 [conditional_branch] END ELSE BEGIN
- L1075 [conditional_branch] IF ModifyLine THEN BEGIN
- L1076 [record_update] TransLine.VALIDATE("Qty. to Ship",0);
- L1077 [record_update] TransLine.VALIDATE("Qty. to Receive",0);
- L1080 [conditional_branch] IF ModifyLine THEN

### Codeunit 5763 / HandleServiceLine
Source: codeunit/Codeunit5763.txt
- L1094 [conditional_branch] IF ServLine.FIND('-') THEN
- L1097 [conditional_branch] IF FIND('-') THEN BEGIN   // Whse Shipment Line
- L1098 [conditional_branch] IF "Source Document" = "Source Document"::"Service Order" THEN BEGIN
- L1100 [conditional_branch] IF ModifyLine THEN BEGIN
- L1101 [record_update] ServLine.VALIDATE("Qty. to Ship","Qty. to Ship");
- L1103 [conditional_branch] IF InvoiceService THEN BEGIN
- L1104 [record_update] ServLine.VALIDATE("Qty. to Consume",0);
- L1105 [record_update] ServLine.VALIDATE(
- L1112 [conditional_branch] IF ServLine."Bin Code" <> "Bin Code" THEN BEGIN
- L1116 [conditional_branch] END ELSE BEGIN
- L1124 [conditional_branch] IF ModifyLine THEN BEGIN
- L1125 [conditional_branch] IF "Source Document" = "Source Document"::"Service Order" THEN
- L1126 [record_update] ServLine.VALIDATE("Qty. to Ship",0);
- L1127 [record_update] ServLine.VALIDATE("Qty. to Invoice",0);
- L1128 [record_update] ServLine.VALIDATE("Qty. to Consume",0);
- L1131 [conditional_branch] IF ModifyLine THEN

### Codeunit 5763 / ModifyIfDifferent
Source: codeunit/Codeunit5763.txt
- L1139 [conditional_branch] IF (Source = '') OR (Target = Source) THEN

### Codeunit 5763 / UpdatePostingDateBatch
Source: codeunit/Codeunit5763.txt
- L1168 [conditional_branch] IF CustomProcess THEN BEGIN
- L1169 [conditional_branch] IF NOT (CustomPostingDate = 0D) THEN
- L1174 [conditional_branch] IF WhseShptHeader.CODJT OR WhseShptHeader.TTF THEN BEGIN
- L1177 [conditional_branch] END ELSE BEGIN
- L1178 [record_update] SalesHeader.VALIDATE("Document Date",SalesHeader.SetDocDate(SalesHeader."Document Date",CustomPostingDate));
- L1184 [conditional_branch] END ELSE BEGIN
- L1185 [conditional_branch] IF WhseShptHeader.CODJT OR WhseShptHeader.TTF THEN BEGIN

### Codeunit 5763 / CheckDeptMAS
Source: codeunit/Codeunit5763.txt
- L1208 [conditional_branch] IF whs_header.COUNT > 0 THEN
- L1209 [validation] ERROR('Dept Code masih kosong');
- L1217 [conditional_branch] IF whs_header.COUNT > 0 THEN
- L1218 [validation] ERROR('Dept Code kepala 4 baru digunakan mulai 2 Jan 2017');
- L1226 [conditional_branch] IF whs_header.COUNT > 0 THEN
- L1227 [validation] ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');

### Codeunit 70 / CalculateInvoiceDiscount
Source: codeunit/Codeunit70.txt
- L48 [validation] PurchHeader.TESTFIELD("Vendor Posting Group");
- L58 [conditional_branch] IF PurchLine2.FINDSET(TRUE,FALSE) THEN
- L60 [record_update] PurchLine2.VALIDATE("Direct Unit Cost",0);
- L70 [conditional_branch] IF PurchLine2.FIND('-') THEN;
- L79 [conditional_branch] IF NOT TemporaryHeader THEN
- L82 [conditional_branch] IF PurchHeader."Posting Date" = 0D THEN
- L84 [conditional_branch] ELSE
- L90 [conditional_branch] IF VendInvDisc."Service Charge" <> 0 THEN BEGIN
- L91 [validation] VendPostingGr.TESTFIELD("Service Charge Acc.");
- L92 [conditional_branch] IF PurchHeader."Currency Code" = '' THEN
- L94 [conditional_branch] ELSE
- L96 [conditional_branch] IF TemporaryHeader THEN
- L98 [conditional_branch] IF NOT TempServiceChargeLine.ISEMPTY THEN BEGIN
- L101 [conditional_branch] IF PurchHeader."Prices Including VAT" THEN
- L102 [record_update] PurchLine2.VALIDATE(
- L107 [conditional_branch] ELSE
- L108 [record_update] PurchLine2.VALIDATE("Direct Unit Cost",VendInvDisc."Service Charge");
- L110 [conditional_branch] END ELSE BEGIN
- L116 [conditional_branch] IF TemporaryHeader THEN
- L120 [record_update] PurchLine2.VALIDATE("No.",VendPostingGr."Service Charge Acc.");
- L122 [record_update] PurchLine2.VALIDATE(Quantity,1);
- L126 [record_update] PurchLine2.VALIDATE("Return Qty. to Ship",PurchLine2.Quantity)
- L127 [conditional_branch] ELSE
- L128 [record_update] PurchLine2.VALIDATE("Qty. to Receive",PurchLine2.Quantity);
- L129 [conditional_branch] IF PurchHeader."Prices Including VAT" THEN
- L130 [record_update] PurchLine2.VALIDATE(
- L135 [conditional_branch] ELSE
- L136 [record_update] PurchLine2.VALIDATE("Direct Unit Cost",VendInvDisc."Service Charge");
- L141 [conditional_branch] END ELSE
- L142 [conditional_branch] IF TempServiceChargeLine.FINDSET(FALSE,FALSE) THEN
- L144 [conditional_branch] IF (TempServiceChargeLine."Receipt No." = '') AND (TempServiceChargeLine."Qty. Rcd. Not Invoiced (Base)" = 0) THEN BEGIN
- L146 [record_delete] PurchLine2.DELETE(TRUE);
- L150 [conditional_branch] IF VendInvDiscRecExists(PurchHeader."Invoice Disc. Code") THEN BEGIN
- L151 [conditional_branch] IF InvDiscBase <> ChargeBase THEN
- L157 [conditional_branch] IF NOT TemporaryHeader THEN

### Codeunit 70 / CalculateIncDiscForHeader
Source: codeunit/Codeunit70.txt
- L183 [conditional_branch] IF NOT PurchSetup."Calc. Inv. Discount" THEN

### Codeunit 7301 / Code
Source: codeunit/Codeunit7301.txt
- L42 [conditional_branch] IF ("Qty. (Absolute)" = 0) AND ("Qty. (Base)" = 0) AND (NOT "Phys. Inventory") THEN
- L45 [conditional_branch] IF WhseEntryNo = 0 THEN BEGIN
- L47 [conditional_branch] IF GlobalWhseEntry.FINDLAST THEN
- L51 [conditional_branch] IF "From Bin Code" <> '' THEN BEGIN
- L53 [conditional_branch] IF "To Bin Code" <> '' THEN BEGIN
- L58 [conditional_branch] END ELSE

### Codeunit 7301 / InitWhseEntry
Source: codeunit/Codeunit7301.txt
- L78 [conditional_branch] IF "Entry Type" <> "Entry Type"::Movement THEN BEGIN
- L79 [conditional_branch] IF Sign >= 0 THEN
- L81 [conditional_branch] ELSE
- L83 [conditional_branch] END ELSE
- L99 [conditional_branch] IF Location."Directed Put-away and Pick" THEN BEGIN
- L100 [state_transition] WhseEntry.Quantity := "Qty. (Absolute)" * Sign;
- L103 [conditional_branch] END ELSE BEGIN
- L104 [state_transition] WhseEntry.Quantity := "Qty. (Absolute, Base)" * Sign;
- L127 [conditional_branch] IF OnMovement AND ("Entry Type" = "Entry Type"::Movement) THEN BEGIN
- L128 [conditional_branch] IF "New Serial No." <> '' THEN
- L130 [conditional_branch] IF "New Lot No." <> '' THEN
- L132 [conditional_branch] IF ("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::Movement) THEN
- L142 [conditional_branch] IF Sign > 0 THEN BEGIN
- L143 [conditional_branch] IF BinCode <> Location."Adjustment Bin Code" THEN BEGIN
- L148 [conditional_branch] ELSE
- L149 [conditional_branch] IF Location."Default Bin Selection" = Location."Default Bin Selection"::"Last-Used Bin" THEN
- L152 [conditional_branch] END ELSE BEGIN
- L153 [conditional_branch] IF BinCode <> Location."Adjustment Bin Code" THEN

### Codeunit 7301 / DeleteFromBinContent
Source: codeunit/Codeunit7301.txt
- L171 [conditional_branch] IF WhseLNRequired THEN
- L173 [conditional_branch] IF WhseSNRequired THEN
- L177 [conditional_branch] IF FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0 THEN BEGIN
- L185 [conditional_branch] IF WhseLNRequired THEN
- L187 [conditional_branch] IF WhseSNRequired THEN
- L192 [conditional_branch] IF WhseEntry2."Qty. (Base)" + "Qty. (Base)" <> 0 THEN
- L198 [conditional_branch] IF FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0 THEN
- L204 [conditional_branch] END ELSE
- L205 [conditional_branch] IF FromBinContent."Quantity (Base)" + "Qty. (Base)" < 0 THEN BEGIN
- L207 [conditional_branch] IF FromBinContent.Quantity + Quantity = 0 THEN
- L209 [conditional_branch] ELSE

### Codeunit 7301 / RegisterRoundResidual
Source: codeunit/Codeunit7301.txt
- L228 [state_transition] WhseJnlLine2.Quantity := 0;
- L230 [conditional_branch] IF WhseEntry2."Qty. (Base)" > ABS("Qty. (Base)") THEN BEGIN
- L233 [conditional_branch] END ELSE BEGIN

### Codeunit 7301 / InsertWhseEntry
Source: codeunit/Codeunit7301.txt
- L258 [conditional_branch] IF ItemTrackingCode.GET(Item."Item Tracking Code") THEN
- L264 [conditional_branch] IF WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.") THEN
- L265 [validation] ERROR(Text001,"Serial No.");
- L270 [validation] TESTFIELD("Expiration Date");
- L272 [conditional_branch] IF (ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate) THEN
- L273 [validation] TESTFIELD("Expiration Date",ExistingExpDate)
- L278 [conditional_branch] IF Quantity > 0 THEN BEGIN
- L279 [conditional_branch] IF Bin.Empty THEN BEGIN
- L283 [conditional_branch] END ELSE BEGIN
- L288 [conditional_branch] IF WhseEntry2."Qty. (Base)" = 0 THEN BEGIN
- L289 [conditional_branch] IF NOT Bin.Empty THEN BEGIN
- L293 [conditional_branch] END ELSE
- L294 [conditional_branch] IF Bin.Empty THEN BEGIN

### Codeunit 7301 / InsertToBinContent
Source: codeunit/Codeunit7301.txt
- L324 [conditional_branch] IF WhseIntegrationMgt.IsOpenShopFloorBin("Location Code","Bin Code") THEN BEGIN
- L327 [conditional_branch] END ELSE
- L329 [conditional_branch] IF NOT Location."Directed Put-away and Pick" THEN BEGIN
- L330 [conditional_branch] IF WMSMgt.CheckDefaultBin("Item No.","Variant Code","Location Code","Bin Code") THEN BEGIN
- L331 [conditional_branch] IF Location."Default Bin Selection" = Location."Default Bin Selection"::"Last-Used Bin" THEN BEGIN
- L335 [conditional_branch] END ELSE

### Codeunit 7301 / UpdateDefaultBinContent
Source: codeunit/Codeunit7301.txt
- L359 [conditional_branch] IF BinContent.FINDFIRST THEN
- L360 [conditional_branch] IF BinContent."Bin Code" <> BinCode THEN BEGIN
- L365 [conditional_branch] IF BinContent."Bin Code" <> BinCode THEN BEGIN

### Codeunit 7301 / DeleteDefaultBinContent
Source: codeunit/Codeunit7301.txt
- L385 [conditional_branch] IF BinContent.FINDFIRST THEN BEGIN

### Codeunit 7301 / InsertWhseReg
Source: codeunit/Codeunit7301.txt
- L394 [conditional_branch] IF WhseReg."No." = 0 THEN BEGIN
- L396 [conditional_branch] IF WhseReg.FIND('+') THEN
- L398 [conditional_branch] ELSE
- L408 [conditional_branch] END ELSE BEGIN
- L413 [conditional_branch] IF WhseEntryNo > WhseReg."To Entry No." THEN

### Codeunit 7301 / GetLocation
Source: codeunit/Codeunit7301.txt
- L429 [conditional_branch] IF Location.Code <> LocationCode THEN

### Codeunit 7301 / GetItemDescription
Source: codeunit/Codeunit7301.txt
- L436 [conditional_branch] IF Item.Description = Description2 THEN

### Codeunit 7301 / GetItem
Source: codeunit/Codeunit7301.txt
- L443 [conditional_branch] IF Item."No." <> ItemNo THEN

## Semantic evidence summary (static observations, not execution order)
### Conditional Branch (1108)
- codeunit/Codeunit90.txt:71 IF PurchLine.FINDFIRST THEN
- codeunit/Codeunit90.txt:73 IF PurchLine."Line Discount %" < 0 THEN
- codeunit/Codeunit90.txt:80 IF PostingDateExists AND (ReplacePostingDate OR ("Posting Date" = 0D)) THEN BEGIN
- codeunit/Codeunit90.txt:85 IF PostingDateExists AND (ReplaceDocumentDate OR ("Document Date" = 0D)) THEN
- codeunit/Codeunit90.txt:89 IF NOT ("Document Type" IN ["Document Type"::Invoice, "Document Type"::"Credit Memo"]) THEN
- codeunit/Codeunit90.txt:90 IF ("No. Printed" = 0) OR ("On Hold" <> '') THEN
- codeunit/Codeunit90.txt:104 IF Rec_PL.FINDSET THEN
- codeunit/Codeunit90.txt:107 IF Rec_Loc.GET(Rec_PL."Location Code") THEN
- codeunit/Codeunit90.txt:108 IF Rec_Loc.Ownership THEN
- codeunit/Codeunit90.txt:116 IF PurchHeader."Document Type" = PurchHeader."Document Type"::Order THEN
- codeunit/Codeunit90.txt:118 IF PurchHeader."Order Date" > 012616D THEN
- codeunit/Codeunit90.txt:120 IF PurchHeader."Approval Now" <> 'COMPLETED APPROVAL' THEN
- codeunit/Codeunit90.txt:123 IF (PurchHeader."Responsibility Center"='DIVISI III') AND (PurchHeader."Buy-from Vendor No."='101') THEN
- codeunit/Codeunit90.txt:126 ELSE
- codeunit/Codeunit90.txt:131 IF RespCenter.FINDFIRST THEN
- codeunit/Codeunit90.txt:133 IF RespCenter."Approval PO" THEN
- codeunit/Codeunit90.txt:137 IF VendorRec.FINDFIRST THEN
- codeunit/Codeunit90.txt:139 IF NOT VendorRec."Not Include Approval PO" THEN
- codeunit/Codeunit90.txt:155 IF GenJnlCheckLine.DateNotAllowed("Posting Date") THEN
- codeunit/Codeunit90.txt:158 CASE "Document Type" OF
- codeunit/Codeunit90.txt:177 IF NOT (Receive OR Invoice OR Ship) THEN
- codeunit/Codeunit90.txt:185 IF Invoice THEN
- codeunit/Codeunit90.txt:194 IF "Pay-to Vendor No." <> "Buy-from Vendor No." THEN BEGIN
- codeunit/Codeunit90.txt:199 IF Invoice AND ("IC Direction" = "IC Direction"::Incoming) THEN BEGIN
- codeunit/Codeunit90.txt:200 IF "Document Type" = "Document Type"::Order THEN BEGIN
- Further observations appear in source-level reconstruction above.
### Ledger Reference (1)
- codeunit/Codeunit90.txt:2797 ItemApplnEntry.SETFILTER("Item Ledger Entry No.",'<>%1',TransRcptLine."Item Rcpt. Entry No.");
### Record Delete (3)
- codeunit/Codeunit90.txt:6292 DELETEALL(TRUE);
- codeunit/Codeunit70.txt:146 PurchLine2.DELETE(TRUE);
- codeunit/Codeunit70.txt:146 PurchLine2.DELETE(TRUE);
### Record Insert (2)
- codeunit/Codeunit90.txt:709 PurchCrMemoHeader.INSERT(TRUE);
- codeunit/Codeunit90.txt:3988 PurchCrMemoHeader.INSERT(TRUE);
### Record Update (107)
- codeunit/Codeunit90.txt:82 VALIDATE("Currency Code");
- codeunit/Codeunit90.txt:86 VALIDATE("Document Date",PostingDate);
- codeunit/Codeunit5763.txt:188 SalesHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");
- codeunit/Codeunit5763.txt:234 PurchHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");
- codeunit/Codeunit5763.txt:263 TransHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");
- codeunit/Codeunit5763.txt:304 ServiceHeader.VALIDATE("Posting Date",WhseShptHeader."Posting Date");
- codeunit/Codeunit5763.txt:361 SalesHeader.VALIDATE("Document Date",SalesHeader.SetDocDate(SalesHeader."Document Date",CustomPostingDate));
- codeunit/Codeunit5763.txt:541 WhseShptLine2.VALIDATE("Qty. Outstanding","Qty. Outstanding" - "Qty. to Ship");
- codeunit/Codeunit5763.txt:926 SalesLine.VALIDATE("Qty. to Ship",SumOfQtyToShip);
- codeunit/Codeunit5763.txt:931 SalesLine.VALIDATE(
- codeunit/Codeunit5763.txt:938 SalesLine.VALIDATE("Return Qty. to Receive",-"Qty. to Ship");
- codeunit/Codeunit5763.txt:940 SalesLine.VALIDATE(
- codeunit/Codeunit5763.txt:955 AsmHeader.MODIFY(TRUE);
- codeunit/Codeunit5763.txt:974 SalesLine.VALIDATE("Qty. to Ship",0)
- codeunit/Codeunit5763.txt:976 SalesLine.VALIDATE("Return Qty. to Receive",0);
- codeunit/Codeunit5763.txt:977 SalesLine.VALIDATE("Qty. to Invoice",0);
- codeunit/Codeunit5763.txt:1001 PurchLine.VALIDATE("Qty. to Receive",-"Qty. to Ship");
- codeunit/Codeunit5763.txt:1003 PurchLine.VALIDATE(
- codeunit/Codeunit5763.txt:1010 PurchLine.VALIDATE("Return Qty. to Ship","Qty. to Ship");
- codeunit/Codeunit5763.txt:1012 PurchLine.VALIDATE(
- codeunit/Codeunit5763.txt:1035 PurchLine.VALIDATE("Qty. to Receive",0)
- codeunit/Codeunit5763.txt:1037 PurchLine.VALIDATE("Return Qty. to Ship",0);
- codeunit/Codeunit5763.txt:1038 PurchLine.VALIDATE("Qty. to Invoice",0);
- codeunit/Codeunit5763.txt:1061 TransLine.VALIDATE("Qty. to Ship","Qty. to Ship");
- codeunit/Codeunit5763.txt:1076 TransLine.VALIDATE("Qty. to Ship",0);
- Further observations appear in source-level reconstruction above.
### State Transition (26)
- codeunit/Codeunit90.txt:440 Status := PrevStatus;
- codeunit/Codeunit90.txt:446 Status := Status::Released;
- codeunit/Codeunit90.txt:478 ICHandledInboxTransaction.Status := ICHandledInboxTransaction.Status::Posted;
- codeunit/Codeunit90.txt:1113 DropShptPostBuffer.Quantity := PurchLine."Qty. to Receive";
- codeunit/Codeunit90.txt:1182 PurchRcptLine.Quantity := TempPurchLine."Qty. to Receive";
- codeunit/Codeunit5763.txt:544 WhseShptLine2.Status := WhseShptLine2.CalcStatusShptLine;
- codeunit/Codeunit5763.txt:677 Quantity := WhseShptLine."Qty. to Ship";
- codeunit/Codeunit90.txt:2260 ItemJnlLine.Quantity := QtyToBeReceived;
- codeunit/Codeunit90.txt:3041 ItemJnlLine.Quantity := QtyToBeShipped;
- codeunit/Codeunit90.txt:3389 InvPostingBuffer[2].Quantity :=
- codeunit/Codeunit90.txt:3830 PurchLine.Quantity := PurchLineQty;
- codeunit/Codeunit90.txt:5124 PurchLine.Quantity := PurchLine.Quantity - QtyToAssign;
- codeunit/Codeunit90.txt:5545 Quantity := PurchOrderLine.Quantity;
- codeunit/Codeunit90.txt:5952 ReservationEntry2.Quantity := ReservationEntry2.Quantity * -1;
- codeunit/Codeunit90.txt:6049 Quantity := -Quantity;
- codeunit/Codeunit90.txt:6061 Quantity := -Quantity;
- codeunit/Codeunit90.txt:6259 PurchInvLine.Quantity := TempPurchLine."Qty. to Invoice";
- codeunit/Codeunit90.txt:6268 PurchCrMemoLine.Quantity := TempPurchLine."Qty. to Invoice";
- codeunit/Codeunit5763.txt:544 WhseShptLine2.Status := WhseShptLine2.CalcStatusShptLine;
- codeunit/Codeunit5763.txt:677 Quantity := WhseShptLine."Qty. to Ship";
- codeunit/Codeunit7301.txt:100 WhseEntry.Quantity := "Qty. (Absolute)" * Sign;
- codeunit/Codeunit7301.txt:104 WhseEntry.Quantity := "Qty. (Absolute, Base)" * Sign;
- codeunit/Codeunit7301.txt:228 WhseJnlLine2.Quantity := 0;
- codeunit/Codeunit7301.txt:100 WhseEntry.Quantity := "Qty. (Absolute)" * Sign;
- codeunit/Codeunit7301.txt:104 WhseEntry.Quantity := "Qty. (Absolute, Base)" * Sign;
- Further observations appear in source-level reconstruction above.
### Transaction Boundary (9)
- codeunit/Codeunit90.txt:411 COMMIT;
- codeunit/Codeunit90.txt:430 COMMIT;
- codeunit/Codeunit90.txt:445 COMMIT;
- codeunit/Codeunit90.txt:450 ArchiveUnpostedOrder; // has a COMMIT;
- codeunit/Codeunit5763.txt:114 COMMIT;
- codeunit/Codeunit5763.txt:129 COMMIT;
- codeunit/Codeunit90.txt:5907 COMMIT;
- codeunit/Codeunit5763.txt:114 COMMIT;
- codeunit/Codeunit5763.txt:129 COMMIT;
### Validation (193)
- codeunit/Codeunit90.txt:74 ERROR('Line Discount tidak boleh minus');
- codeunit/Codeunit90.txt:91 ERROR(Text063);
- codeunit/Codeunit90.txt:106 Rec_PL.TESTFIELD("Location Code");
- codeunit/Codeunit90.txt:109 Rec_PL.TESTFIELD(Owner);
- codeunit/Codeunit90.txt:112 TESTFIELD(Status, Status::Released);
- codeunit/Codeunit90.txt:140 ERROR('Status approval belum complete');
- codeunit/Codeunit90.txt:150 TESTFIELD("Document Type");
- codeunit/Codeunit90.txt:151 TESTFIELD("Buy-from Vendor No.");
- codeunit/Codeunit90.txt:152 TESTFIELD("Pay-to Vendor No.");
- codeunit/Codeunit90.txt:153 TESTFIELD("Posting Date");
- codeunit/Codeunit90.txt:154 TESTFIELD("Document Date");
- codeunit/Codeunit90.txt:178 ERROR(
- codeunit/Codeunit90.txt:204 IF NOT CONFIRM(Text052,TRUE,"No.",PurchHeader2."No.") THEN
- codeunit/Codeunit90.txt:205 ERROR('');
- codeunit/Codeunit90.txt:209 IF NOT CONFIRM(Text053,TRUE,"No.",ICInboxPurchHdr."No.") THEN
- codeunit/Codeunit90.txt:210 ERROR('');
- codeunit/Codeunit90.txt:213 IF NOT CONFIRM(Text054,FALSE,PurchInvHdr."No.","No.") THEN
- codeunit/Codeunit90.txt:214 ERROR('');
- codeunit/Codeunit90.txt:220 IF NOT CONFIRM(Text055,TRUE,PurchHeader2."No.","No.") THEN
- codeunit/Codeunit90.txt:221 ERROR('');
- codeunit/Codeunit90.txt:225 IF NOT CONFIRM(Text056,TRUE,"No.",ICInboxPurchHdr."No.") THEN
- codeunit/Codeunit90.txt:226 ERROR('');
- codeunit/Codeunit90.txt:229 IF NOT CONFIRM(Text057,FALSE,PurchInvHdr."No.","No.") THEN
- codeunit/Codeunit90.txt:230 ERROR('');
- codeunit/Codeunit90.txt:266 TESTFIELD("Due Date");
- Further observations appear in source-level reconstruction above.

## Cross-object and local dispatch edges
- Codeunit 90:186 → Codeunit 90.CreatePrepmtLines (local)
- Codeunit 90:263 → Codeunit 90.CopyAndCheckItemCharge (local)
- Codeunit 90:281 → Codeunit 90.CheckTrackingSpecification (local)
- Codeunit 90:283 → Codeunit 90.CheckWarehouse (local)
- Codeunit 90:298 → Codeunit 90.CheckTrackingSpecification (local)
- Codeunit 90:300 → Codeunit 90.CheckWarehouse (local)
- Codeunit 90:339 → Codeunit 90.InitProgressWindow (local)
- Codeunit 90:397 → "Release Sales Document" (symbolic_unresolved)
- Codeunit 90:425 → Codeunit 70 (typed_variable)
- Codeunit 90:438 → "Release Purchase Document" (symbolic_unresolved)
- Codeunit 90:556 → Codeunit 90.CheckGudangWMS (local)
- Codeunit 90:570 → Codeunit 90.CopyCommentLines (local)
- Codeunit 90:608 → Codeunit 90.CopyCommentLines (local)
- Codeunit 90:664 → Codeunit 90.CopyCommentLines (local)
- Codeunit 90:714 → Codeunit 90.CopyCommentLines (local)
- Codeunit 90:724 → Codeunit 90.UpdateIncomingDocument (local)
- Codeunit 90:736 → Codeunit 90.MergePurchLines (local)
- Codeunit 90:737 → Codeunit 90.AdjustFinalInvWith100PctPrepmt (local)
- Codeunit 90:742 → Codeunit 90.SortLines (local)
- Codeunit 90:767 → Codeunit 90.UpdateQtyPerUnitOfMeasure (local)
- Codeunit 90:869 → Codeunit 90.DivideAmount (local)
- Codeunit 90:874 → Codeunit 90.RoundAmount (local)
- Codeunit 90:877 → Codeunit 90.ReverseAmount (local)
- Codeunit 90:878 → Codeunit 90.ReverseAmount (local)
- Codeunit 90:966 → Codeunit 90.PostItemJnlLine (local)
- Codeunit 90:1016 → Codeunit 90.UpdateRemainingQtyToBeInvoiced (local)
- Codeunit 90:1027 → Codeunit 90.UpdateQtyToBeInvoiced (local)
- Codeunit 90:1039 → Codeunit 90.UpdateInvoicedQtyOnPurchRcptLine (local)
- Codeunit 90:1041 → Codeunit 90.PostItemJnlLine (local)
- Codeunit 90:1068 → Codeunit 90.SaveInvoiceSpecification (local)
- Codeunit 90:1077 → Codeunit 90.CreateJobPurchLine (local)
- Codeunit 90:1081 → Codeunit 90.InsertICGenJnlLine (local)
- Codeunit 90:1087 → Codeunit 90.PostItemJnlLine (local)
- Codeunit 90:1095 → Codeunit 90.PostItemJnlLine (local)
- Codeunit 90:1103 → Codeunit 90.PostItemJnlLine (local)
- Codeunit 90:1116 → Codeunit 90.PostAssocItemJnlLine (local)
- Codeunit 90:1127 → Codeunit 90.FindTempItemChargeAssgntPurch (local)
- Codeunit 90:1134 → Codeunit 90.PostItemChargePerRcpt (local)
- Codeunit 90:1139 → Codeunit 90.PostItemChargePerTransfer (local)
- Codeunit 90:1144 → Codeunit 90.PostItemChargePerRetShpt (local)
- Codeunit 90:1149 → Codeunit 90.PostItemChargePerSalesShpt (local)
- Codeunit 90:1154 → Codeunit 90.PostItemChargePerRetRcpt (local)
- Codeunit 90:1161 → Codeunit 90.CheckItemCharge (local)
- Codeunit 90:1168 → Codeunit 90.AdjustPrepmtAmountLCY (local)
- Codeunit 90:1170 → Codeunit 90.FillInvPostingBuffer (local)
- Codeunit 90:1171 → Codeunit 90.InsertPrepmtAdjInvPostingBuf (local)
- Codeunit 5763:21 → Codeunit 5763.CheckDeptMAS (local)
- Codeunit 5763:84 → Codeunit 5763.GetLocation (local)
- Codeunit 5763:86 → Codeunit 5763.CheckItemTrkgPicked (local)
- Codeunit 5763:103 → Codeunit 5763.GetLocation (local)
- Codeunit 5763:126 → Codeunit 5763.EnsureAuthorization (local)
- Codeunit 5763:127 → Codeunit 5763.InitSourceDocumentLines (local)
- Codeunit 5763:132 → Codeunit 5763.PostSourceDocument (local)
- Codeunit 5763:308 → Codeunit 5763.ModifyIfDifferent (local)
- Codeunit 5763:309 → Codeunit 5763.ModifyIfDifferent (local)
- Codeunit 5763:310 → Codeunit 5763.ModifyIfDifferent (local)
- Codeunit 5763:324 → Codeunit 5763.HandleSalesLine (local)
- Codeunit 5763:326 → Codeunit 5763.HandlePurchaseLine (local)
- Codeunit 5763:328 → Codeunit 5763.HandleTransferLine (local)
- Codeunit 5763:330 → Codeunit 5763.HandleServiceLine (local)
- Codeunit 5763:399 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:403 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:434 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:438 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:485 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:489 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:672 → Codeunit 5763.UpdateWhseShptLineBuf (local)
- Codeunit 5763:706 → Codeunit 5763.PostWhseJnlLine (local)
- Codeunit 5763:727 → Codeunit 5763.GetLocation (local)
- Codeunit 5763:729 → Codeunit 5763.CreateWhseJnlLine (local)
- Codeunit 5763:735 → Codeunit 7301 (typed_variable)
- Codeunit 5763:767 → Codeunit 5763.GetItemUnitOfMeasure2 (local)
- Codeunit 90:2315 → Codeunit 90.CalcBaseQty (local)
- Codeunit 90:2316 → Codeunit 90.CalcBaseQty (local)
- Codeunit 90:2350 → Codeunit 90.GetLocation (local)
- Codeunit 90:2355 → Codeunit 90.CreateWhseJnlLine (local)
- Codeunit 90:2390 → Codeunit 90.PostItemJrnlLineJobConsumption (local)
- Codeunit 90:2427 → Codeunit 90.PostItemJrnlLineJobConsumption (local)
- Codeunit 90:2440 → Codeunit 90.CreatePositiveEntry (local)
- Codeunit 90:2441 → Codeunit 7301 (typed_variable)
- Codeunit 90:2442 → Codeunit 90.RevertWarehouseEntry (local)
- Codeunit 90:2443 → Codeunit 7301 (typed_variable)
- Codeunit 90:2458 → Codeunit 90.GetItemChargeLine (local)
- Codeunit 90:2464 → Codeunit 90.PostItemChargePerOrder (local)
- Codeunit 90:2496 → Codeunit 90.CalcQtyToInvoice (local)
- Codeunit 90:2499 → Codeunit 90.CalcQtyToInvoice (local)
- Codeunit 90:2634 → Codeunit 90.GetSign (local)
- Codeunit 90:2657 → Codeunit 90.PostItemCharge (local)
- Codeunit 90:2664 → Codeunit 90.PostItemCharge (local)
- Codeunit 90:2671 → Codeunit 90.PostItemCharge (local)
- Codeunit 90:2696 → Codeunit 90.GetSign (local)
- Codeunit 90:2722 → Codeunit 90.PostItemCharge (local)
- Codeunit 90:2729 → Codeunit 90.PostItemCharge (local)
- Codeunit 90:2736 → Codeunit 90.PostItemCharge (local)
- Codeunit 90:2772 → Codeunit 90.PostItemChargePerITTransfer (local)
- Codeunit 90:2826 → Codeunit 90.PostItemJnlLine (local)
- Codeunit 90:2860 → Codeunit 90.PostItemCharge (local)
- Codeunit 90:2867 → Codeunit 90.PostItemCharge (local)
- Codeunit 90:2896 → Codeunit 90.GetSign (local)
- Codeunit 90:2919 → Codeunit 90.PostItemCharge (local)
- Codeunit 90:2926 → Codeunit 90.PostItemCharge (local)
- Codeunit 90:2933 → Codeunit 90.PostItemCharge (local)
- Codeunit 90:2958 → Codeunit 90.GetSign (local)
- Codeunit 90:2981 → Codeunit 90.PostItemCharge (local)
- Codeunit 90:2988 → Codeunit 90.PostItemCharge (local)
- Codeunit 90:2995 → Codeunit 90.PostItemCharge (local)
- Codeunit 90:3016 → Codeunit 90.GetCountryCode (local)
- Codeunit 90:3065 → Codeunit 90.TransferReservToItemJnlLine (local)
- Codeunit 90:3407 → Codeunit 90.FillPrepmtAdjInvPostingBuffer (local)
- Codeunit 90:3408 → Codeunit 90.FillPrepmtAdjInvPostingBuffer (local)
- Codeunit 90:3414 → Codeunit 90.FillPrepmtAdjInvPostingBuffer (local)
- Codeunit 90:3483 → Codeunit 90.GetPrepmtDiffToLineAmount (local)
- Codeunit 90:3576 → Codeunit 90.IncrAmount (local)
- Codeunit 90:3577 → Codeunit 90.Increment (local)
- Codeunit 90:3578 → Codeunit 90.Increment (local)
- Codeunit 90:3579 → Codeunit 90.Increment (local)
- Codeunit 90:3580 → Codeunit 90.Increment (local)
- Codeunit 90:3582 → Codeunit 90.Increment (local)
- Codeunit 90:3653 → Codeunit 90.IncrAmount (local)
- Codeunit 90:3654 → Codeunit 90.Increment (local)
- Codeunit 90:3735 → Codeunit 90.Increment (local)
- Codeunit 90:3736 → Codeunit 90.Increment (local)
- Codeunit 90:3737 → Codeunit 90.Increment (local)
- Codeunit 90:3738 → Codeunit 90.Increment (local)
- Codeunit 90:3739 → Codeunit 90.Increment (local)
- Codeunit 90:3740 → Codeunit 90.Increment (local)
- Codeunit 90:3741 → Codeunit 90.Increment (local)
- Codeunit 90:3742 → Codeunit 90.Increment (local)
- Codeunit 90:3743 → Codeunit 90.Increment (local)
- Codeunit 90:3744 → Codeunit 90.Increment (local)
- Codeunit 90:3745 → Codeunit 90.Increment (local)
- Codeunit 90:3746 → Codeunit 90.Increment (local)
- Codeunit 90:3747 → Codeunit 90.Increment (local)
- Codeunit 90:3748 → Codeunit 90.Increment (local)
- Codeunit 90:3749 → Codeunit 90.Increment (local)
- Codeunit 90:3765 → Codeunit 90.CreatePrepmtLines (local)
- Codeunit 90:3766 → Codeunit 90.MergePurchLines (local)
- Codeunit 90:3767 → Codeunit 90.SumPurchLines2 (local)
- Codeunit 90:3769 → Codeunit 90.SumPurchLines2 (local)
- Codeunit 90:3776 → Codeunit 90.SumPurchLinesTemp (local)
- Codeunit 90:3787 → Codeunit 90.SumPurchLines2 (local)
- Codeunit 90:3829 → Codeunit 90.DivideAmount (local)
- Codeunit 90:3838 → Codeunit 90.RoundAmount (local)
- Codeunit 90:3848 → Codeunit 90.MAX (local)
- Codeunit 90:3851 → Codeunit 90.InvoiceRounding (local)
- Codeunit 90:3957 → Codeunit 90.TestDeleteHeader (local)
- Codeunit 90:4152 → Codeunit 90.FindVendorLedgerEntry (local)
- Codeunit 90:4158 → Codeunit 90.FindVendorLedgerEntry (local)
- Codeunit 90:4195 → Codeunit 90.CheckDimComb (local)
- Codeunit 90:4196 → Codeunit 90.CheckDimValuePosting (local)
- Codeunit 90:4207 → Codeunit 90.CheckDimComb (local)
- Codeunit 90:4208 → Codeunit 90.CheckDimValuePosting (local)
- Codeunit 90:4345 → Codeunit 90.UpdatePurchChargeAssgntLines (local)
- Codeunit 90:4353 → Codeunit 90.UpdatePurchChargeAssgntLines (local)
- Codeunit 90:4408 → Codeunit 90.InsertAssocOrderCharge (local)
- Codeunit 90:4557 → Codeunit 90.ItemLedgerEntryExist (local)
- Codeunit 90:4648 → Codeunit 90.CopyAndCheckItemCharge (local)
- Codeunit 90:4695 → Codeunit 90.GetLocation (local)
- Codeunit 90:4797 → Codeunit 90.GetLocation (local)
- Codeunit 90:4932 → Codeunit 90.GetTrackingQuantities (local)
- Codeunit 90:4939 → Codeunit 90.GetTrackingQuantities (local)
- Codeunit 90:5120 → Codeunit 90.UpdatePurchLineDimSetIDFromAppliedEntry (local)
- Codeunit 90:5125 → Codeunit 90.PostItemJnlLine (local)
- Codeunit 90:5297 → Codeunit 90.TestGetRcptPPmtAmtToDeduct (local)
- Codeunit 90:5320 → Codeunit 90.InsertedPrepmtVATBaseToDeduct (local)
- Codeunit 90:5343 → Codeunit 90.InsertedPrepmtVATBaseToDeduct (local)
- Codeunit 90:5376 → Codeunit 90.DividePrepmtAmountLCY (local)
- Codeunit 90:5398 → Codeunit 90.GetQtyToInvoice (local)
- Codeunit 90:5400 → Codeunit 90.GetLineDataFromOrder (local)
- Codeunit 90:5431 → Codeunit 90.UpdatePrepmtAmountInvBuf (local)
- Codeunit 90:5446 → Codeunit 90.CalcRoundedAmount (local)
- Codeunit 90:5478 → Codeunit 90.GetPurchOrderLine (local)
- Codeunit 90:5482 → Codeunit 90.CalcPrepmtAmtToDeduct (local)
- Codeunit 90:5488 → Codeunit 90.CalcRoundedAmount (local)
- Codeunit 90:5490 → Codeunit 90.CalcPrepmtRoundingAmounts (local)
- Codeunit 90:5507 → Codeunit 90.UpdatePrepmtPurchLineWithRounding (local)
- Codeunit 90:5516 → Codeunit 90.GetQtyToInvoice (local)
- Codeunit 90:5612 → Codeunit 90.Increment (local)
- Codeunit 90:5841 → Codeunit 90.AdjustInvLineWith100PctPrepmt (local)
- Codeunit 90:5932 → Codeunit 90.GetNextItemLedgEntryNo (local)
- Codeunit 90:6067 → Codeunit 7301 (typed_variable)
- Codeunit 90:6175 → Codeunit 90.GetCountryRegionCode (local)
- Codeunit 90:6181 → Codeunit 90.GetCountryRegionCode (local)
- Codeunit 90:6229 → Codeunit 90.InsertTempSKU (local)
- Codeunit 70:20 → Codeunit 70.CalculateInvoiceDiscount (local)
- Codeunit 70:150 → Codeunit 70.VendInvDiscRecExists (local)
- Codeunit 70:188 → Codeunit 70.CalculateInvoiceDiscount (local)
- Codeunit 5763:84 → Codeunit 5763.GetLocation (local)
- Codeunit 5763:86 → Codeunit 5763.CheckItemTrkgPicked (local)
- Codeunit 5763:103 → Codeunit 5763.GetLocation (local)
- Codeunit 5763:126 → Codeunit 5763.EnsureAuthorization (local)
- Codeunit 5763:127 → Codeunit 5763.InitSourceDocumentLines (local)
- Codeunit 5763:132 → Codeunit 5763.PostSourceDocument (local)
- Codeunit 5763:308 → Codeunit 5763.ModifyIfDifferent (local)
- Codeunit 5763:309 → Codeunit 5763.ModifyIfDifferent (local)
- Codeunit 5763:310 → Codeunit 5763.ModifyIfDifferent (local)
- Codeunit 5763:324 → Codeunit 5763.HandleSalesLine (local)
- Codeunit 5763:326 → Codeunit 5763.HandlePurchaseLine (local)
- Codeunit 5763:328 → Codeunit 5763.HandleTransferLine (local)
- Codeunit 5763:330 → Codeunit 5763.HandleServiceLine (local)
- Codeunit 5763:399 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:403 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:434 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:438 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:485 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:489 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:672 → Codeunit 5763.UpdateWhseShptLineBuf (local)
- Codeunit 5763:706 → Codeunit 5763.PostWhseJnlLine (local)
- Codeunit 5763:727 → Codeunit 5763.GetLocation (local)
- Codeunit 5763:729 → Codeunit 5763.CreateWhseJnlLine (local)
- Codeunit 5763:735 → Codeunit 7301 (typed_variable)
- Codeunit 5763:767 → Codeunit 5763.GetItemUnitOfMeasure2 (local)
- Codeunit 5763:1235 → Codeunit 5763.code (local)
- Codeunit 7301:44 → Codeunit 7301.GetLocation (local)
- Codeunit 7301:52 → Codeunit 7301.InitWhseEntry (local)
- Codeunit 7301:54 → Codeunit 7301.InsertWhseEntry (local)
- Codeunit 7301:56 → Codeunit 7301.InitWhseEntry (local)
- Codeunit 7301:59 → Codeunit 7301.InitWhseEntry (local)
- Codeunit 7301:61 → Codeunit 7301.InsertWhseEntry (local)
- Codeunit 7301:94 → Codeunit 7301.GetBin (local)
- Codeunit 7301:98 → Codeunit 7301.GetItemDescription (local)
- Codeunit 7301:147 → Codeunit 7301.InsertToBinContent (local)
- Codeunit 7301:150 → Codeunit 7301.UpdateDefaultBinContent (local)
- Codeunit 7301:154 → Codeunit 7301.DeleteFromBinContent (local)
- Codeunit 7301:193 → Codeunit 7301.RegisterRoundResidual (local)
- Codeunit 7301:227 → Codeunit 7301.GetBin (local)
- Codeunit 7301:257 → Codeunit 7301.GetItem (local)
- Codeunit 7301:277 → Codeunit 7301.InsertWhseReg (local)
- Codeunit 7301:309 → Codeunit 7301.GetBin (local)
- Codeunit 7301:332 → Codeunit 7301.DeleteDefaultBinContent (local)
- Codeunit 7301:435 → Codeunit 7301.GetItem (local)
- Codeunit 70:150 → Codeunit 70.VendInvDiscRecExists (local)
- Codeunit 70:188 → Codeunit 70.CalculateInvoiceDiscount (local)
- Codeunit 7301:44 → Codeunit 7301.GetLocation (local)
- Codeunit 7301:52 → Codeunit 7301.InitWhseEntry (local)
- Codeunit 7301:54 → Codeunit 7301.InsertWhseEntry (local)
- Codeunit 7301:56 → Codeunit 7301.InitWhseEntry (local)
- Codeunit 7301:59 → Codeunit 7301.InitWhseEntry (local)
- Codeunit 7301:61 → Codeunit 7301.InsertWhseEntry (local)
- Codeunit 7301:94 → Codeunit 7301.GetBin (local)
- Codeunit 7301:98 → Codeunit 7301.GetItemDescription (local)
- Codeunit 7301:147 → Codeunit 7301.InsertToBinContent (local)
- Codeunit 7301:150 → Codeunit 7301.UpdateDefaultBinContent (local)
- Codeunit 7301:154 → Codeunit 7301.DeleteFromBinContent (local)
- Codeunit 7301:193 → Codeunit 7301.RegisterRoundResidual (local)
- Codeunit 7301:227 → Codeunit 7301.GetBin (local)
- Codeunit 7301:257 → Codeunit 7301.GetItem (local)
- Codeunit 7301:277 → Codeunit 7301.InsertWhseReg (local)
- Codeunit 7301:309 → Codeunit 7301.GetBin (local)
- Codeunit 7301:332 → Codeunit 7301.DeleteDefaultBinContent (local)
- Codeunit 7301:435 → Codeunit 7301.GetItem (local)

## Source-order evidence links
- Adjacent source observations (not CFG or runtime reachability): 1881

## Source traversal limitations
- Traversal truncated: false
- Unresolved targets: 0
- Discovered procedures in loaded objects: 164
- Visited procedures: 164
- Pending nodes at cap: 0
- Source statements line-verified: 2025
- Invalid source evidence: 0
- Variable-typed and event-based dispatch may not resolve statically.

## Coverage metrics
- Source nodes visited: 168
- Source call edges: 2132
- Source statements: 2025
- Unresolved source nodes: 0
- Discovered procedures: 164
- Visited procedures: 164
- Pending at cap: 0
- Source lines verified: 2025

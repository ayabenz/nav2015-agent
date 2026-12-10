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

### Codeunit 5763 / object scope
Source: codeunit/Codeunit5763.txt

### Codeunit 90 / OnRun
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
- codeunit/Codeunit90.txt:1201 [data_or_transaction] `WhseRcptLine.SETRANGE("No.",WhseRcptHeader."No.");`
- codeunit/Codeunit90.txt:1202 [data_or_transaction] `WhseRcptLine.SETRANGE("Source Type",DATABASE::"Purchase Line");`
- codeunit/Codeunit90.txt:1203 [data_or_transaction] `WhseRcptLine.SETRANGE("Source Subtype",PurchLine."Document Type");`
- codeunit/Codeunit90.txt:1204 [data_or_transaction] `WhseRcptLine.SETRANGE("Source No.",PurchLine."Document No.");`
- codeunit/Codeunit90.txt:1205 [data_or_transaction] `WhseRcptLine.SETRANGE("Source Line No.",PurchLine."Line No.");`
- codeunit/Codeunit90.txt:1207 [data_or_transaction] `WhseRcptLine.TESTFIELD("Qty. to Receive",PurchRcptLine.Quantity);`
- codeunit/Codeunit90.txt:1212 [branch] `IF WhseShip THEN BEGIN`
- codeunit/Codeunit90.txt:1215 [data_or_transaction] `WhseShptLine.SETRANGE("No.",WhseShptHeader."No.");`
- codeunit/Codeunit90.txt:1216 [data_or_transaction] `WhseShptLine.SETRANGE("Source Type",DATABASE::"Purchase Line");`
- codeunit/Codeunit90.txt:1217 [data_or_transaction] `WhseShptLine.SETRANGE("Source Subtype",PurchLine."Document Type");`
- codeunit/Codeunit90.txt:1218 [data_or_transaction] `WhseShptLine.SETRANGE("Source No.",PurchLine."Document No.");`
- codeunit/Codeunit90.txt:1219 [data_or_transaction] `WhseShptLine.SETRANGE("Source Line No.",PurchLine."Line No.");`
- codeunit/Codeunit90.txt:1221 [data_or_transaction] `WhseShptLine.TESTFIELD("Qty. to Ship",-PurchRcptLine.Quantity);`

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

### Codeunit 5763 / OnRun
Source: codeunit/Codeunit5763.txt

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

### Codeunit 70 / object scope
Source: codeunit/Codeunit70.txt

### Codeunit 414 / object scope
Source: codeunit/Codeunit414.txt

### Codeunit 415 / object scope
Source: codeunit/Codeunit415.txt

### Codeunit 416 / object scope
Source: codeunit/Codeunit416.txt

### Codeunit 80 / object scope
Source: codeunit/Codeunit80.txt

### Codeunit 5704 / object scope
Source: codeunit/Codeunit5704.txt

### Codeunit 5980 / object scope
Source: codeunit/Codeunit5980.txt

### Codeunit 70 / OnRun
Source: codeunit/Codeunit70.txt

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

### Codeunit 414 / OnRun
Source: codeunit/Codeunit414.txt
- codeunit/Codeunit414.txt:23 [branch] `IF Status = Status::Released THEN`
- codeunit/Codeunit414.txt:26 [branch] `IF "Document Type" = "Document Type"::Quote THEN`
- codeunit/Codeunit414.txt:27 [branch] `IF CheckCustomerCreated(TRUE) THEN`
- codeunit/Codeunit414.txt:29 [branch] `ELSE`
- codeunit/Codeunit414.txt:33 [branch] `IF "Document Type" IN ["Document Type"::Order] THEN`
- codeunit/Codeunit414.txt:39 [branch] `{IF TODAY >= 090119D THEN`
- codeunit/Codeunit414.txt:41 [branch] `IF "Document Type" IN ["Document Type"::Order] THEN`
- codeunit/Codeunit414.txt:43 [branch] `IF("Zyllem Address" = '' )THEN`
- codeunit/Codeunit414.txt:44 [data_or_transaction] `ERROR('Maaf, Map Address masih kosong ')`
- codeunit/Codeunit414.txt:48 [branch] `IF(NOT "Flag eCommerce") THEN`
- codeunit/Codeunit414.txt:50 [branch] `IF TODAY >= 090119D THEN`
- codeunit/Codeunit414.txt:52 [branch] `IF "Document Type" IN ["Document Type"::Order] THEN`
- codeunit/Codeunit414.txt:54 [branch] `IF("Zyllem Address" = '' )THEN`
- codeunit/Codeunit414.txt:55 [data_or_transaction] `ERROR('Maaf, Map Address masih kosong ')`
- codeunit/Codeunit414.txt:61 [branch] `IF "Document Type" IN ["Document Type"::"Return Order"] THEN`
- codeunit/Codeunit414.txt:64 [data_or_transaction] `recSalesLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit414.txt:65 [data_or_transaction] `recSalesLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit414.txt:66 [branch] `IF recSalesLine.FINDSET THEN`
- codeunit/Codeunit414.txt:67 [branch] `REPEAT`
- codeunit/Codeunit414.txt:70 [branch] `UNTIL recSalesLine.NEXT = 0;`
- codeunit/Codeunit414.txt:72 [branch] `IF (TotalSCSalesLine <> 0) OR (TotalITSalesLine <> 0) OR ("Sales Charge Amount" <> 0) OR ("Insentif Tambahan Amount" <> 0) THEN`
- codeunit/Codeunit414.txt:74 [branch] `IF NOT DIALOG.CONFIRM('RSO ini memiliki Sales Charge dan Insentif Tambahan/ED, silakan periksa kembali Sales Charge dan Insentif Tambahan/ED pada Header dan Line. Apakah anda ingin melanjutkan?') THEN`
- codeunit/Codeunit414.txt:80 [data_or_transaction] `TESTFIELD("Sell-to Customer No.");`
- codeunit/Codeunit414.txt:83 [data_or_transaction] `TESTFIELD("Payment Terms Code");`
- codeunit/Codeunit414.txt:84 [data_or_transaction] `TESTFIELD("Salesperson Code");`
- codeunit/Codeunit414.txt:85 [data_or_transaction] `TESTFIELD("Responsibility Center");`
- codeunit/Codeunit414.txt:86 [data_or_transaction] `TESTFIELD("Location Code");`
- codeunit/Codeunit414.txt:89 [branch] `{IF "Document Type" IN ["Document Type"::Order] THEN`
- codeunit/Codeunit414.txt:91 [branch] `IF("Zyllem Address" = '' )THEN`
- codeunit/Codeunit414.txt:92 [data_or_transaction] `ERROR('Maaf, Map Address masih kosong ')`
- codeunit/Codeunit414.txt:100 [data_or_transaction] `Rec_SL.SETRANGE("Document Type", Rec_SL."Document Type"::Order);`
- codeunit/Codeunit414.txt:101 [data_or_transaction] `Rec_SL.SETRANGE("Document No.", "No.");`
- codeunit/Codeunit414.txt:102 [data_or_transaction] `Rec_SL.SETFILTER(Type, '%1|%2', Rec_SL.Type::Item, Rec_SL.Type::Resource); // BNY 22.02.24`
- codeunit/Codeunit414.txt:103 [data_or_transaction] `Rec_SL.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit414.txt:104 [branch] `IF Rec_SL.FINDSET THEN`
- codeunit/Codeunit414.txt:105 [branch] `REPEAT`
- codeunit/Codeunit414.txt:107 [data_or_transaction] `Rec_DimSetEntry.SETRANGE("Dimension Set ID", Rec_SL."Dimension Set ID");`
- codeunit/Codeunit414.txt:108 [data_or_transaction] `Rec_DimSetEntry.SETRANGE("Dimension Code", 'DEPARTMENT');`
- codeunit/Codeunit414.txt:109 [branch] `IF NOT Rec_DimSetEntry.FINDFIRST THEN`
- codeunit/Codeunit414.txt:110 [branch] `IF Rec_SL."Shortcut Dimension 1 Code" <> '' THEN`
- codeunit/Codeunit414.txt:111 [data_or_transaction] `ERROR('Please input DIM DEPARTMENT on Sales Line %1', Rec_SL."Line No.");`
- codeunit/Codeunit414.txt:113 [data_or_transaction] `Rec_DimSetEntry.SETRANGE("Dimension Code", 'AREA');`
- codeunit/Codeunit414.txt:114 [branch] `IF NOT Rec_DimSetEntry.FINDFIRST THEN`
- codeunit/Codeunit414.txt:115 [branch] `IF Rec_SL."Shortcut Dimension 2 Code" <> '' THEN`
- codeunit/Codeunit414.txt:116 [data_or_transaction] `ERROR('Please input DIM AREA on Sales Line %1', Rec_SL."Line No.");`
- codeunit/Codeunit414.txt:118 [data_or_transaction] `Rec_DimSetEntry.SETRANGE("Dimension Code", 'PRODUCTGROUP');`
- codeunit/Codeunit414.txt:119 [branch] `IF NOT Rec_DimSetEntry.FINDFIRST THEN`
- codeunit/Codeunit414.txt:120 [data_or_transaction] `ERROR('Please input DIM PRODUCTGROUP on Sales Line %1', Rec_SL."Line No.");`
- codeunit/Codeunit414.txt:122 [data_or_transaction] `Rec_DimSetEntry.SETRANGE("Dimension Code", 'SLSPERSON');`
- codeunit/Codeunit414.txt:123 [branch] `IF NOT Rec_DimSetEntry.FINDFIRST THEN`
- codeunit/Codeunit414.txt:124 [data_or_transaction] `ERROR('Please input DIM SLSPERSON on Sales Line %1', Rec_SL."Line No.");`
- codeunit/Codeunit414.txt:126 [branch] `UNTIL Rec_SL.NEXT = 0;`
- codeunit/Codeunit414.txt:129 [data_or_transaction] `SalesLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit414.txt:130 [data_or_transaction] `SalesLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit414.txt:131 [data_or_transaction] `SalesLine.SETFILTER(Type,'>0');`
- codeunit/Codeunit414.txt:132 [data_or_transaction] `SalesLine.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit414.txt:133 [data_or_transaction, branch] `IF NOT SalesLine.FIND('-') THEN`
- codeunit/Codeunit414.txt:134 [data_or_transaction] `ERROR(Text001,"Document Type","No.");`
- codeunit/Codeunit414.txt:136 [branch] `IF InvtSetup."Location Mandatory" THEN BEGIN`
- codeunit/Codeunit414.txt:137 [data_or_transaction] `SalesLine.SETRANGE(Type,SalesLine.Type::Item);`
- codeunit/Codeunit414.txt:138 [branch] `IF SalesLine.FINDSET THEN`
- codeunit/Codeunit414.txt:139 [branch] `REPEAT`
- codeunit/Codeunit414.txt:140 [branch] `IF NOT SalesLine.IsServiceItem THEN`
- codeunit/Codeunit414.txt:141 [data_or_transaction] `SalesLine.TESTFIELD("Location Code");`
- codeunit/Codeunit414.txt:142 [branch] `UNTIL SalesLine.NEXT = 0;`
- codeunit/Codeunit414.txt:143 [data_or_transaction] `SalesLine.SETFILTER(Type,'>0');`
- codeunit/Codeunit414.txt:145 [data_or_transaction] `SalesLine.SETRANGE("Drop Shipment",FALSE);`
- codeunit/Codeunit414.txt:150 [branch] `IF SalesSetup."Calc. Inv. Discount" THEN BEGIN`
- codeunit/Codeunit414.txt:153 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Sales-Calc. Discount",SalesLine);`
- codeunit/Codeunit414.txt:156 [branch] `IF PostingDate <> "Posting Date" THEN`
- codeunit/Codeunit414.txt:157 [data_or_transaction] `VALIDATE("Posting Date",PostingDate);`
- codeunit/Codeunit414.txt:160 [branch] `IF TestPrepayment(Rec) AND ("Document Type" = "Document Type"::Order) THEN BEGIN`
- codeunit/Codeunit414.txt:161 [state_assignment] `Status := Status::"Pending Prepayment";`
- codeunit/Codeunit414.txt:162 [data_or_transaction] `MODIFY(TRUE);`
- codeunit/Codeunit414.txt:168 [branch] `IF "Released Date Time" = 0DT THEN`
- codeunit/Codeunit414.txt:174 [state_assignment] `Status := Status::Released;`
- codeunit/Codeunit414.txt:184 [data_or_transaction] `MODIFY(TRUE);`
- codeunit/Codeunit414.txt:186 [branch] `IF NotOnlyDropShipment THEN`
- codeunit/Codeunit414.txt:187 [branch] `IF "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"] THEN`

### Codeunit 414 / Reopen
Source: codeunit/Codeunit414.txt
- codeunit/Codeunit414.txt:210 [branch] `IF Status = Status::Open THEN`
- codeunit/Codeunit414.txt:212 [state_assignment] `Status := Status::Open;`
- codeunit/Codeunit414.txt:214 [branch] `IF "Document Type" <> "Document Type"::Order THEN`
- codeunit/Codeunit414.txt:221 [data_or_transaction] `MODIFY(TRUE);`
- codeunit/Codeunit414.txt:222 [branch] `IF "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"] THEN`

### Codeunit 414 / PerformManualRelease
Source: codeunit/Codeunit414.txt
- codeunit/Codeunit414.txt:236 [branch] `IF "End User Information" = '' THEN`
- codeunit/Codeunit414.txt:237 [branch] `IF  "Responsibility Center" IN ['MAS JKT','KPC DAERAH'] THEN`
- codeunit/Codeunit414.txt:240 [data_or_transaction] `SlsLine.SETRANGE(SlsLine."Document Type", "Document Type");`
- codeunit/Codeunit414.txt:241 [data_or_transaction] `SlsLine.SETFILTER(SlsLine."Document No.", "No.");`
- codeunit/Codeunit414.txt:242 [data_or_transaction, branch] `IF SlsLine.FIND('-') THEN`
- codeunit/Codeunit414.txt:243 [branch] `REPEAT`
- codeunit/Codeunit414.txt:244 [branch] `IF COPYSTR(SlsLine."Item Category Code",1,3) = '103' THEN`
- codeunit/Codeunit414.txt:245 [data_or_transaction] `ERROR('End User Information must be filled');`
- codeunit/Codeunit414.txt:246 [branch] `UNTIL SlsLine.NEXT = 0;`
- codeunit/Codeunit414.txt:249 [branch] `IF ApprovalManagement.TestSalesPrepayment(SalesHeader) THEN`
- codeunit/Codeunit414.txt:250 [data_or_transaction] `ERROR(STRSUBSTNO(Text004,"Document Type","No."));`
- codeunit/Codeunit414.txt:251 [branch] `IF ("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader) THEN BEGIN`
- codeunit/Codeunit414.txt:252 [branch] `IF Status <> Status::"Pending Prepayment" THEN BEGIN`
- codeunit/Codeunit414.txt:253 [state_assignment] `Status := Status::"Pending Prepayment";`
- codeunit/Codeunit414.txt:255 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit414.txt:257 [data_or_transaction] `ERROR(STRSUBSTNO(Text005,"Document Type","No."));`
- codeunit/Codeunit414.txt:260 [branch] `IF ApprovalManagement.CheckApprSalesDocument(SalesHeader) THEN BEGIN`
- codeunit/Codeunit414.txt:261 [branch] `CASE Status OF`
- codeunit/Codeunit414.txt:263 [data_or_transaction] `ERROR(Text002);`
- codeunit/Codeunit414.txt:265 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader);`
- codeunit/Codeunit414.txt:270 [data_or_transaction] `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Sales Header");`
- codeunit/Codeunit414.txt:271 [data_or_transaction] `ApprovalEntry.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit414.txt:272 [data_or_transaction] `ApprovalEntry.SETRANGE("Document No.","No.");`
- codeunit/Codeunit414.txt:273 [data_or_transaction] `ApprovalEntry.SETFILTER(Status,'<>%1&<>%2',ApprovalEntry.Status::Rejected,ApprovalEntry.Status::Canceled);`
- codeunit/Codeunit414.txt:274 [branch] `IF ApprovalEntry.FINDSET THEN BEGIN`
- codeunit/Codeunit414.txt:275 [branch] `REPEAT`
- codeunit/Codeunit414.txt:276 [branch] `IF ApprovalEntry.Status <> ApprovalEntry.Status::Approved THEN`
- codeunit/Codeunit414.txt:278 [branch] `UNTIL NOT ApprovedOnly OR (ApprovalEntry.NEXT = 0);`
- codeunit/Codeunit414.txt:280 [branch] `IF ApprovedOnly AND TestApprovalLimit(SalesHeader) THEN`
- codeunit/Codeunit414.txt:283 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader)`
- codeunit/Codeunit414.txt:285 [branch] `ELSE`
- codeunit/Codeunit414.txt:286 [data_or_transaction] `ERROR(Text002);`
- codeunit/Codeunit414.txt:287 [branch] `END ELSE`
- codeunit/Codeunit414.txt:288 [data_or_transaction] `ERROR(Text002);`
- codeunit/Codeunit414.txt:291 [branch] `END ELSE`
- codeunit/Codeunit414.txt:293 [branch] `IF Status<>Status::Released THEN //----HSL`
- codeunit/Codeunit414.txt:295 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader);`

### Codeunit 414 / PerformManualReopen
Source: codeunit/Codeunit414.txt
- codeunit/Codeunit414.txt:305 [branch] `IF ApprovalManagement.CheckApprSalesDocument(SalesHeader) THEN BEGIN`
- codeunit/Codeunit414.txt:306 [branch] `CASE Status OF`
- codeunit/Codeunit414.txt:308 [data_or_transaction] `ERROR(Text003);`
- codeunit/Codeunit414.txt:312 [branch] `END ELSE`

### Codeunit 414 / TestPrepayment
Source: codeunit/Codeunit414.txt
- codeunit/Codeunit414.txt:321 [data_or_transaction] `SalesLines.SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit414.txt:322 [data_or_transaction] `SalesLines.SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit414.txt:323 [data_or_transaction] `SalesLines.SETFILTER("Prepmt. Line Amount",'<>%1',0);`
- codeunit/Codeunit414.txt:324 [data_or_transaction, branch] `IF SalesLines.FIND('-') THEN`
- codeunit/Codeunit414.txt:325 [branch] `REPEAT`
- codeunit/Codeunit414.txt:326 [branch] `IF SalesLines."Prepmt. Amt. Inv." <> SalesLines."Prepmt. Line Amount" THEN`
- codeunit/Codeunit414.txt:328 [branch] `UNTIL SalesLines.NEXT = 0;`

### Codeunit 414 / TestApprovalLimit
Source: codeunit/Codeunit414.txt
- codeunit/Codeunit414.txt:340 [branch] `IF UserSetup."Unlimited Sales Approval" THEN`
- codeunit/Codeunit414.txt:343 [branch] `IF AppAmountLCY > UserSetup."Sales Amount Approval Limit" THEN`
- codeunit/Codeunit414.txt:344 [data_or_transaction] `ERROR(Text002);`

### Codeunit 414 / ReleaseATOs
Source: codeunit/Codeunit414.txt
- codeunit/Codeunit414.txt:354 [data_or_transaction] `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit414.txt:355 [data_or_transaction] `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit414.txt:356 [branch] `IF SalesLine.FINDSET THEN`
- codeunit/Codeunit414.txt:357 [branch] `REPEAT`
- codeunit/Codeunit414.txt:358 [branch] `IF SalesLine.AsmToOrderExists(AsmHeader) THEN`
- codeunit/Codeunit414.txt:359 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Release Assembly Document",AsmHeader);`
- codeunit/Codeunit414.txt:360 [branch] `UNTIL SalesLine.NEXT = 0;`

### Codeunit 414 / ReopenATOs
Source: codeunit/Codeunit414.txt
- codeunit/Codeunit414.txt:369 [data_or_transaction] `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit414.txt:370 [data_or_transaction] `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit414.txt:371 [branch] `IF SalesLine.FINDSET THEN`
- codeunit/Codeunit414.txt:372 [branch] `REPEAT`
- codeunit/Codeunit414.txt:373 [branch] `IF SalesLine.AsmToOrderExists(AsmHeader) THEN`
- codeunit/Codeunit414.txt:375 [branch] `UNTIL SalesLine.NEXT = 0;`

### Codeunit 414 / CheckSO
Source: codeunit/Codeunit414.txt
- codeunit/Codeunit414.txt:385 [branch] `IF "Document Type" = "Document Type"::"Return Order" THEN`
- codeunit/Codeunit414.txt:386 [branch] `IF CONFIRM('Apakah RSO ini memiliki COS Pengganti ?') THEN BEGIN`
- codeunit/Codeunit414.txt:387 [data_or_transaction] `SalesHeader1.SETRANGE(SalesHeader1."Document Type",SalesHeader1."Document Type"::Order);`
- codeunit/Codeunit414.txt:388 [data_or_transaction] `SalesHeader1.SETRANGE(SalesHeader1."Responsibility Center","Responsibility Center");`
- codeunit/Codeunit414.txt:391 [data_or_transaction] `SalesHeader1.SETRANGE(SalesHeader1."Ex.Faktur Pengganti",TRUE);`
- codeunit/Codeunit414.txt:392 [branch] `IF PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK THEN`
- codeunit/Codeunit414.txt:394 [branch] `ELSE`
- codeunit/Codeunit414.txt:399 [branch] `IF Flag THEN BEGIN`
- codeunit/Codeunit414.txt:403 [branch] `END ELSE BEGIN`

### Codeunit 414 / CheckDept
Source: codeunit/Codeunit414.txt
- codeunit/Codeunit414.txt:416 [branch] `IF (recSalesHeader."Shortcut Dimension 1 Code" = '') THEN`
- codeunit/Codeunit414.txt:417 [data_or_transaction] `ERROR('Dept. Code masih kosong');`
- codeunit/Codeunit414.txt:427 [data_or_transaction] `ERROR('Dept Code %1 hanya bisa dipakai di tahun 2019',recSalesHeader."Shortcut Dimension 1 Code");  }`

### Codeunit 415 / OnRun
Source: codeunit/Codeunit415.txt
- codeunit/Codeunit415.txt:27 [branch] `IF Status = Status::Released THEN`
- codeunit/Codeunit415.txt:31 [branch] `IF "Document Type" IN ["Document Type"::Order] THEN`
- codeunit/Codeunit415.txt:37 [branch] `IF "Document Type" IN ["Document Type"::"Return Order"] THEN`
- codeunit/Codeunit415.txt:39 [branch] `IF ("Gen. Bus. Posting Group" IN ['P-LOKAL']) THEN BEGIN`
- codeunit/Codeunit415.txt:41 [data_or_transaction] `MODIFY(TRUE);`
- codeunit/Codeunit415.txt:46 [data_or_transaction] `TESTFIELD("Buy-from Vendor No.");`
- codeunit/Codeunit415.txt:48 [data_or_transaction] `PurchLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit415.txt:49 [data_or_transaction] `PurchLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit415.txt:50 [data_or_transaction] `PurchLine.SETFILTER(Type,'>0');`
- codeunit/Codeunit415.txt:51 [data_or_transaction] `PurchLine.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit415.txt:52 [data_or_transaction, branch] `IF NOT PurchLine.FIND('-') THEN`
- codeunit/Codeunit415.txt:53 [data_or_transaction] `ERROR(Text001,"Document Type","No.");`
- codeunit/Codeunit415.txt:55 [branch] `IF InvtSetup."Location Mandatory" THEN BEGIN`
- codeunit/Codeunit415.txt:56 [data_or_transaction] `PurchLine.SETRANGE(Type,PurchLine.Type::Item);`
- codeunit/Codeunit415.txt:57 [data_or_transaction, branch] `IF PurchLine.FIND('-') THEN`
- codeunit/Codeunit415.txt:58 [branch] `REPEAT`
- codeunit/Codeunit415.txt:59 [branch] `IF NOT PurchLine.IsServiceItem THEN`
- codeunit/Codeunit415.txt:60 [data_or_transaction] `PurchLine.TESTFIELD("Location Code");`
- codeunit/Codeunit415.txt:61 [branch] `UNTIL PurchLine.NEXT = 0;`
- codeunit/Codeunit415.txt:62 [data_or_transaction] `PurchLine.SETFILTER(Type,'>0');`
- codeunit/Codeunit415.txt:64 [data_or_transaction] `PurchLine.SETRANGE("Drop Shipment",FALSE);`
- codeunit/Codeunit415.txt:65 [data_or_transaction] `NotOnlyDropShipment := PurchLine.FIND('-');`
- codeunit/Codeunit415.txt:69 [branch] `IF PurchSetup."Calc. Inv. Discount" THEN BEGIN`
- codeunit/Codeunit415.txt:72 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Purch.-Calc.Discount",PurchLine);`
- codeunit/Codeunit415.txt:75 [branch] `IF PostingDate <> "Posting Date" THEN`
- codeunit/Codeunit415.txt:76 [data_or_transaction] `VALIDATE("Posting Date",PostingDate);`
- codeunit/Codeunit415.txt:80 [branch] `IF "Approval Now" = 'COMPLETED APPROVAL' THEN`
- codeunit/Codeunit415.txt:87 [branch] `IF TestPrepayment(Rec) AND ("Document Type" = "Document Type"::Order) THEN BEGIN`
- codeunit/Codeunit415.txt:88 [state_assignment] `Status := Status::"Pending Prepayment";`
- codeunit/Codeunit415.txt:89 [data_or_transaction] `MODIFY(TRUE);`
- codeunit/Codeunit415.txt:93 [state_assignment] `Status := Status::Released;`
- codeunit/Codeunit415.txt:96 [branch] `IF NOT IsFromWMSGlobal THEN`
- codeunit/Codeunit415.txt:98 [branch] `IF Status = Status::Released THEN`
- codeunit/Codeunit415.txt:109 [data_or_transaction] `MODIFY(TRUE);`
- codeunit/Codeunit415.txt:111 [branch] `IF NotOnlyDropShipment THEN`
- codeunit/Codeunit415.txt:112 [branch] `IF "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"] THEN`
- codeunit/Codeunit415.txt:116 [branch] `IF Status = Status::Released THEN`
- codeunit/Codeunit415.txt:120 [branch] `IF ("Responsibility Center"='DIVISI III') AND ("Buy-from Vendor No."='101') THEN`
- codeunit/Codeunit415.txt:123 [branch] `ELSE`
- codeunit/Codeunit415.txt:126 [data_or_transaction] `RespCenter.SETFILTER(RespCenter.Code, "Responsibility Center");`
- codeunit/Codeunit415.txt:127 [branch] `IF RespCenter.FINDFIRST THEN`
- codeunit/Codeunit415.txt:129 [branch] `IF RespCenter."Approval PO" THEN`
- codeunit/Codeunit415.txt:132 [branch] `IF "Document Type" = "Document Type"::Order THEN`
- codeunit/Codeunit415.txt:134 [branch] `IF UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'') THEN`
- codeunit/Codeunit415.txt:135 [branch] `IF ("Pay-to Country/Region Code" <> '') AND (Country.GET("Pay-to Country/Region Code")) AND (Country."Default User (Purchase)" <> '') THEN`
- codeunit/Codeunit415.txt:139 [branch] `IF UserSetup1."E-Mail" = '' THEN`
- codeunit/Codeunit415.txt:140 [data_or_transaction] `ERROR('Email untuk user setup %1 harus diisi',UserSetup1."User ID")`
- codeunit/Codeunit415.txt:141 [branch] `ELSE`
- codeunit/Codeunit415.txt:142 [branch] `IF UserSetup2."E-Mail" = '' THEN`
- codeunit/Codeunit415.txt:143 [data_or_transaction] `ERROR('Email untuk user setup %1 harus diisi',UserSetup2."User ID")`
- codeunit/Codeunit415.txt:144 [branch] `ELSE`
- codeunit/Codeunit415.txt:146 [branch] `IF STRPOS(UserSetup."E-Mail",';') <> 0 THEN`
- codeunit/Codeunit415.txt:148 [branch] `ELSE`
- codeunit/Codeunit415.txt:152 [branch] `ELSE`
- codeunit/Codeunit415.txt:154 [branch] `IF PurchSetup."Default User Purchaser" <> '' THEN`
- codeunit/Codeunit415.txt:158 [branch] `IF UserSetup1."E-Mail" = '' THEN`
- codeunit/Codeunit415.txt:159 [data_or_transaction] `ERROR('Email untuk user setup %1 harus diisi',UserSetup1."User ID")`
- codeunit/Codeunit415.txt:160 [branch] `ELSE`
- codeunit/Codeunit415.txt:161 [branch] `IF UserSetup2."E-Mail" = '' THEN`
- codeunit/Codeunit415.txt:162 [data_or_transaction] `ERROR('Email untuk user setup %1 harus diisi',UserSetup2."User ID")`
- codeunit/Codeunit415.txt:163 [branch] `ELSE`
- codeunit/Codeunit415.txt:165 [branch] `IF STRPOS(UserSetup."E-Mail",';') <> 0 THEN`
- codeunit/Codeunit415.txt:167 [branch] `ELSE`

### Codeunit 415 / Reopen
Source: codeunit/Codeunit415.txt
- codeunit/Codeunit415.txt:199 [branch] `IF Status = Status::Open THEN`
- codeunit/Codeunit415.txt:203 [branch] `IF (PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL') THEN`
- codeunit/Codeunit415.txt:204 [data_or_transaction] `ERROR('Untuk reopen PO ini silakan terlebih dahulu minta reject kepada %1',PurchHeader."Approval Now" );`
- codeunit/Codeunit415.txt:207 [branch] `IF "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"] THEN`
- codeunit/Codeunit415.txt:209 [state_assignment] `Status := Status::Open;`
- codeunit/Codeunit415.txt:211 [data_or_transaction] `MODIFY(TRUE);`

### Codeunit 415 / PerformManualRelease
Source: codeunit/Codeunit415.txt
- codeunit/Codeunit415.txt:223 [branch] `IF PurchHeader."Shortcut Dimension 1 Code"='' THEN`
- codeunit/Codeunit415.txt:224 [data_or_transaction] `ERROR('Department Code harus diisi');`
- codeunit/Codeunit415.txt:231 [data_or_transaction] `PurchLine.SETFILTER("Document No.", PurchHeader."No.");`
- codeunit/Codeunit415.txt:232 [data_or_transaction] `PurchLine.SETFILTER(Type, '<>%1', PurchLine.Type::" ");`
- codeunit/Codeunit415.txt:233 [branch] `IF PurchLine.FINDFIRST THEN`
- codeunit/Codeunit415.txt:234 [branch] `REPEAT`
- codeunit/Codeunit415.txt:237 [branch] `IF ((PurchLine.Type=PurchLine.Type::Item) AND (PurchLine.Quantity>0)) THEN`
- codeunit/Codeunit415.txt:238 [branch] `IF PurchLine.Amount=0 THEN`
- codeunit/Codeunit415.txt:239 [branch] `IF PurchLine."Return Reason Code" = '' THEN`
- codeunit/Codeunit415.txt:240 [data_or_transaction] `ERROR(Text006)`
- codeunit/Codeunit415.txt:241 [branch] `ELSE ;`
- codeunit/Codeunit415.txt:245 [branch] `UNTIL PurchLine.NEXT = 0;`
- codeunit/Codeunit415.txt:250 [branch] `IF ApprovalManagement.TestPurchasePrepayment(PurchHeader) THEN`
- codeunit/Codeunit415.txt:251 [data_or_transaction] `ERROR(STRSUBSTNO(Text004,"Document Type","No."));`
- codeunit/Codeunit415.txt:252 [branch] `IF ("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader) THEN BEGIN`
- codeunit/Codeunit415.txt:253 [branch] `IF Status <> Status::"Pending Prepayment" THEN BEGIN`
- codeunit/Codeunit415.txt:254 [state_assignment] `Status := Status::"Pending Prepayment";`
- codeunit/Codeunit415.txt:256 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit415.txt:258 [data_or_transaction] `ERROR(STRSUBSTNO(Text005,"Document Type","No."));`
- codeunit/Codeunit415.txt:261 [branch] `IF ApprovalManagement.CheckApprPurchaseDocument(PurchHeader) THEN BEGIN`
- codeunit/Codeunit415.txt:262 [branch] `CASE Status OF`
- codeunit/Codeunit415.txt:264 [data_or_transaction] `ERROR(Text002);`
- codeunit/Codeunit415.txt:266 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Release Purchase Document",PurchHeader);`
- codeunit/Codeunit415.txt:271 [data_or_transaction] `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Purchase Header");`
- codeunit/Codeunit415.txt:272 [data_or_transaction] `ApprovalEntry.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit415.txt:273 [data_or_transaction] `ApprovalEntry.SETRANGE("Document No.","No.");`
- codeunit/Codeunit415.txt:274 [data_or_transaction] `ApprovalEntry.SETFILTER(Status,'<>%1&<>%2',ApprovalEntry.Status::Rejected,ApprovalEntry.Status::Canceled);`
- codeunit/Codeunit415.txt:275 [branch] `IF ApprovalEntry.FINDSET THEN BEGIN`
- codeunit/Codeunit415.txt:276 [branch] `REPEAT`
- codeunit/Codeunit415.txt:277 [branch] `IF ApprovalEntry.Status <> ApprovalEntry.Status::Approved THEN`
- codeunit/Codeunit415.txt:279 [branch] `UNTIL NOT ApprovedOnly OR (ApprovalEntry.NEXT = 0);`
- codeunit/Codeunit415.txt:281 [branch] `IF ApprovedOnly AND TestApprovalLimit(PurchHeader) THEN`
- codeunit/Codeunit415.txt:282 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Release Purchase Document",PurchHeader)`
- codeunit/Codeunit415.txt:283 [branch] `ELSE`
- codeunit/Codeunit415.txt:284 [data_or_transaction] `ERROR(Text002);`
- codeunit/Codeunit415.txt:285 [branch] `END ELSE`
- codeunit/Codeunit415.txt:286 [data_or_transaction] `ERROR(Text002);`
- codeunit/Codeunit415.txt:289 [branch] `END ELSE`
- codeunit/Codeunit415.txt:290 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Release Purchase Document",PurchHeader);`

### Codeunit 415 / PerformManualReopen
Source: codeunit/Codeunit415.txt
- codeunit/Codeunit415.txt:299 [branch] `IF ApprovalManagement.CheckApprPurchaseDocument(PurchHeader) THEN BEGIN`
- codeunit/Codeunit415.txt:300 [branch] `CASE Status OF`
- codeunit/Codeunit415.txt:302 [data_or_transaction] `ERROR(Text003);`
- codeunit/Codeunit415.txt:306 [branch] `END ELSE`

### Codeunit 415 / TestPrepayment
Source: codeunit/Codeunit415.txt
- codeunit/Codeunit415.txt:315 [data_or_transaction] `PurchaseLines.SETRANGE("Document Type",PurchaseHeader."Document Type");`
- codeunit/Codeunit415.txt:316 [data_or_transaction] `PurchaseLines.SETRANGE("Document No.",PurchaseHeader."No.");`
- codeunit/Codeunit415.txt:317 [data_or_transaction] `PurchaseLines.SETFILTER("Prepmt. Line Amount",'<>%1',0);`
- codeunit/Codeunit415.txt:318 [data_or_transaction, branch] `IF PurchaseLines.FIND('-') THEN`
- codeunit/Codeunit415.txt:319 [branch] `REPEAT`
- codeunit/Codeunit415.txt:320 [branch] `IF PurchaseLines."Prepmt. Amt. Inv." <> PurchaseLines."Prepmt. Line Amount" THEN`
- codeunit/Codeunit415.txt:322 [branch] `UNTIL PurchaseLines.NEXT = 0;`

### Codeunit 415 / TestApprovalLimit
Source: codeunit/Codeunit415.txt
- codeunit/Codeunit415.txt:334 [branch] `IF UserSetup."Unlimited Purchase Approval" THEN`
- codeunit/Codeunit415.txt:337 [branch] `IF AppAmountLCY > UserSetup."Purchase Amount Approval Limit" THEN`
- codeunit/Codeunit415.txt:338 [data_or_transaction] `ERROR(Text002);`

### Codeunit 415 / SendEmailPORelease
Source: codeunit/Codeunit415.txt
- codeunit/Codeunit415.txt:354 [branch] `IF PurchHdr.Status = PurchHdr.Status::Released THEN`
- codeunit/Codeunit415.txt:359 [branch] `IF (PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101') THEN`
- codeunit/Codeunit415.txt:362 [branch] `ELSE`
- codeunit/Codeunit415.txt:365 [data_or_transaction] `RespCenter.SETFILTER(RespCenter.Code, PurchHdr."Responsibility Center");`
- codeunit/Codeunit415.txt:366 [branch] `IF RespCenter.FINDFIRST THEN`
- codeunit/Codeunit415.txt:368 [branch] `IF RespCenter."Approval PO" THEN BEGIN`
- codeunit/Codeunit415.txt:370 [data_or_transaction] `Vendor.SETRANGE("No.",PurchHdr."Buy-from Vendor No.");`
- codeunit/Codeunit415.txt:371 [branch] `IF Vendor.FINDFIRST THEN`
- codeunit/Codeunit415.txt:372 [branch] `IF Vendor."Not Include Approval PO"=FALSE THEN`
- codeunit/Codeunit415.txt:376 [branch] `IF PurchHdr."Document Type" = PurchHdr."Document Type"::Order THEN`
- codeunit/Codeunit415.txt:378 [branch] `IF UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'') THEN`
- codeunit/Codeunit415.txt:379 [branch] `IF (PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code")) AND (Country."Default User (Purchase)" <> '') THEN`
- codeunit/Codeunit415.txt:383 [branch] `IF UserSetup1."E-Mail" = '' THEN`
- codeunit/Codeunit415.txt:384 [data_or_transaction] `ERROR('Email untuk user setup %1 harus diisi',UserSetup1."User ID")`
- codeunit/Codeunit415.txt:385 [branch] `ELSE`
- codeunit/Codeunit415.txt:386 [branch] `IF UserSetup2."E-Mail" = '' THEN`
- codeunit/Codeunit415.txt:387 [data_or_transaction] `ERROR('Email untuk user setup %1 harus diisi',UserSetup2."User ID")`
- codeunit/Codeunit415.txt:388 [branch] `ELSE`
- codeunit/Codeunit415.txt:390 [branch] `IF STRPOS(UserSetup."E-Mail",';') <> 0 THEN`
- codeunit/Codeunit415.txt:392 [branch] `ELSE`
- codeunit/Codeunit415.txt:396 [branch] `ELSE`
- codeunit/Codeunit415.txt:398 [branch] `IF PurchSetup."Default User Purchaser" <> '' THEN`
- codeunit/Codeunit415.txt:402 [branch] `IF UserSetup1."E-Mail" = '' THEN`
- codeunit/Codeunit415.txt:403 [data_or_transaction] `ERROR('Email untuk user setup %1 harus diisi',UserSetup1."User ID")`
- codeunit/Codeunit415.txt:404 [branch] `ELSE`
- codeunit/Codeunit415.txt:405 [branch] `IF UserSetup2."E-Mail" = '' THEN`
- codeunit/Codeunit415.txt:406 [data_or_transaction] `ERROR('Email untuk user setup %1 harus diisi',UserSetup2."User ID")`
- codeunit/Codeunit415.txt:407 [branch] `ELSE`
- codeunit/Codeunit415.txt:409 [branch] `IF STRPOS(UserSetup."E-Mail",';') <> 0 THEN`
- codeunit/Codeunit415.txt:411 [branch] `ELSE`

### Codeunit 415 / CheckDept
Source: codeunit/Codeunit415.txt
- codeunit/Codeunit415.txt:433 [branch] `IF (recPurchaseHeader."Shortcut Dimension 1 Code" = '') THEN`
- codeunit/Codeunit415.txt:434 [data_or_transaction] `ERROR('Dept. Code masih kosong');`
- codeunit/Codeunit415.txt:445 [data_or_transaction] `ERROR('Dept Code %1 hanya bisa dipakai di tahun 2019',recPurchaseHeader."Shortcut Dimension 1 Code");     }`

### Codeunit 415 / IsFromWHSReceipt
Source: codeunit/Codeunit415.txt

### Codeunit 416 / OnRun
Source: codeunit/Codeunit416.txt
- codeunit/Codeunit416.txt:17 [branch] `IF "Release Status" = "Release Status"::"Released to Ship" THEN`
- codeunit/Codeunit416.txt:19 [branch] `IF "Document Type" = "Document Type"::Quote THEN`
- codeunit/Codeunit416.txt:20 [data_or_transaction] `TESTFIELD("Bill-to Customer No.");`
- codeunit/Codeunit416.txt:21 [data_or_transaction] `ServLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit416.txt:22 [data_or_transaction] `ServLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit416.txt:23 [data_or_transaction] `ServLine.SETFILTER(Type,'<>%1',ServLine.Type::" ");`
- codeunit/Codeunit416.txt:24 [data_or_transaction] `ServLine.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit416.txt:25 [branch] `IF ServLine.ISEMPTY THEN`
- codeunit/Codeunit416.txt:26 [data_or_transaction] `ERROR(Text001,"Document Type","No.");`
- codeunit/Codeunit416.txt:28 [branch] `IF InvtSetup."Location Mandatory" THEN BEGIN`
- codeunit/Codeunit416.txt:30 [data_or_transaction] `ServLine.SETRANGE(Type,ServLine.Type::Item);`
- codeunit/Codeunit416.txt:31 [branch] `IF ServLine.FINDSET THEN`
- codeunit/Codeunit416.txt:32 [branch] `REPEAT`
- codeunit/Codeunit416.txt:33 [data_or_transaction] `ServLine.TESTFIELD("Location Code");`
- codeunit/Codeunit416.txt:34 [branch] `UNTIL ServLine.NEXT = 0;`
- codeunit/Codeunit416.txt:35 [data_or_transaction] `ServLine.SETFILTER(Type,'<>%1',ServLine.Type::" ");`
- codeunit/Codeunit416.txt:38 [data_or_transaction] `VALIDATE("Release Status","Release Status"::"Released to Ship");`
- codeunit/Codeunit416.txt:44 [data_or_transaction] `MODIFY(TRUE);`
- codeunit/Codeunit416.txt:46 [branch] `IF "Document Type" = "Document Type"::Order THEN`

### Codeunit 416 / Reopen
Source: codeunit/Codeunit416.txt
- codeunit/Codeunit416.txt:63 [branch] `IF "Release Status" = "Release Status"::Open THEN`
- codeunit/Codeunit416.txt:65 [data_or_transaction] `VALIDATE("Release Status","Release Status"::Open);`
- codeunit/Codeunit416.txt:66 [data_or_transaction] `ServLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit416.txt:67 [data_or_transaction] `ServLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit416.txt:68 [data_or_transaction] `ServLine.SETFILTER(Type,'<>%1',ServLine.Type::" ");`
- codeunit/Codeunit416.txt:69 [data_or_transaction] `ServLine.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit416.txt:71 [branch] `IF ServLine.FINDSET THEN`
- codeunit/Codeunit416.txt:72 [branch] `REPEAT`
- codeunit/Codeunit416.txt:78 [branch] `UNTIL ServLine.NEXT = 0;`
- codeunit/Codeunit416.txt:80 [data_or_transaction] `MODIFY(TRUE);`
- codeunit/Codeunit416.txt:81 [branch] `IF "Document Type" IN ["Document Type"::Order] THEN`

### Codeunit 416 / PerformManualRelease
Source: codeunit/Codeunit416.txt
- codeunit/Codeunit416.txt:88 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Release Service Document",ServHeader);`

### Codeunit 416 / PerformManualReopen
Source: codeunit/Codeunit416.txt

### Codeunit 80 / OnRun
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
- codeunit/Codeunit80.txt:440 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit80.txt:448 [data_or_transaction] `SalesLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit80.txt:449 [data_or_transaction] `SalesLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit80.txt:459 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit80.txt:463 [branch] `IF Ship OR Receive THEN`
- codeunit/Codeunit80.txt:464 [data_or_transaction] `ArchiveUnpostedOrder; // has a COMMIT;`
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
- codeunit/Codeunit80.txt:1205 [branch] `IF TrackingSpecificationExists OR HasATOShippedNotInvoiced THEN`
- codeunit/Codeunit80.txt:1213 [branch] `IF SalesLine.Type = SalesLine.Type::Item THEN`
- codeunit/Codeunit80.txt:1221 [branch] `UNTIL IsEndLoopForShippedNotInvoiced(`
- codeunit/Codeunit80.txt:1224 [branch] `END ELSE`
- codeunit/Codeunit80.txt:1225 [data_or_transaction] `ERROR(`
- codeunit/Codeunit80.txt:1230 [branch] `IF ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Qty. to Ship") THEN BEGIN`
- codeunit/Codeunit80.txt:1231 [branch] `IF "Document Type" = "Document Type"::Invoice THEN`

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
- codeunit/Codeunit80.txt:6082 [data_or_transaction] `COMMIT;`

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

### Codeunit 5704 / OnRun
Source: codeunit/Codeunit5704.txt
- codeunit/Codeunit5704.txt:29 [branch] `IF Status = Status::Open THEN BEGIN`
- codeunit/Codeunit5704.txt:30 [data_or_transaction] `ERROR('Status must be Released.');`
- codeunit/Codeunit5704.txt:32 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Release Transfer Document",Rec);`
- codeunit/Codeunit5704.txt:33 [state_assignment] `Status := Status::Open;`
- codeunit/Codeunit5704.txt:35 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit5704.txt:36 [state_assignment] `Status := Status::Released;`
- codeunit/Codeunit5704.txt:43 [data_or_transaction] `TESTFIELD("Transfer-from Code");`
- codeunit/Codeunit5704.txt:44 [data_or_transaction] `TESTFIELD("Transfer-to Code");`
- codeunit/Codeunit5704.txt:45 [branch] `IF "Transfer-from Code" = "Transfer-to Code" THEN`
- codeunit/Codeunit5704.txt:49 [data_or_transaction] `TESTFIELD("In-Transit Code");`
- codeunit/Codeunit5704.txt:50 [data_or_transaction] `TESTFIELD(Status,Status::Released);`
- codeunit/Codeunit5704.txt:51 [data_or_transaction] `TESTFIELD("Posting Date");`
- codeunit/Codeunit5704.txt:54 [branch] `IF ("Transfer Type" = "Transfer Type"::Loan) THEN`
- codeunit/Codeunit5704.txt:56 [data_or_transaction] `TESTFIELD("Salesperson Code");`
- codeunit/Codeunit5704.txt:57 [data_or_transaction] `TESTFIELD("Purchaser Code");`
- codeunit/Codeunit5704.txt:64 [branch] `IF "Shipping Advice" = "Shipping Advice"::Complete THEN`
- codeunit/Codeunit5704.txt:65 [branch] `IF NOT GetShippingAdvice THEN`
- codeunit/Codeunit5704.txt:66 [data_or_transaction] `ERROR(Text008);`
- codeunit/Codeunit5704.txt:71 [data_or_transaction] `TransLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit5704.txt:72 [data_or_transaction] `TransLine.SETRANGE("Derived From Line No.",0);`
- codeunit/Codeunit5704.txt:73 [data_or_transaction] `TransLine.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit5704.txt:74 [data_or_transaction] `TransLine.SETFILTER("Qty. to Ship",'<>0');`
- codeunit/Codeunit5704.txt:75 [branch] `IF TransLine.ISEMPTY THEN`
- codeunit/Codeunit5704.txt:76 [data_or_transaction] `ERROR(Text001);`
- codeunit/Codeunit5704.txt:83 [branch] `IF Location."Bin Mandatory" AND NOT (WhseShip OR InvtPickPutaway) THEN`
- codeunit/Codeunit5704.txt:95 [data_or_transaction] `InvtSetup.TESTFIELD("Posted Transfer Shpt. Nos.");`
- codeunit/Codeunit5704.txt:96 [data_or_transaction] `InventoryPostingSetup.SETRANGE("Location Code","Transfer-from Code");`
- codeunit/Codeunit5704.txt:98 [data_or_transaction] `InventoryPostingSetup.SETRANGE("Location Code","Transfer-to Code");`
- codeunit/Codeunit5704.txt:102 [branch] `IF NoSeriesLine.FINDLAST THEN;`
- codeunit/Codeunit5704.txt:103 [branch] `IF InvtSetup."Automatic Cost Posting" THEN BEGIN`
- codeunit/Codeunit5704.txt:105 [branch] `IF GLEntry.FINDLAST THEN;`
- codeunit/Codeunit5704.txt:202 [branch] `IF InvtSetup."Copy Comments Order to Shpt." THEN BEGIN`
- codeunit/Codeunit5704.txt:207 [branch] `IF WhseShip THEN BEGIN`
- codeunit/Codeunit5704.txt:214 [branch] `IF WhseShip THEN`
- codeunit/Codeunit5704.txt:216 [branch] `IF InvtPickPutaway THEN`
- codeunit/Codeunit5704.txt:219 [data_or_transaction] `TransLine.SETRANGE(Quantity);`
- codeunit/Codeunit5704.txt:220 [data_or_transaction] `TransLine.SETRANGE("Qty. to Ship");`
- codeunit/Codeunit5704.txt:221 [data_or_transaction, branch] `IF TransLine.FIND('-') THEN`
- codeunit/Codeunit5704.txt:222 [branch] `REPEAT`
- codeunit/Codeunit5704.txt:226 [branch] `IF TransLine."Item No." <> '' THEN BEGIN`
- codeunit/Codeunit5704.txt:228 [data_or_transaction] `Item.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit5704.txt:237 [state_assignment] `TransShptLine.Quantity := TransLine."Qty. to Ship";`
- codeunit/Codeunit5704.txt:265 [branch] `IF TransLine."Qty. to Ship" > 0 THEN BEGIN`
- codeunit/Codeunit5704.txt:270 [branch] `IF WhseShip THEN BEGIN`
- codeunit/Codeunit5704.txt:273 [data_or_transaction] `WhseShptLine.SETRANGE("No.",WhseShptHeader."No.");`
- codeunit/Codeunit5704.txt:274 [data_or_transaction] `WhseShptLine.SETRANGE("Source Type",DATABASE::"Transfer Line");`
- codeunit/Codeunit5704.txt:275 [data_or_transaction] `WhseShptLine.SETRANGE("Source No.",TransLine."Document No.");`
- codeunit/Codeunit5704.txt:276 [data_or_transaction] `WhseShptLine.SETRANGE("Source Line No.",TransLine."Line No.");`
- codeunit/Codeunit5704.txt:278 [data_or_transaction] `WhseShptLine.TESTFIELD("Qty. to Ship",TransShptLine.Quantity);`
- codeunit/Codeunit5704.txt:282 [branch] `IF WhsePosting THEN`
- codeunit/Codeunit5704.txt:286 [branch] `UNTIL TransLine.NEXT = 0;`
- codeunit/Codeunit5704.txt:296 [branch] `IF WhseShip THEN`
- codeunit/Codeunit5704.txt:299 [data_or_transaction] `TransLine.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit5704.txt:300 [data_or_transaction] `TransLine.SETFILTER("Qty. to Ship",'<>0');`
- codeunit/Codeunit5704.txt:301 [data_or_transaction, branch] `IF TransLine.FIND('-') THEN BEGIN`
- codeunit/Codeunit5704.txt:303 [branch] `REPEAT`
- codeunit/Codeunit5704.txt:311 [state_assignment] `TransLine2.Quantity := TransLine."Qty. to Ship";`
- codeunit/Codeunit5704.txt:329 [data_or_transaction] `TransLine.VALIDATE("Quantity Shipped",TransLine."Quantity Shipped" + TransLine."Qty. to Ship");`
- codeunit/Codeunit5704.txt:334 [branch] `UNTIL TransLine.NEXT = 0;`
- codeunit/Codeunit5704.txt:337 [branch] `IF WhseShip THEN`
- codeunit/Codeunit5704.txt:340 [branch] `IF WhseShip THEN BEGIN`
- codeunit/Codeunit5704.txt:348 [data_or_transaction] `TransLine.SETRANGE(Quantity);`
- codeunit/Codeunit5704.txt:349 [data_or_transaction] `TransLine.SETRANGE("Qty. to Ship");`
- codeunit/Codeunit5704.txt:351 [branch] `IF NOT HeaderDeleted THEN BEGIN`
- codeunit/Codeunit5704.txt:357 [branch] `IF NOT InvtPickPutaway THEN`
- codeunit/Codeunit5704.txt:358 [data_or_transaction] `COMMIT;`

### Codeunit 5704 / PostItemJnlLine
Source: codeunit/Codeunit5704.txt
- codeunit/Codeunit5704.txt:425 [branch] `IF Rec_Loc.GET(TransShptHeader2."Transfer-from Code") AND Rec_Loc.Ownership THEN`
- codeunit/Codeunit5704.txt:426 [branch] `IF (TransShptLine2.Owner <> '') THEN`
- codeunit/Codeunit5704.txt:428 [branch] `ELSE`
- codeunit/Codeunit5704.txt:452 [state_assignment] `ItemJnlLine.Quantity := TransShptLine2.Quantity;`
- codeunit/Codeunit5704.txt:484 [branch] `IF (Rec_Item."Item Tracking Code" <> '') THEN`
- codeunit/Codeunit5704.txt:486 [branch] `ELSE`

### Codeunit 5704 / CopyCommentLines
Source: codeunit/Codeunit5704.txt
- codeunit/Codeunit5704.txt:500 [data_or_transaction] `InvtCommentLine.SETRANGE("Document Type",FromDocumentType);`
- codeunit/Codeunit5704.txt:501 [data_or_transaction] `InvtCommentLine.SETRANGE("No.",FromNumber);`
- codeunit/Codeunit5704.txt:502 [data_or_transaction, branch] `IF InvtCommentLine.FIND('-') THEN`
- codeunit/Codeunit5704.txt:503 [branch] `REPEAT`
- codeunit/Codeunit5704.txt:508 [branch] `UNTIL InvtCommentLine.NEXT = 0;`

### Codeunit 5704 / CheckDim
Source: codeunit/Codeunit5704.txt
- codeunit/Codeunit5704.txt:517 [data_or_transaction] `TransLine.SETRANGE("Document No.",TransHeader."No.");`
- codeunit/Codeunit5704.txt:518 [branch] `IF TransLine.FINDFIRST THEN BEGIN`

### Codeunit 5704 / CheckDimComb
Source: codeunit/Codeunit5704.txt
- codeunit/Codeunit5704.txt:526 [branch] `IF TransferLine."Line No." = 0 THEN`
- codeunit/Codeunit5704.txt:527 [branch] `IF NOT DimMgt.CheckDimIDComb(TransferHeader."Dimension Set ID") THEN`
- codeunit/Codeunit5704.txt:528 [data_or_transaction] `ERROR(`
- codeunit/Codeunit5704.txt:531 [branch] `IF TransferLine."Line No." <> 0 THEN`
- codeunit/Codeunit5704.txt:532 [branch] `IF NOT DimMgt.CheckDimIDComb(TransferLine."Dimension Set ID") THEN`
- codeunit/Codeunit5704.txt:533 [data_or_transaction] `ERROR(`

### Codeunit 5704 / CheckDimValuePosting
Source: codeunit/Codeunit5704.txt
- codeunit/Codeunit5704.txt:545 [branch] `IF TransferLine."Line No." = 0 THEN`
- codeunit/Codeunit5704.txt:546 [branch] `IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferHeader."Dimension Set ID") THEN`
- codeunit/Codeunit5704.txt:547 [data_or_transaction] `ERROR(Text007,TransHeader."No.",TransferLine."Line No.",DimMgt.GetDimValuePostingErr);`
- codeunit/Codeunit5704.txt:549 [branch] `IF TransferLine."Line No." <> 0 THEN`
- codeunit/Codeunit5704.txt:550 [branch] `IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferLine."Dimension Set ID") THEN`
- codeunit/Codeunit5704.txt:551 [data_or_transaction] `ERROR(Text007,TransHeader."No.",TransferLine."Line No.",DimMgt.GetDimValuePostingErr);`

### Codeunit 5704 / SetHideValidationDialog
Source: codeunit/Codeunit5704.txt

### Codeunit 5704 / AssignLineNo
Source: codeunit/Codeunit5704.txt
- codeunit/Codeunit5704.txt:563 [data_or_transaction] `TransLine3.SETRANGE("Document No.",FromDocNo);`
- codeunit/Codeunit5704.txt:564 [branch] `IF TransLine3.FINDLAST THEN`

### Codeunit 5704 / InsertShptEntryRelation
Source: codeunit/Codeunit5704.txt
- codeunit/Codeunit5704.txt:576 [branch] `IF WhsePosting THEN BEGIN`
- codeunit/Codeunit5704.txt:582 [branch] `IF ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2) THEN BEGIN`
- codeunit/Codeunit5704.txt:583 [data_or_transaction] `TempHandlingSpecification2.SETRANGE("Buffer Status",0);`
- codeunit/Codeunit5704.txt:584 [data_or_transaction, branch] `IF TempHandlingSpecification2.FIND('-') THEN BEGIN`
- codeunit/Codeunit5704.txt:585 [branch] `REPEAT`
- codeunit/Codeunit5704.txt:586 [branch] `IF WhsePosting OR WhseShip OR InvtPickPutaway THEN BEGIN`
- codeunit/Codeunit5704.txt:589 [branch] `IF WhseSNRequired OR WhseLNRequired THEN BEGIN`
- codeunit/Codeunit5704.txt:608 [branch] `UNTIL TempHandlingSpecification2.NEXT = 0;`
- codeunit/Codeunit5704.txt:611 [branch] `END ELSE`

### Codeunit 5704 / TransferTracking
Source: codeunit/Codeunit5704.txt
- codeunit/Codeunit5704.txt:620 [data_or_transaction] `TempHandlingSpecification.SETRANGE("Source Prod. Order Line",ToTransLine."Derived From Line No.");`
- codeunit/Codeunit5704.txt:621 [data_or_transaction, branch] `IF TempHandlingSpecification.FIND('-') THEN BEGIN`
- codeunit/Codeunit5704.txt:622 [branch] `REPEAT`
- codeunit/Codeunit5704.txt:626 [branch] `UNTIL TempHandlingSpecification.NEXT = 0;`
- codeunit/Codeunit5704.txt:630 [branch] `IF TransferQty > 0 THEN`

### Codeunit 5704 / CheckWarehouse
Source: codeunit/Codeunit5704.txt
- codeunit/Codeunit5704.txt:641 [branch] `IF Location."Require Pick" OR Location."Require Shipment" THEN BEGIN`
- codeunit/Codeunit5704.txt:642 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit5704.txt:644 [branch] `ELSE`
- codeunit/Codeunit5704.txt:655 [branch] `IF ShowError THEN`
- codeunit/Codeunit5704.txt:656 [data_or_transaction] `ERROR(`

### Codeunit 5704 / GetLocation
Source: codeunit/Codeunit5704.txt
- codeunit/Codeunit5704.txt:666 [branch] `IF LocationCode = '' THEN`
- codeunit/Codeunit5704.txt:668 [branch] `ELSE`
- codeunit/Codeunit5704.txt:669 [branch] `IF Location.Code <> LocationCode THEN`

### Codeunit 5704 / PostWhseJnlLine
Source: codeunit/Codeunit5704.txt
- codeunit/Codeunit5704.txt:682 [state_assignment] `Quantity := OriginalQuantity;`
- codeunit/Codeunit5704.txt:685 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit5704.txt:686 [branch] `IF WMSMgmt.CreateWhseJnlLine(ItemJnlLine,1,WhseJnlLine,FALSE) THEN BEGIN`
- codeunit/Codeunit5704.txt:690 [data_or_transaction, branch] `IF TempWhseJnlLine2.FIND('-') THEN`
- codeunit/Codeunit5704.txt:691 [branch] `REPEAT`
- codeunit/Codeunit5704.txt:694 [branch] `UNTIL TempWhseJnlLine2.NEXT = 0;`

### Codeunit 5704 / SetWhseShptHeader
Source: codeunit/Codeunit5704.txt

### Codeunit 5704 / GetShippingAdvice
Source: codeunit/Codeunit5704.txt
- codeunit/Codeunit5704.txt:710 [data_or_transaction] `TransLine.SETRANGE("Document No.",TransHeader."No.");`
- codeunit/Codeunit5704.txt:711 [data_or_transaction, branch] `IF TransLine.FIND('-') THEN`
- codeunit/Codeunit5704.txt:712 [branch] `REPEAT`
- codeunit/Codeunit5704.txt:717 [branch] `UNTIL TransLine.NEXT = 0;`

### Codeunit 5704 / CheckItemInInventory
Source: codeunit/Codeunit5704.txt
- codeunit/Codeunit5704.txt:727 [data_or_transaction] `SETFILTER("Variant Filter",TransLine."Variant Code");`
- codeunit/Codeunit5704.txt:728 [data_or_transaction] `SETFILTER("Location Filter",TransLine."Transfer-from Code");`
- codeunit/Codeunit5704.txt:729 [data_or_transaction] `CALCFIELDS(Inventory);`
- codeunit/Codeunit5704.txt:730 [branch] `IF Inventory <= 0 THEN`
- codeunit/Codeunit5704.txt:731 [data_or_transaction] `ERROR(Text009,TransLine."Item No.");`

### Codeunit 5704 / CheckItemInInventoryAndWarehouse
Source: codeunit/Codeunit5704.txt
- codeunit/Codeunit5704.txt:741 [branch] `REPEAT`
- codeunit/Codeunit5704.txt:743 [branch] `IF  NeedCheckWarehouse THEN`
- codeunit/Codeunit5704.txt:745 [branch] `UNTIL TransLine2.NEXT = 0;`

### Codeunit 5980 / OnRun
Source: codeunit/Codeunit5980.txt

### Codeunit 5980 / PostWithLines
Source: codeunit/Codeunit5980.txt
- codeunit/Codeunit5980.txt:83 [branch] `IF PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D)) THEN BEGIN`
- codeunit/Codeunit5980.txt:85 [data_or_transaction] `ServiceHeader.VALIDATE("Currency Code");`
- codeunit/Codeunit5980.txt:87 [branch] `IF PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D)) THEN`
- codeunit/Codeunit5980.txt:88 [data_or_transaction] `ServiceHeader.VALIDATE("Document Date",PostingDate);`
- codeunit/Codeunit5980.txt:92 [branch] `IF Invoice THEN`
- codeunit/Codeunit5980.txt:94 [branch] `ELSE`
- codeunit/Codeunit5980.txt:98 [branch] `IF ServDocumentsMgt.SetNoSeries(ServiceHeader) THEN`
- codeunit/Codeunit5980.txt:117 [branch] `IF Ship THEN BEGIN`
- codeunit/Codeunit5980.txt:121 [branch] `IF Invoice THEN`
- codeunit/Codeunit5980.txt:122 [branch] `IF "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] THEN`
- codeunit/Codeunit5980.txt:124 [branch] `ELSE`
- codeunit/Codeunit5980.txt:127 [branch] `IF WhseShip THEN BEGIN`
- codeunit/Codeunit5980.txt:144 [branch] `IF WhseShip THEN BEGIN`
- codeunit/Codeunit5980.txt:145 [branch] `IF TempWarehouseShipmentLine.FINDSET THEN`
- codeunit/Codeunit5980.txt:146 [branch] `REPEAT`
- codeunit/Codeunit5980.txt:151 [branch] `UNTIL TempWarehouseShipmentLine.NEXT = 0;`
- codeunit/Codeunit5980.txt:152 [branch] `IF WarehouseShipmentHeaderLocal.GET(WarehouseShipmentHeader."No.") THEN`
- codeunit/Codeunit5980.txt:159 [branch] `IF WhseShip THEN`
- codeunit/Codeunit5980.txt:161 [data_or_transaction] `COMMIT;`

### Codeunit 5980 / Initialize
Source: codeunit/Codeunit5980.txt

### Codeunit 5980 / Finalize
Source: codeunit/Codeunit5980.txt

### Codeunit 5980 / CheckCloseCondition
Source: codeunit/Codeunit5980.txt

### Codeunit 5980 / CheckAndSetPostingConstants
Source: codeunit/Codeunit5980.txt
- codeunit/Codeunit5980.txt:199 [branch] `CASE "Document Type" OF`
- codeunit/Codeunit5980.txt:214 [branch] `IF NOT (PassedShip OR PassedInvoice OR PassedConsume) THEN`
- codeunit/Codeunit5980.txt:215 [data_or_transaction] `ERROR(Text001);`
- codeunit/Codeunit5980.txt:217 [branch] `IF Invoice AND ("Document Type" <> "Document Type"::"Credit Memo") THEN`
- codeunit/Codeunit5980.txt:218 [data_or_transaction] `TESTFIELD("Due Date");`

### Codeunit 5980 / TestMandatoryFields
Source: codeunit/Codeunit5980.txt
- codeunit/Codeunit5980.txt:228 [data_or_transaction] `TESTFIELD("Document Type");`
- codeunit/Codeunit5980.txt:229 [data_or_transaction] `TESTFIELD("Customer No.");`
- codeunit/Codeunit5980.txt:230 [data_or_transaction] `TESTFIELD("Bill-to Customer No.");`
- codeunit/Codeunit5980.txt:231 [data_or_transaction] `TESTFIELD("Posting Date");`
- codeunit/Codeunit5980.txt:232 [data_or_transaction] `TESTFIELD("Document Date");`
- codeunit/Codeunit5980.txt:233 [branch] `IF PassedServiceLine.ISEMPTY THEN`
- codeunit/Codeunit5980.txt:235 [branch] `ELSE BEGIN`
- codeunit/Codeunit5980.txt:236 [branch] `IF "Posting Date" <> PassedServiceLine."Posting Date" THEN BEGIN`
- codeunit/Codeunit5980.txt:237 [branch] `IF GenJnlCheckLine.DateNotAllowed(PassedServiceLine."Posting Date") THEN`
- codeunit/Codeunit5980.txt:240 [branch] `IF GenJnlCheckLine.DateNotAllowed("Posting Date") THEN`

### Codeunit 5980 / SetPostingDate
Source: codeunit/Codeunit5980.txt

### Codeunit 5980 / SetPostingOptions
Source: codeunit/Codeunit5980.txt

### Codeunit 5980 / SetHideValidationDialog
Source: codeunit/Codeunit5980.txt

### Codeunit 5980 / TestDeleteHeader
Source: codeunit/Codeunit5980.txt
- codeunit/Codeunit5980.txt:279 [data_or_transaction] `SourceCodeSetup.TESTFIELD("Deleted Document");`
- codeunit/Codeunit5980.txt:282 [branch] `IF ("Shipping No. Series" <> '') AND ("Shipping No." <> '') THEN BEGIN`
- codeunit/Codeunit5980.txt:283 [data_or_transaction] `ServiceShptHeader.TRANSFERFIELDS(ServiceHeader);`
- codeunit/Codeunit5980.txt:296 [data_or_transaction] `ServiceInvHeader.TRANSFERFIELDS(ServiceHeader);`
- codeunit/Codeunit5980.txt:297 [branch] `IF "Posting No." <> '' THEN`
- codeunit/Codeunit5980.txt:299 [branch] `IF "Document Type" = "Document Type"::Invoice THEN BEGIN`
- codeunit/Codeunit5980.txt:302 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5980.txt:319 [data_or_transaction] `ServiceCrMemoHeader.TRANSFERFIELDS(ServiceHeader);`
- codeunit/Codeunit5980.txt:320 [branch] `IF "Posting No." <> '' THEN`

### Codeunit 5980 / LockTables
Source: codeunit/Codeunit5980.txt
- codeunit/Codeunit5980.txt:338 [branch] `IF NOT GLSetup.OptimGLEntLockForMultiuserEnv THEN BEGIN`
- codeunit/Codeunit5980.txt:340 [data_or_transaction, branch] `IF GLEntry.FIND('+') THEN;`

### Codeunit 5980 / DeleteHeader
Source: codeunit/Codeunit5980.txt
- codeunit/Codeunit5980.txt:348 [branch] `IF ServiceShptHeader."No." <> '' THEN BEGIN`
- codeunit/Codeunit5980.txt:357 [branch] `IF ServiceInvHeader."No." <> '' THEN BEGIN`
- codeunit/Codeunit5980.txt:366 [branch] `IF ServiceCrMemoHeader."No." <> '' THEN BEGIN`

### Codeunit 5980 / CollectWhseShipmentInformation
Source: codeunit/Codeunit5980.txt
- codeunit/Codeunit5980.txt:386 [data_or_transaction] `ServiceLine.SETRANGE("Document Type",ServiceHeader."Document Type");`
- codeunit/Codeunit5980.txt:387 [data_or_transaction] `ServiceLine.SETRANGE("Document No.",ServiceHeader."No.");`
- codeunit/Codeunit5980.txt:388 [data_or_transaction] `ServiceLine.SETRANGE(Type,ServiceLine.Type::Item);`
- codeunit/Codeunit5980.txt:389 [data_or_transaction] `ServiceLine.SETFILTER("Qty. to Ship",'<>%1',0);`
- codeunit/Codeunit5980.txt:390 [branch] `IF NOT ServiceLine.FINDSET THEN`
- codeunit/Codeunit5980.txt:393 [data_or_transaction] `WarehouseShipmentLineLocal.SETRANGE("Source Type",DATABASE::"Service Line");`
- codeunit/Codeunit5980.txt:394 [data_or_transaction] `WarehouseShipmentLineLocal.SETRANGE("Source Subtype",ServiceHeader."Document Type");`
- codeunit/Codeunit5980.txt:395 [data_or_transaction] `WarehouseShipmentLineLocal.SETRANGE("Source No.",ServiceHeader."No.");`
- codeunit/Codeunit5980.txt:396 [branch] `REPEAT`
- codeunit/Codeunit5980.txt:397 [data_or_transaction] `WarehouseShipmentLineLocal.SETRANGE("Source Line No.",ServiceLine."Line No.");`
- codeunit/Codeunit5980.txt:398 [branch] `IF WarehouseShipmentLineLocal.FINDSET THEN`
- codeunit/Codeunit5980.txt:399 [branch] `REPEAT`
- codeunit/Codeunit5980.txt:400 [branch] `IF WarehouseShipmentLineLocal."Qty. to Ship" <> 0 THEN BEGIN`
- codeunit/Codeunit5980.txt:406 [branch] `IF TempWarehouseShipmentHeader.INSERT THEN;`
- codeunit/Codeunit5980.txt:408 [branch] `UNTIL WarehouseShipmentLineLocal.NEXT = 0;`
- codeunit/Codeunit5980.txt:409 [branch] `UNTIL ServiceLine.NEXT = 0;`

### Codeunit 5980 / CollectItemTrackingInformationFromWhseShptLine
Source: codeunit/Codeunit5980.txt
- codeunit/Codeunit5980.txt:418 [data_or_transaction] `SETRANGE("Source Type",WarehouseShipmentLine."Source Type");`
- codeunit/Codeunit5980.txt:419 [data_or_transaction] `SETRANGE("Source ID",WarehouseShipmentLine."Source No.");`
- codeunit/Codeunit5980.txt:420 [data_or_transaction] `SETRANGE("Source Subtype",WarehouseShipmentLine."Source Subtype");`
- codeunit/Codeunit5980.txt:421 [data_or_transaction] `SETRANGE("Source Ref. No.",WarehouseShipmentLine."Source Line No.");`
- codeunit/Codeunit5980.txt:422 [branch] `IF NOT FINDSET THEN`
- codeunit/Codeunit5980.txt:424 [branch] `REPEAT`
- codeunit/Codeunit5980.txt:425 [data_or_transaction] `TempTrackingSpecification.TRANSFERFIELDS(TempReservationEntry,TRUE);`
- codeunit/Codeunit5980.txt:428 [branch] `UNTIL NEXT = 0;`

### Codeunit 5980 / SaveItemTrackingInformationForWhseShptLine
Source: codeunit/Codeunit5980.txt
- codeunit/Codeunit5980.txt:442 [data_or_transaction] `SETRANGE("Source Type",TempWarehouseShipmentLine."Source Type");`
- codeunit/Codeunit5980.txt:443 [data_or_transaction] `SETRANGE("Source ID",TempWarehouseShipmentLine."Source No.");`
- codeunit/Codeunit5980.txt:444 [data_or_transaction] `SETRANGE("Source Subtype",TempWarehouseShipmentLine."Source Subtype");`
- codeunit/Codeunit5980.txt:445 [data_or_transaction] `SETRANGE("Source Ref. No.",TempWarehouseShipmentLine."Source Line No.");`
- codeunit/Codeunit5980.txt:446 [branch] `IF NOT FINDSET THEN`
- codeunit/Codeunit5980.txt:448 [branch] `REPEAT`
- codeunit/Codeunit5980.txt:452 [branch] `IF EntriesExist THEN`
- codeunit/Codeunit5980.txt:455 [branch] `UNTIL NEXT = 0;`

### Codeunit 5980 / TestServLinePostingDate
Source: codeunit/Codeunit5980.txt
- codeunit/Codeunit5980.txt:465 [data_or_transaction] `SETRANGE("Document Type",ServHeaderDocType);`
- codeunit/Codeunit5980.txt:466 [data_or_transaction] `SETRANGE("Document No.",ServHeaderNo);`
- codeunit/Codeunit5980.txt:467 [data_or_transaction] `SETFILTER(Type,'<>%1',Type::" ");`
- codeunit/Codeunit5980.txt:468 [branch] `IF FINDSET THEN`
- codeunit/Codeunit5980.txt:469 [branch] `REPEAT`
- codeunit/Codeunit5980.txt:470 [branch] `IF GenJnlCheckLine.DateNotAllowed("Posting Date") THEN`
- codeunit/Codeunit5980.txt:472 [branch] `UNTIL NEXT = 0;`

## Conditional structure (static AST, not runtime reachability)
- Codeunit 90 / OnRun: IF=247, CASE=9, diagnostics=["CASE arm without ':' near line 1736"]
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
- Codeunit 5763 / OnRun: IF=0, CASE=0, diagnostics=['procedure_body_not_found']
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
- Codeunit 414 / OnRun: IF=28, CASE=0, diagnostics=[]
- Codeunit 414 / Reopen: IF=2, CASE=0, diagnostics=[]
- Codeunit 414 / PerformManualRelease: IF=8, CASE=1, diagnostics=[]
- Codeunit 414 / TestPrepayment: IF=1, CASE=0, diagnostics=[]
- Codeunit 414 / TestApprovalLimit: IF=2, CASE=0, diagnostics=[]
- Codeunit 414 / ReleaseATOs: IF=1, CASE=0, diagnostics=[]
- Codeunit 414 / ReopenATOs: IF=1, CASE=0, diagnostics=[]
- Codeunit 414 / CheckSO: IF=2, CASE=0, diagnostics=[]
- Codeunit 414 / CheckDept: IF=1, CASE=0, diagnostics=[]
- Codeunit 415 / OnRun: IF=14, CASE=0, diagnostics=[]
- Codeunit 415 / Reopen: IF=2, CASE=0, diagnostics=[]
- Codeunit 415 / PerformManualRelease: IF=7, CASE=1, diagnostics=[]
- Codeunit 415 / TestPrepayment: IF=1, CASE=0, diagnostics=[]
- Codeunit 415 / TestApprovalLimit: IF=2, CASE=0, diagnostics=[]
- Codeunit 415 / SendEmailPORelease: IF=15, CASE=0, diagnostics=[]
- Codeunit 415 / CheckDept: IF=1, CASE=0, diagnostics=[]
- Codeunit 416 / OnRun: IF=6, CASE=0, diagnostics=[]
- Codeunit 416 / Reopen: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / OnRun: IF=288, CASE=7, diagnostics=["CASE arm without ':' near line 2087"]
- Codeunit 80 / PostItemJnlLine: IF=34, CASE=0, diagnostics=[]
- Codeunit 80 / ShouldPostWhseJnlLine: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / PostItemChargePerOrder: IF=9, CASE=0, diagnostics=[]
- Codeunit 80 / PostItemChargePerShpt: IF=5, CASE=0, diagnostics=[]
- Codeunit 80 / PostItemChargePerRetRcpt: IF=5, CASE=0, diagnostics=[]
- Codeunit 80 / PostAssocItemJnlLine: IF=5, CASE=0, diagnostics=[]
- Codeunit 80 / UpdateAssocOrder: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / FillInvPostingBuffer: IF=9, CASE=0, diagnostics=[]
- Codeunit 80 / UpdInvPostingBuffer: IF=6, CASE=0, diagnostics=[]
- Codeunit 80 / InsertPrepmtAdjInvPostingBuf: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / FillPrepmtAdjInvPostingBuffer: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / DivideAmount: IF=13, CASE=0, diagnostics=[]
- Codeunit 80 / RoundAmount: IF=6, CASE=0, diagnostics=[]
- Codeunit 80 / InvoiceRounding: IF=5, CASE=0, diagnostics=[]
- Codeunit 80 / GetSalesLines: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / SumSalesLinesTemp: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / SumSalesLines2: IF=10, CASE=1, diagnostics=[]
- Codeunit 80 / GetSalesLineAdjCostLCY: IF=2, CASE=1, diagnostics=[]
- Codeunit 80 / TestDeleteHeader: IF=9, CASE=0, diagnostics=[]
- Codeunit 80 / DeleteHeader: IF=6, CASE=0, diagnostics=[]
- Codeunit 80 / UpdateBlanketOrderLine: IF=13, CASE=1, diagnostics=[]
- Codeunit 80 / CopyCommentLines: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / CheckDim: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / CheckDimComb: IF=4, CASE=0, diagnostics=[]
- Codeunit 80 / CheckDimValuePosting: IF=3, CASE=0, diagnostics=[]
- Codeunit 80 / CopyAprvlToTempApprvl: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / DeleteItemChargeAssgnt: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / UpdateItemChargeAssgnt: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / UpdateSalesOrderChargeAssgnt: IF=5, CASE=0, diagnostics=[]
- Codeunit 80 / UpdateSalesChargeAssgntLines: IF=3, CASE=0, diagnostics=[]
- Codeunit 80 / CopyAndCheckItemCharge: IF=22, CASE=0, diagnostics=[]
- Codeunit 80 / GetItemChargeLine: IF=5, CASE=0, diagnostics=[]
- Codeunit 80 / OnlyAssgntPosting: IF=4, CASE=0, diagnostics=[]
- Codeunit 80 / CalcQtyToInvoice: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / CheckWarehouse: IF=9, CASE=1, diagnostics=[]
- Codeunit 80 / CreateWhseJnlLine: IF=0, CASE=1, diagnostics=[]
- Codeunit 80 / WhseHandlingRequired: IF=4, CASE=0, diagnostics=[]
- Codeunit 80 / GetLocation: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / InsertShptEntryRelation: IF=3, CASE=0, diagnostics=[]
- Codeunit 80 / InsertReturnEntryRelation: IF=3, CASE=0, diagnostics=[]
- Codeunit 80 / CheckTrackingSpecification: IF=8, CASE=0, diagnostics=[]
- Codeunit 80 / GetTrackingQuantities: IF=4, CASE=1, diagnostics=[]
- Codeunit 80 / SaveInvoiceSpecification: IF=3, CASE=0, diagnostics=[]
- Codeunit 80 / InsertTrackingSpecification: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / InsertValueEntryRelation: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / PostItemCharge: IF=4, CASE=0, diagnostics=[]
- Codeunit 80 / SaveTempWhseSplitSpec: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / TransferReservToItemJnlLine: IF=5, CASE=0, diagnostics=[]
- Codeunit 80 / TransferReservFromPurchLine: IF=5, CASE=0, diagnostics=[]
- Codeunit 80 / CopyPurchCommentLines: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / GetItem: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / GetNextSalesline: IF=3, CASE=0, diagnostics=[]
- Codeunit 80 / CreatePrepaymentLines: IF=11, CASE=1, diagnostics=[]
- Codeunit 80 / InsertedPrepmtVATBaseToDeduct: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / DividePrepmtAmountLCY: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / UpdatePrepmtAmountInvBuf: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / AdjustPrepmtAmountLCY: IF=8, CASE=0, diagnostics=[]
- Codeunit 80 / GetQtyToInvoice: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / UpdatePrepmtSalesLineWithRounding: IF=7, CASE=0, diagnostics=[]
- Codeunit 80 / DecrementPrepmtAmtInvLCY: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / AdjustFinalInvWith100PctPrepmt: IF=3, CASE=0, diagnostics=[]
- Codeunit 80 / MergeSaleslines: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / PostJobContractLine: IF=4, CASE=0, diagnostics=[]
- Codeunit 80 / InsertICGenJnlLine: IF=5, CASE=0, diagnostics=[]
- Codeunit 80 / PostICGenJnl: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / TestGetShipmentPPmtAmtToDeduct: IF=7, CASE=0, diagnostics=[]
- Codeunit 80 / AdjustInvLineWith100PctPrepmt: IF=3, CASE=0, diagnostics=[]
- Codeunit 80 / ArchiveUnpostedOrder: IF=4, CASE=0, diagnostics=[]
- Codeunit 80 / SynchBOMSerialNo: IF=10, CASE=0, diagnostics=[]
- Codeunit 80 / GetGLSetup: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / LockTables: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / PostCustomerEntry: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / UpdateSalesHeader: IF=0, CASE=1, diagnostics=[]
- Codeunit 80 / CaptureOrRefundCreditCardPmnt: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / MAX: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / PostBalanceEntry: IF=5, CASE=1, diagnostics=[]
- Codeunit 80 / IsOnlinePayment: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / SortLines: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / ItemLedgerEntryExist: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / CheckCustBlockage: IF=3, CASE=0, diagnostics=[]
- Codeunit 80 / CheckDocumentType: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / UpdateWonOpportunities: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / UpdateQtyToBeInvoiced: IF=4, CASE=0, diagnostics=[]
- Codeunit 80 / UpdateRemainingQtyToBeInvoiced: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / IsEndLoopForShippedNotInvoiced: IF=3, CASE=0, diagnostics=[]
- Codeunit 80 / SetItemEntryRelation: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / PostATOAssocItemJnlLine: IF=3, CASE=0, diagnostics=[]
- Codeunit 80 / GetOpenLinkedATOs: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / ReopenAsmOrders: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / InitPostATO: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / PostATO: IF=3, CASE=0, diagnostics=[]
- Codeunit 80 / FinalizePostATO: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / CheckATOLink: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / DeleteATOLinks: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / HasQtyToAsm: IF=3, CASE=0, diagnostics=[]
- Codeunit 80 / GetATOItemLedgEntriesNotInvoiced: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / PostWhseShptLines: IF=4, CASE=0, diagnostics=[]
- Codeunit 80 / GetCountryCode: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / GetCountryRegionCode: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / CheckItemReservDisruption: IF=3, CASE=0, diagnostics=[]
- Codeunit 80 / InitProgressWindow: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / CheckCertificateOfSupplyStatus: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / HasSpecificTracking: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / ValidateQuantity: IF=3, CASE=0, diagnostics=[]
- Codeunit 80 / SendEmailFP: IF=8, CASE=0, diagnostics=[]
- Codeunit 80 / CopyExternalDocumentLine: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / CalcSlsChrgLineAmt: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / UpdateSlsChrgInvAmt: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / CalcSlsChrgLineAmt2: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / UpdateSlsChrgRemLineAmt: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / CalcInsentifTambahanLineAmt: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / CalcInsentifTambahanLineAmt2: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / UpdateInsentifTambahanHdr: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / PostInsentifTambahanEntry: IF=2, CASE=0, diagnostics=[]
- Codeunit 80 / PostStampDutyEntry: IF=1, CASE=0, diagnostics=[]
- Codeunit 80 / InsUpdSalesItemCustRegister: IF=9, CASE=1, diagnostics=[]
- Codeunit 80 / UpdateSalesInvoiceCreditMemo: IF=13, CASE=1, diagnostics=[]
- Codeunit 80 / CheckDeptMAS: IF=5, CASE=0, diagnostics=[]
- Codeunit 5704 / OnRun: IF=26, CASE=0, diagnostics=[]
- Codeunit 5704 / PostItemJnlLine: IF=3, CASE=0, diagnostics=[]
- Codeunit 5704 / CopyCommentLines: IF=1, CASE=0, diagnostics=[]
- Codeunit 5704 / CheckDim: IF=1, CASE=0, diagnostics=[]
- Codeunit 5704 / CheckDimComb: IF=4, CASE=0, diagnostics=[]
- Codeunit 5704 / CheckDimValuePosting: IF=4, CASE=0, diagnostics=[]
- Codeunit 5704 / AssignLineNo: IF=1, CASE=0, diagnostics=[]
- Codeunit 5704 / InsertShptEntryRelation: IF=4, CASE=0, diagnostics=[]
- Codeunit 5704 / TransferTracking: IF=2, CASE=0, diagnostics=[]
- Codeunit 5704 / CheckWarehouse: IF=4, CASE=0, diagnostics=[]
- Codeunit 5704 / GetLocation: IF=2, CASE=0, diagnostics=[]
- Codeunit 5704 / PostWhseJnlLine: IF=3, CASE=0, diagnostics=[]
- Codeunit 5704 / GetShippingAdvice: IF=1, CASE=0, diagnostics=[]
- Codeunit 5704 / CheckItemInInventory: IF=1, CASE=0, diagnostics=[]
- Codeunit 5704 / CheckItemInInventoryAndWarehouse: IF=1, CASE=0, diagnostics=[]
- Codeunit 5980 / PostWithLines: IF=11, CASE=0, diagnostics=[]
- Codeunit 5980 / Initialize: IF=1, CASE=0, diagnostics=[]
- Codeunit 5980 / CheckAndSetPostingConstants: IF=2, CASE=0, diagnostics=[]
- Codeunit 5980 / TestMandatoryFields: IF=4, CASE=0, diagnostics=[]
- Codeunit 5980 / TestDeleteHeader: IF=6, CASE=0, diagnostics=[]
- Codeunit 5980 / LockTables: IF=2, CASE=0, diagnostics=[]
- Codeunit 5980 / DeleteHeader: IF=3, CASE=0, diagnostics=[]
- Codeunit 5980 / CollectWhseShipmentInformation: IF=3, CASE=0, diagnostics=[]
- Codeunit 5980 / CollectItemTrackingInformationFromWhseShptLine: IF=1, CASE=0, diagnostics=[]
- Codeunit 5980 / SaveItemTrackingInformationForWhseShptLine: IF=2, CASE=0, diagnostics=[]
- Codeunit 5980 / TestServLinePostingDate: IF=1, CASE=0, diagnostics=[]

## Guarded ledger/record effects (static provenance, not execution)
- Codeunit 90:263 -> Codeunit 90.CopyAndCheckItemCharge -> Table 39.TESTFIELD [guards: (if_true: Invoice)] (target source line 4477, static_callee_source_effect_not_execution)
- Codeunit 90:263 -> Codeunit 90.CopyAndCheckItemCharge -> Table 39.TESTFIELD [guards: (if_true: Invoice)] (target source line 4485, static_callee_source_effect_not_execution)
- Codeunit 90:1144 -> Codeunit 90.PostItemChargePerRetShpt -> Table 6651.TESTFIELD [guards: (case_arm: PurchLine.Type = PurchLine.Type::"Charge (Item)") AND (if_true: Invoice OR ItemChargeAssgntOnly) AND (case_arm: TempItemChargeAssgntPurch."Applies-to Doc. Type" = TempItemChargeAssgntPurch."Applies-to Doc. Type"::"Return Shipment")] (target source line 2694, static_callee_source_effect_not_execution)
- Codeunit 90:1149 -> Codeunit 90.PostItemChargePerSalesShpt -> Table 111.TESTFIELD [guards: (case_arm: PurchLine.Type = PurchLine.Type::"Charge (Item)") AND (if_true: Invoice OR ItemChargeAssgntOnly) AND (case_arm: TempItemChargeAssgntPurch."Applies-to Doc. Type" = TempItemChargeAssgntPurch."Applies-to Doc. Type"::"Sales Shipment")] (target source line 2894, static_callee_source_effect_not_execution)
- Codeunit 90:1154 -> Codeunit 90.PostItemChargePerRetRcpt -> Table 6661.TESTFIELD [guards: (case_arm: PurchLine.Type = PurchLine.Type::"Charge (Item)") AND (if_true: Invoice OR ItemChargeAssgntOnly) AND (case_arm: TempItemChargeAssgntPurch."Applies-to Doc. Type" = TempItemChargeAssgntPurch."Applies-to Doc. Type"::"Return Receipt")] (target source line 2957, static_callee_source_effect_not_execution)
- Codeunit 90:4648 -> Codeunit 90.CopyAndCheckItemCharge -> Table 39.TESTFIELD [guards: (if_true: QtyLeftToAssign)] (target source line 4477, static_callee_source_effect_not_execution)
- Codeunit 90:4648 -> Codeunit 90.CopyAndCheckItemCharge -> Table 39.TESTFIELD [guards: (if_true: QtyLeftToAssign)] (target source line 4485, static_callee_source_effect_not_execution)
- Codeunit 5763:189 -> Codeunit 414 -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 141, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:235 -> Codeunit 415 -> Table 39.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 60, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:305 -> Codeunit 416 -> Table 5902.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 33, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (target source line 926, static_callee_source_effect_not_execution)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (target source line 931, static_callee_source_effect_not_execution)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (target source line 938, static_callee_source_effect_not_execution)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (target source line 940, static_callee_source_effect_not_execution)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 900.MODIFY [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (target source line 955, static_callee_source_effect_not_execution)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (target source line 974, static_callee_source_effect_not_execution)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (target source line 976, static_callee_source_effect_not_execution)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (target source line 977, static_callee_source_effect_not_execution)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Purchase Line")] (target source line 1001, static_callee_source_effect_not_execution)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Purchase Line")] (target source line 1003, static_callee_source_effect_not_execution)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Purchase Line")] (target source line 1010, static_callee_source_effect_not_execution)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Purchase Line")] (target source line 1012, static_callee_source_effect_not_execution)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Purchase Line")] (target source line 1035, static_callee_source_effect_not_execution)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Purchase Line")] (target source line 1037, static_callee_source_effect_not_execution)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Purchase Line")] (target source line 1038, static_callee_source_effect_not_execution)
- Codeunit 5763:328 -> Codeunit 5763.HandleTransferLine -> Table 5741.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Transfer Line")] (target source line 1061, static_callee_source_effect_not_execution)
- Codeunit 5763:328 -> Codeunit 5763.HandleTransferLine -> Table 5741.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Transfer Line")] (target source line 1076, static_callee_source_effect_not_execution)
- Codeunit 5763:328 -> Codeunit 5763.HandleTransferLine -> Table 5741.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Transfer Line")] (target source line 1077, static_callee_source_effect_not_execution)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Service Line")] (target source line 1101, static_callee_source_effect_not_execution)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Service Line")] (target source line 1104, static_callee_source_effect_not_execution)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Service Line")] (target source line 1105, static_callee_source_effect_not_execution)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Service Line")] (target source line 1126, static_callee_source_effect_not_execution)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Service Line")] (target source line 1127, static_callee_source_effect_not_execution)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Service Line")] (target source line 1128, static_callee_source_effect_not_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 38.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 417, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 38.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 421, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 413.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 467, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 413.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 469, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 17.VALIDATE [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 543, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 17.VALIDATE [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 544, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 6660.INSERT [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 756, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 923, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 924, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 925, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 933, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 937, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 938, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 939, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 942, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 946, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 947, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 948, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 977, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 978, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 5611.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 980, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 5600.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 982, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 984, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 985, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 986, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 987, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 988, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1023, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1025, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1026, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1027, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1028, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1038, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1092, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1093, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1094, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1095, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1096, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1097, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1098, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1099, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1188, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1189, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1190, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1191, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1192, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1193, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1194, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1195, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 3071, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 3131, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 4166, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 4167, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 4168, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 4587, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 4594, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:385 -> Codeunit 80 -> Table 900.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 6702, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 38.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 417, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 38.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 421, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 413.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 467, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 413.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 469, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 17.VALIDATE [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 543, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 17.VALIDATE [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 544, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 6660.INSERT [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 756, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 923, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 924, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 925, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 933, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 937, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 938, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 939, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 942, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 946, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 947, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 948, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 977, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 978, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 5611.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 980, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 5600.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 982, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 984, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 985, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 986, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 987, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 988, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1023, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1025, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1026, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1027, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1028, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1038, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1092, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1093, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1094, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1095, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1096, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1097, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1098, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1099, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1188, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1189, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1190, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1191, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1192, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1193, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1194, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1195, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 3071, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 3131, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 4166, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 4167, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 4168, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 4587, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 37.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 4594, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:390 -> Codeunit 80 -> Table 900.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 6702, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 106, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 109, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 36.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 395, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 36.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 399, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 413.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 453, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 413.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 455, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 124.INSERT [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 709, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 751, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 759, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 761, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 762, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 769, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 770, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 771, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 5600.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 774, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 5600.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 777, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 780, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 781, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 782, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 5611.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 783, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 786, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 5611.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 787, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 5603.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 791, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 794, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 795, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 796, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 797, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 798, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 799, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 800, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 801, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 802, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 803, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 804, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 809, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 813, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 814, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 815, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 818, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 822, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 823, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 824, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 865, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 866, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 867, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 868, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 871, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 926, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 927, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 928, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 929, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 930, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 931, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 932, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 933, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 934, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1017, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1018, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1019, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1020, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1021, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1022, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1023, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1024, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1025, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 15.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1075, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 7317.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1207, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 7321.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 1221, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 2694, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 2894, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 2957, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 4032, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 4033, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 4034, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 4477, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:420 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 4485, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 106, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 109, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 36.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 395, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 36.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 399, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 413.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 453, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 413.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 455, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 124.INSERT [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 709, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 751, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 759, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 761, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 762, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 769, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 770, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 771, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 5600.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 774, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 5600.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 777, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 780, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 781, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 782, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 5611.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 783, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 786, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 5611.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 787, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 5603.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 791, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 794, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 795, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 796, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 797, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 798, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 799, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 800, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 801, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 802, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 803, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 804, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 809, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 813, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 814, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 815, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 818, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 822, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 823, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 824, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 865, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 866, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 867, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 868, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 871, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 926, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 927, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 928, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 929, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 930, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 931, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 932, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 933, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 934, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1017, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1018, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1019, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1020, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1021, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1022, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1023, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1024, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 121.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1025, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 15.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1075, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 7317.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1207, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 7321.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 1221, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 6651.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 2694, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 111.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 2894, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 6661.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 2957, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 4032, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 4033, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 4034, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 4477, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:425 -> Codeunit 90 -> Table 39.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 4485, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:449 -> Codeunit 5704 -> Table 313.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Transfer Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 95, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:449 -> Codeunit 5704 -> Table 27.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Transfer Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 228, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:449 -> Codeunit 5704 -> Table 7321.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Transfer Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 278, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:449 -> Codeunit 5704 -> Table 5741.VALIDATE [guards: (case_arm: "Source Type" = DATABASE::"Transfer Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 329, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:454 -> Codeunit 5704 -> Table 313.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Transfer Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 95, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:454 -> Codeunit 5704 -> Table 27.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Transfer Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 228, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:454 -> Codeunit 5704 -> Table 7321.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Transfer Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 278, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:454 -> Codeunit 5704 -> Table 5741.VALIDATE [guards: (case_arm: "Source Type" = DATABASE::"Transfer Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 329, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:472 -> Codeunit 5980 -> Table 5900.VALIDATE [guards: (case_arm: "Source Type" = DATABASE::"Service Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 85, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:472 -> Codeunit 5980 -> Table 5900.VALIDATE [guards: (case_arm: "Source Type" = DATABASE::"Service Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (target source line 88, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:477 -> Codeunit 5980 -> Table 5900.VALIDATE [guards: (case_arm: "Source Type" = DATABASE::"Service Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 85, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 5763:477 -> Codeunit 5980 -> Table 5900.VALIDATE [guards: (case_arm: "Source Type" = DATABASE::"Service Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (target source line 88, static_target_object_inventory_not_entrypoint_or_execution)
- Codeunit 80:213 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD [guards: (if_true: Invoice)] (target source line 4587, static_callee_source_effect_not_execution)
- Codeunit 80:213 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD [guards: (if_true: Invoice)] (target source line 4594, static_callee_source_effect_not_execution)
- Codeunit 80:4770 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD [guards: (if_true: QtyLeftToAssign)] (target source line 4587, static_callee_source_effect_not_execution)
- Codeunit 80:4770 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD [guards: (if_true: QtyLeftToAssign)] (target source line 4594, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 38.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 417, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 38.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 421, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 413.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 467, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 413.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 469, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 17.VALIDATE [guards: no_enclosing_branch_identified] (target source line 543, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 17.VALIDATE [guards: no_enclosing_branch_identified] (target source line 544, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6660.INSERT [guards: no_enclosing_branch_identified] (target source line 756, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 923, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 924, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 925, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 933, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 937, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 938, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 939, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 942, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 946, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 947, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 948, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 977, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 978, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 5611.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 980, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 5600.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 982, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 984, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 985, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 986, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 987, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 988, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1023, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1025, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1026, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1027, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1028, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1038, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1092, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1093, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1094, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1095, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1096, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1097, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1098, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1099, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 111.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1188, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 111.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1189, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 111.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1190, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 111.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1191, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 111.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1192, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 111.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1193, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 111.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1194, static_callee_source_effect_not_execution)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 111.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1195, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 38.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 417, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 38.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 421, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 413.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 467, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 413.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 469, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 17.VALIDATE [guards: no_enclosing_branch_identified] (target source line 543, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 17.VALIDATE [guards: no_enclosing_branch_identified] (target source line 544, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6660.INSERT [guards: no_enclosing_branch_identified] (target source line 756, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 923, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 924, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 925, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 933, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 937, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 938, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 939, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 942, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 946, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 947, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 948, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 977, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 978, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 5611.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 980, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 5600.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 982, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 984, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 985, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 986, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 987, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 988, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1023, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1025, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1026, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1027, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1028, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1038, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1092, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1093, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1094, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1095, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1096, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1097, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1098, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1099, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 111.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1188, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 111.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1189, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 111.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1190, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 111.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1191, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 111.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1192, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 111.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1193, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 111.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1194, static_callee_source_effect_not_execution)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 111.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1195, static_callee_source_effect_not_execution)
- Codeunit 5980:26 -> Codeunit 5980.PostWithLines -> Table 5900.VALIDATE [guards: no_enclosing_branch_identified] (target source line 85, static_callee_source_effect_not_execution)
- Codeunit 5980:26 -> Codeunit 5980.PostWithLines -> Table 5900.VALIDATE [guards: no_enclosing_branch_identified] (target source line 88, static_callee_source_effect_not_execution)

## Callsite path conditions (static branch containment only)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines [(if_true: Invoice)] (static containment, satisfiability unknown)
- Codeunit 90:263 -> Codeunit 90.CopyAndCheckItemCharge [(if_true: Invoice)] (static containment, satisfiability unknown)
- Codeunit 90:281 -> Codeunit 90.CheckTrackingSpecification [(if_true: Receive) AND (if_true: Receive)] (static containment, satisfiability unknown)
- Codeunit 90:283 -> Codeunit 90.CheckWarehouse [(if_true: Receive) AND (if_true: Receive AND NOT (WhseReceive OR WhseShip OR InvtPickPutaway))] (static containment, satisfiability unknown)
- Codeunit 90:298 -> Codeunit 90.CheckTrackingSpecification [(if_true: Ship) AND (if_true: Ship)] (static containment, satisfiability unknown)
- Codeunit 90:300 -> Codeunit 90.CheckWarehouse [(if_true: Ship) AND (if_true: Ship AND NOT (WhseShip OR WhseReceive OR InvtPickPutaway))] (static containment, satisfiability unknown)
- Codeunit 90:397 -> "Release Sales Document" [(if_true: NOT ItemChargeAssgntOnly) AND (if_true: PurchLine.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 90:425 -> Codeunit 70 [(if_true: PurchSetup."Calc. Inv. Discount" AND
                 (Status <> Status::Open) AND
                 NOT ItemChargeAssgntOnly)] (static containment, satisfiability unknown)
- Codeunit 90:438 -> "Release Purchase Document" [(if_true: (Status = Status::Open) OR (Status = Status::"Pending Prepayment"))] (static containment, satisfiability unknown)
- Codeunit 90:556 -> Codeunit 90.CheckGudangWMS [(if_true: Receive) AND (if_true: ("Document Type" = "Document Type"::Order) OR
                   (("Document Type" = "Document Type"::Invoice) AND PurchSetup."Receipt on Invoice"))] (static containment, satisfiability unknown)
- Codeunit 90:570 -> Codeunit 90.CopyCommentLines [(if_true: Receive) AND (if_true: ("Document Type" = "Document Type"::Order) OR
                   (("Document Type" = "Document Type"::Invoice) AND PurchSetup."Receipt on Invoice")) AND (if_true: PurchSetup."Copy Comments Order to Receipt")] (static containment, satisfiability unknown)
- Codeunit 90:608 -> Codeunit 90.CopyCommentLines [(if_true: Ship) AND (if_true: ("Document Type" = "Document Type"::"Return Order") OR
                   (("Document Type" = "Document Type"::"Credit Memo") AND PurchSetup."Return Shipment on Credit Memo")) AND (if_true: PurchSetup."Copy Cmts Ret.Ord. to Ret.Shpt")] (static containment, satisfiability unknown)
- Codeunit 90:664 -> Codeunit 90.CopyCommentLines [(if_true: Invoice) AND (if_true: "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND (if_true: PurchSetup."Copy Comments Order to Invoice")] (static containment, satisfiability unknown)
- Codeunit 90:714 -> Codeunit 90.CopyCommentLines [(if_true: Invoice) AND (if_false: "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND (if_true: PurchSetup."Copy Cmts Ret.Ord. to Cr. Memo")] (static containment, satisfiability unknown)
- Codeunit 90:869 -> Codeunit 90.DivideAmount [(if_true: PurchLine.Quantity <> 0)] (static containment, satisfiability unknown)
- Codeunit 90:877 -> Codeunit 90.ReverseAmount [(if_true: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])] (static containment, satisfiability unknown)
- Codeunit 90:878 -> Codeunit 90.ReverseAmount [(if_true: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])] (static containment, satisfiability unknown)
- Codeunit 90:966 -> Codeunit 90.PostItemJnlLine [(if_true: NOT PurchLine."Prepayment Line") AND (if_true: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND (if_true: ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Return Qty. to Ship")) AND (if_true: PurchLine.Type = PurchLine.Type::Item)] (static containment, satisfiability unknown)
- Codeunit 90:1016 -> Codeunit 90.UpdateRemainingQtyToBeInvoiced [(if_false: NOT PurchLine."Prepayment Line") AND (if_true: ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive"))] (static containment, satisfiability unknown)
- Codeunit 90:1027 -> Codeunit 90.UpdateQtyToBeInvoiced [(if_false: NOT PurchLine."Prepayment Line") AND (if_true: ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive"))] (static containment, satisfiability unknown)
- Codeunit 90:1039 -> Codeunit 90.UpdateInvoicedQtyOnPurchRcptLine [(if_false: NOT PurchLine."Prepayment Line") AND (if_true: ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive"))] (static containment, satisfiability unknown)
- Codeunit 90:1041 -> Codeunit 90.PostItemJnlLine [(if_false: NOT PurchLine."Prepayment Line") AND (if_true: ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive")) AND (if_true: PurchLine.Type = PurchLine.Type::Item)] (static containment, satisfiability unknown)
- Codeunit 90:1068 -> Codeunit 90.SaveInvoiceSpecification [(if_true: TrackingSpecificationExists)] (static containment, satisfiability unknown)
- Codeunit 90:1077 -> Codeunit 90.CreateJobPurchLine [(case_arm: PurchLine.Type = PurchLine.Type::"G/L Account") AND (if_true: (PurchLine."No." <> '') AND NOT PurchLine."System-Created Entry") AND (if_true: (PurchLine."Job No." <> '') AND (PurchLine."Qty. to Invoice" <> 0))] (static containment, satisfiability unknown)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine [(case_arm: PurchLine.Type = PurchLine.Type::"G/L Account") AND (if_true: (PurchLine."No." <> '') AND NOT PurchLine."System-Created Entry") AND (if_true: (PurchLine."IC Partner Code" <> '') AND Invoice)] (static containment, satisfiability unknown)
- Codeunit 90:1087 -> Codeunit 90.PostItemJnlLine [(case_arm: PurchLine.Type = PurchLine.Type::Item) AND (if_true: RemQtyToBeInvoiced <> 0)] (static containment, satisfiability unknown)
- Codeunit 90:1095 -> Codeunit 90.PostItemJnlLine [(case_arm: PurchLine.Type = PurchLine.Type::Item) AND (if_true: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND (if_true: ABS(PurchLine."Return Qty. to Ship") > ABS(RemQtyToBeInvoiced))] (static containment, satisfiability unknown)
- Codeunit 90:1103 -> Codeunit 90.PostItemJnlLine [(case_arm: PurchLine.Type = PurchLine.Type::Item) AND (if_false: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND (if_true: ABS(PurchLine."Qty. to Receive") > ABS(RemQtyToBeInvoiced))] (static containment, satisfiability unknown)
- Codeunit 90:1116 -> Codeunit 90.PostAssocItemJnlLine [(case_arm: PurchLine.Type = PurchLine.Type::Item) AND (if_false: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND (if_true: (PurchLine."Qty. to Receive" <> 0) AND
                             (PurchLine."Sales Order Line No." <> 0))] (static containment, satisfiability unknown)
- Codeunit 90:1127 -> Codeunit 90.FindTempItemChargeAssgntPurch [ambiguous branch association]
- Codeunit 90:1134 -> Codeunit 90.PostItemChargePerRcpt [(case_arm: PurchLine.Type = PurchLine.Type::"Charge (Item)") AND (if_true: Invoice OR ItemChargeAssgntOnly) AND (case_arm: TempItemChargeAssgntPurch."Applies-to Doc. Type" = TempItemChargeAssgntPurch."Applies-to Doc. Type"::Receipt)] (static containment, satisfiability unknown)
- Codeunit 90:1139 -> Codeunit 90.PostItemChargePerTransfer [(case_arm: PurchLine.Type = PurchLine.Type::"Charge (Item)") AND (if_true: Invoice OR ItemChargeAssgntOnly) AND (case_arm: TempItemChargeAssgntPurch."Applies-to Doc. Type" = TempItemChargeAssgntPurch."Applies-to Doc. Type"::"Transfer Receipt")] (static containment, satisfiability unknown)
- Codeunit 90:1144 -> Codeunit 90.PostItemChargePerRetShpt [(case_arm: PurchLine.Type = PurchLine.Type::"Charge (Item)") AND (if_true: Invoice OR ItemChargeAssgntOnly) AND (case_arm: TempItemChargeAssgntPurch."Applies-to Doc. Type" = TempItemChargeAssgntPurch."Applies-to Doc. Type"::"Return Shipment")] (static containment, satisfiability unknown)
- Codeunit 90:1149 -> Codeunit 90.PostItemChargePerSalesShpt [(case_arm: PurchLine.Type = PurchLine.Type::"Charge (Item)") AND (if_true: Invoice OR ItemChargeAssgntOnly) AND (case_arm: TempItemChargeAssgntPurch."Applies-to Doc. Type" = TempItemChargeAssgntPurch."Applies-to Doc. Type"::"Sales Shipment")] (static containment, satisfiability unknown)
- Codeunit 90:1154 -> Codeunit 90.PostItemChargePerRetRcpt [(case_arm: PurchLine.Type = PurchLine.Type::"Charge (Item)") AND (if_true: Invoice OR ItemChargeAssgntOnly) AND (case_arm: TempItemChargeAssgntPurch."Applies-to Doc. Type" = TempItemChargeAssgntPurch."Applies-to Doc. Type"::"Return Receipt")] (static containment, satisfiability unknown)
- Codeunit 90:1161 -> Codeunit 90.CheckItemCharge [(case_arm: PurchLine.Type = PurchLine.Type::"Charge (Item)") AND (if_true: Invoice OR ItemChargeAssgntOnly) AND (case_arm: TempItemChargeAssgntPurch."Applies-to Doc. Type" = TempItemChargeAssgntPurch."Applies-to Doc. Type"::Order,
                              TempItemChargeAssgntPurch."Applies-to Doc. Type"::Invoice,
                              TempItemChargeAssgntPurch."Applies-to Doc. Type"::"Return Order",
       )] (static containment, satisfiability unknown)
- Codeunit 90:1168 -> Codeunit 90.AdjustPrepmtAmountLCY [(if_true: (PurchLine.Type >= PurchLine.Type::"G/L Account") AND (PurchLine."Qty. to Invoice" <> 0))] (static containment, satisfiability unknown)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer [(if_true: (PurchLine.Type >= PurchLine.Type::"G/L Account") AND (PurchLine."Qty. to Invoice" <> 0))] (static containment, satisfiability unknown)
- Codeunit 90:1171 -> Codeunit 90.InsertPrepmtAdjInvPostingBuf [(if_true: (PurchLine.Type >= PurchLine.Type::"G/L Account") AND (PurchLine."Qty. to Invoice" <> 0))] (static containment, satisfiability unknown)
- Codeunit 90:1208 -> Codeunit 90.SaveTempWhseSplitSpec [(if_true: (PurchRcptHeader."No." <> '') AND (PurchLine."Receipt No." = '') AND
                     NOT RoundingLineInserted AND NOT TempPurchLine."Prepayment Line") AND (if_true: (PurchLine.Type = PurchLine.Type::Item) AND (TempPurchLine."Qty. to Receive" <> 0)) AND (if_true: WhseReceive)] (static containment, satisfiability unknown)
- Codeunit 90:1222 -> Codeunit 90.SaveTempWhseSplitSpec [(if_true: (PurchRcptHeader."No." <> '') AND (PurchLine."Receipt No." = '') AND
                     NOT RoundingLineInserted AND NOT TempPurchLine."Prepayment Line") AND (if_true: (PurchLine.Type = PurchLine.Type::Item) AND (TempPurchLine."Qty. to Receive" <> 0)) AND (if_true: WhseShip)] (static containment, satisfiability unknown)
- Codeunit 90:1228 -> Codeunit 90.InsertRcptEntryRelation [(if_true: (PurchRcptHeader."No." <> '') AND (PurchLine."Receipt No." = '') AND
                     NOT RoundingLineInserted AND NOT TempPurchLine."Prepayment Line") AND (if_true: (PurchLine.Type = PurchLine.Type::Item) AND (TempPurchLine."Qty. to Receive" <> 0))] (static containment, satisfiability unknown)
- Codeunit 90:2315 -> Codeunit 90.CalcBaseQty [(if_true: "Prod. Order No." <> '')] (static containment, satisfiability unknown)
- Codeunit 90:2316 -> Codeunit 90.CalcBaseQty [(if_true: "Prod. Order No." <> '')] (static containment, satisfiability unknown)
- Codeunit 90:2350 -> Codeunit 90.GetLocation [(if_true: ("Location Code" <> '') AND
           (Type = Type::Item) AND
           (ItemJnlLine.Quantity <> 0) AND
           NOT ItemJnlLine.Subcontracting)] (static containment, satisfiability unknown)
- Codeunit 90:2355 -> Codeunit 90.CreateWhseJnlLine [(if_true: ("Location Code" <> '') AND
           (Type = Type::Item) AND
           (ItemJnlLine.Quantity <> 0) AND
           NOT ItemJnlLine.Subcontracting) AND (if_true: (("Document Type" IN ["Document Type"::Invoice,"Document Type"::"Credit Memo"]) AND
              Location."Directed Put-away and Pick") OR
             (Location."Bin Mandatory" AND NOT (WhseReceive OR WhseShip OR InvtPickPutaway OR "Drop Shipment")))] (static containment, satisfiability unknown)
- Codeunit 90:2390 -> Codeunit 90.PostItemJrnlLineJobConsumption [(if_true: "Job No." <> '') AND (if_true: PostJobConsumptionBeforePurch)] (static containment, satisfiability unknown)
- Codeunit 90:2427 -> Codeunit 90.PostItemJrnlLineJobConsumption [(if_true: "Job No." <> '') AND (if_true: NOT PostJobConsumptionBeforePurch)] (static containment, satisfiability unknown)
- Codeunit 90:2440 -> Codeunit 90.CreatePositiveEntry [(if_true: PostWhseJnlLine) AND (if_true: TempWhseJnlLine2.FIND('-'))] (static containment, satisfiability unknown)
- Codeunit 90:2442 -> Codeunit 90.RevertWarehouseEntry [(if_true: PostWhseJnlLine)] (static containment, satisfiability unknown)
- Codeunit 90:2458 -> Codeunit 90.GetItemChargeLine [(if_true: (Type = Type::Item) AND PurchHeader.Invoice)] (static containment, satisfiability unknown)
- Codeunit 90:2464 -> Codeunit 90.PostItemChargePerOrder [(if_true: (Type = Type::Item) AND PurchHeader.Invoice) AND (if_true: (ItemChargePurchLine."Qty. to Invoice" <> 0) OR
                 (ABS(ItemChargePurchLine."Qty. Assigned") < ABS(ItemChargePurchLine."Quantity Invoiced")))] (static containment, satisfiability unknown)
- Codeunit 90:2496 -> Codeunit 90.CalcQtyToInvoice [(if_true: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])] (static containment, satisfiability unknown)
- Codeunit 90:2499 -> Codeunit 90.CalcQtyToInvoice [(if_false: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])] (static containment, satisfiability unknown)
- Codeunit 90:2657 -> Codeunit 90.PostItemCharge [(if_true: DistributeCharge) AND (if_true: TempItemLedgEntry.FINDSET) AND (if_true: Factor < 1)] (static containment, satisfiability unknown)
- Codeunit 90:2664 -> Codeunit 90.PostItemCharge [(if_true: DistributeCharge) AND (if_true: TempItemLedgEntry.FINDSET) AND (if_false: Factor < 1)] (static containment, satisfiability unknown)
- Codeunit 90:2671 -> Codeunit 90.PostItemCharge [(if_false: DistributeCharge)] (static containment, satisfiability unknown)
- Codeunit 90:2722 -> Codeunit 90.PostItemCharge [(if_true: DistributeCharge) AND (if_true: TempItemLedgEntry.FINDSET) AND (if_true: Factor < 1)] (static containment, satisfiability unknown)
- Codeunit 90:2729 -> Codeunit 90.PostItemCharge [(if_true: DistributeCharge) AND (if_true: TempItemLedgEntry.FINDSET) AND (if_false: Factor < 1)] (static containment, satisfiability unknown)
- Codeunit 90:2736 -> Codeunit 90.PostItemCharge [(if_false: DistributeCharge)] (static containment, satisfiability unknown)
- Codeunit 90:2772 -> Codeunit 90.PostItemChargePerITTransfer [(if_true: TransRcptLine."Item Rcpt. Entry No." = 0)] (static containment, satisfiability unknown)
- Codeunit 90:2826 -> Codeunit 90.PostItemJnlLine [(if_false: TransRcptLine."Item Rcpt. Entry No." = 0)] (static containment, satisfiability unknown)
- Codeunit 90:2860 -> Codeunit 90.PostItemCharge [(if_true: TempItemLedgEntry.FINDSET) AND (if_true: Factor < 1)] (static containment, satisfiability unknown)
- Codeunit 90:2867 -> Codeunit 90.PostItemCharge [(if_true: TempItemLedgEntry.FINDSET) AND (if_false: Factor < 1)] (static containment, satisfiability unknown)
- Codeunit 90:2919 -> Codeunit 90.PostItemCharge [(if_true: DistributeCharge) AND (if_true: TempItemLedgEntry.FINDSET) AND (if_true: Factor < 1)] (static containment, satisfiability unknown)
- Codeunit 90:2926 -> Codeunit 90.PostItemCharge [(if_true: DistributeCharge) AND (if_true: TempItemLedgEntry.FINDSET) AND (if_false: Factor < 1)] (static containment, satisfiability unknown)
- Codeunit 90:2933 -> Codeunit 90.PostItemCharge [(if_false: DistributeCharge)] (static containment, satisfiability unknown)
- Codeunit 90:2981 -> Codeunit 90.PostItemCharge [(if_true: DistributeCharge) AND (if_true: TempItemLedgEntry.FINDSET) AND (if_true: Factor < 1)] (static containment, satisfiability unknown)
- Codeunit 90:2988 -> Codeunit 90.PostItemCharge [(if_true: DistributeCharge) AND (if_true: TempItemLedgEntry.FINDSET) AND (if_false: Factor < 1)] (static containment, satisfiability unknown)
- Codeunit 90:2995 -> Codeunit 90.PostItemCharge [(if_false: DistributeCharge)] (static containment, satisfiability unknown)
- Codeunit 90:3065 -> Codeunit 90.TransferReservToItemJnlLine [(if_true: SalesOrderLine."Job Contract Entry No." = 0)] (static containment, satisfiability unknown)
- Codeunit 90:3414 -> Codeunit 90.FillPrepmtAdjInvPostingBuffer [(if_true: ("Prepayment %" = 100) AND ("Prepmt. VAT Amount Inv. (LCY)" <> 0))] (static containment, satisfiability unknown)
- Codeunit 90:3582 -> Codeunit 90.Increment [(if_true: "Units per Parcel" > 0)] (static containment, satisfiability unknown)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines [(if_true: QtyType = QtyType::Invoicing)] (static containment, satisfiability unknown)
- Codeunit 90:3766 -> Codeunit 90.MergePurchLines [(if_true: QtyType = QtyType::Invoicing)] (static containment, satisfiability unknown)
- Codeunit 90:3767 -> Codeunit 90.SumPurchLines2 [(if_true: QtyType = QtyType::Invoicing)] (static containment, satisfiability unknown)
- Codeunit 90:3769 -> Codeunit 90.SumPurchLines2 [(if_false: QtyType = QtyType::Invoicing)] (static containment, satisfiability unknown)
- Codeunit 90:3838 -> Codeunit 90.RoundAmount [(if_true: PurchLineQty <> 0)] (static containment, satisfiability unknown)
- Codeunit 90:3848 -> Codeunit 90.MAX [(if_false: RoundingLineInserted)] (static containment, satisfiability unknown)
- Codeunit 90:3851 -> Codeunit 90.InvoiceRounding [(if_false: RoundingLineInserted) AND (if_true: LastLineRetrieved AND PurchSetup."Invoice Rounding")] (static containment, satisfiability unknown)
- Codeunit 90:4152 -> Codeunit 90.FindVendorLedgerEntry [(case_arm: GenJnlLineDocType = GenJnlLine."Document Type"::Invoice)] (static containment, satisfiability unknown)
- Codeunit 90:4158 -> Codeunit 90.FindVendorLedgerEntry [(case_arm: GenJnlLineDocType = GenJnlLine."Document Type"::"Credit Memo")] (static containment, satisfiability unknown)
- Codeunit 90:4207 -> Codeunit 90.CheckDimComb [(if_true: PurchLine2.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 90:4345 -> Codeunit 90.UpdatePurchChargeAssgntLines [(if_true: ((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::Order) AND
                  (PurchOrderInvLine2."Receipt No." = "Receipt No.")) OR
                 ((PurchOrderLine."Document Type" = PurchOrderLine."Document Type"::"Return Order") AND
                  (PurchOrderInvLine2."Return)] (static containment, satisfiability unknown)
- Codeunit 90:4408 -> Codeunit 90.InsertAssocOrderCharge [(if_false: ItemChargeAssgntPurch.FINDFIRST)] (static containment, satisfiability unknown)
- Codeunit 90:4557 -> Codeunit 90.ItemLedgerEntryExist [(if_true: PurchLine2."Qty. to Invoice" <> 0) AND (if_false: TempItemChargeAssgntPurch.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 90:4648 -> Codeunit 90.CopyAndCheckItemCharge [(if_true: QtyLeftToAssign)] (static containment, satisfiability unknown)
- Codeunit 90:4695 -> Codeunit 90.GetLocation [(if_true: PurchLine2.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 90:4797 -> Codeunit 90.GetLocation [(if_true: (PurchLine.Type = PurchLine.Type::Item) AND
         (NOT PurchLine."Drop Shipment"))] (static containment, satisfiability unknown)
- Codeunit 90:4932 -> Codeunit 90.GetTrackingQuantities [(if_true: PurchLineToCheck.FINDSET) AND (if_true: Item."Item Tracking Code" <> '') AND (if_true: CheckPurchLine)] (static containment, satisfiability unknown)
- Codeunit 90:4939 -> Codeunit 90.GetTrackingQuantities [(if_true: PurchLineToCheck.FINDSET) AND (if_true: CheckPurchLine)] (static containment, satisfiability unknown)
- Codeunit 90:5297 -> Codeunit 90.TestGetRcptPPmtAmtToDeduct [(if_true: NOT PrePmtTestRun)] (static containment, satisfiability unknown)
- Codeunit 90:5320 -> Codeunit 90.InsertedPrepmtVATBaseToDeduct [(if_true: "Prepmt Amt to Deduct" <> 0) AND (if_true: TempLineFound)] (static containment, satisfiability unknown)
- Codeunit 90:5343 -> Codeunit 90.InsertedPrepmtVATBaseToDeduct [(if_true: "Prepmt Amt to Deduct" <> 0) AND (if_false: TempLineFound)] (static containment, satisfiability unknown)
- Codeunit 90:5398 -> Codeunit 90.GetQtyToInvoice [(if_true: "Document Type" = "Document Type"::Order)] (static containment, satisfiability unknown)
- Codeunit 90:5400 -> Codeunit 90.GetLineDataFromOrder [(if_false: "Document Type" = "Document Type"::Order)] (static containment, satisfiability unknown)
- Codeunit 90:5446 -> Codeunit 90.CalcRoundedAmount [(if_true: FINDSET(TRUE))] (static containment, satisfiability unknown)
- Codeunit 90:5478 -> Codeunit 90.GetPurchOrderLine [(if_true: PrepmtPurchLine."Prepayment Line") AND (if_true: FINDSET(TRUE)) AND (if_true: "Document Type" = "Document Type"::Invoice)] (static containment, satisfiability unknown)
- Codeunit 90:5482 -> Codeunit 90.CalcPrepmtAmtToDeduct [(if_true: PrepmtPurchLine."Prepayment Line") AND (if_true: FINDSET(TRUE)) AND (if_true: PurchLine."Qty. to Invoice" <> "Qty. to Invoice")] (static containment, satisfiability unknown)
- Codeunit 90:5488 -> Codeunit 90.CalcRoundedAmount [(if_true: PrepmtPurchLine."Prepayment Line") AND (if_true: FINDSET(TRUE))] (static containment, satisfiability unknown)
- Codeunit 90:5490 -> Codeunit 90.CalcPrepmtRoundingAmounts [(if_true: PrepmtPurchLine."Prepayment Line") AND (if_true: FINDSET(TRUE)) AND (if_true: ("Prepayment %" <> 100) OR IsFinalInvoice)] (static containment, satisfiability unknown)
- Codeunit 90:5612 -> Codeunit 90.Increment [(if_true: (PricesInclVATRoundingAmount[1] = 0) AND (PricesInclVATRoundingAmount[2] = 0) OR
           ("Currency Code" <> '') AND FinalInvoice)] (static containment, satisfiability unknown)
- Codeunit 90:5932 -> Codeunit 90.GetNextItemLedgEntryNo [(if_true: "Quantity Received" <> 0)] (static containment, satisfiability unknown)
- Codeunit 90:6175 -> Codeunit 90.GetCountryRegionCode [(if_true: SalesLine."Shipment No." <> '')] (static containment, satisfiability unknown)
- Codeunit 90:6229 -> Codeunit 90.InsertTempSKU [(if_true: (Item."Reserved Qty. on Inventory" > 0) AND
           (AvailableQty < "Return Qty. to Ship (Base)") AND
           (Item."Reserved Qty. on Inventory" > ABS("Reserved Qty. (Base)")))] (static containment, satisfiability unknown)
- Codeunit 5763:86 -> Codeunit 5763.CheckItemTrkgPicked [(if_true: Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete))] (static containment, satisfiability unknown)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine [(case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (static containment, satisfiability unknown)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine [(case_arm: WhseShptLine2."Source Type" = DATABASE::"Purchase Line")] (static containment, satisfiability unknown)
- Codeunit 5763:328 -> Codeunit 5763.HandleTransferLine [(case_arm: WhseShptLine2."Source Type" = DATABASE::"Transfer Line")] (static containment, satisfiability unknown)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine [(case_arm: WhseShptLine2."Source Type" = DATABASE::"Service Line")] (static containment, satisfiability unknown)
- Codeunit 5763:385 -> Codeunit 80 [(case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (static containment, satisfiability unknown)
- Codeunit 5763:390 -> Codeunit 80 [(case_arm: "Source Type" = DATABASE::"Sales Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (static containment, satisfiability unknown)
- Codeunit 5763:399 -> Codeunit 5763.PrintReport [ambiguous branch association]
- Codeunit 5763:403 -> Codeunit 5763.PrintReport [(case_arm: "Source Type" = DATABASE::"Sales Line") AND (if_true: Print) AND (if_true: "Source Document" = "Source Document"::"Sales Order") AND (if_true: Invoice)] (static containment, satisfiability unknown)
- Codeunit 5763:420 -> Codeunit 90 [(case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (static containment, satisfiability unknown)
- Codeunit 5763:425 -> Codeunit 90 [(case_arm: "Source Type" = DATABASE::"Purchase Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (static containment, satisfiability unknown)
- Codeunit 5763:434 -> Codeunit 5763.PrintReport [ambiguous branch association]
- Codeunit 5763:438 -> Codeunit 5763.PrintReport [(case_arm: "Source Type" = DATABASE::"Purchase Line") AND (if_true: Print) AND (if_true: "Source Document" = "Source Document"::"Purchase Return Order") AND (if_true: Invoice)] (static containment, satisfiability unknown)
- Codeunit 5763:449 -> Codeunit 5704 [(case_arm: "Source Type" = DATABASE::"Transfer Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (static containment, satisfiability unknown)
- Codeunit 5763:454 -> Codeunit 5704 [(case_arm: "Source Type" = DATABASE::"Transfer Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (static containment, satisfiability unknown)
- Codeunit 5763:472 -> Codeunit 5980 [(case_arm: "Source Type" = DATABASE::"Service Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Posting errors are not processed")] (static containment, satisfiability unknown)
- Codeunit 5763:477 -> Codeunit 5980 [(case_arm: "Source Type" = DATABASE::"Service Line") AND (case_arm: WhseSetup."Shipment Posting Policy" = WhseSetup."Shipment Posting Policy"::"Stop and show the first posting error")] (static containment, satisfiability unknown)
- Codeunit 5763:485 -> Codeunit 5763.PrintReport [ambiguous branch association]
- Codeunit 5763:489 -> Codeunit 5763.PrintReport [(case_arm: "Source Type" = DATABASE::"Service Line") AND (if_true: Print) AND (if_true: "Source Document" = "Source Document"::"Service Order") AND (if_true: Invoice)] (static containment, satisfiability unknown)
- Codeunit 5763:729 -> Codeunit 5763.CreateWhseJnlLine [(if_true: Location."Bin Mandatory")] (static containment, satisfiability unknown)
- Codeunit 70:150 -> Codeunit 70.VendInvDiscRecExists [ambiguous branch association]
- Codeunit 414:35 -> Codeunit 414.CheckDept [(if_true: "Document Type" IN ["Document Type"::Order])] (static containment, satisfiability unknown)
- Codeunit 414:153 -> "Sales-Calc. Discount" [(if_true: SalesSetup."Calc. Inv. Discount")] (static containment, satisfiability unknown)
- Codeunit 414:160 -> Codeunit 414.TestPrepayment [ambiguous branch association]
- Codeunit 414:215 -> Codeunit 414.ReopenATOs [(if_true: "Document Type" <> "Document Type"::Order)] (static containment, satisfiability unknown)
- Codeunit 414:265 -> "Release Sales Document" [(if_true: ApprovalManagement.CheckApprSalesDocument(SalesHeader)) AND (case_arm: Status = Status::Released,Status::"Pending Prepayment")] (static containment, satisfiability unknown)
- Codeunit 414:280 -> Codeunit 414.TestApprovalLimit [(if_true: ApprovalManagement.CheckApprSalesDocument(SalesHeader)) AND (case_arm: Status = Status::Open) AND (if_true: ApprovalEntry.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 414:283 -> "Release Sales Document" [(if_true: ApprovalManagement.CheckApprSalesDocument(SalesHeader)) AND (case_arm: Status = Status::Open) AND (if_true: ApprovalEntry.FINDSET) AND (if_true: ApprovedOnly AND TestApprovalLimit(SalesHeader))] (static containment, satisfiability unknown)
- Codeunit 414:294 -> Codeunit 414.CheckSO [(if_false: ApprovalManagement.CheckApprSalesDocument(SalesHeader)) AND (if_true: Status<>Status::Released)] (static containment, satisfiability unknown)
- Codeunit 414:295 -> "Release Sales Document" [(if_false: ApprovalManagement.CheckApprSalesDocument(SalesHeader))] (static containment, satisfiability unknown)
- Codeunit 414:359 -> "Release Assembly Document" [(if_true: SalesLine.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 415:33 -> Codeunit 415.CheckDept [(if_true: "Document Type" IN ["Document Type"::Order])] (static containment, satisfiability unknown)
- Codeunit 415:72 -> "Purch.-Calc.Discount" [(if_true: PurchSetup."Calc. Inv. Discount")] (static containment, satisfiability unknown)
- Codeunit 415:87 -> Codeunit 415.TestPrepayment [ambiguous branch association]
- Codeunit 415:266 -> "Release Purchase Document" [(if_true: ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) AND (case_arm: Status = Status::Released,Status::"Pending Prepayment")] (static containment, satisfiability unknown)
- Codeunit 415:281 -> Codeunit 415.TestApprovalLimit [(if_true: ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) AND (case_arm: Status = Status::Open) AND (if_true: ApprovalEntry.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 415:282 -> "Release Purchase Document" [(if_true: ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) AND (case_arm: Status = Status::Open) AND (if_true: ApprovalEntry.FINDSET) AND (if_true: ApprovedOnly AND TestApprovalLimit(PurchHeader))] (static containment, satisfiability unknown)
- Codeunit 415:290 -> "Release Purchase Document" [(if_false: ApprovalManagement.CheckApprPurchaseDocument(PurchHeader))] (static containment, satisfiability unknown)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines [(if_true: Invoice)] (static containment, satisfiability unknown)
- Codeunit 80:171 -> Codeunit 80.CheckCustBlockage [(if_true: "Bill-to Customer No." <> "Sell-to Customer No.")] (static containment, satisfiability unknown)
- Codeunit 80:213 -> Codeunit 80.CopyAndCheckItemCharge [(if_true: Invoice)] (static containment, satisfiability unknown)
- Codeunit 80:232 -> Codeunit 80.InitPostATO [(if_true: Ship) AND (if_true: SalesLine.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 80:242 -> Codeunit 80.ValidateQuantity [(if_true: Ship) AND (if_true: Ship)] (static containment, satisfiability unknown)
- Codeunit 80:253 -> Codeunit 80.CheckTrackingSpecification [(if_true: Ship) AND (if_true: Ship)] (static containment, satisfiability unknown)
- Codeunit 80:255 -> Codeunit 80.CheckWarehouse [(if_true: Ship) AND (if_true: Ship AND NOT (WhseShip OR WhseReceive OR InvtPickPutaway))] (static containment, satisfiability unknown)
- Codeunit 80:270 -> Codeunit 80.CheckTrackingSpecification [(if_true: Receive) AND (if_true: Receive)] (static containment, satisfiability unknown)
- Codeunit 80:272 -> Codeunit 80.CheckWarehouse [(if_true: Receive) AND (if_true: Receive AND NOT (WhseReceive OR WhseShip OR InvtPickPutaway))] (static containment, satisfiability unknown)
- Codeunit 80:398 -> Codeunit 80.SendEmailFP [(if_true: ("Tax Invoice No. Series" <> '') AND ("Tax Invoice No." <> '') AND ("Document Type" = "Document Type"::Order))] (static containment, satisfiability unknown)
- Codeunit 80:419 -> "Release Purchase Document" [(if_true: NOT ItemChargeAssgntOnly) AND (if_true: NOT SalesLine.ISEMPTY) AND (if_true: Ship)] (static containment, satisfiability unknown)
- Codeunit 80:454 -> Codeunit 60 [(if_true: SalesSetup."Calc. Inv. Discount" AND
                 (Status <> Status::Open) AND
                 NOT ItemChargeAssgntOnly)] (static containment, satisfiability unknown)
- Codeunit 80:668 -> Codeunit 80.CopyExternalDocumentLine [(if_true: Ship) AND (if_true: ("Document Type" = "Document Type"::Order) OR
                   (("Document Type" = "Document Type"::Invoice) AND SalesSetup."Shipment on Invoice")) AND (if_true: WhseShip)] (static containment, satisfiability unknown)
- Codeunit 80:670 -> Codeunit 80.CopyExternalDocumentLine [(if_true: Ship) AND (if_true: ("Document Type" = "Document Type"::Order) OR
                   (("Document Type" = "Document Type"::Invoice) AND SalesSetup."Shipment on Invoice")) AND (if_false: WhseShip)] (static containment, satisfiability unknown)
- Codeunit 80:702 -> Codeunit 80.CopyCommentLines [(if_true: Ship) AND (if_true: ("Document Type" = "Document Type"::Order) OR
                   (("Document Type" = "Document Type"::Invoice) AND SalesSetup."Shipment on Invoice")) AND (if_true: SalesSetup."Copy Comments Order to Shpt.") AND (if_false: WhseShip)] (static containment, satisfiability unknown)
- Codeunit 80:763 -> Codeunit 80.CopyCommentLines [(if_true: Receive) AND (if_true: ("Document Type" = "Document Type"::"Return Order") OR
                   (("Document Type" = "Document Type"::"Credit Memo") AND SalesSetup."Return Receipt on Credit Memo")) AND (if_true: SalesSetup."Copy Cmts Ret.Ord. to Ret.Rcpt")] (static containment, satisfiability unknown)
- Codeunit 80:834 -> Codeunit 80.UpdateWonOpportunities [(if_true: Invoice) AND (if_true: "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice])] (static containment, satisfiability unknown)
- Codeunit 80:841 -> Codeunit 80.CopyCommentLines [(if_true: Invoice) AND (if_true: "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND (if_true: SalesSetup."Copy Comments Order to Invoice")] (static containment, satisfiability unknown)
- Codeunit 80:878 -> Codeunit 80.CopyCommentLines [(if_true: Invoice) AND (if_false: "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND (if_true: SalesSetup."Copy Cmts Ret.Ord. to Cr. Memo")] (static containment, satisfiability unknown)
- Codeunit 80:955 -> Codeunit 80.PostATO [(if_true: Ship)] (static containment, satisfiability unknown)
- Codeunit 80:972 -> Codeunit 80.PostJobContractLine [(if_true: (SalesLine.Type = SalesLine.Type::Item) OR
                     (SalesLine.Type = SalesLine.Type::"G/L Account") OR
                     (SalesLine.Type = SalesLine.Type::" ")) AND (if_true: SalesLine."Job Contract Entry No." > 0)] (static containment, satisfiability unknown)
- Codeunit 80:1014 -> Codeunit 80.GetItem [(if_true: (SalesLine.Type = SalesLine.Type::Item) AND (SalesLine."No." <> ''))] (static containment, satisfiability unknown)
- Codeunit 80:1033 -> Codeunit 80.DivideAmount [(if_false: SalesLine.Quantity = 0)] (static containment, satisfiability unknown)
- Codeunit 80:1050 -> Codeunit 80.ReverseAmount [(if_true: NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))] (static containment, satisfiability unknown)
- Codeunit 80:1051 -> Codeunit 80.ReverseAmount [(if_true: NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))] (static containment, satisfiability unknown)
- Codeunit 80:1131 -> Codeunit 80.PostItemJnlLine [(if_true: NOT SalesLine."Prepayment Line") AND (if_true: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND (if_true: ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Return Qty. to Receive")) AND (if_true: SalesLine.Type = SalesLine.Type::Item)] (static containment, satisfiability unknown)
- Codeunit 80:1175 -> Codeunit 80.GetATOItemLedgEntriesNotInvoiced [(if_false: NOT SalesLine."Prepayment Line") AND (if_true: ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Qty. to Ship")) AND (if_true: NOT TrackingSpecificationExists)] (static containment, satisfiability unknown)
- Codeunit 80:1181 -> Codeunit 80.SetItemEntryRelation [(if_false: NOT SalesLine."Prepayment Line") AND (if_true: ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Qty. to Ship")) AND (if_true: SalesShptLine.FINDFIRST)] (static containment, satisfiability unknown)
- Codeunit 80:1186 -> Codeunit 80.UpdateRemainingQtyToBeInvoiced [(if_false: NOT SalesLine."Prepayment Line") AND (if_true: ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Qty. to Ship")) AND (if_true: SalesShptLine.FINDFIRST)] (static containment, satisfiability unknown)
- Codeunit 80:1199 -> Codeunit 80.UpdateQtyToBeInvoiced [(if_false: NOT SalesLine."Prepayment Line") AND (if_true: ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Qty. to Ship")) AND (if_true: SalesShptLine.FINDFIRST)] (static containment, satisfiability unknown)
- Codeunit 80:1212 -> Codeunit 80.UpdateInvoicedQtyOnShipmentLine [(if_false: NOT SalesLine."Prepayment Line") AND (if_true: ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Qty. to Ship")) AND (if_true: SalesShptLine.FINDFIRST)] (static containment, satisfiability unknown)
- Codeunit 80:1214 -> Codeunit 80.PostItemJnlLine [(if_false: NOT SalesLine."Prepayment Line") AND (if_true: ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Qty. to Ship")) AND (if_true: SalesShptLine.FINDFIRST) AND (if_true: SalesLine.Type = SalesLine.Type::Item)] (static containment, satisfiability unknown)
- Codeunit 80:1221 -> Codeunit 80.IsEndLoopForShippedNotInvoiced [(if_false: NOT SalesLine."Prepayment Line") AND (if_true: ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Qty. to Ship")) AND (if_true: SalesShptLine.FINDFIRST)] (static containment, satisfiability unknown)
- Codeunit 80:2835 -> Codeunit 80.ShouldPostWhseJnlLine [ambiguous branch association]
- Codeunit 80:2836 -> Codeunit 80.CreateWhseJnlLine [ambiguous branch association]
- Codeunit 80:2845 -> Codeunit 80.TransferReservToItemJnlLine [(if_true: NOT JobContractLine) AND (if_true: QtyToBeShippedBase <> 0) AND (if_false: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])] (static containment, satisfiability unknown)
- Codeunit 80:2893 -> Codeunit 80.GetItemChargeLine [(if_true: NOT JobContractLine) AND (if_true: (Type = Type::Item) AND SalesHeader.Invoice)] (static containment, satisfiability unknown)
- Codeunit 80:2899 -> Codeunit 80.PostItemChargePerOrder [(if_true: NOT JobContractLine) AND (if_true: (Type = Type::Item) AND SalesHeader.Invoice) AND (if_true: (ItemChargeSalesLine."Qty. to Invoice" <> 0) OR
                   (ABS(ItemChargeSalesLine."Qty. Assigned") < ABS(ItemChargeSalesLine."Quantity Invoiced")))] (static containment, satisfiability unknown)
- Codeunit 80:2945 -> Codeunit 80.CalcQtyToInvoice [(if_true: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])] (static containment, satisfiability unknown)
- Codeunit 80:2948 -> Codeunit 80.CalcQtyToInvoice [(if_false: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])] (static containment, satisfiability unknown)
- Codeunit 80:3096 -> Codeunit 80.PostItemCharge [(if_true: DistributeCharge) AND (if_true: Factor < 1)] (static containment, satisfiability unknown)
- Codeunit 80:3103 -> Codeunit 80.PostItemCharge [(if_true: DistributeCharge) AND (if_false: Factor < 1)] (static containment, satisfiability unknown)
- Codeunit 80:3108 -> Codeunit 80.PostItemCharge [(if_false: DistributeCharge)] (static containment, satisfiability unknown)
- Codeunit 80:3156 -> Codeunit 80.PostItemCharge [(if_true: DistributeCharge) AND (if_true: Factor < 1)] (static containment, satisfiability unknown)
- Codeunit 80:3163 -> Codeunit 80.PostItemCharge [(if_true: DistributeCharge) AND (if_false: Factor < 1)] (static containment, satisfiability unknown)
- Codeunit 80:3168 -> Codeunit 80.PostItemCharge [(if_false: DistributeCharge)] (static containment, satisfiability unknown)
- Codeunit 80:3243 -> Codeunit 80.TransferReservFromPurchLine [(if_true: PurchOrderLine."Job No." = '')] (static containment, satisfiability unknown)
- Codeunit 80:3360 -> Codeunit 80.UpdInvPostingBuffer [(if_true: SalesSetup."Discount Posting" IN
         [SalesSetup."Discount Posting"::"Invoice Discounts",SalesSetup."Discount Posting"::"All Discounts"]) AND (if_true: (InvPostingBuffer[1].Amount <> 0) OR
           (InvPostingBuffer[1]."Amount (ACY)" <> 0))] (static containment, satisfiability unknown)
- Codeunit 80:3386 -> Codeunit 80.UpdInvPostingBuffer [(if_true: SalesSetup."Discount Posting" IN
         [SalesSetup."Discount Posting"::"Line Discounts",SalesSetup."Discount Posting"::"All Discounts"]) AND (if_true: (InvPostingBuffer[1].Amount <> 0) OR
           (InvPostingBuffer[1]."Amount (ACY)" <> 0))] (static containment, satisfiability unknown)
- Codeunit 80:3493 -> Codeunit 80.FillPrepmtAdjInvPostingBuffer [(if_true: ("Prepayment %" = 100) AND ("Prepmt. VAT Amount Inv. (LCY)" <> 0))] (static containment, satisfiability unknown)
- Codeunit 80:3659 -> Codeunit 80.Increment [(if_true: "Units per Parcel" > 0)] (static containment, satisfiability unknown)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines [(if_true: QtyType = QtyType::Invoicing)] (static containment, satisfiability unknown)
- Codeunit 80:3846 -> Codeunit 80.MergeSaleslines [(if_true: QtyType = QtyType::Invoicing)] (static containment, satisfiability unknown)
- Codeunit 80:3847 -> Codeunit 80.SumSalesLines2 [(if_true: QtyType = QtyType::Invoicing)] (static containment, satisfiability unknown)
- Codeunit 80:3849 -> Codeunit 80.SumSalesLines2 [(if_false: QtyType = QtyType::Invoicing)] (static containment, satisfiability unknown)
- Codeunit 80:3934 -> Codeunit 80.RoundAmount [(if_true: SalesLineQty <> 0)] (static containment, satisfiability unknown)
- Codeunit 80:3940 -> Codeunit 80.GetSalesLineAdjCostLCY [(if_true: SalesLineQty <> 0) AND (if_true: (QtyType IN [QtyType::General,QtyType::Invoicing]) AND
                 NOT InsertSalesLine AND CalcAdCostLCY)] (static containment, satisfiability unknown)
- Codeunit 80:3952 -> Codeunit 80.MAX [(if_false: RoundingLineInserted)] (static containment, satisfiability unknown)
- Codeunit 80:3955 -> Codeunit 80.InvoiceRounding [(if_false: RoundingLineInserted) AND (if_true: LastLineRetrieved AND SalesSetup."Invoice Rounding")] (static containment, satisfiability unknown)
- Codeunit 80:4316 -> Codeunit 80.CheckDimComb [(if_true: SalesLine2.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 80:4454 -> Codeunit 80.UpdateSalesChargeAssgntLines [(if_true: ((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) AND
                  (SalesOrderInvLine2."Shipment No." = "Shipment No.")) OR
                 ((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::"Return Order") AND
                  (SalesOrderInvLine2."Retu)] (static containment, satisfiability unknown)
- Codeunit 80:4517 -> Codeunit 80.InsertAssocOrderCharge [(if_false: ItemChargeAssgntSales.FINDFIRST)] (static containment, satisfiability unknown)
- Codeunit 80:4664 -> Codeunit 80.ItemLedgerEntryExist [(if_true: SalesLine2."Qty. to Invoice" <> 0) AND (if_false: TempItemChargeAssgntSales.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 80:4770 -> Codeunit 80.CopyAndCheckItemCharge [(if_true: QtyLeftToAssign)] (static containment, satisfiability unknown)
- Codeunit 80:4807 -> Codeunit 80.GetLocation [(if_true: SalesLine2.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 80:4909 -> Codeunit 80.GetLocation [(if_true: (SalesLine.Type = SalesLine.Type::Item) AND
         (NOT SalesLine."Drop Shipment"))] (static containment, satisfiability unknown)
- Codeunit 80:5030 -> Codeunit 80.GetItem [(if_true: SalesLineToCheck.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 80:5043 -> Codeunit 80.GetTrackingQuantities [(if_true: SalesLineToCheck.FINDSET) AND (if_true: Item."Item Tracking Code" <> '') AND (if_true: CheckSalesLine)] (static containment, satisfiability unknown)
- Codeunit 80:5050 -> Codeunit 80.GetTrackingQuantities [(if_true: SalesLineToCheck.FINDSET) AND (if_true: CheckSalesLine)] (static containment, satisfiability unknown)
- Codeunit 80:5251 -> Codeunit 80.HasSpecificTracking [(if_true: NOT SalesOrderLine."Drop Shipment")] (static containment, satisfiability unknown)
- Codeunit 80:5251 -> Codeunit 80.HasInvtPickLine [(if_true: NOT SalesOrderLine."Drop Shipment")] (static containment, satisfiability unknown)
- Codeunit 80:5458 -> Codeunit 80.TestGetShipmentPPmtAmtToDeduct [(if_true: NOT PrePmtTestRun)] (static containment, satisfiability unknown)
- Codeunit 80:5479 -> Codeunit 80.InsertedPrepmtVATBaseToDeduct [(if_true: "Prepmt Amt to Deduct" <> 0) AND (if_true: TempLineFound)] (static containment, satisfiability unknown)
- Codeunit 80:5503 -> Codeunit 80.InsertedPrepmtVATBaseToDeduct [(if_true: "Prepmt Amt to Deduct" <> 0) AND (if_false: TempLineFound)] (static containment, satisfiability unknown)
- Codeunit 80:5555 -> Codeunit 80.GetQtyToInvoice [(if_true: "Document Type" = "Document Type"::Order)] (static containment, satisfiability unknown)
- Codeunit 80:5557 -> Codeunit 80.GetLineDataFromOrder [(if_false: "Document Type" = "Document Type"::Order)] (static containment, satisfiability unknown)
- Codeunit 80:5603 -> Codeunit 80.CalcRoundedAmount [(if_true: FINDSET(TRUE))] (static containment, satisfiability unknown)
- Codeunit 80:5635 -> Codeunit 80.GetSalesOrderLine [(if_true: PrepmtSalesLine."Prepayment Line") AND (if_true: FINDSET(TRUE)) AND (if_true: "Document Type" = "Document Type"::Invoice)] (static containment, satisfiability unknown)
- Codeunit 80:5639 -> Codeunit 80.CalcPrepmtAmtToDeduct [(if_true: PrepmtSalesLine."Prepayment Line") AND (if_true: FINDSET(TRUE)) AND (if_true: SalesLine."Qty. to Invoice" <> "Qty. to Invoice")] (static containment, satisfiability unknown)
- Codeunit 80:5645 -> Codeunit 80.CalcRoundedAmount [(if_true: PrepmtSalesLine."Prepayment Line") AND (if_true: FINDSET(TRUE))] (static containment, satisfiability unknown)
- Codeunit 80:5647 -> Codeunit 80.CalcPrepmtRoundingAmounts [(if_true: PrepmtSalesLine."Prepayment Line") AND (if_true: FINDSET(TRUE)) AND (if_true: ("Prepayment %" <> 100) OR IsFinalInvoice)] (static containment, satisfiability unknown)
- Codeunit 80:5769 -> Codeunit 80.Increment [(if_true: (PricesInclVATRoundingAmount[1] = 0) AND (PricesInclVATRoundingAmount[2] = 0) OR
           ("Currency Code" <> '') AND FinalInvoice)] (static containment, satisfiability unknown)
- Codeunit 80:6253 -> Codeunit 80.FindCustLedgEntry [(case_arm: GenJnlLineDocType = GenJnlLine."Document Type"::Invoice)] (static containment, satisfiability unknown)
- Codeunit 80:6259 -> Codeunit 80.FindCustLedgEntry [(case_arm: GenJnlLineDocType = GenJnlLine."Document Type"::"Credit Memo")] (static containment, satisfiability unknown)
- Codeunit 80:6436 -> Codeunit 80.CheckDocumentType [ambiguous branch association]
- Codeunit 80:6560 -> Codeunit 80.PostItemJnlLine [(if_true: SalesLine."Document Type" = SalesLine."Document Type"::Order) AND (if_true: ABS(RemQtyToBeInvoiced) >= ABS("Assembled Quantity"))] (static containment, satisfiability unknown)
- Codeunit 80:6570 -> Codeunit 80.PostItemJnlLine [(if_true: SalesLine."Document Type" = SalesLine."Document Type"::Order) AND (if_false: ABS(RemQtyToBeInvoiced) >= ABS("Assembled Quantity")) AND (if_true: RemQtyToBeInvoiced <> 0)] (static containment, satisfiability unknown)
- Codeunit 80:6579 -> Codeunit 80.PostItemJnlLine [(if_true: SalesLine."Document Type" = SalesLine."Document Type"::Order) AND (if_false: ABS(RemQtyToBeInvoiced) >= ABS("Assembled Quantity"))] (static containment, satisfiability unknown)
- Codeunit 80:6635 -> Codeunit 80.HasQtyToAsm [(if_true: SalesLine.AsmToOrderExists(AsmHeader))] (static containment, satisfiability unknown)
- Codeunit 80:6659 -> Codeunit 80.HasQtyToAsm [(if_true: SalesLine.AsmToOrderExists(AsmHeader))] (static containment, satisfiability unknown)
- Codeunit 80:6811 -> Codeunit 80.GetCountryRegionCode [(if_true: SalesLine."Shipment No." <> '')] (static containment, satisfiability unknown)
- Codeunit 80:6902 -> Codeunit 80.InsertTempSKU [(if_true: (Item."Reserved Qty. on Inventory" > 0) AND
           (AvailableQty < "Qty. to Ship (Base)") AND
           (Item."Reserved Qty. on Inventory" > "Reserved Qty. (Base)"))] (static containment, satisfiability unknown)
- Codeunit 80:7667 -> Codeunit 80.InsUpdSalesItemCustRegister [(case_arm: PType = PType::Invoice) AND (if_true: LSalesInvHeader.GET(PDocNo)) AND (if_true: LSalesInvHeader."VAT Bus. Posting Group" = 'TD') AND (if_true: LValEntry.FIND('-'))] (static containment, satisfiability unknown)
- Codeunit 80:7686 -> Codeunit 80.InsUpdSalesItemCustRegister [(case_arm: PType = PType::Invoice) AND (if_true: LSalesInvHeader.GET(PDocNo)) AND (if_true: LCurrRate = 1)] (static containment, satisfiability unknown)
- Codeunit 80:7695 -> Codeunit 80.InsUpdSalesItemCustRegister [(case_arm: PType = PType::Invoice) AND (if_true: LSalesInvHeader.GET(PDocNo)) AND (if_false: LCurrRate = 1)] (static containment, satisfiability unknown)
- Codeunit 80:7728 -> Codeunit 80.InsUpdSalesItemCustRegister [(if_true: LCurrRate = 1)] (static containment, satisfiability unknown)
- Codeunit 80:7737 -> Codeunit 80.InsUpdSalesItemCustRegister [(if_false: LCurrRate = 1)] (static containment, satisfiability unknown)
- Codeunit 80:7756 -> Codeunit 80.InsUpdSalesItemCustRegister [(if_true: LValEntry.FIND('-'))] (static containment, satisfiability unknown)
- Codeunit 5704:32 -> "Release Transfer Document" [(if_true: Status = Status::Open)] (static containment, satisfiability unknown)
- Codeunit 5704:203 -> Codeunit 5704.CopyCommentLines [(if_true: InvtSetup."Copy Comments Order to Shpt.")] (static containment, satisfiability unknown)
- Codeunit 5704:268 -> Codeunit 5704.PostItemJnlLine [(if_true: TransLine."Qty. to Ship" > 0)] (static containment, satisfiability unknown)
- Codeunit 5704:269 -> Codeunit 5704.InsertShptEntryRelation [(if_true: TransLine."Qty. to Ship" > 0)] (static containment, satisfiability unknown)
- Codeunit 5704:283 -> Codeunit 5704.PostWhseJnlLine [(if_true: TransLine."Qty. to Ship" > 0) AND (if_true: WhsePosting)] (static containment, satisfiability unknown)
- Codeunit 5704:302 -> Codeunit 5704.AssignLineNo [(if_true: TransLine.FIND('-'))] (static containment, satisfiability unknown)
- Codeunit 5704:327 -> Codeunit 5704.TransferTracking [(if_true: TransLine.FIND('-'))] (static containment, satisfiability unknown)
- Codeunit 5704:519 -> Codeunit 5704.CheckDimComb [(if_true: TransLine.FINDFIRST)] (static containment, satisfiability unknown)
- Codeunit 5704:520 -> Codeunit 5704.CheckDimValuePosting [(if_true: TransLine.FINDFIRST)] (static containment, satisfiability unknown)
- Codeunit 5704:693 -> Codeunit 7301 [ambiguous branch association]
- Codeunit 5704:744 -> Codeunit 5704.CheckWarehouse [(if_true: NeedCheckWarehouse)] (static containment, satisfiability unknown)
- Codeunit 5980:147 -> Codeunit 5980.CollectItemTrackingInformationFromWhseShptLine [(if_true: WhseShip) AND (if_true: TempWarehouseShipmentLine.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 5980:234 -> Codeunit 5980.TestServLinePostingDate [(if_true: PassedServiceLine.ISEMPTY)] (static containment, satisfiability unknown)

## Cross-object OnRun entrypoint source (static, not transitive reachability)
- Codeunit 90:425 -> Codeunit 70 [OnRun: source_procedure_found]
- Codeunit 5763:189 -> Codeunit 414 [OnRun: source_procedure_found]
  - Table 37.TESTFIELD @141 (OnRun source only; not execution)
- Codeunit 5763:235 -> Codeunit 415 [OnRun: source_procedure_found]
  - Table 39.TESTFIELD @60 (OnRun source only; not execution)
- Codeunit 5763:305 -> Codeunit 416 [OnRun: source_procedure_found]
  - Table 5902.TESTFIELD @33 (OnRun source only; not execution)
- Codeunit 5763:385 -> Codeunit 80 [OnRun: source_procedure_found]
  - Table 38.TESTFIELD @417 (OnRun source only; not execution)
  - Table 38.TESTFIELD @421 (OnRun source only; not execution)
  - Table 413.TESTFIELD @467 (OnRun source only; not execution)
  - Table 413.TESTFIELD @469 (OnRun source only; not execution)
  - Table 17.VALIDATE @543 (OnRun source only; not execution)
  - Table 17.VALIDATE @544 (OnRun source only; not execution)
  - Table 6660.INSERT @756 (OnRun source only; not execution)
  - Table 37.TESTFIELD @923 (OnRun source only; not execution)
  - Table 37.TESTFIELD @924 (OnRun source only; not execution)
  - Table 37.TESTFIELD @925 (OnRun source only; not execution)
  - Table 37.TESTFIELD @933 (OnRun source only; not execution)
  - Table 37.TESTFIELD @937 (OnRun source only; not execution)
  - Table 37.TESTFIELD @938 (OnRun source only; not execution)
  - Table 37.TESTFIELD @939 (OnRun source only; not execution)
  - Table 37.TESTFIELD @942 (OnRun source only; not execution)
  - Table 37.TESTFIELD @946 (OnRun source only; not execution)
  - Table 37.TESTFIELD @947 (OnRun source only; not execution)
  - Table 37.TESTFIELD @948 (OnRun source only; not execution)
  - Table 37.TESTFIELD @977 (OnRun source only; not execution)
  - Table 37.TESTFIELD @978 (OnRun source only; not execution)
  - Table 5611.TESTFIELD @980 (OnRun source only; not execution)
  - Table 5600.TESTFIELD @982 (OnRun source only; not execution)
  - Table 37.TESTFIELD @984 (OnRun source only; not execution)
  - Table 37.TESTFIELD @985 (OnRun source only; not execution)
  - Table 37.TESTFIELD @986 (OnRun source only; not execution)
  - Table 37.TESTFIELD @987 (OnRun source only; not execution)
  - Table 37.TESTFIELD @988 (OnRun source only; not execution)
  - Table 37.TESTFIELD @1023 (OnRun source only; not execution)
  - Table 37.TESTFIELD @1025 (OnRun source only; not execution)
  - Table 37.TESTFIELD @1026 (OnRun source only; not execution)
  - Table 37.TESTFIELD @1027 (OnRun source only; not execution)
  - Table 37.TESTFIELD @1028 (OnRun source only; not execution)
  - Table 37.TESTFIELD @1038 (OnRun source only; not execution)
  - Table 6661.TESTFIELD @1092 (OnRun source only; not execution)
  - Table 6661.TESTFIELD @1093 (OnRun source only; not execution)
  - Table 6661.TESTFIELD @1094 (OnRun source only; not execution)
  - Table 6661.TESTFIELD @1095 (OnRun source only; not execution)
  - Table 6661.TESTFIELD @1096 (OnRun source only; not execution)
  - Table 6661.TESTFIELD @1097 (OnRun source only; not execution)
  - Table 6661.TESTFIELD @1098 (OnRun source only; not execution)
  - Table 6661.TESTFIELD @1099 (OnRun source only; not execution)
  - Table 111.TESTFIELD @1188 (OnRun source only; not execution)
  - Table 111.TESTFIELD @1189 (OnRun source only; not execution)
  - Table 111.TESTFIELD @1190 (OnRun source only; not execution)
  - Table 111.TESTFIELD @1191 (OnRun source only; not execution)
  - Table 111.TESTFIELD @1192 (OnRun source only; not execution)
  - Table 111.TESTFIELD @1193 (OnRun source only; not execution)
  - Table 111.TESTFIELD @1194 (OnRun source only; not execution)
  - Table 111.TESTFIELD @1195 (OnRun source only; not execution)
- Codeunit 5763:390 -> Codeunit 80 [OnRun: source_procedure_found]
  - Table 38.TESTFIELD @417 (OnRun source only; not execution)
  - Table 38.TESTFIELD @421 (OnRun source only; not execution)
  - Table 413.TESTFIELD @467 (OnRun source only; not execution)
  - Table 413.TESTFIELD @469 (OnRun source only; not execution)
  - Table 17.VALIDATE @543 (OnRun source only; not execution)
  - Table 17.VALIDATE @544 (OnRun source only; not execution)
  - Table 6660.INSERT @756 (OnRun source only; not execution)
  - Table 37.TESTFIELD @923 (OnRun source only; not execution)
  - Table 37.TESTFIELD @924 (OnRun source only; not execution)
  - Table 37.TESTFIELD @925 (OnRun source only; not execution)
  - Table 37.TESTFIELD @933 (OnRun source only; not execution)
  - Table 37.TESTFIELD @937 (OnRun source only; not execution)
  - Table 37.TESTFIELD @938 (OnRun source only; not execution)
  - Table 37.TESTFIELD @939 (OnRun source only; not execution)
  - Table 37.TESTFIELD @942 (OnRun source only; not execution)
  - Table 37.TESTFIELD @946 (OnRun source only; not execution)
  - Table 37.TESTFIELD @947 (OnRun source only; not execution)
  - Table 37.TESTFIELD @948 (OnRun source only; not execution)
  - Table 37.TESTFIELD @977 (OnRun source only; not execution)
  - Table 37.TESTFIELD @978 (OnRun source only; not execution)
  - Table 5611.TESTFIELD @980 (OnRun source only; not execution)
  - Table 5600.TESTFIELD @982 (OnRun source only; not execution)
  - Table 37.TESTFIELD @984 (OnRun source only; not execution)
  - Table 37.TESTFIELD @985 (OnRun source only; not execution)
  - Table 37.TESTFIELD @986 (OnRun source only; not execution)
  - Table 37.TESTFIELD @987 (OnRun source only; not execution)
  - Table 37.TESTFIELD @988 (OnRun source only; not execution)
  - Table 37.TESTFIELD @1023 (OnRun source only; not execution)
  - Table 37.TESTFIELD @1025 (OnRun source only; not execution)
  - Table 37.TESTFIELD @1026 (OnRun source only; not execution)
  - Table 37.TESTFIELD @1027 (OnRun source only; not execution)
  - Table 37.TESTFIELD @1028 (OnRun source only; not execution)
  - Table 37.TESTFIELD @1038 (OnRun source only; not execution)
  - Table 6661.TESTFIELD @1092 (OnRun source only; not execution)
  - Table 6661.TESTFIELD @1093 (OnRun source only; not execution)
  - Table 6661.TESTFIELD @1094 (OnRun source only; not execution)
  - Table 6661.TESTFIELD @1095 (OnRun source only; not execution)
  - Table 6661.TESTFIELD @1096 (OnRun source only; not execution)
  - Table 6661.TESTFIELD @1097 (OnRun source only; not execution)
  - Table 6661.TESTFIELD @1098 (OnRun source only; not execution)
  - Table 6661.TESTFIELD @1099 (OnRun source only; not execution)
  - Table 111.TESTFIELD @1188 (OnRun source only; not execution)
  - Table 111.TESTFIELD @1189 (OnRun source only; not execution)
  - Table 111.TESTFIELD @1190 (OnRun source only; not execution)
  - Table 111.TESTFIELD @1191 (OnRun source only; not execution)
  - Table 111.TESTFIELD @1192 (OnRun source only; not execution)
  - Table 111.TESTFIELD @1193 (OnRun source only; not execution)
  - Table 111.TESTFIELD @1194 (OnRun source only; not execution)
  - Table 111.TESTFIELD @1195 (OnRun source only; not execution)
- Codeunit 5763:420 -> Codeunit 90 [OnRun: source_procedure_found]
  - Table 39.TESTFIELD @106 (OnRun source only; not execution)
  - Table 39.TESTFIELD @109 (OnRun source only; not execution)
  - Table 36.TESTFIELD @395 (OnRun source only; not execution)
  - Table 36.TESTFIELD @399 (OnRun source only; not execution)
  - Table 413.TESTFIELD @453 (OnRun source only; not execution)
  - Table 413.TESTFIELD @455 (OnRun source only; not execution)
  - Table 124.INSERT @709 (OnRun source only; not execution)
  - Table 39.TESTFIELD @751 (OnRun source only; not execution)
  - Table 39.TESTFIELD @759 (OnRun source only; not execution)
  - Table 39.TESTFIELD @761 (OnRun source only; not execution)
  - Table 39.TESTFIELD @762 (OnRun source only; not execution)
  - Table 39.TESTFIELD @769 (OnRun source only; not execution)
  - Table 39.TESTFIELD @770 (OnRun source only; not execution)
  - Table 39.TESTFIELD @771 (OnRun source only; not execution)
  - Table 5600.TESTFIELD @774 (OnRun source only; not execution)
  - Table 5600.TESTFIELD @777 (OnRun source only; not execution)
  - Table 39.TESTFIELD @780 (OnRun source only; not execution)
  - Table 39.TESTFIELD @781 (OnRun source only; not execution)
  - Table 39.TESTFIELD @782 (OnRun source only; not execution)
  - Table 5611.TESTFIELD @783 (OnRun source only; not execution)
  - Table 39.TESTFIELD @786 (OnRun source only; not execution)
  - Table 5611.TESTFIELD @787 (OnRun source only; not execution)
  - Table 5603.TESTFIELD @791 (OnRun source only; not execution)
  - Table 39.TESTFIELD @794 (OnRun source only; not execution)
  - Table 39.TESTFIELD @795 (OnRun source only; not execution)
  - Table 39.TESTFIELD @796 (OnRun source only; not execution)
  - Table 39.TESTFIELD @797 (OnRun source only; not execution)
  - Table 39.TESTFIELD @798 (OnRun source only; not execution)
  - Table 39.TESTFIELD @799 (OnRun source only; not execution)
  - Table 39.TESTFIELD @800 (OnRun source only; not execution)
  - Table 39.TESTFIELD @801 (OnRun source only; not execution)
  - Table 39.TESTFIELD @802 (OnRun source only; not execution)
  - Table 39.TESTFIELD @803 (OnRun source only; not execution)
  - Table 39.TESTFIELD @804 (OnRun source only; not execution)
  - Table 39.TESTFIELD @809 (OnRun source only; not execution)
  - Table 39.TESTFIELD @813 (OnRun source only; not execution)
  - Table 39.TESTFIELD @814 (OnRun source only; not execution)
  - Table 39.TESTFIELD @815 (OnRun source only; not execution)
  - Table 39.TESTFIELD @818 (OnRun source only; not execution)
  - Table 39.TESTFIELD @822 (OnRun source only; not execution)
  - Table 39.TESTFIELD @823 (OnRun source only; not execution)
  - Table 39.TESTFIELD @824 (OnRun source only; not execution)
  - Table 39.TESTFIELD @865 (OnRun source only; not execution)
  - Table 39.TESTFIELD @866 (OnRun source only; not execution)
  - Table 39.TESTFIELD @867 (OnRun source only; not execution)
  - Table 39.TESTFIELD @868 (OnRun source only; not execution)
  - Table 39.TESTFIELD @871 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @926 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @927 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @928 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @929 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @930 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @931 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @932 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @933 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @934 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1017 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1018 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1019 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1020 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1021 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1022 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1023 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1024 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1025 (OnRun source only; not execution)
  - Table 15.TESTFIELD @1075 (OnRun source only; not execution)
  - Table 7317.TESTFIELD @1207 (OnRun source only; not execution)
  - Table 7321.TESTFIELD @1221 (OnRun source only; not execution)
- Codeunit 5763:425 -> Codeunit 90 [OnRun: source_procedure_found]
  - Table 39.TESTFIELD @106 (OnRun source only; not execution)
  - Table 39.TESTFIELD @109 (OnRun source only; not execution)
  - Table 36.TESTFIELD @395 (OnRun source only; not execution)
  - Table 36.TESTFIELD @399 (OnRun source only; not execution)
  - Table 413.TESTFIELD @453 (OnRun source only; not execution)
  - Table 413.TESTFIELD @455 (OnRun source only; not execution)
  - Table 124.INSERT @709 (OnRun source only; not execution)
  - Table 39.TESTFIELD @751 (OnRun source only; not execution)
  - Table 39.TESTFIELD @759 (OnRun source only; not execution)
  - Table 39.TESTFIELD @761 (OnRun source only; not execution)
  - Table 39.TESTFIELD @762 (OnRun source only; not execution)
  - Table 39.TESTFIELD @769 (OnRun source only; not execution)
  - Table 39.TESTFIELD @770 (OnRun source only; not execution)
  - Table 39.TESTFIELD @771 (OnRun source only; not execution)
  - Table 5600.TESTFIELD @774 (OnRun source only; not execution)
  - Table 5600.TESTFIELD @777 (OnRun source only; not execution)
  - Table 39.TESTFIELD @780 (OnRun source only; not execution)
  - Table 39.TESTFIELD @781 (OnRun source only; not execution)
  - Table 39.TESTFIELD @782 (OnRun source only; not execution)
  - Table 5611.TESTFIELD @783 (OnRun source only; not execution)
  - Table 39.TESTFIELD @786 (OnRun source only; not execution)
  - Table 5611.TESTFIELD @787 (OnRun source only; not execution)
  - Table 5603.TESTFIELD @791 (OnRun source only; not execution)
  - Table 39.TESTFIELD @794 (OnRun source only; not execution)
  - Table 39.TESTFIELD @795 (OnRun source only; not execution)
  - Table 39.TESTFIELD @796 (OnRun source only; not execution)
  - Table 39.TESTFIELD @797 (OnRun source only; not execution)
  - Table 39.TESTFIELD @798 (OnRun source only; not execution)
  - Table 39.TESTFIELD @799 (OnRun source only; not execution)
  - Table 39.TESTFIELD @800 (OnRun source only; not execution)
  - Table 39.TESTFIELD @801 (OnRun source only; not execution)
  - Table 39.TESTFIELD @802 (OnRun source only; not execution)
  - Table 39.TESTFIELD @803 (OnRun source only; not execution)
  - Table 39.TESTFIELD @804 (OnRun source only; not execution)
  - Table 39.TESTFIELD @809 (OnRun source only; not execution)
  - Table 39.TESTFIELD @813 (OnRun source only; not execution)
  - Table 39.TESTFIELD @814 (OnRun source only; not execution)
  - Table 39.TESTFIELD @815 (OnRun source only; not execution)
  - Table 39.TESTFIELD @818 (OnRun source only; not execution)
  - Table 39.TESTFIELD @822 (OnRun source only; not execution)
  - Table 39.TESTFIELD @823 (OnRun source only; not execution)
  - Table 39.TESTFIELD @824 (OnRun source only; not execution)
  - Table 39.TESTFIELD @865 (OnRun source only; not execution)
  - Table 39.TESTFIELD @866 (OnRun source only; not execution)
  - Table 39.TESTFIELD @867 (OnRun source only; not execution)
  - Table 39.TESTFIELD @868 (OnRun source only; not execution)
  - Table 39.TESTFIELD @871 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @926 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @927 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @928 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @929 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @930 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @931 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @932 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @933 (OnRun source only; not execution)
  - Table 6651.TESTFIELD @934 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1017 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1018 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1019 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1020 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1021 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1022 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1023 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1024 (OnRun source only; not execution)
  - Table 121.TESTFIELD @1025 (OnRun source only; not execution)
  - Table 15.TESTFIELD @1075 (OnRun source only; not execution)
  - Table 7317.TESTFIELD @1207 (OnRun source only; not execution)
  - Table 7321.TESTFIELD @1221 (OnRun source only; not execution)
- Codeunit 5763:449 -> Codeunit 5704 [OnRun: source_procedure_found]
  - Table 313.TESTFIELD @95 (OnRun source only; not execution)
  - Table 27.TESTFIELD @228 (OnRun source only; not execution)
  - Table 7321.TESTFIELD @278 (OnRun source only; not execution)
  - Table 5741.VALIDATE @329 (OnRun source only; not execution)
- Codeunit 5763:454 -> Codeunit 5704 [OnRun: source_procedure_found]
  - Table 313.TESTFIELD @95 (OnRun source only; not execution)
  - Table 27.TESTFIELD @228 (OnRun source only; not execution)
  - Table 7321.TESTFIELD @278 (OnRun source only; not execution)
  - Table 5741.VALIDATE @329 (OnRun source only; not execution)
- Codeunit 5763:472 -> Codeunit 5980 [OnRun: source_procedure_found]
- Codeunit 5763:477 -> Codeunit 5980 [OnRun: source_procedure_found]
- Codeunit 80:454 -> Codeunit 60 [OnRun: not_found_or_unverified]
- Codeunit 5704:693 -> Codeunit 7301 [OnRun: not_found_or_unverified]

## OnRun bounded local-call effects (static reachability only)
- Codeunit 90:425 -> Codeunit 70 [coverage: bounded_static_local_graph, gaps: []]
  - calculateinvoicediscount -> None.TESTFIELD @48 (bounded local-call graph, not runtime execution)
  - calculateinvoicediscount -> None.VALIDATE @60 (bounded local-call graph, not runtime execution)
  - calculateinvoicediscount -> None.TESTFIELD @91 (bounded local-call graph, not runtime execution)
  - calculateinvoicediscount -> None.VALIDATE @102 (bounded local-call graph, not runtime execution)
  - calculateinvoicediscount -> None.VALIDATE @108 (bounded local-call graph, not runtime execution)
  - calculateinvoicediscount -> None.VALIDATE @120 (bounded local-call graph, not runtime execution)
  - calculateinvoicediscount -> None.VALIDATE @122 (bounded local-call graph, not runtime execution)
  - calculateinvoicediscount -> None.VALIDATE @126 (bounded local-call graph, not runtime execution)
  - calculateinvoicediscount -> None.VALIDATE @128 (bounded local-call graph, not runtime execution)
  - calculateinvoicediscount -> None.VALIDATE @130 (bounded local-call graph, not runtime execution)
  - calculateinvoicediscount -> None.VALIDATE @136 (bounded local-call graph, not runtime execution)
  - calculateinvoicediscount -> None.DELETE @146 (bounded local-call graph, not runtime execution)
- Codeunit 5763:189 -> Codeunit 414 [coverage: bounded_static_local_graph, gaps: []]
  - onrun -> Table 37.TESTFIELD @141 (bounded local-call graph, not runtime execution)
- Codeunit 5763:235 -> Codeunit 415 [coverage: bounded_static_local_graph, gaps: []]
  - onrun -> Table 39.TESTFIELD @60 (bounded local-call graph, not runtime execution)
- Codeunit 5763:305 -> Codeunit 416 [coverage: bounded_static_local_graph, gaps: []]
  - onrun -> Table 5902.TESTFIELD @33 (bounded local-call graph, not runtime execution)
- Codeunit 5763:385 -> Codeunit 80 [coverage: bounded_static_local_graph, gaps: []]
  - checkwarehouse -> None.TESTFIELD @4849 (bounded local-call graph, not runtime execution)
  - copyandcheckitemcharge -> None.TESTFIELD @4586 (bounded local-call graph, not runtime execution)
  - copyandcheckitemcharge -> Table 37.TESTFIELD @4587 (bounded local-call graph, not runtime execution)
  - copyandcheckitemcharge -> Table 37.TESTFIELD @4594 (bounded local-call graph, not runtime execution)
  - createprepaymentlines -> None.TESTFIELD @5467 (bounded local-call graph, not runtime execution)
  - createprepaymentlines -> None.VALIDATE @5481 (bounded local-call graph, not runtime execution)
  - createprepaymentlines -> None.VALIDATE @5483 (bounded local-call graph, not runtime execution)
  - createprepaymentlines -> None.VALIDATE @5495 (bounded local-call graph, not runtime execution)
  - createprepaymentlines -> None.VALIDATE @5498 (bounded local-call graph, not runtime execution)
  - createprepaymentlines -> None.VALIDATE @5500 (bounded local-call graph, not runtime execution)
  - createprepaymentlines -> None.VALIDATE @5504 (bounded local-call graph, not runtime execution)
  - createprepaymentlines -> None.VALIDATE @5505 (bounded local-call graph, not runtime execution)
  - onrun -> Table 38.TESTFIELD @417 (bounded local-call graph, not runtime execution)
  - onrun -> Table 38.TESTFIELD @421 (bounded local-call graph, not runtime execution)
  - onrun -> Table 413.TESTFIELD @467 (bounded local-call graph, not runtime execution)
  - onrun -> Table 413.TESTFIELD @469 (bounded local-call graph, not runtime execution)
  - onrun -> Table 17.VALIDATE @543 (bounded local-call graph, not runtime execution)
  - onrun -> Table 17.VALIDATE @544 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6660.INSERT @756 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @923 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @924 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @925 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @933 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @937 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @938 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @939 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @942 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @946 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @947 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @948 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @977 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @978 (bounded local-call graph, not runtime execution)
  - onrun -> Table 5611.TESTFIELD @980 (bounded local-call graph, not runtime execution)
  - onrun -> Table 5600.TESTFIELD @982 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @984 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @985 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @986 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @987 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @988 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @1023 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @1025 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @1026 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @1027 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @1028 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @1038 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6661.TESTFIELD @1092 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6661.TESTFIELD @1093 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6661.TESTFIELD @1094 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6661.TESTFIELD @1095 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6661.TESTFIELD @1096 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6661.TESTFIELD @1097 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6661.TESTFIELD @1098 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6661.TESTFIELD @1099 (bounded local-call graph, not runtime execution)
  - onrun -> Table 111.TESTFIELD @1188 (bounded local-call graph, not runtime execution)
  - onrun -> Table 111.TESTFIELD @1189 (bounded local-call graph, not runtime execution)
  - onrun -> Table 111.TESTFIELD @1190 (bounded local-call graph, not runtime execution)
  - onrun -> Table 111.TESTFIELD @1191 (bounded local-call graph, not runtime execution)
  - onrun -> Table 111.TESTFIELD @1192 (bounded local-call graph, not runtime execution)
  - onrun -> Table 111.TESTFIELD @1193 (bounded local-call graph, not runtime execution)
  - onrun -> Table 111.TESTFIELD @1194 (bounded local-call graph, not runtime execution)
  - onrun -> Table 111.TESTFIELD @1195 (bounded local-call graph, not runtime execution)
  - postitemchargeperorder -> None.TESTFIELD @2934 (bounded local-call graph, not runtime execution)
  - postitemchargeperorder -> None.TESTFIELD @2935 (bounded local-call graph, not runtime execution)
  - postjobcontractline -> None.TESTFIELD @5872 (bounded local-call graph, not runtime execution)
  - postjobcontractline -> None.TESTFIELD @5874 (bounded local-call graph, not runtime execution)
  - postjobcontractline -> None.TESTFIELD @5875 (bounded local-call graph, not runtime execution)
- Codeunit 5763:390 -> Codeunit 80 [coverage: bounded_static_local_graph, gaps: []]
  - checkwarehouse -> None.TESTFIELD @4849 (bounded local-call graph, not runtime execution)
  - copyandcheckitemcharge -> None.TESTFIELD @4586 (bounded local-call graph, not runtime execution)
  - copyandcheckitemcharge -> Table 37.TESTFIELD @4587 (bounded local-call graph, not runtime execution)
  - copyandcheckitemcharge -> Table 37.TESTFIELD @4594 (bounded local-call graph, not runtime execution)
  - createprepaymentlines -> None.TESTFIELD @5467 (bounded local-call graph, not runtime execution)
  - createprepaymentlines -> None.VALIDATE @5481 (bounded local-call graph, not runtime execution)
  - createprepaymentlines -> None.VALIDATE @5483 (bounded local-call graph, not runtime execution)
  - createprepaymentlines -> None.VALIDATE @5495 (bounded local-call graph, not runtime execution)
  - createprepaymentlines -> None.VALIDATE @5498 (bounded local-call graph, not runtime execution)
  - createprepaymentlines -> None.VALIDATE @5500 (bounded local-call graph, not runtime execution)
  - createprepaymentlines -> None.VALIDATE @5504 (bounded local-call graph, not runtime execution)
  - createprepaymentlines -> None.VALIDATE @5505 (bounded local-call graph, not runtime execution)
  - onrun -> Table 38.TESTFIELD @417 (bounded local-call graph, not runtime execution)
  - onrun -> Table 38.TESTFIELD @421 (bounded local-call graph, not runtime execution)
  - onrun -> Table 413.TESTFIELD @467 (bounded local-call graph, not runtime execution)
  - onrun -> Table 413.TESTFIELD @469 (bounded local-call graph, not runtime execution)
  - onrun -> Table 17.VALIDATE @543 (bounded local-call graph, not runtime execution)
  - onrun -> Table 17.VALIDATE @544 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6660.INSERT @756 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @923 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @924 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @925 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @933 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @937 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @938 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @939 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @942 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @946 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @947 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @948 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @977 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @978 (bounded local-call graph, not runtime execution)
  - onrun -> Table 5611.TESTFIELD @980 (bounded local-call graph, not runtime execution)
  - onrun -> Table 5600.TESTFIELD @982 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @984 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @985 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @986 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @987 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @988 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @1023 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @1025 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @1026 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @1027 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @1028 (bounded local-call graph, not runtime execution)
  - onrun -> Table 37.TESTFIELD @1038 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6661.TESTFIELD @1092 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6661.TESTFIELD @1093 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6661.TESTFIELD @1094 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6661.TESTFIELD @1095 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6661.TESTFIELD @1096 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6661.TESTFIELD @1097 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6661.TESTFIELD @1098 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6661.TESTFIELD @1099 (bounded local-call graph, not runtime execution)
  - onrun -> Table 111.TESTFIELD @1188 (bounded local-call graph, not runtime execution)
  - onrun -> Table 111.TESTFIELD @1189 (bounded local-call graph, not runtime execution)
  - onrun -> Table 111.TESTFIELD @1190 (bounded local-call graph, not runtime execution)
  - onrun -> Table 111.TESTFIELD @1191 (bounded local-call graph, not runtime execution)
  - onrun -> Table 111.TESTFIELD @1192 (bounded local-call graph, not runtime execution)
  - onrun -> Table 111.TESTFIELD @1193 (bounded local-call graph, not runtime execution)
  - onrun -> Table 111.TESTFIELD @1194 (bounded local-call graph, not runtime execution)
  - onrun -> Table 111.TESTFIELD @1195 (bounded local-call graph, not runtime execution)
  - postitemchargeperorder -> None.TESTFIELD @2934 (bounded local-call graph, not runtime execution)
  - postitemchargeperorder -> None.TESTFIELD @2935 (bounded local-call graph, not runtime execution)
  - postjobcontractline -> None.TESTFIELD @5872 (bounded local-call graph, not runtime execution)
  - postjobcontractline -> None.TESTFIELD @5874 (bounded local-call graph, not runtime execution)
  - postjobcontractline -> None.TESTFIELD @5875 (bounded local-call graph, not runtime execution)
- Codeunit 5763:420 -> Codeunit 90 [coverage: bounded_static_local_graph, gaps: []]
  - checkwarehouse -> None.TESTFIELD @4737 (bounded local-call graph, not runtime execution)
  - copyandcheckitemcharge -> Table 39.TESTFIELD @4477 (bounded local-call graph, not runtime execution)
  - copyandcheckitemcharge -> Table 39.TESTFIELD @4485 (bounded local-call graph, not runtime execution)
  - createprepmtlines -> None.TESTFIELD @5307 (bounded local-call graph, not runtime execution)
  - createprepmtlines -> None.VALIDATE @5322 (bounded local-call graph, not runtime execution)
  - createprepmtlines -> None.VALIDATE @5324 (bounded local-call graph, not runtime execution)
  - createprepmtlines -> None.VALIDATE @5336 (bounded local-call graph, not runtime execution)
  - createprepmtlines -> None.VALIDATE @5339 (bounded local-call graph, not runtime execution)
  - createprepmtlines -> None.VALIDATE @5340 (bounded local-call graph, not runtime execution)
  - createprepmtlines -> None.VALIDATE @5344 (bounded local-call graph, not runtime execution)
  - createprepmtlines -> None.VALIDATE @5345 (bounded local-call graph, not runtime execution)
  - fillinvpostingbuffer -> None.TESTFIELD @3187 (bounded local-call graph, not runtime execution)
  - fillinvpostingbuffer -> None.TESTFIELD @3190 (bounded local-call graph, not runtime execution)
  - fillinvpostingbuffer -> None.TESTFIELD @3261 (bounded local-call graph, not runtime execution)
  - fillinvpostingbuffer -> None.TESTFIELD @3264 (bounded local-call graph, not runtime execution)
  - fillinvpostingbuffer -> None.TESTFIELD @3336 (bounded local-call graph, not runtime execution)
  - fillinvpostingbuffer -> None.TESTFIELD @3344 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.TESTFIELD @5715 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.TESTFIELD @5716 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.TESTFIELD @5717 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5722 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5729 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5730 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5740 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5741 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5747 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5748 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5750 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5787 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @106 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @109 (bounded local-call graph, not runtime execution)
  - onrun -> Table 36.TESTFIELD @395 (bounded local-call graph, not runtime execution)
  - onrun -> Table 36.TESTFIELD @399 (bounded local-call graph, not runtime execution)
  - onrun -> Table 413.TESTFIELD @453 (bounded local-call graph, not runtime execution)
  - onrun -> Table 413.TESTFIELD @455 (bounded local-call graph, not runtime execution)
  - onrun -> Table 124.INSERT @709 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @751 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @759 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @761 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @762 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @769 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @770 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @771 (bounded local-call graph, not runtime execution)
  - onrun -> Table 5600.TESTFIELD @774 (bounded local-call graph, not runtime execution)
  - onrun -> Table 5600.TESTFIELD @777 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @780 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @781 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @782 (bounded local-call graph, not runtime execution)
  - onrun -> Table 5611.TESTFIELD @783 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @786 (bounded local-call graph, not runtime execution)
  - onrun -> Table 5611.TESTFIELD @787 (bounded local-call graph, not runtime execution)
  - onrun -> Table 5603.TESTFIELD @791 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @794 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @795 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @796 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @797 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @798 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @799 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @800 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @801 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @802 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @803 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @804 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @809 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @813 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @814 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @815 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @818 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @822 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @823 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @824 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @865 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @866 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @867 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @868 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @871 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @926 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @927 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @928 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @929 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @930 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @931 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @932 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @933 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @934 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1017 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1018 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1019 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1020 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1021 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1022 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1023 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1024 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1025 (bounded local-call graph, not runtime execution)
  - onrun -> Table 15.TESTFIELD @1075 (bounded local-call graph, not runtime execution)
  - onrun -> Table 7317.TESTFIELD @1207 (bounded local-call graph, not runtime execution)
  - onrun -> Table 7321.TESTFIELD @1221 (bounded local-call graph, not runtime execution)
  - postitemchargeperorder -> None.TESTFIELD @2486 (bounded local-call graph, not runtime execution)
  - postitemchargeperretrcpt -> Table 6661.TESTFIELD @2957 (bounded local-call graph, not runtime execution)
  - postitemchargeperretshpt -> Table 6651.TESTFIELD @2694 (bounded local-call graph, not runtime execution)
  - postitemchargepersalesshpt -> Table 111.TESTFIELD @2894 (bounded local-call graph, not runtime execution)
- Codeunit 5763:425 -> Codeunit 90 [coverage: bounded_static_local_graph, gaps: []]
  - checkwarehouse -> None.TESTFIELD @4737 (bounded local-call graph, not runtime execution)
  - copyandcheckitemcharge -> Table 39.TESTFIELD @4477 (bounded local-call graph, not runtime execution)
  - copyandcheckitemcharge -> Table 39.TESTFIELD @4485 (bounded local-call graph, not runtime execution)
  - createprepmtlines -> None.TESTFIELD @5307 (bounded local-call graph, not runtime execution)
  - createprepmtlines -> None.VALIDATE @5322 (bounded local-call graph, not runtime execution)
  - createprepmtlines -> None.VALIDATE @5324 (bounded local-call graph, not runtime execution)
  - createprepmtlines -> None.VALIDATE @5336 (bounded local-call graph, not runtime execution)
  - createprepmtlines -> None.VALIDATE @5339 (bounded local-call graph, not runtime execution)
  - createprepmtlines -> None.VALIDATE @5340 (bounded local-call graph, not runtime execution)
  - createprepmtlines -> None.VALIDATE @5344 (bounded local-call graph, not runtime execution)
  - createprepmtlines -> None.VALIDATE @5345 (bounded local-call graph, not runtime execution)
  - fillinvpostingbuffer -> None.TESTFIELD @3187 (bounded local-call graph, not runtime execution)
  - fillinvpostingbuffer -> None.TESTFIELD @3190 (bounded local-call graph, not runtime execution)
  - fillinvpostingbuffer -> None.TESTFIELD @3261 (bounded local-call graph, not runtime execution)
  - fillinvpostingbuffer -> None.TESTFIELD @3264 (bounded local-call graph, not runtime execution)
  - fillinvpostingbuffer -> None.TESTFIELD @3336 (bounded local-call graph, not runtime execution)
  - fillinvpostingbuffer -> None.TESTFIELD @3344 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.TESTFIELD @5715 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.TESTFIELD @5716 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.TESTFIELD @5717 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5722 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5729 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5730 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5740 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5741 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5747 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5748 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5750 (bounded local-call graph, not runtime execution)
  - inserticgenjnlline -> None.VALIDATE @5787 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @106 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @109 (bounded local-call graph, not runtime execution)
  - onrun -> Table 36.TESTFIELD @395 (bounded local-call graph, not runtime execution)
  - onrun -> Table 36.TESTFIELD @399 (bounded local-call graph, not runtime execution)
  - onrun -> Table 413.TESTFIELD @453 (bounded local-call graph, not runtime execution)
  - onrun -> Table 413.TESTFIELD @455 (bounded local-call graph, not runtime execution)
  - onrun -> Table 124.INSERT @709 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @751 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @759 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @761 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @762 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @769 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @770 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @771 (bounded local-call graph, not runtime execution)
  - onrun -> Table 5600.TESTFIELD @774 (bounded local-call graph, not runtime execution)
  - onrun -> Table 5600.TESTFIELD @777 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @780 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @781 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @782 (bounded local-call graph, not runtime execution)
  - onrun -> Table 5611.TESTFIELD @783 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @786 (bounded local-call graph, not runtime execution)
  - onrun -> Table 5611.TESTFIELD @787 (bounded local-call graph, not runtime execution)
  - onrun -> Table 5603.TESTFIELD @791 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @794 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @795 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @796 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @797 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @798 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @799 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @800 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @801 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @802 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @803 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @804 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @809 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @813 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @814 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @815 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @818 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @822 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @823 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @824 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @865 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @866 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @867 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @868 (bounded local-call graph, not runtime execution)
  - onrun -> Table 39.TESTFIELD @871 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @926 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @927 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @928 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @929 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @930 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @931 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @932 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @933 (bounded local-call graph, not runtime execution)
  - onrun -> Table 6651.TESTFIELD @934 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1017 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1018 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1019 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1020 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1021 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1022 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1023 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1024 (bounded local-call graph, not runtime execution)
  - onrun -> Table 121.TESTFIELD @1025 (bounded local-call graph, not runtime execution)
  - onrun -> Table 15.TESTFIELD @1075 (bounded local-call graph, not runtime execution)
  - onrun -> Table 7317.TESTFIELD @1207 (bounded local-call graph, not runtime execution)
  - onrun -> Table 7321.TESTFIELD @1221 (bounded local-call graph, not runtime execution)
  - postitemchargeperorder -> None.TESTFIELD @2486 (bounded local-call graph, not runtime execution)
  - postitemchargeperretrcpt -> Table 6661.TESTFIELD @2957 (bounded local-call graph, not runtime execution)
  - postitemchargeperretshpt -> Table 6651.TESTFIELD @2694 (bounded local-call graph, not runtime execution)
  - postitemchargepersalesshpt -> Table 111.TESTFIELD @2894 (bounded local-call graph, not runtime execution)
- Codeunit 5763:449 -> Codeunit 5704 [coverage: bounded_static_local_graph, gaps: []]
  - onrun -> Table 313.TESTFIELD @95 (bounded local-call graph, not runtime execution)
  - onrun -> Table 27.TESTFIELD @228 (bounded local-call graph, not runtime execution)
  - onrun -> Table 7321.TESTFIELD @278 (bounded local-call graph, not runtime execution)
  - onrun -> Table 5741.VALIDATE @329 (bounded local-call graph, not runtime execution)
- Codeunit 5763:454 -> Codeunit 5704 [coverage: bounded_static_local_graph, gaps: []]
  - onrun -> Table 313.TESTFIELD @95 (bounded local-call graph, not runtime execution)
  - onrun -> Table 27.TESTFIELD @228 (bounded local-call graph, not runtime execution)
  - onrun -> Table 7321.TESTFIELD @278 (bounded local-call graph, not runtime execution)
  - onrun -> Table 5741.VALIDATE @329 (bounded local-call graph, not runtime execution)
- Codeunit 5763:472 -> Codeunit 5980 [coverage: bounded_static_local_graph, gaps: []]
  - postwithlines -> Table 5900.VALIDATE @85 (bounded local-call graph, not runtime execution)
  - postwithlines -> Table 5900.VALIDATE @88 (bounded local-call graph, not runtime execution)
- Codeunit 5763:477 -> Codeunit 5980 [coverage: bounded_static_local_graph, gaps: []]
  - postwithlines -> Table 5900.VALIDATE @85 (bounded local-call graph, not runtime execution)
  - postwithlines -> Table 5900.VALIDATE @88 (bounded local-call graph, not runtime execution)
- Codeunit 80:454 -> Codeunit 60 [coverage: entrypoint_not_verified, gaps: []]
- Codeunit 5704:693 -> Codeunit 7301 [coverage: entrypoint_not_verified, gaps: []]

## Cross-object dispatch to target record inventory (not proven execution)
- Codeunit 5763:189 -> Codeunit 414.onrun -> Table 37.TESTFIELD (target line 141, inventory only)
- Codeunit 5763:235 -> Codeunit 415.onrun -> Table 39.TESTFIELD (target line 60, inventory only)
- Codeunit 5763:305 -> Codeunit 416.onrun -> Table 5902.TESTFIELD (target line 33, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 38.TESTFIELD (target line 417, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 38.TESTFIELD (target line 421, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 413.TESTFIELD (target line 467, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 413.TESTFIELD (target line 469, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 17.VALIDATE (target line 543, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 17.VALIDATE (target line 544, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 6660.INSERT (target line 756, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 923, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 924, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 925, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 933, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 937, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 938, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 939, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 942, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 946, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 947, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 948, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 977, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 978, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 5611.TESTFIELD (target line 980, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 5600.TESTFIELD (target line 982, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 984, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 985, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 986, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 987, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 988, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 1023, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 1025, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 1026, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 1027, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 1028, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 1038, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 6661.TESTFIELD (target line 1092, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 6661.TESTFIELD (target line 1093, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 6661.TESTFIELD (target line 1094, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 6661.TESTFIELD (target line 1095, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 6661.TESTFIELD (target line 1096, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 6661.TESTFIELD (target line 1097, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 6661.TESTFIELD (target line 1098, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 6661.TESTFIELD (target line 1099, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 111.TESTFIELD (target line 1188, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 111.TESTFIELD (target line 1189, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 111.TESTFIELD (target line 1190, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 111.TESTFIELD (target line 1191, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 111.TESTFIELD (target line 1192, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 111.TESTFIELD (target line 1193, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 111.TESTFIELD (target line 1194, inventory only)
- Codeunit 5763:385 -> Codeunit 80.onrun -> Table 111.TESTFIELD (target line 1195, inventory only)
- Codeunit 5763:385 -> Codeunit 80.postitemchargepershpt -> Table 111.TESTFIELD (target line 3071, inventory only)
- Codeunit 5763:385 -> Codeunit 80.postitemchargeperretrcpt -> Table 6661.TESTFIELD (target line 3131, inventory only)
- Codeunit 5763:385 -> Codeunit 80.updateblanketorderline -> Table 37.TESTFIELD (target line 4166, inventory only)
- Codeunit 5763:385 -> Codeunit 80.updateblanketorderline -> Table 37.TESTFIELD (target line 4167, inventory only)
- Codeunit 5763:385 -> Codeunit 80.updateblanketorderline -> Table 37.TESTFIELD (target line 4168, inventory only)
- Codeunit 5763:385 -> Codeunit 80.copyandcheckitemcharge -> Table 37.TESTFIELD (target line 4587, inventory only)
- Codeunit 5763:385 -> Codeunit 80.copyandcheckitemcharge -> Table 37.TESTFIELD (target line 4594, inventory only)
- Codeunit 5763:385 -> Codeunit 80.finalizepostato -> Table 900.TESTFIELD (target line 6702, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 38.TESTFIELD (target line 417, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 38.TESTFIELD (target line 421, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 413.TESTFIELD (target line 467, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 413.TESTFIELD (target line 469, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 17.VALIDATE (target line 543, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 17.VALIDATE (target line 544, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 6660.INSERT (target line 756, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 923, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 924, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 925, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 933, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 937, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 938, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 939, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 942, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 946, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 947, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 948, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 977, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 978, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 5611.TESTFIELD (target line 980, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 5600.TESTFIELD (target line 982, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 984, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 985, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 986, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 987, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 988, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 1023, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 1025, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 1026, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 1027, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 1028, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 37.TESTFIELD (target line 1038, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 6661.TESTFIELD (target line 1092, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 6661.TESTFIELD (target line 1093, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 6661.TESTFIELD (target line 1094, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 6661.TESTFIELD (target line 1095, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 6661.TESTFIELD (target line 1096, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 6661.TESTFIELD (target line 1097, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 6661.TESTFIELD (target line 1098, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 6661.TESTFIELD (target line 1099, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 111.TESTFIELD (target line 1188, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 111.TESTFIELD (target line 1189, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 111.TESTFIELD (target line 1190, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 111.TESTFIELD (target line 1191, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 111.TESTFIELD (target line 1192, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 111.TESTFIELD (target line 1193, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 111.TESTFIELD (target line 1194, inventory only)
- Codeunit 5763:390 -> Codeunit 80.onrun -> Table 111.TESTFIELD (target line 1195, inventory only)
- Codeunit 5763:390 -> Codeunit 80.postitemchargepershpt -> Table 111.TESTFIELD (target line 3071, inventory only)
- Codeunit 5763:390 -> Codeunit 80.postitemchargeperretrcpt -> Table 6661.TESTFIELD (target line 3131, inventory only)
- Codeunit 5763:390 -> Codeunit 80.updateblanketorderline -> Table 37.TESTFIELD (target line 4166, inventory only)
- Codeunit 5763:390 -> Codeunit 80.updateblanketorderline -> Table 37.TESTFIELD (target line 4167, inventory only)
- Codeunit 5763:390 -> Codeunit 80.updateblanketorderline -> Table 37.TESTFIELD (target line 4168, inventory only)
- Codeunit 5763:390 -> Codeunit 80.copyandcheckitemcharge -> Table 37.TESTFIELD (target line 4587, inventory only)
- Codeunit 5763:390 -> Codeunit 80.copyandcheckitemcharge -> Table 37.TESTFIELD (target line 4594, inventory only)
- Codeunit 5763:390 -> Codeunit 80.finalizepostato -> Table 900.TESTFIELD (target line 6702, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 106, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 109, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 36.TESTFIELD (target line 395, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 36.TESTFIELD (target line 399, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 413.TESTFIELD (target line 453, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 413.TESTFIELD (target line 455, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 124.INSERT (target line 709, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 751, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 759, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 761, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 762, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 769, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 770, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 771, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 5600.TESTFIELD (target line 774, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 5600.TESTFIELD (target line 777, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 780, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 781, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 782, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 5611.TESTFIELD (target line 783, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 786, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 5611.TESTFIELD (target line 787, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 5603.TESTFIELD (target line 791, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 794, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 795, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 796, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 797, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 798, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 799, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 800, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 801, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 802, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 803, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 804, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 809, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 813, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 814, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 815, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 818, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 822, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 823, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 824, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 865, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 866, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 867, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 868, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 871, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 926, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 927, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 928, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 929, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 930, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 931, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 932, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 933, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 934, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1017, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1018, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1019, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1020, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1021, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1022, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1023, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1024, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1025, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 15.TESTFIELD (target line 1075, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 7317.TESTFIELD (target line 1207, inventory only)
- Codeunit 5763:420 -> Codeunit 90.onrun -> Table 7321.TESTFIELD (target line 1221, inventory only)
- Codeunit 5763:420 -> Codeunit 90.postitemchargeperretshpt -> Table 6651.TESTFIELD (target line 2694, inventory only)
- Codeunit 5763:420 -> Codeunit 90.postitemchargepersalesshpt -> Table 111.TESTFIELD (target line 2894, inventory only)
- Codeunit 5763:420 -> Codeunit 90.postitemchargeperretrcpt -> Table 6661.TESTFIELD (target line 2957, inventory only)
- Codeunit 5763:420 -> Codeunit 90.updateblanketorderline -> Table 39.TESTFIELD (target line 4032, inventory only)
- Codeunit 5763:420 -> Codeunit 90.updateblanketorderline -> Table 39.TESTFIELD (target line 4033, inventory only)
- Codeunit 5763:420 -> Codeunit 90.updateblanketorderline -> Table 39.TESTFIELD (target line 4034, inventory only)
- Codeunit 5763:420 -> Codeunit 90.copyandcheckitemcharge -> Table 39.TESTFIELD (target line 4477, inventory only)
- Codeunit 5763:420 -> Codeunit 90.copyandcheckitemcharge -> Table 39.TESTFIELD (target line 4485, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 106, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 109, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 36.TESTFIELD (target line 395, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 36.TESTFIELD (target line 399, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 413.TESTFIELD (target line 453, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 413.TESTFIELD (target line 455, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 124.INSERT (target line 709, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 751, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 759, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 761, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 762, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 769, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 770, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 771, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 5600.TESTFIELD (target line 774, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 5600.TESTFIELD (target line 777, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 780, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 781, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 782, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 5611.TESTFIELD (target line 783, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 786, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 5611.TESTFIELD (target line 787, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 5603.TESTFIELD (target line 791, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 794, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 795, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 796, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 797, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 798, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 799, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 800, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 801, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 802, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 803, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 804, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 809, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 813, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 814, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 815, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 818, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 822, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 823, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 824, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 865, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 866, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 867, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 868, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 39.TESTFIELD (target line 871, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 926, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 927, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 928, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 929, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 930, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 931, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 932, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 933, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 6651.TESTFIELD (target line 934, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1017, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1018, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1019, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1020, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1021, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1022, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1023, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1024, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 121.TESTFIELD (target line 1025, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 15.TESTFIELD (target line 1075, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 7317.TESTFIELD (target line 1207, inventory only)
- Codeunit 5763:425 -> Codeunit 90.onrun -> Table 7321.TESTFIELD (target line 1221, inventory only)
- Codeunit 5763:425 -> Codeunit 90.postitemchargeperretshpt -> Table 6651.TESTFIELD (target line 2694, inventory only)
- Codeunit 5763:425 -> Codeunit 90.postitemchargepersalesshpt -> Table 111.TESTFIELD (target line 2894, inventory only)
- Codeunit 5763:425 -> Codeunit 90.postitemchargeperretrcpt -> Table 6661.TESTFIELD (target line 2957, inventory only)
- Codeunit 5763:425 -> Codeunit 90.updateblanketorderline -> Table 39.TESTFIELD (target line 4032, inventory only)
- Codeunit 5763:425 -> Codeunit 90.updateblanketorderline -> Table 39.TESTFIELD (target line 4033, inventory only)
- Codeunit 5763:425 -> Codeunit 90.updateblanketorderline -> Table 39.TESTFIELD (target line 4034, inventory only)
- Codeunit 5763:425 -> Codeunit 90.copyandcheckitemcharge -> Table 39.TESTFIELD (target line 4477, inventory only)
- Codeunit 5763:425 -> Codeunit 90.copyandcheckitemcharge -> Table 39.TESTFIELD (target line 4485, inventory only)
- Codeunit 5763:449 -> Codeunit 5704.onrun -> Table 313.TESTFIELD (target line 95, inventory only)
- Codeunit 5763:449 -> Codeunit 5704.onrun -> Table 27.TESTFIELD (target line 228, inventory only)
- Codeunit 5763:449 -> Codeunit 5704.onrun -> Table 7321.TESTFIELD (target line 278, inventory only)
- Codeunit 5763:449 -> Codeunit 5704.onrun -> Table 5741.VALIDATE (target line 329, inventory only)
- Codeunit 5763:454 -> Codeunit 5704.onrun -> Table 313.TESTFIELD (target line 95, inventory only)
- Codeunit 5763:454 -> Codeunit 5704.onrun -> Table 27.TESTFIELD (target line 228, inventory only)
- Codeunit 5763:454 -> Codeunit 5704.onrun -> Table 7321.TESTFIELD (target line 278, inventory only)
- Codeunit 5763:454 -> Codeunit 5704.onrun -> Table 5741.VALIDATE (target line 329, inventory only)
- Codeunit 5763:472 -> Codeunit 5980.postwithlines -> Table 5900.VALIDATE (target line 85, inventory only)
- Codeunit 5763:472 -> Codeunit 5980.postwithlines -> Table 5900.VALIDATE (target line 88, inventory only)
- Codeunit 5763:477 -> Codeunit 5980.postwithlines -> Table 5900.VALIDATE (target line 85, inventory only)
- Codeunit 5763:477 -> Codeunit 5980.postwithlines -> Table 5900.VALIDATE (target line 88, inventory only)

## Local callsite to callee record effects (static evidence only)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines -> None.TESTFIELD (callee line 5307, not executed-path proof)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5322, not executed-path proof)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5324, not executed-path proof)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5336, not executed-path proof)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5339, not executed-path proof)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5340, not executed-path proof)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5344, not executed-path proof)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5345, not executed-path proof)
- Codeunit 90:263 -> Codeunit 90.CopyAndCheckItemCharge -> Table 39.TESTFIELD (callee line 4477, not executed-path proof)
- Codeunit 90:263 -> Codeunit 90.CopyAndCheckItemCharge -> Table 39.TESTFIELD (callee line 4485, not executed-path proof)
- Codeunit 90:283 -> Codeunit 90.CheckWarehouse -> None.TESTFIELD (callee line 4737, not executed-path proof)
- Codeunit 90:300 -> Codeunit 90.CheckWarehouse -> None.TESTFIELD (callee line 4737, not executed-path proof)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> None.TESTFIELD (callee line 5715, not executed-path proof)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> None.TESTFIELD (callee line 5716, not executed-path proof)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> None.TESTFIELD (callee line 5717, not executed-path proof)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> None.VALIDATE (callee line 5722, not executed-path proof)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> None.VALIDATE (callee line 5729, not executed-path proof)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> None.VALIDATE (callee line 5730, not executed-path proof)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> None.VALIDATE (callee line 5740, not executed-path proof)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> None.VALIDATE (callee line 5741, not executed-path proof)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> None.VALIDATE (callee line 5747, not executed-path proof)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> None.VALIDATE (callee line 5748, not executed-path proof)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> None.VALIDATE (callee line 5750, not executed-path proof)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> None.VALIDATE (callee line 5787, not executed-path proof)
- Codeunit 90:1144 -> Codeunit 90.PostItemChargePerRetShpt -> Table 6651.TESTFIELD (callee line 2694, not executed-path proof)
- Codeunit 90:1149 -> Codeunit 90.PostItemChargePerSalesShpt -> Table 111.TESTFIELD (callee line 2894, not executed-path proof)
- Codeunit 90:1154 -> Codeunit 90.PostItemChargePerRetRcpt -> Table 6661.TESTFIELD (callee line 2957, not executed-path proof)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> None.TESTFIELD (callee line 3187, not executed-path proof)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> None.TESTFIELD (callee line 3190, not executed-path proof)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> None.TESTFIELD (callee line 3261, not executed-path proof)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> None.TESTFIELD (callee line 3264, not executed-path proof)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> None.TESTFIELD (callee line 3336, not executed-path proof)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> None.TESTFIELD (callee line 3344, not executed-path proof)
- Codeunit 90:2464 -> Codeunit 90.PostItemChargePerOrder -> None.TESTFIELD (callee line 2486, not executed-path proof)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines -> None.TESTFIELD (callee line 5307, not executed-path proof)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5322, not executed-path proof)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5324, not executed-path proof)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5336, not executed-path proof)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5339, not executed-path proof)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5340, not executed-path proof)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5344, not executed-path proof)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5345, not executed-path proof)
- Codeunit 90:3851 -> Codeunit 90.InvoiceRounding -> None.TESTFIELD (callee line 3682, not executed-path proof)
- Codeunit 90:3851 -> Codeunit 90.InvoiceRounding -> None.TESTFIELD (callee line 3693, not executed-path proof)
- Codeunit 90:3957 -> Codeunit 90.TestDeleteHeader -> None.TESTFIELD (callee line 3867, not executed-path proof)
- Codeunit 90:4648 -> Codeunit 90.CopyAndCheckItemCharge -> Table 39.TESTFIELD (callee line 4477, not executed-path proof)
- Codeunit 90:4648 -> Codeunit 90.CopyAndCheckItemCharge -> Table 39.TESTFIELD (callee line 4485, not executed-path proof)
- Codeunit 5763:132 -> Codeunit 5763.PostSourceDocument -> None.VALIDATE (callee line 361, not executed-path proof)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE (callee line 926, not executed-path proof)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE (callee line 931, not executed-path proof)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE (callee line 938, not executed-path proof)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE (callee line 940, not executed-path proof)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 900.MODIFY (callee line 955, not executed-path proof)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE (callee line 974, not executed-path proof)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE (callee line 976, not executed-path proof)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE (callee line 977, not executed-path proof)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE (callee line 1001, not executed-path proof)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE (callee line 1003, not executed-path proof)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE (callee line 1010, not executed-path proof)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE (callee line 1012, not executed-path proof)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE (callee line 1035, not executed-path proof)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE (callee line 1037, not executed-path proof)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE (callee line 1038, not executed-path proof)
- Codeunit 5763:328 -> Codeunit 5763.HandleTransferLine -> Table 5741.VALIDATE (callee line 1061, not executed-path proof)
- Codeunit 5763:328 -> Codeunit 5763.HandleTransferLine -> Table 5741.VALIDATE (callee line 1076, not executed-path proof)
- Codeunit 5763:328 -> Codeunit 5763.HandleTransferLine -> Table 5741.VALIDATE (callee line 1077, not executed-path proof)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE (callee line 1101, not executed-path proof)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE (callee line 1104, not executed-path proof)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE (callee line 1105, not executed-path proof)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE (callee line 1126, not executed-path proof)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE (callee line 1127, not executed-path proof)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE (callee line 1128, not executed-path proof)
- Codeunit 5763:399 -> Codeunit 5763.PrintReport -> None.TESTFIELD (callee line 504, not executed-path proof)
- Codeunit 5763:403 -> Codeunit 5763.PrintReport -> None.TESTFIELD (callee line 504, not executed-path proof)
- Codeunit 5763:434 -> Codeunit 5763.PrintReport -> None.TESTFIELD (callee line 504, not executed-path proof)
- Codeunit 5763:438 -> Codeunit 5763.PrintReport -> None.TESTFIELD (callee line 504, not executed-path proof)
- Codeunit 5763:485 -> Codeunit 5763.PrintReport -> None.TESTFIELD (callee line 504, not executed-path proof)
- Codeunit 5763:489 -> Codeunit 5763.PrintReport -> None.TESTFIELD (callee line 504, not executed-path proof)
- Codeunit 5763:1235 -> Codeunit 5763.code -> None.TESTFIELD (callee line 105, not executed-path proof)
- Codeunit 5763:1235 -> Codeunit 5763.code -> None.TESTFIELD (callee line 107, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.TESTFIELD (callee line 48, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 60, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.TESTFIELD (callee line 91, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 102, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 108, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 120, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 122, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 126, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 128, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 130, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 136, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.DELETE (callee line 146, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.TESTFIELD (callee line 48, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 60, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.TESTFIELD (callee line 91, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 102, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 108, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 120, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 122, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 126, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 128, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 130, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 136, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.DELETE (callee line 146, not executed-path proof)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines -> None.TESTFIELD (callee line 5467, not executed-path proof)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5481, not executed-path proof)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5483, not executed-path proof)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5495, not executed-path proof)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5498, not executed-path proof)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5500, not executed-path proof)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5504, not executed-path proof)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5505, not executed-path proof)
- Codeunit 80:213 -> Codeunit 80.CopyAndCheckItemCharge -> None.TESTFIELD (callee line 4586, not executed-path proof)
- Codeunit 80:213 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD (callee line 4587, not executed-path proof)
- Codeunit 80:213 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD (callee line 4594, not executed-path proof)
- Codeunit 80:255 -> Codeunit 80.CheckWarehouse -> None.TESTFIELD (callee line 4849, not executed-path proof)
- Codeunit 80:272 -> Codeunit 80.CheckWarehouse -> None.TESTFIELD (callee line 4849, not executed-path proof)
- Codeunit 80:972 -> Codeunit 80.PostJobContractLine -> None.TESTFIELD (callee line 5872, not executed-path proof)
- Codeunit 80:972 -> Codeunit 80.PostJobContractLine -> None.TESTFIELD (callee line 5874, not executed-path proof)
- Codeunit 80:972 -> Codeunit 80.PostJobContractLine -> None.TESTFIELD (callee line 5875, not executed-path proof)
- Codeunit 80:2899 -> Codeunit 80.PostItemChargePerOrder -> None.TESTFIELD (callee line 2934, not executed-path proof)
- Codeunit 80:2899 -> Codeunit 80.PostItemChargePerOrder -> None.TESTFIELD (callee line 2935, not executed-path proof)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines -> None.TESTFIELD (callee line 5467, not executed-path proof)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5481, not executed-path proof)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5483, not executed-path proof)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5495, not executed-path proof)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5498, not executed-path proof)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5500, not executed-path proof)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5504, not executed-path proof)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5505, not executed-path proof)
- Codeunit 80:3955 -> Codeunit 80.InvoiceRounding -> None.TESTFIELD (callee line 3759, not executed-path proof)
- Codeunit 80:3955 -> Codeunit 80.InvoiceRounding -> None.TESTFIELD (callee line 3770, not executed-path proof)
- Codeunit 80:4090 -> Codeunit 80.TestDeleteHeader -> None.TESTFIELD (callee line 3998, not executed-path proof)
- Codeunit 80:4770 -> Codeunit 80.CopyAndCheckItemCharge -> None.TESTFIELD (callee line 4586, not executed-path proof)
- Codeunit 80:4770 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD (callee line 4587, not executed-path proof)
- Codeunit 80:4770 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD (callee line 4594, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 38.TESTFIELD (callee line 417, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 38.TESTFIELD (callee line 421, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 413.TESTFIELD (callee line 467, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 413.TESTFIELD (callee line 469, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 17.VALIDATE (callee line 543, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 17.VALIDATE (callee line 544, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6660.INSERT (callee line 756, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 923, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 924, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 925, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 933, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 937, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 938, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 939, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 942, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 946, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 947, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 948, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 977, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 978, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 5611.TESTFIELD (callee line 980, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 5600.TESTFIELD (callee line 982, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 984, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 985, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 986, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 987, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 988, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 1023, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 1025, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 1026, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 1027, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 1028, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 1038, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD (callee line 1092, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD (callee line 1093, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD (callee line 1094, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD (callee line 1095, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD (callee line 1096, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD (callee line 1097, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD (callee line 1098, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD (callee line 1099, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 111.TESTFIELD (callee line 1188, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 111.TESTFIELD (callee line 1189, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 111.TESTFIELD (callee line 1190, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 111.TESTFIELD (callee line 1191, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 111.TESTFIELD (callee line 1192, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 111.TESTFIELD (callee line 1193, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 111.TESTFIELD (callee line 1194, not executed-path proof)
- Codeunit 80:7809 -> Codeunit 80.OnRun -> Table 111.TESTFIELD (callee line 1195, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 38.TESTFIELD (callee line 417, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 38.TESTFIELD (callee line 421, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 413.TESTFIELD (callee line 467, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 413.TESTFIELD (callee line 469, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 17.VALIDATE (callee line 543, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 17.VALIDATE (callee line 544, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6660.INSERT (callee line 756, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 923, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 924, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 925, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 933, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 937, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 938, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 939, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 942, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 946, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 947, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 948, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 977, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 978, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 5611.TESTFIELD (callee line 980, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 5600.TESTFIELD (callee line 982, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 984, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 985, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 986, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 987, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 988, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 1023, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 1025, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 1026, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 1027, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 1028, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 37.TESTFIELD (callee line 1038, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD (callee line 1092, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD (callee line 1093, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD (callee line 1094, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD (callee line 1095, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD (callee line 1096, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD (callee line 1097, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD (callee line 1098, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 6661.TESTFIELD (callee line 1099, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 111.TESTFIELD (callee line 1188, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 111.TESTFIELD (callee line 1189, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 111.TESTFIELD (callee line 1190, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 111.TESTFIELD (callee line 1191, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 111.TESTFIELD (callee line 1192, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 111.TESTFIELD (callee line 1193, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 111.TESTFIELD (callee line 1194, not executed-path proof)
- Codeunit 80:7841 -> Codeunit 80.OnRun -> Table 111.TESTFIELD (callee line 1195, not executed-path proof)
- Codeunit 5980:26 -> Codeunit 5980.PostWithLines -> Table 5900.VALIDATE (callee line 85, not executed-path proof)
- Codeunit 5980:26 -> Codeunit 5980.PostWithLines -> Table 5900.VALIDATE (callee line 88, not executed-path proof)
- Codeunit 5980:347 -> Codeunit 5980.TestDeleteHeader -> None.TESTFIELD (callee line 279, not executed-path proof)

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
- codeunit/Codeunit90.txt:1207 WhseRcptLine.TESTFIELD => Table 7317 (typed_record)
- codeunit/Codeunit90.txt:1221 WhseShptLine.TESTFIELD => Table 7321 (typed_record)
- codeunit/Codeunit90.txt:2486 PurchLine.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:2694 ReturnShptLine.TESTFIELD => Table 6651 (typed_record)
- codeunit/Codeunit90.txt:2894 SalesShptLine.TESTFIELD => Table 111 (typed_record)
- codeunit/Codeunit90.txt:2957 ReturnRcptLine.TESTFIELD => Table 6661 (typed_record)
- codeunit/Codeunit90.txt:3187 GenPostingSetup.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:3190 GenPostingSetup.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:3261 GenPostingSetup.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:3264 GenPostingSetup.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:3336 GenPostingSetup.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:3344 GenPostingSetup.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:3456 Currency.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:3682 Currency.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:3693 VendPostingGr.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:3867 SourceCodeSetup.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:3988 PurchCrMemoHeader.INSERT => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:4032 BlanketOrderPurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:4033 BlanketOrderPurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:4034 BlanketOrderPurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:4477 PurchLine2.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:4485 PurchLine2.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit90.txt:4737 Location.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5307 GenPostingSetup.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5322 TempPrepmtPurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5324 TempPrepmtPurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5336 TempPrepmtPurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5339 TempPrepmtPurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5340 TempPrepmtPurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5344 TempPrepmtPurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5345 TempPrepmtPurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5715 PurchHeader.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5716 PurchHeader.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5717 PurchLine.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5722 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5729 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5730 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5740 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5741 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5747 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5748 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5750 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit90.txt:5787 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:105 WhseShptHeader.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:107 WhseShptHeader.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:188 SalesHeader.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:234 PurchHeader.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:263 TransHeader.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:304 ServiceHeader.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:361 SalesHeader.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5763.txt:504 ReportSelection.TESTFIELD => None (unresolved_record_receiver)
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
- codeunit/Codeunit5763.txt:1178 SalesHeader.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:48 PurchHeader.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:60 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:91 VendPostingGr.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:102 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:108 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:120 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:122 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:126 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:128 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:130 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:136 PurchLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit70.txt:146 PurchLine2.DELETE => None (unresolved_record_receiver)
- codeunit/Codeunit414.txt:141 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit415.txt:60 PurchLine.TESTFIELD => Table 39 (typed_record)
- codeunit/Codeunit416.txt:33 ServLine.TESTFIELD => Table 5902 (typed_record)
- codeunit/Codeunit80.txt:417 PurchOrderHeader.TESTFIELD => Table 38 (typed_record)
- codeunit/Codeunit80.txt:421 PurchOrderHeader.TESTFIELD => Table 38 (typed_record)
- codeunit/Codeunit80.txt:467 ICPartner.TESTFIELD => Table 413 (typed_record)
- codeunit/Codeunit80.txt:469 ICPartner.TESTFIELD => Table 413 (typed_record)
- codeunit/Codeunit80.txt:543 GLEntry.VALIDATE => Table 17 (typed_record)
- codeunit/Codeunit80.txt:544 GLEntry.VALIDATE => Table 17 (typed_record)
- codeunit/Codeunit80.txt:756 ReturnRcptHeader.INSERT => Table 6660 (typed_record)
- codeunit/Codeunit80.txt:923 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:924 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:925 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:933 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:937 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:938 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:939 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:942 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:946 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:947 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:948 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:977 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:978 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:980 DeprBook.TESTFIELD => Table 5611 (typed_record)
- codeunit/Codeunit80.txt:982 FA.TESTFIELD => Table 5600 (typed_record)
- codeunit/Codeunit80.txt:984 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:985 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:986 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:987 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:988 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:1023 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:1025 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:1026 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:1027 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:1028 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:1038 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:1092 ReturnRcptLine.TESTFIELD => Table 6661 (typed_record)
- codeunit/Codeunit80.txt:1093 ReturnRcptLine.TESTFIELD => Table 6661 (typed_record)
- codeunit/Codeunit80.txt:1094 ReturnRcptLine.TESTFIELD => Table 6661 (typed_record)
- codeunit/Codeunit80.txt:1095 ReturnRcptLine.TESTFIELD => Table 6661 (typed_record)
- codeunit/Codeunit80.txt:1096 ReturnRcptLine.TESTFIELD => Table 6661 (typed_record)
- codeunit/Codeunit80.txt:1097 ReturnRcptLine.TESTFIELD => Table 6661 (typed_record)
- codeunit/Codeunit80.txt:1098 ReturnRcptLine.TESTFIELD => Table 6661 (typed_record)
- codeunit/Codeunit80.txt:1099 ReturnRcptLine.TESTFIELD => Table 6661 (typed_record)
- codeunit/Codeunit80.txt:1188 SalesShptLine.TESTFIELD => Table 111 (typed_record)
- codeunit/Codeunit80.txt:1189 SalesShptLine.TESTFIELD => Table 111 (typed_record)
- codeunit/Codeunit80.txt:1190 SalesShptLine.TESTFIELD => Table 111 (typed_record)
- codeunit/Codeunit80.txt:1191 SalesShptLine.TESTFIELD => Table 111 (typed_record)
- codeunit/Codeunit80.txt:1192 SalesShptLine.TESTFIELD => Table 111 (typed_record)
- codeunit/Codeunit80.txt:1193 SalesShptLine.TESTFIELD => Table 111 (typed_record)
- codeunit/Codeunit80.txt:1194 SalesShptLine.TESTFIELD => Table 111 (typed_record)
- codeunit/Codeunit80.txt:1195 SalesShptLine.TESTFIELD => Table 111 (typed_record)
- codeunit/Codeunit80.txt:2934 SalesLine.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:2935 SalesLine.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:3071 SalesShptLine.TESTFIELD => Table 111 (typed_record)
- codeunit/Codeunit80.txt:3131 ReturnRcptLine.TESTFIELD => Table 6661 (typed_record)
- codeunit/Codeunit80.txt:3353 GenPostingSetup.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:3379 GenPostingSetup.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:3406 GenPostingSetup.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:3414 GenPostingSetup.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:3535 Currency.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:3759 Currency.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:3770 CustPostingGr.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:3998 SourceCodeSetup.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:4166 BlanketOrderSalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:4167 BlanketOrderSalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:4168 BlanketOrderSalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:4586 SalesLine.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:4587 SalesLine2.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:4594 SalesLine2.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:4849 Location.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5467 GenPostingSetup.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5481 TempPrepmtSalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5483 TempPrepmtSalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5495 TempPrepmtSalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5498 TempPrepmtSalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5500 TempPrepmtSalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5504 TempPrepmtSalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5505 TempPrepmtSalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5872 SalesLine.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5874 SalesLine.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5875 SalesLine.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5891 SalesHeader.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5892 SalesHeader.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5893 SalesLine.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5898 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5905 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5906 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5916 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5917 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5923 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5924 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5926 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5961 TempICGenJnlLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:6702 AsmHeader.TESTFIELD => Table 900 (typed_record)
- codeunit/Codeunit80.txt:6791 SalesShptLine2.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit5704.txt:95 InvtSetup.TESTFIELD => Table 313 (typed_record)
- codeunit/Codeunit5704.txt:228 Item.TESTFIELD => Table 27 (typed_record)
- codeunit/Codeunit5704.txt:278 WhseShptLine.TESTFIELD => Table 7321 (typed_record)
- codeunit/Codeunit5704.txt:329 TransLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit5980.txt:85 ServiceHeader.VALIDATE => Table 5900 (typed_record)
- codeunit/Codeunit5980.txt:88 ServiceHeader.VALIDATE => Table 5900 (typed_record)
- codeunit/Codeunit5980.txt:279 SourceCodeSetup.TESTFIELD => None (unresolved_record_receiver)

## Branch-associated source effects (static containment, not executed paths)
- codeunit/Codeunit90.txt:82 [if_true @80] PostingDateExists AND (ReplacePostingDate OR ("Posting Date" = 0D)) => VALIDATE("Currency Code");
- codeunit/Codeunit90.txt:86 [if_true @85] PostingDateExists AND (ReplaceDocumentDate OR ("Document Date" = 0D)) => VALIDATE("Document Date",PostingDate);
- codeunit/Codeunit90.txt:91 [if_true @90] ("No. Printed" = 0) OR ("On Hold" <> '') => ERROR(Text063);
- codeunit/Codeunit90.txt:106 [if_true @104] Rec_PL.FINDSET => Rec_PL.TESTFIELD("Location Code");
- codeunit/Codeunit90.txt:109 [if_true @108] Rec_Loc.Ownership => Rec_PL.TESTFIELD(Owner);
- codeunit/Codeunit90.txt:140 [if_true @139] NOT VendorRec."Not Include Approval PO" => ERROR('Status approval belum complete');
- codeunit/Codeunit90.txt:178 [if_true @177] NOT (Receive OR Invoice OR Ship) => ERROR(
- codeunit/Codeunit90.txt:204 [if_true @203] PurchHeader2.FINDFIRST => IF NOT CONFIRM(Text052,TRUE,"No.",PurchHeader2."No.") THEN
- codeunit/Codeunit90.txt:205 [if_true @204] NOT CONFIRM(Text052,TRUE,"No.",PurchHeader2."No.") => ERROR('');
- codeunit/Codeunit90.txt:209 [if_true @208] ICInboxPurchHdr.FINDFIRST => IF NOT CONFIRM(Text053,TRUE,"No.",ICInboxPurchHdr."No.") THEN
- codeunit/Codeunit90.txt:210 [if_true @209] NOT CONFIRM(Text053,TRUE,"No.",ICInboxPurchHdr."No.") => ERROR('');
- codeunit/Codeunit90.txt:213 [if_true @212] PurchInvHdr.FINDFIRST => IF NOT CONFIRM(Text054,FALSE,PurchInvHdr."No.","No.") THEN
- codeunit/Codeunit90.txt:214 [if_true @213] NOT CONFIRM(Text054,FALSE,PurchInvHdr."No.","No.") => ERROR('');
- codeunit/Codeunit90.txt:220 [if_true @219] PurchHeader2.FINDFIRST => IF NOT CONFIRM(Text055,TRUE,PurchHeader2."No.","No.") THEN
- codeunit/Codeunit90.txt:221 [if_true @220] NOT CONFIRM(Text055,TRUE,PurchHeader2."No.","No.") => ERROR('');
- codeunit/Codeunit90.txt:225 [if_true @224] ICInboxPurchHdr.FINDFIRST => IF NOT CONFIRM(Text056,TRUE,"No.",ICInboxPurchHdr."No.") THEN
- codeunit/Codeunit90.txt:226 [if_true @225] NOT CONFIRM(Text056,TRUE,"No.",ICInboxPurchHdr."No.") => ERROR('');
- codeunit/Codeunit90.txt:229 [if_true @228] PurchInvHdr.FINDFIRST => IF NOT CONFIRM(Text057,FALSE,PurchInvHdr."No.","No.") THEN
- codeunit/Codeunit90.txt:230 [if_true @229] NOT CONFIRM(Text057,FALSE,PurchInvHdr."No.","No.") => ERROR('');
- codeunit/Codeunit90.txt:266 [if_true @265] Invoice AND NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] => TESTFIELD("Due Date");
- codeunit/Codeunit90.txt:305 [if_true @304] NOT OnlyAssgntPosting => ERROR(Text001);
- codeunit/Codeunit90.txt:322 [if_true @317] Receive AND
                       Invoice AND
                       (PurchLine."Qty. to Invoice" < => ERROR(Text002);
- codeunit/Codeunit90.txt:332 [if_true @329] ABS(PurchLine.Quantity - (PurchLine."Qty. to Invoice" + PurchLine."Quantity Invoiced")) <
           => ERROR(
- codeunit/Codeunit90.txt:347 [if_true @346] "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] => TESTFIELD("Vendor Invoice No.")
- codeunit/Codeunit90.txt:349 [if_false @346] "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] => TESTFIELD("Vendor Cr. Memo No.");
- codeunit/Codeunit90.txt:355 [if_true @352] ("Document Type" = "Document Type"::Order) OR
                   (("Document Type" = "Document Type" => TESTFIELD("Receiving No. Series");
- codeunit/Codeunit90.txt:364 [if_true @361] ("Document Type" = "Document Type"::"Return Order") OR
                   (("Document Type" = "Docum => TESTFIELD("Return Shipment No. Series");
- codeunit/Codeunit90.txt:373 [if_true @370] ("No. Series" <> '') OR
                   ("Document Type" IN ["Document Type"::Order,"Document Typ => TESTFIELD("Posting No. Series");
- codeunit/Codeunit90.txt:395 [if_true @387] PurchLine.FINDSET => SalesOrderHeader.TESTFIELD("Bill-to Customer No.");
- codeunit/Codeunit90.txt:399 [if_true @398] SalesOrderHeader."Shipping No." = '' => SalesOrderHeader.TESTFIELD("Shipping No. Series");
- codeunit/Codeunit90.txt:411 [if_true @409] ModifyHeader => COMMIT;
- codeunit/Codeunit90.txt:430 [if_true @414] PurchSetup."Calc. Inv. Discount" AND
                 (Status <> Status::Open) AND
                  => COMMIT;
- codeunit/Codeunit90.txt:439 [if_true @433] (Status = Status::Open) OR (Status = Status::"Pending Prepayment") => TESTFIELD(Status,Status::Released);
- codeunit/Codeunit90.txt:440 [if_true @433] (Status = Status::Open) OR (Status = Status::"Pending Prepayment") => Status := PrevStatus;
- codeunit/Codeunit90.txt:445 [if_true @433] (Status = Status::Open) OR (Status = Status::"Pending Prepayment") => COMMIT;
- codeunit/Codeunit90.txt:446 [if_true @433] (Status = Status::Open) OR (Status = Status::"Pending Prepayment") => Status := Status::Released;
- codeunit/Codeunit90.txt:450 [if_true @449] Receive OR Ship => ArchiveUnpostedOrder; // has a COMMIT;
- codeunit/Codeunit90.txt:453 [if_true @452] ("Buy-from IC Partner Code" <> '') AND ICPartner.GET("Buy-from IC Partner Code") => ICPartner.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit90.txt:455 [if_true @454] ("Pay-to IC Partner Code" <> '') AND ICPartner.GET("Pay-to IC Partner Code") => ICPartner.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit90.txt:478 [if_true @477] ICHandledInboxTransaction.FINDFIRST => ICHandledInboxTransaction.Status := ICHandledInboxTransaction.Status::Posted;
- codeunit/Codeunit90.txt:709 [if_false @625] "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] => PurchCrMemoHeader.INSERT(TRUE);
- codeunit/Codeunit90.txt:751 [if_true @750] PurchLine."Job No." <> '' => PurchLine.TESTFIELD("Job Task No.");
- codeunit/Codeunit90.txt:759 [if_true @756] PurchLine.Type = PurchLine.Type::"Charge (Item)" => PurchLine.TESTFIELD("Qty. to Assign");
- codeunit/Codeunit90.txt:761 [if_true @756] PurchLine.Type = PurchLine.Type::"Charge (Item)" => PurchLine.TESTFIELD(Amount);
- codeunit/Codeunit90.txt:762 [if_true @756] PurchLine.Type = PurchLine.Type::"Charge (Item)" => PurchLine.TESTFIELD("Job No.",'');
- codeunit/Codeunit90.txt:769 [if_true @768] PurchLine.Type = PurchLine.Type::"Fixed Asset" => PurchLine.TESTFIELD("Job No.",'');
- codeunit/Codeunit90.txt:770 [if_true @768] PurchLine.Type = PurchLine.Type::"Fixed Asset" => PurchLine.TESTFIELD("Depreciation Book Code");
- codeunit/Codeunit90.txt:771 [if_true @768] PurchLine.Type = PurchLine.Type::"Fixed Asset" => PurchLine.TESTFIELD("FA Posting Type");
- codeunit/Codeunit90.txt:774 [if_true @768] PurchLine.Type = PurchLine.Type::"Fixed Asset" => FA.TESTFIELD("Budgeted Asset",FALSE);
- codeunit/Codeunit90.txt:777 [if_true @775] PurchLine."Budgeted FA No." <> '' => FA.TESTFIELD("Budgeted Asset",TRUE);
- codeunit/Codeunit90.txt:780 [if_true @779] PurchLine."FA Posting Type" = PurchLine."FA Posting Type"::Maintenance => PurchLine.TESTFIELD("Insurance No.",'');
- codeunit/Codeunit90.txt:781 [if_true @779] PurchLine."FA Posting Type" = PurchLine."FA Posting Type"::Maintenance => PurchLine.TESTFIELD("Depr. until FA Posting Date",FALSE);
- codeunit/Codeunit90.txt:782 [if_true @779] PurchLine."FA Posting Type" = PurchLine."FA Posting Type"::Maintenance => PurchLine.TESTFIELD("Depr. Acquisition Cost",FALSE);
- codeunit/Codeunit90.txt:783 [if_true @779] PurchLine."FA Posting Type" = PurchLine."FA Posting Type"::Maintenance => DeprBook.TESTFIELD("G/L Integration - Maintenance",TRUE);
- codeunit/Codeunit90.txt:786 [if_true @785] PurchLine."FA Posting Type" = PurchLine."FA Posting Type"::"Acquisition Cost" => PurchLine.TESTFIELD("Maintenance Code",'');
- codeunit/Codeunit90.txt:787 [if_true @785] PurchLine."FA Posting Type" = PurchLine."FA Posting Type"::"Acquisition Cost" => DeprBook.TESTFIELD("G/L Integration - Acq. Cost",TRUE);
- codeunit/Codeunit90.txt:791 [if_true @789] PurchLine."Insurance No." <> '' => FASetup.TESTFIELD("Insurance Depr. Book",PurchLine."Depreciation Book Code");
- codeunit/Codeunit90.txt:794 [if_false @768] PurchLine.Type = PurchLine.Type::"Fixed Asset" => PurchLine.TESTFIELD("Depreciation Book Code",'');
- codeunit/Codeunit90.txt:795 [if_false @768] PurchLine.Type = PurchLine.Type::"Fixed Asset" => PurchLine.TESTFIELD("FA Posting Type",0);
- codeunit/Codeunit90.txt:796 [if_false @768] PurchLine.Type = PurchLine.Type::"Fixed Asset" => PurchLine.TESTFIELD("Maintenance Code",'');
- codeunit/Codeunit90.txt:797 [if_false @768] PurchLine.Type = PurchLine.Type::"Fixed Asset" => PurchLine.TESTFIELD("Insurance No.",'');
- codeunit/Codeunit90.txt:798 [if_false @768] PurchLine.Type = PurchLine.Type::"Fixed Asset" => PurchLine.TESTFIELD("Depr. until FA Posting Date",FALSE);
- codeunit/Codeunit90.txt:799 [if_false @768] PurchLine.Type = PurchLine.Type::"Fixed Asset" => PurchLine.TESTFIELD("Depr. Acquisition Cost",FALSE);
- codeunit/Codeunit90.txt:800 [if_false @768] PurchLine.Type = PurchLine.Type::"Fixed Asset" => PurchLine.TESTFIELD("Budgeted FA No.",'');
- codeunit/Codeunit90.txt:801 [if_false @768] PurchLine.Type = PurchLine.Type::"Fixed Asset" => PurchLine.TESTFIELD("FA Posting Date",0D);
- codeunit/Codeunit90.txt:802 [if_false @768] PurchLine.Type = PurchLine.Type::"Fixed Asset" => PurchLine.TESTFIELD("Salvage Value",0);
- codeunit/Codeunit90.txt:803 [if_false @768] PurchLine.Type = PurchLine.Type::"Fixed Asset" => PurchLine.TESTFIELD("Duplicate in Depreciation Book",'');
- codeunit/Codeunit90.txt:804 [if_false @768] PurchLine.Type = PurchLine.Type::"Fixed Asset" => PurchLine.TESTFIELD("Use Duplication List",FALSE);
- codeunit/Codeunit90.txt:809 [case_arm @807] "Document Type" = "Document Type"::Order => PurchLine.TESTFIELD("Return Qty. to Ship",0);
- codeunit/Codeunit90.txt:813 [if_true @812] PurchLine."Receipt No." = '' => PurchLine.TESTFIELD("Qty. to Receive",PurchLine.Quantity);
- codeunit/Codeunit90.txt:814 [case_arm @807] "Document Type" = "Document Type"::Invoice => PurchLine.TESTFIELD("Return Qty. to Ship",0);
- codeunit/Codeunit90.txt:815 [case_arm @807] "Document Type" = "Document Type"::Invoice => PurchLine.TESTFIELD("Qty. to Invoice",PurchLine.Quantity);
- codeunit/Codeunit90.txt:818 [case_arm @807] "Document Type" = "Document Type"::"Return Order" => PurchLine.TESTFIELD("Qty. to Receive",0);
- codeunit/Codeunit90.txt:822 [if_true @821] PurchLine."Return Shipment No." = '' => PurchLine.TESTFIELD("Return Qty. to Ship",PurchLine.Quantity);
- codeunit/Codeunit90.txt:823 [case_arm @807] "Document Type" = "Document Type"::"Credit Memo" => PurchLine.TESTFIELD("Qty. to Receive",0);
- codeunit/Codeunit90.txt:824 [case_arm @807] "Document Type" = "Document Type"::"Credit Memo" => PurchLine.TESTFIELD("Qty. to Invoice",PurchLine.Quantity);
- codeunit/Codeunit90.txt:865 [if_true @864] PurchLine.Quantity <> 0 => PurchLine.TESTFIELD("No.");
- codeunit/Codeunit90.txt:866 [if_true @864] PurchLine.Quantity <> 0 => PurchLine.TESTFIELD(Type);
- codeunit/Codeunit90.txt:867 [if_true @864] PurchLine.Quantity <> 0 => PurchLine.TESTFIELD("Gen. Bus. Posting Group");
- codeunit/Codeunit90.txt:868 [if_true @864] PurchLine.Quantity <> 0 => PurchLine.TESTFIELD("Gen. Prod. Posting Group");
- codeunit/Codeunit90.txt:871 [if_false @864] PurchLine.Quantity <> 0 => PurchLine.TESTFIELD(Amount,0);
- codeunit/Codeunit90.txt:926 [if_true @902] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Return Qty. to Ship") => ReturnShptLine.TESTFIELD("Buy-from Vendor No.",PurchLine."Buy-from Vendor No.");
- codeunit/Codeunit90.txt:927 [if_true @902] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Return Qty. to Ship") => ReturnShptLine.TESTFIELD(Type,PurchLine.Type);
- codeunit/Codeunit90.txt:928 [if_true @902] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Return Qty. to Ship") => ReturnShptLine.TESTFIELD("No.",PurchLine."No.");
- codeunit/Codeunit90.txt:929 [if_true @902] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Return Qty. to Ship") => ReturnShptLine.TESTFIELD("Gen. Bus. Posting Group",PurchLine."Gen. Bus. Posting Group");
- codeunit/Codeunit90.txt:930 [if_true @902] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Return Qty. to Ship") => ReturnShptLine.TESTFIELD("Gen. Prod. Posting Group",PurchLine."Gen. Prod. Posting Group");
- codeunit/Codeunit90.txt:931 [if_true @902] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Return Qty. to Ship") => ReturnShptLine.TESTFIELD("Job No.",PurchLine."Job No.");
- codeunit/Codeunit90.txt:932 [if_true @902] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Return Qty. to Ship") => ReturnShptLine.TESTFIELD("Unit of Measure Code",PurchLine."Unit of Measure Code");
- codeunit/Codeunit90.txt:933 [if_true @902] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Return Qty. to Ship") => ReturnShptLine.TESTFIELD("Variant Code",PurchLine."Variant Code");
- codeunit/Codeunit90.txt:934 [if_true @902] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Return Qty. to Ship") => ReturnShptLine.TESTFIELD("Prod. Order No.",PurchLine."Prod. Order No.");
- codeunit/Codeunit90.txt:978 [if_false @902] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Return Qty. to Ship") => ERROR(
- codeunit/Codeunit90.txt:985 [if_true @984] "Document Type" = "Document Type"::"Credit Memo" => ERROR(
- codeunit/Codeunit90.txt:988 [if_true @983] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Return Qty. to Ship") => ERROR(Text040);
- codeunit/Codeunit90.txt:1017 [if_true @991] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive") => PurchRcptLine.TESTFIELD("Buy-from Vendor No.",PurchLine."Buy-from Vendor No.");
- codeunit/Codeunit90.txt:1018 [if_true @991] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive") => PurchRcptLine.TESTFIELD(Type,PurchLine.Type);
- codeunit/Codeunit90.txt:1019 [if_true @991] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive") => PurchRcptLine.TESTFIELD("No.",PurchLine."No.");
- codeunit/Codeunit90.txt:1020 [if_true @991] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive") => PurchRcptLine.TESTFIELD("Gen. Bus. Posting Group",PurchLine."Gen. Bus. Posting Group");
- codeunit/Codeunit90.txt:1021 [if_true @991] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive") => PurchRcptLine.TESTFIELD("Gen. Prod. Posting Group",PurchLine."Gen. Prod. Posting Group");
- codeunit/Codeunit90.txt:1022 [if_true @991] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive") => PurchRcptLine.TESTFIELD("Job No.",PurchLine."Job No.");
- codeunit/Codeunit90.txt:1023 [if_true @991] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive") => PurchRcptLine.TESTFIELD("Unit of Measure Code",PurchLine."Unit of Measure Code");
- codeunit/Codeunit90.txt:1024 [if_true @991] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive") => PurchRcptLine.TESTFIELD("Variant Code",PurchLine."Variant Code");
- codeunit/Codeunit90.txt:1025 [if_true @991] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive") => PurchRcptLine.TESTFIELD("Prod. Order No.",PurchLine."Prod. Order No.");
- codeunit/Codeunit90.txt:1053 [if_false @991] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive") => ERROR(
- codeunit/Codeunit90.txt:1060 [if_true @1059] "Document Type" = "Document Type"::Invoice => ERROR(
- codeunit/Codeunit90.txt:1063 [if_true @1058] ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive") => ERROR(Text014);
- codeunit/Codeunit90.txt:1075 [case_arm @1071] PurchLine.Type = PurchLine.Type::"G/L Account" => GLAcc.TESTFIELD("Direct Posting");
- codeunit/Codeunit90.txt:1113 [if_true @1108] (PurchLine."Qty. to Receive" <> 0) AND
                             (PurchLine."Sales Order Line No. => DropShptPostBuffer.Quantity := PurchLine."Qty. to Receive";
- codeunit/Codeunit90.txt:1122 [case_arm @1071] PurchLine.Type = 3 => ERROR(Text015);
- codeunit/Codeunit90.txt:1182 [if_true @1174] (PurchRcptHeader."No." <> '') AND (PurchLine."Receipt No." = '') AND
                     NOT Roundi => PurchRcptLine.Quantity := TempPurchLine."Qty. to Receive";
- codeunit/Codeunit90.txt:1207 [if_true @1198] WhseReceive => WhseRcptLine.TESTFIELD("Qty. to Receive",PurchRcptLine.Quantity);
- codeunit/Codeunit90.txt:1221 [if_true @1212] WhseShip => WhseShptLine.TESTFIELD("Qty. to Ship",-PurchRcptLine.Quantity);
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
- codeunit/Codeunit414.txt:55 [if_true @54] ("Zyllem Address" = '' ) => ERROR('Maaf, Map Address masih kosong ')
- codeunit/Codeunit414.txt:74 [if_true @72] (TotalSCSalesLine <> 0) OR (TotalITSalesLine <> 0) OR ("Sales Charge Amount" <> 0) OR ("Insentif Tam => IF NOT DIALOG.CONFIRM('RSO ini memiliki Sales Charge dan Insentif Tambahan/ED, silakan periksa kembali Sales Charge dan Insentif Tambahan/ED
- codeunit/Codeunit414.txt:111 [if_true @110] Rec_SL."Shortcut Dimension 1 Code" <> '' => ERROR('Please input DIM DEPARTMENT on Sales Line %1', Rec_SL."Line No.");
- codeunit/Codeunit414.txt:116 [if_true @115] Rec_SL."Shortcut Dimension 2 Code" <> '' => ERROR('Please input DIM AREA on Sales Line %1', Rec_SL."Line No.");
- codeunit/Codeunit414.txt:120 [if_true @119] NOT Rec_DimSetEntry.FINDFIRST => ERROR('Please input DIM PRODUCTGROUP on Sales Line %1', Rec_SL."Line No.");
- codeunit/Codeunit414.txt:124 [if_true @123] NOT Rec_DimSetEntry.FINDFIRST => ERROR('Please input DIM SLSPERSON on Sales Line %1', Rec_SL."Line No.");
- codeunit/Codeunit414.txt:134 [if_true @133] NOT SalesLine.FIND('-') => ERROR(Text001,"Document Type","No.");
- codeunit/Codeunit414.txt:141 [if_true @138] SalesLine.FINDSET => SalesLine.TESTFIELD("Location Code");
- codeunit/Codeunit414.txt:157 [if_true @156] PostingDate <> "Posting Date" => VALIDATE("Posting Date",PostingDate);
- codeunit/Codeunit414.txt:161 [if_true @160] TestPrepayment(Rec) AND ("Document Type" = "Document Type"::Order) => Status := Status::"Pending Prepayment";
- codeunit/Codeunit414.txt:162 [if_true @160] TestPrepayment(Rec) AND ("Document Type" = "Document Type"::Order) => MODIFY(TRUE);
- codeunit/Codeunit414.txt:245 [if_true @242] SlsLine.FIND('-') => ERROR('End User Information must be filled');
- codeunit/Codeunit414.txt:250 [if_true @249] ApprovalManagement.TestSalesPrepayment(SalesHeader) => ERROR(STRSUBSTNO(Text004,"Document Type","No."));
- codeunit/Codeunit414.txt:253 [if_true @252] Status <> Status::"Pending Prepayment" => Status := Status::"Pending Prepayment";
- codeunit/Codeunit414.txt:255 [if_true @252] Status <> Status::"Pending Prepayment" => COMMIT;
- codeunit/Codeunit414.txt:257 [if_true @251] ("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader) => ERROR(STRSUBSTNO(Text005,"Document Type","No."));
- codeunit/Codeunit414.txt:263 [case_arm @261] Status = Status::"Pending Approval" => ERROR(Text002);
- codeunit/Codeunit414.txt:286 [if_false @280] ApprovedOnly AND TestApprovalLimit(SalesHeader) => ERROR(Text002);
- codeunit/Codeunit414.txt:288 [if_false @274] ApprovalEntry.FINDSET => ERROR(Text002);
- codeunit/Codeunit414.txt:344 [if_true @343] AppAmountLCY > UserSetup."Sales Amount Approval Limit" => ERROR(Text002);
- codeunit/Codeunit414.txt:417 [if_true @416] (recSalesHeader."Shortcut Dimension 1 Code" = '') => ERROR('Dept. Code masih kosong');
- codeunit/Codeunit415.txt:41 [if_true @39] ("Gen. Bus. Posting Group" IN ['P-LOKAL']) => MODIFY(TRUE);
- codeunit/Codeunit415.txt:53 [if_true @52] NOT PurchLine.FIND('-') => ERROR(Text001,"Document Type","No.");
- codeunit/Codeunit415.txt:60 [if_true @57] PurchLine.FIND('-') => PurchLine.TESTFIELD("Location Code");
- codeunit/Codeunit415.txt:76 [if_true @75] PostingDate <> "Posting Date" => VALIDATE("Posting Date",PostingDate);
- codeunit/Codeunit415.txt:88 [if_true @87] TestPrepayment(Rec) AND ("Document Type" = "Document Type"::Order) => Status := Status::"Pending Prepayment";
- codeunit/Codeunit415.txt:89 [if_true @87] TestPrepayment(Rec) AND ("Document Type" = "Document Type"::Order) => MODIFY(TRUE);
- codeunit/Codeunit415.txt:204 [if_true @203] (PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL') => ERROR('Untuk reopen PO ini silakan terlebih dahulu minta reject kepada %1',PurchHeader."Approval Now" );
- codeunit/Codeunit415.txt:224 [if_true @223] PurchHeader."Shortcut Dimension 1 Code"='' => ERROR('Department Code harus diisi');
- codeunit/Codeunit415.txt:240 [if_true @233] PurchLine.FINDFIRST => ERROR(Text006)
- codeunit/Codeunit415.txt:254 [if_true @253] Status <> Status::"Pending Prepayment" => Status := Status::"Pending Prepayment";
- codeunit/Codeunit415.txt:256 [if_true @253] Status <> Status::"Pending Prepayment" => COMMIT;
- codeunit/Codeunit415.txt:258 [if_true @252] ("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader) => ERROR(STRSUBSTNO(Text005,"Document Type","No."));
- codeunit/Codeunit415.txt:264 [case_arm @262] Status = Status::"Pending Approval" => ERROR(Text002);
- codeunit/Codeunit415.txt:284 [if_false @281] ApprovedOnly AND TestApprovalLimit(PurchHeader) => ERROR(Text002);
- codeunit/Codeunit415.txt:286 [if_false @275] ApprovalEntry.FINDSET => ERROR(Text002);
- codeunit/Codeunit415.txt:338 [if_true @337] AppAmountLCY > UserSetup."Purchase Amount Approval Limit" => ERROR(Text002);
- codeunit/Codeunit415.txt:384 [if_true @383] UserSetup1."E-Mail" = '' => ERROR('Email untuk user setup %1 harus diisi',UserSetup1."User ID")
- codeunit/Codeunit415.txt:387 [if_true @386] UserSetup2."E-Mail" = '' => ERROR('Email untuk user setup %1 harus diisi',UserSetup2."User ID")
- codeunit/Codeunit415.txt:403 [if_true @402] UserSetup1."E-Mail" = '' => ERROR('Email untuk user setup %1 harus diisi',UserSetup1."User ID")
- codeunit/Codeunit415.txt:406 [if_true @405] UserSetup2."E-Mail" = '' => ERROR('Email untuk user setup %1 harus diisi',UserSetup2."User ID")
- codeunit/Codeunit415.txt:434 [if_true @433] (recPurchaseHeader."Shortcut Dimension 1 Code" = '') => ERROR('Dept. Code masih kosong');
- codeunit/Codeunit416.txt:20 [if_true @19] "Document Type" = "Document Type"::Quote => TESTFIELD("Bill-to Customer No.");
- codeunit/Codeunit416.txt:26 [if_true @25] ServLine.ISEMPTY => ERROR(Text001,"Document Type","No.");
- codeunit/Codeunit416.txt:33 [if_true @31] ServLine.FINDSET => ServLine.TESTFIELD("Location Code");
- codeunit/Codeunit80.txt:90 [if_true @88] PostingDateExists AND (ReplacePostingDate OR ("Posting Date" = 0D)) => VALIDATE("Currency Code");
- codeunit/Codeunit80.txt:94 [if_true @93] PostingDateExists AND (ReplaceDocumentDate OR ("Document Date" = 0D)) => VALIDATE("Document Date",PostingDate);
- codeunit/Codeunit80.txt:152 [if_true @151] NOT (Ship OR Invoice OR Receive) => ERROR(
- codeunit/Codeunit80.txt:183 [if_false @180] LCustomer."Transaction Code" <> '' => ERROR('Kode Transaksi Customer No ' + LCustomer."No." + ' belum diisi ...');
- codeunit/Codeunit80.txt:216 [if_true @215] Invoice AND NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] => TESTFIELD("Due Date");
- codeunit/Codeunit80.txt:244 [if_true @243] Ship = FALSE => ERROR('Quantity to ship untuk item ' + SalesLine."No." +
- codeunit/Codeunit80.txt:277 [if_true @276] NOT OnlyAssgntPosting => ERROR(Text001);
- codeunit/Codeunit80.txt:291 [if_true @288] ("Document Type" = "Document Type"::Order) OR
                   (("Document Type" = "Document Type" => TESTFIELD("Shipping No. Series");
- codeunit/Codeunit80.txt:300 [if_true @297] ("Document Type" = "Document Type"::"Return Order") OR
                   (("Document Type" = "Docum => TESTFIELD("Return Receipt No. Series");
- codeunit/Codeunit80.txt:310 [if_true @309] ("No. Series" <> '') OR ("Document Type" = "Document Type"::Order) => TESTFIELD("Posting No. Series");
- codeunit/Codeunit80.txt:417 [if_true @410] Ship => PurchOrderHeader.TESTFIELD("Pay-to Vendor No.");
- codeunit/Codeunit80.txt:421 [if_true @420] PurchOrderHeader."Receiving No." = '' => PurchOrderHeader.TESTFIELD("Receiving No. Series");
- codeunit/Codeunit80.txt:440 [if_true @438] ModifyHeader => COMMIT;
- codeunit/Codeunit80.txt:459 [if_true @443] SalesSetup."Calc. Inv. Discount" AND
                 (Status <> Status::Open) AND
                  => COMMIT;
- codeunit/Codeunit80.txt:464 [if_true @463] Ship OR Receive => ArchiveUnpostedOrder; // has a COMMIT;
- codeunit/Codeunit80.txt:467 [if_true @466] ("Sell-to IC Partner Code" <> '') AND ICPartner.GET("Sell-to IC Partner Code") => ICPartner.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit80.txt:469 [if_true @468] ("Bill-to IC Partner Code" <> '') AND ICPartner.GET("Bill-to IC Partner Code") => ICPartner.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit80.txt:483 [if_true @482] ICHandledInboxTransaction.FINDFIRST => ICHandledInboxTransaction.Status := ICHandledInboxTransaction.Status::Posted;
- codeunit/Codeunit80.txt:543 [if_true @524] RECORDLEVELLOCKING => GLEntry.VALIDATE(GLEntry.Amount,(GLEntry.Amount + beamaterai));
- codeunit/Codeunit80.txt:544 [if_true @524] RECORDLEVELLOCKING => GLEntry.VALIDATE(GLEntry."Debit Amount",(GLEntry."Debit Amount" + beamaterai));
- codeunit/Codeunit80.txt:599 [if_true @598] SalesSetup."Ext. Doc. No. Mandatory" => TESTFIELD("External Document No.");
- codeunit/Codeunit80.txt:750 [if_true @749] SalesSetup."Ext. Doc. No. Mandatory" => TESTFIELD("External Document No.");
- codeunit/Codeunit80.txt:756 [if_true @731] ("Document Type" = "Document Type"::"Return Order") OR
                   (("Document Type" = "Docum => ReturnRcptHeader.INSERT(TRUE);
- codeunit/Codeunit80.txt:797 [if_true @796] SalesSetup."Ext. Doc. No. Mandatory" => TESTFIELD("External Document No.");
- codeunit/Codeunit80.txt:855 [if_true @854] SalesSetup."Ext. Doc. No. Mandatory" => TESTFIELD("External Document No.");
- codeunit/Codeunit80.txt:923 [if_true @922] SalesLine.Type = SalesLine.Type::"Charge (Item)" => SalesLine.TESTFIELD(Amount);
- codeunit/Codeunit80.txt:924 [if_true @922] SalesLine.Type = SalesLine.Type::"Charge (Item)" => SalesLine.TESTFIELD("Job No.",'');
- codeunit/Codeunit80.txt:925 [if_true @922] SalesLine.Type = SalesLine.Type::"Charge (Item)" => SalesLine.TESTFIELD("Job Contract Entry No.",0);
- codeunit/Codeunit80.txt:933 [case_arm @931] "Document Type" = "Document Type"::Order => SalesLine.TESTFIELD("Return Qty. to Receive",0);
- codeunit/Codeunit80.txt:937 [if_true @936] SalesLine."Shipment No." = '' => SalesLine.TESTFIELD("Qty. to Ship",SalesLine.Quantity);
- codeunit/Codeunit80.txt:938 [case_arm @931] "Document Type" = "Document Type"::Invoice => SalesLine.TESTFIELD("Return Qty. to Receive",0);
- codeunit/Codeunit80.txt:939 [case_arm @931] "Document Type" = "Document Type"::Invoice => SalesLine.TESTFIELD("Qty. to Invoice",SalesLine.Quantity);
- codeunit/Codeunit80.txt:942 [case_arm @931] "Document Type" = "Document Type"::"Return Order" => SalesLine.TESTFIELD("Qty. to Ship",0);
- codeunit/Codeunit80.txt:946 [if_true @945] SalesLine."Return Receipt No." = '' => SalesLine.TESTFIELD("Return Qty. to Receive",SalesLine.Quantity);
- codeunit/Codeunit80.txt:947 [case_arm @931] "Document Type" = "Document Type"::"Credit Memo" => SalesLine.TESTFIELD("Qty. to Ship",0);
- codeunit/Codeunit80.txt:948 [case_arm @931] "Document Type" = "Document Type"::"Credit Memo" => SalesLine.TESTFIELD("Qty. to Invoice",SalesLine.Quantity);
- codeunit/Codeunit80.txt:977 [if_true @976] SalesLine.Type = SalesLine.Type::"Fixed Asset" => SalesLine.TESTFIELD("Job No.",'');
- codeunit/Codeunit80.txt:978 [if_true @976] SalesLine.Type = SalesLine.Type::"Fixed Asset" => SalesLine.TESTFIELD("Depreciation Book Code");
- codeunit/Codeunit80.txt:980 [if_true @976] SalesLine.Type = SalesLine.Type::"Fixed Asset" => DeprBook.TESTFIELD("G/L Integration - Disposal",TRUE);
- codeunit/Codeunit80.txt:982 [if_true @976] SalesLine.Type = SalesLine.Type::"Fixed Asset" => FA.TESTFIELD("Budgeted Asset",FALSE);
- codeunit/Codeunit80.txt:984 [if_false @976] SalesLine.Type = SalesLine.Type::"Fixed Asset" => SalesLine.TESTFIELD("Depreciation Book Code",'');
- codeunit/Codeunit80.txt:985 [if_false @976] SalesLine.Type = SalesLine.Type::"Fixed Asset" => SalesLine.TESTFIELD("Depr. until FA Posting Date",FALSE);
- codeunit/Codeunit80.txt:986 [if_false @976] SalesLine.Type = SalesLine.Type::"Fixed Asset" => SalesLine.TESTFIELD("FA Posting Date",0D);
- codeunit/Codeunit80.txt:987 [if_false @976] SalesLine.Type = SalesLine.Type::"Fixed Asset" => SalesLine.TESTFIELD("Duplicate in Depreciation Book",'');
- codeunit/Codeunit80.txt:988 [if_false @976] SalesLine.Type = SalesLine.Type::"Fixed Asset" => SalesLine.TESTFIELD("Use Duplication List",FALSE);
- codeunit/Codeunit80.txt:1023 [if_true @1022] SalesLine.Quantity = 0 => SalesLine.TESTFIELD(Amount,0)
- codeunit/Codeunit80.txt:1025 [if_false @1022] SalesLine.Quantity = 0 => SalesLine.TESTFIELD("No.");
- codeunit/Codeunit80.txt:1026 [if_false @1022] SalesLine.Quantity = 0 => SalesLine.TESTFIELD(Type);
- codeunit/Codeunit80.txt:1027 [if_false @1022] SalesLine.Quantity = 0 => SalesLine.TESTFIELD("Gen. Bus. Posting Group");
- codeunit/Codeunit80.txt:1028 [if_false @1022] SalesLine.Quantity = 0 => SalesLine.TESTFIELD("Gen. Prod. Posting Group");
- codeunit/Codeunit80.txt:1038 [if_true @1037] SalesLine.Type <> SalesLine.Type::Item => SalesLine.TESTFIELD("Drop Shipment",FALSE);
- codeunit/Codeunit80.txt:1040 [if_true @1039] (SalesLine."Qty. to Ship" <> 0) AND (SalesLine."Purch. Order Line No." = 0) => ERROR(
- codeunit/Codeunit80.txt:1092 [if_true @1068] ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Return Qty. to Receive") => ReturnRcptLine.TESTFIELD("Sell-to Customer No.",SalesLine."Sell-to Customer No.");
- codeunit/Codeunit80.txt:1093 [if_true @1068] ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Return Qty. to Receive") => ReturnRcptLine.TESTFIELD(Type,SalesLine.Type);
- codeunit/Codeunit80.txt:1094 [if_true @1068] ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Return Qty. to Receive") => ReturnRcptLine.TESTFIELD("No.",SalesLine."No.");
- codeunit/Codeunit80.txt:1095 [if_true @1068] ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Return Qty. to Receive") => ReturnRcptLine.TESTFIELD("Gen. Bus. Posting Group",SalesLine."Gen. Bus. Posting Group");
- codeunit/Codeunit80.txt:1096 [if_true @1068] ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Return Qty. to Receive") => ReturnRcptLine.TESTFIELD("Gen. Prod. Posting Group",SalesLine."Gen. Prod. Posting Group");
- codeunit/Codeunit80.txt:1097 [if_true @1068] ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Return Qty. to Receive") => ReturnRcptLine.TESTFIELD("Job No.",SalesLine."Job No.");
- codeunit/Codeunit80.txt:1098 [if_true @1068] ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Return Qty. to Receive") => ReturnRcptLine.TESTFIELD("Unit of Measure Code",SalesLine."Unit of Measure Code");
- codeunit/Codeunit80.txt:1099 [if_true @1068] ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Return Qty. to Receive") => ReturnRcptLine.TESTFIELD("Variant Code",SalesLine."Variant Code");
- codeunit/Codeunit80.txt:1145 [if_false @1068] ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Return Qty. to Receive") => ERROR(
- codeunit/Codeunit80.txt:1152 [if_true @1151] "Document Type" = "Document Type"::"Credit Memo" => ERROR(
- codeunit/Codeunit80.txt:1155 [if_true @1150] ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Return Qty. to Receive") => ERROR(Text037);
- codeunit/Codeunit80.txt:1188 [if_true @1178] SalesShptLine.FINDFIRST => SalesShptLine.TESTFIELD("Sell-to Customer No.",SalesLine."Sell-to Customer No.");
- codeunit/Codeunit80.txt:1189 [if_true @1178] SalesShptLine.FINDFIRST => SalesShptLine.TESTFIELD(Type,SalesLine.Type);
- codeunit/Codeunit80.txt:1190 [if_true @1178] SalesShptLine.FINDFIRST => SalesShptLine.TESTFIELD("No.",SalesLine."No.");
- codeunit/Codeunit80.txt:1191 [if_true @1178] SalesShptLine.FINDFIRST => SalesShptLine.TESTFIELD("Gen. Bus. Posting Group",SalesLine."Gen. Bus. Posting Group");
- codeunit/Codeunit80.txt:1192 [if_true @1178] SalesShptLine.FINDFIRST => SalesShptLine.TESTFIELD("Gen. Prod. Posting Group",SalesLine."Gen. Prod. Posting Group");
- codeunit/Codeunit80.txt:1193 [if_true @1178] SalesShptLine.FINDFIRST => SalesShptLine.TESTFIELD("Job No.",SalesLine."Job No.");
- codeunit/Codeunit80.txt:1194 [if_true @1178] SalesShptLine.FINDFIRST => SalesShptLine.TESTFIELD("Unit of Measure Code",SalesLine."Unit of Measure Code");
- codeunit/Codeunit80.txt:1195 [if_true @1178] SalesShptLine.FINDFIRST => SalesShptLine.TESTFIELD("Variant Code",SalesLine."Variant Code");
- codeunit/Codeunit80.txt:1225 [if_false @1178] SalesShptLine.FINDFIRST => ERROR(
- codeunit/Codeunit80.txt:2849 [if_true @2848] CheckApplFromItemEntry AND (NOT IsServiceItem) => TESTFIELD("Appl.-from Item Entry");
- codeunit/Codeunit80.txt:2892 [if_true @2890] TempItemChargeAssgntSales.FINDSET => TESTFIELD("Allow Item Charge Assignment");
- codeunit/Codeunit80.txt:3070 [if_true @3067] NOT SalesShptLine.GET(
           TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAssg => ERROR(Text013);
- codeunit/Codeunit80.txt:3083 [if_true @3079] NOT ItemTrackingMgt.CollectItemEntryRelation(TempItemLedgEntry,
             DATABASE::"Sales Shipme => ERROR(Text040);
- codeunit/Codeunit80.txt:3130 [if_true @3127] NOT ReturnRcptLine.GET(
           TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAss => ERROR(Text013);
- codeunit/Codeunit80.txt:3143 [if_true @3139] NOT ItemTrackingMgt.CollectItemEntryRelation(TempItemLedgEntry,
             DATABASE::"Return Recei => ERROR(Text040);
- codeunit/Codeunit80.txt:3353 [if_true @3350] (InvPostingBuffer[1].Amount <> 0) OR
           (InvPostingBuffer[1]."Amount (ACY)" <> 0) => GenPostingSetup.TESTFIELD("Sales Inv. Disc. Account");
- codeunit/Codeunit80.txt:3379 [if_true @3376] (InvPostingBuffer[1].Amount <> 0) OR
           (InvPostingBuffer[1]."Amount (ACY)" <> 0) => GenPostingSetup.TESTFIELD("Sales Line Disc. Account");
- codeunit/Codeunit80.txt:3406 [if_true @3405] SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::" => GenPostingSetup.TESTFIELD("Sales Credit Memo Account");
- codeunit/Codeunit80.txt:3414 [if_false @3405] SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::" => GenPostingSetup.TESTFIELD("Sales Account");
- codeunit/Codeunit80.txt:3465 [if_true @3450] InvPostingBuffer[2].FIND => InvPostingBuffer[2].Quantity :=
- codeunit/Codeunit80.txt:3770 [if_true @3768] InvoiceRoundingAmount <> 0 => CustPostingGr.TESTFIELD("Invoice Rounding Account");
- codeunit/Codeunit80.txt:3780 [if_false @3775] UseTempData => VALIDATE(Type,Type::"G/L Account");
- codeunit/Codeunit80.txt:3782 [if_true @3768] InvoiceRoundingAmount <> 0 => VALIDATE("No.",CustPostingGr."Invoice Rounding Account");
- codeunit/Codeunit80.txt:3783 [if_true @3768] InvoiceRoundingAmount <> 0 => VALIDATE(Quantity,1);
- codeunit/Codeunit80.txt:3785 [if_true @3784] "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] => VALIDATE("Return Qty. to Receive",Quantity)
- codeunit/Codeunit80.txt:3787 [if_false @3784] "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] => VALIDATE("Qty. to Ship",Quantity);
- codeunit/Codeunit80.txt:3789 [if_true @3788] SalesHeader."Prices Including VAT" => VALIDATE("Unit Price",InvoiceRoundingAmount)
- codeunit/Codeunit80.txt:3791 [if_false @3788] SalesHeader."Prices Including VAT" => VALIDATE(
- codeunit/Codeunit80.txt:3797 [if_true @3768] InvoiceRoundingAmount <> 0 => VALIDATE("Amount Including VAT",InvoiceRoundingAmount);
- codeunit/Codeunit80.txt:4059 [if_true @4058] ("Prepayment No. Series" <> '') AND ("Prepayment No." <> '') => TESTFIELD("Document Type","Document Type"::Order);
- codeunit/Codeunit80.txt:4073 [if_true @4072] ("Prepmt. Cr. Memo No. Series" <> '') AND ("Prepmt. Cr. Memo No." <> '') => TESTFIELD("Document Type","Document Type"::Order);
- codeunit/Codeunit80.txt:4166 [if_true @4162] BlanketOrderSalesLine.GET(
             BlanketOrderSalesLine."Document Type"::"Blanket Order",Sales => BlanketOrderSalesLine.TESTFIELD(Type,SalesLine.Type);
- codeunit/Codeunit80.txt:4167 [if_true @4162] BlanketOrderSalesLine.GET(
             BlanketOrderSalesLine."Document Type"::"Blanket Order",Sales => BlanketOrderSalesLine.TESTFIELD("No.",SalesLine."No.");
- codeunit/Codeunit80.txt:4168 [if_true @4162] BlanketOrderSalesLine.GET(
             BlanketOrderSalesLine."Document Type"::"Blanket Order",Sales => BlanketOrderSalesLine.TESTFIELD("Sell-to Customer No.",SalesLine."Sell-to Customer No.");
- codeunit/Codeunit80.txt:4319 [if_true @4318] SalesHeader."Shortcut Dimension 1 Code" <> SalesLine2."Shortcut Dimension 1 Code" => ERROR('Check %1 dimension in line no. %2',SalesHeader.FIELDNAME("Shortcut Dimension 1 Code"),SalesLine2."Line No."); //T28.02
- codeunit/Codeunit80.txt:4328 [if_true @4327] NOT DimMgt.CheckDimIDComb(SalesHeader."Dimension Set ID") => ERROR(
- codeunit/Codeunit80.txt:4334 [if_true @4333] NOT DimMgt.CheckDimIDComb(SalesLine."Dimension Set ID") => ERROR(
- codeunit/Codeunit80.txt:4354 [if_true @4353] NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesHeader."Dimension Set ID") => ERROR(
- codeunit/Codeunit80.txt:4363 [if_true @4362] NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesLine2."Dimension Set ID") => ERROR(
- codeunit/Codeunit80.txt:4441 [if_true @4438] NOT
                     SalesShptLine.GET(SalesOrderInvLine2."Shipment No.",SalesOrderInvLine2."Shi => ERROR(Text013);
- codeunit/Codeunit80.txt:4449 [if_true @4446] NOT
                     ReturnRcptLine.GET(SalesOrderInvLine2."Return Receipt No.",SalesOrderInvLin => ERROR(Text037);
- codeunit/Codeunit80.txt:4586 [if_true @4585] SalesLine2."Qty. to Invoice" <> 0 => SalesLine.TESTFIELD("Job No.",'');
- codeunit/Codeunit80.txt:4587 [if_true @4585] SalesLine2."Qty. to Invoice" <> 0 => SalesLine2.TESTFIELD("Job Contract Entry No.",0);
- codeunit/Codeunit80.txt:4594 [if_true @4588] (SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND
             ((SalesHeade => SalesLine2.TESTFIELD("Line Amount");
- codeunit/Codeunit80.txt:4614 [if_true @4611] ABS(SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") >
             ABS(SalesLine2."Qty. to => ERROR(Text032,
- codeunit/Codeunit80.txt:4634 [if_true @4633] SalesLine3.Quantity = SalesLine3."Quantity Invoiced" => ERROR(Text034,SalesLine3.TABLECAPTION,
- codeunit/Codeunit80.txt:4648 [if_true @4645] (SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") <
             (SalesLine2."Qty. to Invoi => ERROR(Text052,SalesLine2."No.");
- codeunit/Codeunit80.txt:4670 [if_true @4669] QtyNeeded > 0 => ERROR(Text053,SalesLine2."No.");
- codeunit/Codeunit80.txt:4699 [if_true @4698] InvoiceEverything AND AssignError => ERROR(Text033);
- codeunit/Codeunit80.txt:4849 [if_true @4848] Location."Directed Put-away and Pick" => Location.TESTFIELD("Adjustment Bin Code");
- codeunit/Codeunit80.txt:4852 [if_true @4851] ShowError => ERROR(
- codeunit/Codeunit80.txt:5057 [if_true @5056] TrackingQtyToHandle <> SalesLineQtyToHandle => ERROR(STRSUBSTNO(Text046,ErrorFieldCaption));
- codeunit/Codeunit80.txt:5282 [if_true @5281] TempTrackingSpecification2."Quantity (Base)" / QtyToBeShippedBase < 0 => ERROR(Text043);
- codeunit/Codeunit80.txt:5331 [if_true @5330] -TempTrackingSpecification2."Quantity (Base)" / QtyToBeShippedBase < 0 => ERROR(Text043);
- codeunit/Codeunit80.txt:5340 [if_true @5339] RemainingQuantity <> 0 => ERROR(Text044);
- codeunit/Codeunit80.txt:5431 [if_true @5425] FIND('-') => VALIDATE("Qty. to Invoice","Qty. Shipped Not Invoiced");
- codeunit/Codeunit80.txt:5467 [if_true @5463] ("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen.  => GenPostingSetup.TESTFIELD("Sales Prepayments Account");
- codeunit/Codeunit80.txt:5481 [if_true @5476] TempLineFound => TempPrepmtSalesLine.VALIDATE(
- codeunit/Codeunit80.txt:5483 [if_true @5476] TempLineFound => TempPrepmtSalesLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");
- codeunit/Codeunit80.txt:5495 [if_true @5494] CompleteFunctionality => TempPrepmtSalesLine.VALIDATE(Type,TempPrepmtSalesLine.Type::"G/L Account")
- codeunit/Codeunit80.txt:5498 [if_false @5476] TempLineFound => TempPrepmtSalesLine.VALIDATE("No.",GenPostingSetup."Sales Prepayments Account");
- codeunit/Codeunit80.txt:5500 [if_false @5476] TempLineFound => TempPrepmtSalesLine.VALIDATE(Quantity,-1);
- codeunit/Codeunit80.txt:5504 [if_false @5476] TempLineFound => TempPrepmtSalesLine.VALIDATE("Unit Price","Prepmt Amt to Deduct");
- codeunit/Codeunit80.txt:5505 [if_false @5476] TempLineFound => TempPrepmtSalesLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");
- codeunit/Codeunit80.txt:5872 [if_true @5869] (SalesHeader."Document Type" <> SalesHeader."Document Type"::Invoice) AND
         (SalesHeader."Doc => SalesLine.TESTFIELD("Job Contract Entry No.",0);
- codeunit/Codeunit80.txt:5923 [if_true @5922] Vend.FINDFIRST => TempICGenJnlLine.VALIDATE("Bal. Gen. Bus. Posting Group",Vend."Gen. Bus. Posting Group");
- codeunit/Codeunit80.txt:5924 [if_true @5922] Vend.FINDFIRST => TempICGenJnlLine.VALIDATE("Bal. VAT Bus. Posting Group",Vend."VAT Bus. Posting Group");
- codeunit/Codeunit80.txt:6031 [if_true @6030] TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct => ERROR(STRSUBSTNO(Text050,SalesLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));
- codeunit/Codeunit80.txt:6036 [if_true @6033] (TempTotalSalesLine."Qty. to Invoice" = SalesLine2.Quantity - SalesLine2."Quantity Invoiced") AND
   => ERROR(STRSUBSTNO(Text051,SalesLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));
- codeunit/Codeunit80.txt:6082 [if_true @6080] NOT SalesLine.ISEMPTY => COMMIT;
- codeunit/Codeunit80.txt:6702 [if_true @6694] SalesLine.AsmToOrderExists(AsmHeader) => AsmHeader.TESTFIELD("Remaining Quantity (Base)",0);
- codeunit/Codeunit80.txt:6907 [if_true @6903] NOT CONFIRM(
               Text062Qst,FALSE,FIELDCAPTION("No."),Item."No.",FIELDCAPTION("Location C => ERROR('');
- codeunit/Codeunit80.txt:7775 [if_true @7774] (sls_header."Shortcut Dimension 1 Code" = '') => ERROR('Dept. Code masih kosong');
- codeunit/Codeunit80.txt:7788 [if_true @7787] recSalesHeader.COUNT > 0 => ERROR('Dept Code kepala 4 baru digunakan mulai 2 Jan 2017');
- codeunit/Codeunit80.txt:7797 [if_true @7796] recSalesHeader.COUNT > 0 => ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');
- codeunit/Codeunit5704.txt:30 [if_true @29] Status = Status::Open => ERROR('Status must be Released.');
- codeunit/Codeunit5704.txt:33 [if_true @29] Status = Status::Open => Status := Status::Open;
- codeunit/Codeunit5704.txt:35 [if_true @29] Status = Status::Open => COMMIT;
- codeunit/Codeunit5704.txt:36 [if_true @29] Status = Status::Open => Status := Status::Released;
- codeunit/Codeunit5704.txt:56 [if_true @54] ("Transfer Type" = "Transfer Type"::Loan) => TESTFIELD("Salesperson Code");
- codeunit/Codeunit5704.txt:57 [if_true @54] ("Transfer Type" = "Transfer Type"::Loan) => TESTFIELD("Purchaser Code");
- codeunit/Codeunit5704.txt:66 [if_true @65] NOT GetShippingAdvice => ERROR(Text008);
- codeunit/Codeunit5704.txt:76 [if_true @75] TransLine.ISEMPTY => ERROR(Text001);
- codeunit/Codeunit5704.txt:228 [if_true @226] TransLine."Item No." <> '' => Item.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit5704.txt:278 [if_true @270] WhseShip => WhseShptLine.TESTFIELD("Qty. to Ship",TransShptLine.Quantity);
- codeunit/Codeunit5704.txt:311 [if_true @301] TransLine.FIND('-') => TransLine2.Quantity := TransLine."Qty. to Ship";
- codeunit/Codeunit5704.txt:329 [if_true @301] TransLine.FIND('-') => TransLine.VALIDATE("Quantity Shipped",TransLine."Quantity Shipped" + TransLine."Qty. to Ship");
- codeunit/Codeunit5704.txt:358 [if_true @357] NOT InvtPickPutaway => COMMIT;
- codeunit/Codeunit5704.txt:528 [if_true @527] NOT DimMgt.CheckDimIDComb(TransferHeader."Dimension Set ID") => ERROR(
- codeunit/Codeunit5704.txt:533 [if_true @532] NOT DimMgt.CheckDimIDComb(TransferLine."Dimension Set ID") => ERROR(
- codeunit/Codeunit5704.txt:547 [if_true @546] NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferHeader."Dimension Set ID") => ERROR(Text007,TransHeader."No.",TransferLine."Line No.",DimMgt.GetDimValuePostingErr);
- codeunit/Codeunit5704.txt:551 [if_true @550] NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferLine."Dimension Set ID") => ERROR(Text007,TransHeader."No.",TransferLine."Line No.",DimMgt.GetDimValuePostingErr);
- codeunit/Codeunit5704.txt:656 [if_true @655] ShowError => ERROR(
- codeunit/Codeunit5704.txt:731 [if_true @730] Inventory <= 0 => ERROR(Text009,TransLine."Item No.");
- codeunit/Codeunit5980.txt:85 [if_true @83] PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D)) => ServiceHeader.VALIDATE("Currency Code");
- codeunit/Codeunit5980.txt:88 [if_true @87] PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D)) => ServiceHeader.VALIDATE("Document Date",PostingDate);
- codeunit/Codeunit5980.txt:215 [if_true @214] NOT (PassedShip OR PassedInvoice OR PassedConsume) => ERROR(Text001);
- codeunit/Codeunit5980.txt:218 [if_true @217] Invoice AND ("Document Type" <> "Document Type"::"Credit Memo") => TESTFIELD("Due Date");

## Procedure-local source order (not runtime execution order)
### Codeunit 90 / OnRun
Source: codeunit/Codeunit90.txt
- L71 [conditional_branch] IF PurchLine.FINDFIRST THEN
- L73 [conditional_branch] IF PurchLine."Line Discount %" < 0 THEN
- L74 [validation] ERROR('Line Discount tidak boleh minus');
- L80 [conditional_branch] IF PostingDateExists AND (ReplacePostingDate OR ("Posting Date" = 0D)) THEN BEGIN
- L82 [record_update] VALIDATE("Currency Code");
- L85 [conditional_branch] IF PostingDateExists AND (ReplaceDocumentDate OR ("Document Date" = 0D)) THEN
- L86 [record_update] VALIDATE("Document Date",PostingDate);
- L89 [conditional_branch] IF NOT ("Document Type" IN ["Document Type"::Invoice, "Document Type"::"Credit Memo"]) THEN
- L90 [conditional_branch] IF ("No. Printed" = 0) OR ("On Hold" <> '') THEN
- L91 [validation] ERROR(Text063);
- L104 [conditional_branch] IF Rec_PL.FINDSET THEN
- L106 [validation] Rec_PL.TESTFIELD("Location Code");
- L107 [conditional_branch] IF Rec_Loc.GET(Rec_PL."Location Code") THEN
- L108 [conditional_branch] IF Rec_Loc.Ownership THEN
- L109 [validation] Rec_PL.TESTFIELD(Owner);
- L112 [validation] TESTFIELD(Status, Status::Released);
- L116 [conditional_branch] IF PurchHeader."Document Type" = PurchHeader."Document Type"::Order THEN
- L118 [conditional_branch] IF PurchHeader."Order Date" > 012616D THEN
- L120 [conditional_branch] IF PurchHeader."Approval Now" <> 'COMPLETED APPROVAL' THEN
- L123 [conditional_branch] IF (PurchHeader."Responsibility Center"='DIVISI III') AND (PurchHeader."Buy-from Vendor No."='101') THEN
- L126 [conditional_branch] ELSE
- L131 [conditional_branch] IF RespCenter.FINDFIRST THEN
- L133 [conditional_branch] IF RespCenter."Approval PO" THEN
- L137 [conditional_branch] IF VendorRec.FINDFIRST THEN
- L139 [conditional_branch] IF NOT VendorRec."Not Include Approval PO" THEN
- L140 [validation] ERROR('Status approval belum complete');
- L150 [validation] TESTFIELD("Document Type");
- L151 [validation] TESTFIELD("Buy-from Vendor No.");
- L152 [validation] TESTFIELD("Pay-to Vendor No.");
- L153 [validation] TESTFIELD("Posting Date");
- L154 [validation] TESTFIELD("Document Date");
- L155 [conditional_branch] IF GenJnlCheckLine.DateNotAllowed("Posting Date") THEN
- L158 [conditional_branch] CASE "Document Type" OF
- L177 [conditional_branch] IF NOT (Receive OR Invoice OR Ship) THEN
- L178 [validation] ERROR(
- L185 [conditional_branch] IF Invoice THEN
- L194 [conditional_branch] IF "Pay-to Vendor No." <> "Buy-from Vendor No." THEN BEGIN
- L199 [conditional_branch] IF Invoice AND ("IC Direction" = "IC Direction"::Incoming) THEN BEGIN
- L200 [conditional_branch] IF "Document Type" = "Document Type"::Order THEN BEGIN
- L203 [conditional_branch] IF PurchHeader2.FINDFIRST THEN
- L204 [validation, conditional_branch] IF NOT CONFIRM(Text052,TRUE,"No.",PurchHeader2."No.") THEN
- L205 [validation] ERROR('');
- L208 [conditional_branch] IF ICInboxPurchHdr.FINDFIRST THEN
- L209 [validation, conditional_branch] IF NOT CONFIRM(Text053,TRUE,"No.",ICInboxPurchHdr."No.") THEN
- L210 [validation] ERROR('');
- L212 [conditional_branch] IF PurchInvHdr.FINDFIRST THEN
- L213 [validation, conditional_branch] IF NOT CONFIRM(Text054,FALSE,PurchInvHdr."No.","No.") THEN
- L214 [validation] ERROR('');
- L216 [conditional_branch] IF ("Document Type" = "Document Type"::Invoice) AND ("Vendor Order No." <> '') THEN BEGIN
- L219 [conditional_branch] IF PurchHeader2.FINDFIRST THEN
- L220 [validation, conditional_branch] IF NOT CONFIRM(Text055,TRUE,PurchHeader2."No.","No.") THEN
- L221 [validation] ERROR('');
- L224 [conditional_branch] IF ICInboxPurchHdr.FINDFIRST THEN
- L225 [validation, conditional_branch] IF NOT CONFIRM(Text056,TRUE,"No.",ICInboxPurchHdr."No.") THEN
- L226 [validation] ERROR('');
- L228 [conditional_branch] IF PurchInvHdr.FINDFIRST THEN
- L229 [validation, conditional_branch] IF NOT CONFIRM(Text057,FALSE,PurchInvHdr."No.","No.") THEN
- L230 [validation] ERROR('');
- L234 [conditional_branch] IF Invoice THEN BEGIN
- L239 [conditional_branch] IF "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"] THEN
- L250 [conditional_branch] END ELSE
- L262 [conditional_branch] IF Invoice THEN
- L265 [conditional_branch] IF Invoice AND NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN
- L266 [validation] TESTFIELD("Due Date");
- L268 [conditional_branch] IF Receive THEN BEGIN
- L273 [conditional_branch] IF "Document Type" = "Document Type"::Order THEN
- L280 [conditional_branch] IF Receive THEN
- L282 [conditional_branch] IF Receive AND NOT (WhseReceive OR WhseShip OR InvtPickPutaway) THEN
- L286 [conditional_branch] IF Ship THEN BEGIN
- L297 [conditional_branch] IF Ship THEN
- L299 [conditional_branch] IF Ship AND NOT (WhseShip OR WhseReceive OR InvtPickPutaway) THEN
- L303 [conditional_branch] IF NOT (Receive OR Invoice OR Ship) THEN
- L304 [conditional_branch] IF NOT OnlyAssgntPosting THEN
- L305 [validation] ERROR(Text001);
- L307 [conditional_branch] IF Invoice THEN BEGIN
- L312 [conditional_branch] IF PurchLine.FINDSET THEN
- L322 [validation] ERROR(Text002);
- L332 [validation] ERROR(
- L345 [conditional_branch] IF Invoice AND PurchSetup."Ext. Doc. No. Mandatory" THEN
- L346 [conditional_branch] IF "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] THEN
- L347 [validation] TESTFIELD("Vendor Invoice No.")
- L348 [conditional_branch] ELSE
- L349 [validation] TESTFIELD("Vendor Cr. Memo No.");
- L351 [conditional_branch] IF Receive AND ("Receiving No." = '') THEN
- L355 [validation] TESTFIELD("Receiving No. Series");
- L360 [conditional_branch] IF Ship AND ("Return Shipment No." = '') THEN
- L364 [validation] TESTFIELD("Return Shipment No. Series");
- L369 [conditional_branch] IF Invoice AND ("Posting No." = '') THEN BEGIN
- L373 [validation] TESTFIELD("Posting No. Series");
- L382 [conditional_branch] IF NOT ItemChargeAssgntOnly THEN BEGIN
- L387 [conditional_branch] IF PurchLine.FINDSET THEN BEGIN
- L389 [conditional_branch] IF Receive THEN
- L391 [conditional_branch] IF SalesOrderHeader."No." <> PurchLine."Sales Order No." THEN BEGIN
- L395 [validation] SalesOrderHeader.TESTFIELD("Bill-to Customer No.");
- L398 [conditional_branch] IF SalesOrderHeader."Shipping No." = '' THEN BEGIN
- L399 [validation] SalesOrderHeader.TESTFIELD("Shipping No. Series");
- L409 [conditional_branch] IF ModifyHeader THEN BEGIN
- L411 [transaction_boundary] COMMIT;
- L430 [transaction_boundary] COMMIT;
- L433 [conditional_branch] IF (Status = Status::Open) OR (Status = Status::"Pending Prepayment") THEN BEGIN
- L439 [validation] TESTFIELD(Status,Status::Released);
- L440 [state_transition] Status := PrevStatus;
- L445 [transaction_boundary] COMMIT;
- L446 [state_transition] Status := Status::Released;
- L449 [conditional_branch] IF Receive OR Ship THEN
- L450 [transaction_boundary] ArchiveUnpostedOrder; // has a COMMIT;
- L452 [conditional_branch] IF ("Buy-from IC Partner Code" <> '') AND ICPartner.GET("Buy-from IC Partner Code") THEN
- L453 [validation] ICPartner.TESTFIELD(Blocked,FALSE);
- L454 [conditional_branch] IF ("Pay-to IC Partner Code" <> '') AND ICPartner.GET("Pay-to IC Partner Code") THEN
- L455 [validation] ICPartner.TESTFIELD(Blocked,FALSE);
- L463 [conditional_branch] IF "IC Direction" = "IC Direction"::Incoming THEN BEGIN
- L464 [conditional_branch] CASE "Document Type" OF
- L477 [conditional_branch] IF ICHandledInboxTransaction.FINDFIRST THEN BEGIN
- L478 [state_transition] ICHandledInboxTransaction.Status := ICHandledInboxTransaction.Status::Posted;
- L489 [conditional_branch] IF Receive THEN BEGIN
- L493 [conditional_branch] IF DropShipOrder THEN BEGIN
- L502 [conditional_branch] IF "Document Type" = "Document Type"::Order THEN BEGIN
- L511 [conditional_branch] IF TempWhseRcptHeader."No." <> '' THEN
- L517 [conditional_branch] IF WhseRcptLineRec.FINDFIRST THEN
- L531 [conditional_branch] IF TempWhseRcptHeader."No." <> '' THEN
- L539 [conditional_branch] IF WhseRcptLineRec.FINDFIRST THEN
- L548 [conditional_branch] ELSE
- L556 [conditional_branch] IF CheckGudangWMS(PurchHeader) THEN
- L569 [conditional_branch] IF PurchSetup."Copy Comments Order to Receipt" THEN BEGIN
- L575 [conditional_branch] IF WhseReceive THEN BEGIN
- L579 [conditional_branch] IF WhseShip THEN BEGIN
- L584 [conditional_branch] IF SalesHeader.GET("Document Type",PurchLine."Sales Order No.") THEN
- L588 [conditional_branch] IF Ship THEN
- L595 [conditional_branch] IF "Document Type" = "Document Type"::"Return Order" THEN BEGIN
- L607 [conditional_branch] IF PurchSetup."Copy Cmts Ret.Ord. to Ret.Shpt" THEN BEGIN
- L613 [conditional_branch] IF WhseShip THEN BEGIN
- L617 [conditional_branch] IF WhseReceive THEN BEGIN
- L624 [conditional_branch] IF Invoice THEN
- L625 [conditional_branch] IF "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] THEN BEGIN
- L628 [conditional_branch] IF "Document Type" = "Document Type"::Order THEN BEGIN
- L634 [conditional_branch] IF WhseRcptHeader."Vendor Invoice No." <> '' THEN
- L636 [conditional_branch] IF WhseRcptHeader."Vendor Tax Invoice No." <> '' THEN                                  // BNY 20.06.14
- L639 [conditional_branch] IF GUIALLOWED THEN
- L641 [conditional_branch] END ELSE BEGIN
- L642 [conditional_branch] IF "Posting No." <> '' THEN BEGIN
- L644 [conditional_branch] IF GUIALLOWED THEN
- L663 [conditional_branch] IF PurchSetup."Copy Comments Order to Invoice" THEN BEGIN
- L672 [conditional_branch] IF TempWhseRcptHeader."No." <> '' THEN
- L680 [conditional_branch] IF WhseRcptLineRec.FINDFIRST THEN
- L684 [conditional_branch] ELSE
- L687 [conditional_branch] END ELSE BEGIN // Credit Memo
- L690 [conditional_branch] IF "Document Type" = "Document Type"::"Return Order" THEN BEGIN
- L695 [conditional_branch] IF GUIALLOWED THEN
- L697 [conditional_branch] END ELSE BEGIN
- L700 [conditional_branch] IF "Posting No." <> '' THEN BEGIN
- L702 [conditional_branch] IF GUIALLOWED THEN
- L709 [record_insert] PurchCrMemoHeader.INSERT(TRUE);
- L713 [conditional_branch] IF PurchSetup."Copy Cmts Ret.Ord. to Cr. Memo" THEN BEGIN
- L744 [conditional_branch] IF PurchLine.FINDSET THEN
- L746 [conditional_branch] IF PurchLine.Type = PurchLine.Type::Item THEN
- L750 [conditional_branch] IF PurchLine."Job No." <> '' THEN
- L751 [validation] PurchLine.TESTFIELD("Job Task No.");
- L754 [conditional_branch] IF GUIALLOWED THEN
- L756 [conditional_branch] IF PurchLine.Type = PurchLine.Type::"Charge (Item)" THEN BEGIN
- L759 [validation] PurchLine.TESTFIELD("Qty. to Assign");
- L761 [validation] PurchLine.TESTFIELD(Amount);
- L762 [validation] PurchLine.TESTFIELD("Job No.",'');
- L765 [conditional_branch] IF PurchLine.Type = PurchLine.Type::Item THEN
- L768 [conditional_branch] IF PurchLine.Type = PurchLine.Type::"Fixed Asset" THEN BEGIN
- L769 [validation] PurchLine.TESTFIELD("Job No.",'');
- L770 [validation] PurchLine.TESTFIELD("Depreciation Book Code");
- L771 [validation] PurchLine.TESTFIELD("FA Posting Type");
- L774 [validation] FA.TESTFIELD("Budgeted Asset",FALSE);
- L775 [conditional_branch] IF PurchLine."Budgeted FA No." <> '' THEN BEGIN
- L777 [validation] FA.TESTFIELD("Budgeted Asset",TRUE);
- L779 [conditional_branch] IF PurchLine."FA Posting Type" = PurchLine."FA Posting Type"::Maintenance THEN BEGIN
- L780 [validation] PurchLine.TESTFIELD("Insurance No.",'');
- L781 [validation] PurchLine.TESTFIELD("Depr. until FA Posting Date",FALSE);
- L782 [validation] PurchLine.TESTFIELD("Depr. Acquisition Cost",FALSE);
- L783 [validation] DeprBook.TESTFIELD("G/L Integration - Maintenance",TRUE);
- L785 [conditional_branch] IF PurchLine."FA Posting Type" = PurchLine."FA Posting Type"::"Acquisition Cost" THEN BEGIN
- L786 [validation] PurchLine.TESTFIELD("Maintenance Code",'');
- L787 [validation] DeprBook.TESTFIELD("G/L Integration - Acq. Cost",TRUE);
- L789 [conditional_branch] IF PurchLine."Insurance No." <> '' THEN BEGIN
- L791 [validation] FASetup.TESTFIELD("Insurance Depr. Book",PurchLine."Depreciation Book Code");
- L793 [conditional_branch] END ELSE BEGIN
- L794 [validation] PurchLine.TESTFIELD("Depreciation Book Code",'');
- L795 [validation] PurchLine.TESTFIELD("FA Posting Type",0);
- L796 [validation] PurchLine.TESTFIELD("Maintenance Code",'');
- L797 [validation] PurchLine.TESTFIELD("Insurance No.",'');
- L798 [validation] PurchLine.TESTFIELD("Depr. until FA Posting Date",FALSE);
- L799 [validation] PurchLine.TESTFIELD("Depr. Acquisition Cost",FALSE);
- L800 [validation] PurchLine.TESTFIELD("Budgeted FA No.",'');
- L801 [validation] PurchLine.TESTFIELD("FA Posting Date",0D);
- L802 [validation] PurchLine.TESTFIELD("Salvage Value",0);
- L803 [validation] PurchLine.TESTFIELD("Duplicate in Depreciation Book",'');
- L804 [validation] PurchLine.TESTFIELD("Use Duplication List",FALSE);
- L807 [conditional_branch] CASE "Document Type" OF
- L809 [validation] PurchLine.TESTFIELD("Return Qty. to Ship",0);
- L812 [conditional_branch] IF PurchLine."Receipt No." = '' THEN
- L813 [validation] PurchLine.TESTFIELD("Qty. to Receive",PurchLine.Quantity);
- L814 [validation] PurchLine.TESTFIELD("Return Qty. to Ship",0);
- L815 [validation] PurchLine.TESTFIELD("Qty. to Invoice",PurchLine.Quantity);
- L818 [validation] PurchLine.TESTFIELD("Qty. to Receive",0);
- L821 [conditional_branch] IF PurchLine."Return Shipment No." = '' THEN
- L822 [validation] PurchLine.TESTFIELD("Return Qty. to Ship",PurchLine.Quantity);
- L823 [validation] PurchLine.TESTFIELD("Qty. to Receive",0);
- L824 [validation] PurchLine.TESTFIELD("Qty. to Invoice",PurchLine.Quantity);
- L828 [conditional_branch] IF NOT (Receive OR RoundingLineInserted) THEN BEGIN
- L833 [conditional_branch] IF NOT (Ship OR RoundingLineInserted) THEN BEGIN
- L838 [conditional_branch] IF ("Document Type" = "Document Type"::Invoice) AND (PurchLine."Receipt No." <> '') THEN BEGIN
- L853 [conditional_branch] IF Invoice THEN BEGIN
- L854 [conditional_branch] IF ABS(PurchLine."Qty. to Invoice") > ABS(PurchLine.MaxQtyToInvoice) THEN
- L856 [conditional_branch] END ELSE BEGIN
- L861 [conditional_branch] IF PurchLine."Qty. to Invoice" + PurchLine."Quantity Invoiced" <> PurchLine.Quantity THEN
- L864 [conditional_branch] IF PurchLine.Quantity <> 0 THEN BEGIN
- L865 [validation] PurchLine.TESTFIELD("No.");
- L866 [validation] PurchLine.TESTFIELD(Type);
- L867 [validation] PurchLine.TESTFIELD("Gen. Bus. Posting Group");
- L868 [validation] PurchLine.TESTFIELD("Gen. Prod. Posting Group");
- L870 [conditional_branch] END ELSE
- L871 [validation] PurchLine.TESTFIELD(Amount,0);
- L876 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN BEGIN
- L885 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L892 [conditional_branch] IF NOT PurchLine."Prepayment Line" THEN BEGIN
- L893 [conditional_branch] IF Invoice THEN
- L894 [conditional_branch] IF PurchLine."Qty. to Invoice" = 0 THEN
- L896 [conditional_branch] ELSE
- L901 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN BEGIN
- L902 [conditional_branch] IF ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Return Qty. to Ship") THEN BEGIN
- L904 [conditional_branch] CASE "Document Type" OF
- L918 [conditional_branch] IF ReturnShptLine.FINDSET(TRUE,FALSE) THEN BEGIN
- L921 [conditional_branch] IF TrackingSpecificationExists THEN BEGIN  // Item Tracking
- L924 [conditional_branch] END ELSE
- L926 [validation] ReturnShptLine.TESTFIELD("Buy-from Vendor No.",PurchLine."Buy-from Vendor No.");
- L927 [validation] ReturnShptLine.TESTFIELD(Type,PurchLine.Type);
- L928 [validation] ReturnShptLine.TESTFIELD("No.",PurchLine."No.");
- L929 [validation] ReturnShptLine.TESTFIELD("Gen. Bus. Posting Group",PurchLine."Gen. Bus. Posting Group");
- L930 [validation] ReturnShptLine.TESTFIELD("Gen. Prod. Posting Group",PurchLine."Gen. Prod. Posting Group");
- L931 [validation] ReturnShptLine.TESTFIELD("Job No.",PurchLine."Job No.");
- L932 [validation] ReturnShptLine.TESTFIELD("Unit of Measure Code",PurchLine."Unit of Measure Code");
- L933 [validation] ReturnShptLine.TESTFIELD("Variant Code",PurchLine."Variant Code");
- L934 [validation] ReturnShptLine.TESTFIELD("Prod. Order No.",PurchLine."Prod. Order No.");
- L935 [conditional_branch] IF PurchLine."Qty. to Invoice" * ReturnShptLine.Quantity > 0 THEN
- L937 [conditional_branch] IF TrackingSpecificationExists THEN BEGIN  // Item Tracking
- L940 [conditional_branch] END ELSE BEGIN
- L951 [conditional_branch] IF TrackingSpecificationExists THEN
- L965 [conditional_branch] IF PurchLine.Type = PurchLine.Type::Item THEN
- L971 [conditional_branch] IF TrackingSpecificationExists THEN
- L973 [conditional_branch] ELSE
- L977 [conditional_branch] END ELSE
- L978 [validation] ERROR(
- L983 [conditional_branch] IF ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Return Qty. to Ship") THEN BEGIN
- L984 [conditional_branch] IF "Document Type" = "Document Type"::"Credit Memo" THEN
- L985 [validation] ERROR(
- L988 [validation] ERROR(Text040);
- L990 [conditional_branch] END ELSE BEGIN
- L991 [conditional_branch] IF ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive") THEN BEGIN
- L993 [conditional_branch] CASE "Document Type" OF
- L1008 [conditional_branch] IF PurchRcptLine.FINDSET(TRUE,FALSE) THEN BEGIN
- L1011 [conditional_branch] IF TrackingSpecificationExists THEN BEGIN
- L1014 [conditional_branch] END ELSE
- L1017 [validation] PurchRcptLine.TESTFIELD("Buy-from Vendor No.",PurchLine."Buy-from Vendor No.");
- L1018 [validation] PurchRcptLine.TESTFIELD(Type,PurchLine.Type);
- L1019 [validation] PurchRcptLine.TESTFIELD("No.",PurchLine."No.");
- L1020 [validation] PurchRcptLine.TESTFIELD("Gen. Bus. Posting Group",PurchLine."Gen. Bus. Posting Group");
- L1021 [validation] PurchRcptLine.TESTFIELD("Gen. Prod. Posting Group",PurchLine."Gen. Prod. Posting Group");
- L1022 [validation] PurchRcptLine.TESTFIELD("Job No.",PurchLine."Job No.");
- L1023 [validation] PurchRcptLine.TESTFIELD("Unit of Measure Code",PurchLine."Unit of Measure Code");
- L1024 [validation] PurchRcptLine.TESTFIELD("Variant Code",PurchLine."Variant Code");
- L1025 [validation] PurchRcptLine.TESTFIELD("Prod. Order No.",PurchLine."Prod. Order No.");
- L1032 [conditional_branch] IF TrackingSpecificationExists THEN
- L1040 [conditional_branch] IF PurchLine.Type = PurchLine.Type::Item THEN
- L1046 [conditional_branch] IF TrackingSpecificationExists THEN
- L1048 [conditional_branch] ELSE
- L1052 [conditional_branch] END ELSE
- L1053 [validation] ERROR(
- L1058 [conditional_branch] IF ABS(RemQtyToBeInvoiced) > ABS(PurchLine."Qty. to Receive") THEN BEGIN
- L1059 [conditional_branch] IF "Document Type" = "Document Type"::Invoice THEN
- L1060 [validation] ERROR(
- L1063 [validation] ERROR(Text014);
- L1067 [conditional_branch] IF TrackingSpecificationExists THEN
- L1071 [conditional_branch] CASE PurchLine.Type OF
- L1073 [conditional_branch] IF (PurchLine."No." <> '') AND NOT PurchLine."System-Created Entry" THEN BEGIN
- L1075 [validation] GLAcc.TESTFIELD("Direct Posting");
- L1076 [conditional_branch] IF (PurchLine."Job No." <> '') AND (PurchLine."Qty. to Invoice" <> 0) THEN BEGIN
- L1080 [conditional_branch] IF (PurchLine."IC Partner Code" <> '') AND Invoice THEN
- L1085 [conditional_branch] IF RemQtyToBeInvoiced <> 0 THEN
- L1092 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN BEGIN
- L1093 [conditional_branch] IF ABS(PurchLine."Return Qty. to Ship") > ABS(RemQtyToBeInvoiced) THEN
- L1100 [conditional_branch] END ELSE BEGIN
- L1101 [conditional_branch] IF ABS(PurchLine."Qty. to Receive") > ABS(RemQtyToBeInvoiced) THEN
- L1113 [state_transition] DropShptPostBuffer.Quantity := PurchLine."Qty. to Receive";
- L1122 [validation] ERROR(Text015);
- L1124 [conditional_branch] IF Invoice OR ItemChargeAssgntOnly THEN BEGIN
- L1127 [conditional_branch] IF FindTempItemChargeAssgntPurch(PurchaseLineBackup."Line No.") THEN
- L1129 [conditional_branch] IF ItemChargeAssgntOnly AND (GenJnlLineDocNo = '') THEN
- L1131 [conditional_branch] CASE TempItemChargeAssgntPurch."Applies-to Doc. Type" OF
- L1167 [conditional_branch] IF (PurchLine.Type >= PurchLine.Type::"G/L Account") AND (PurchLine."Qty. to Invoice" <> 0) THEN BEGIN
- L1182 [state_transition] PurchRcptLine.Quantity := TempPurchLine."Qty. to Receive";
- L1184 [conditional_branch] IF ABS(TempPurchLine."Qty. to Invoice") > ABS(TempPurchLine."Qty. to Receive") THEN BEGIN
- L1187 [conditional_branch] END ELSE BEGIN
- L1193 [conditional_branch] IF "Document Type" = "Document Type"::Order THEN BEGIN
- L1197 [conditional_branch] IF (PurchLine.Type = PurchLine.Type::Item) AND (TempPurchLine."Qty. to Receive" <> 0) THEN BEGIN
- L1198 [conditional_branch] IF WhseReceive THEN BEGIN
- L1207 [validation] WhseRcptLine.TESTFIELD("Qty. to Receive",PurchRcptLine.Quantity);
- L1212 [conditional_branch] IF WhseShip THEN BEGIN
- L1221 [validation] WhseShptLine.TESTFIELD("Qty. to Ship",-PurchRcptLine.Quantity);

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

### Codeunit 414 / OnRun
Source: codeunit/Codeunit414.txt
- L23 [conditional_branch] IF Status = Status::Released THEN
- L26 [conditional_branch] IF "Document Type" = "Document Type"::Quote THEN
- L27 [conditional_branch] IF CheckCustomerCreated(TRUE) THEN
- L29 [conditional_branch] ELSE
- L33 [conditional_branch] IF "Document Type" IN ["Document Type"::Order] THEN
- L39 [conditional_branch] {IF TODAY >= 090119D THEN
- L41 [conditional_branch] IF "Document Type" IN ["Document Type"::Order] THEN
- L43 [conditional_branch] IF("Zyllem Address" = '' )THEN
- L44 [validation] ERROR('Maaf, Map Address masih kosong ')
- L48 [conditional_branch] IF(NOT "Flag eCommerce") THEN
- L50 [conditional_branch] IF TODAY >= 090119D THEN
- L52 [conditional_branch] IF "Document Type" IN ["Document Type"::Order] THEN
- L54 [conditional_branch] IF("Zyllem Address" = '' )THEN
- L55 [validation] ERROR('Maaf, Map Address masih kosong ')
- L61 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order"] THEN
- L66 [conditional_branch] IF recSalesLine.FINDSET THEN
- L72 [conditional_branch] IF (TotalSCSalesLine <> 0) OR (TotalITSalesLine <> 0) OR ("Sales Charge Amount" <> 0) OR ("Insentif Tambahan Amount" <> 0) THEN
- L74 [validation, conditional_branch] IF NOT DIALOG.CONFIRM('RSO ini memiliki Sales Charge dan Insentif Tambahan/ED, silakan periksa kembali Sales Charge dan Insentif Tambahan/ED pada Header dan Line. Apakah anda ingin melanjutkan?') THEN
- L80 [validation] TESTFIELD("Sell-to Customer No.");
- L83 [validation] TESTFIELD("Payment Terms Code");
- L84 [validation] TESTFIELD("Salesperson Code");
- L85 [validation] TESTFIELD("Responsibility Center");
- L86 [validation] TESTFIELD("Location Code");
- L89 [conditional_branch] {IF "Document Type" IN ["Document Type"::Order] THEN
- L91 [conditional_branch] IF("Zyllem Address" = '' )THEN
- L92 [validation] ERROR('Maaf, Map Address masih kosong ')
- L104 [conditional_branch] IF Rec_SL.FINDSET THEN
- L109 [conditional_branch] IF NOT Rec_DimSetEntry.FINDFIRST THEN
- L110 [conditional_branch] IF Rec_SL."Shortcut Dimension 1 Code" <> '' THEN
- L111 [validation] ERROR('Please input DIM DEPARTMENT on Sales Line %1', Rec_SL."Line No.");
- L114 [conditional_branch] IF NOT Rec_DimSetEntry.FINDFIRST THEN
- L115 [conditional_branch] IF Rec_SL."Shortcut Dimension 2 Code" <> '' THEN
- L116 [validation] ERROR('Please input DIM AREA on Sales Line %1', Rec_SL."Line No.");
- L119 [conditional_branch] IF NOT Rec_DimSetEntry.FINDFIRST THEN
- L120 [validation] ERROR('Please input DIM PRODUCTGROUP on Sales Line %1', Rec_SL."Line No.");
- L123 [conditional_branch] IF NOT Rec_DimSetEntry.FINDFIRST THEN
- L124 [validation] ERROR('Please input DIM SLSPERSON on Sales Line %1', Rec_SL."Line No.");
- L133 [conditional_branch] IF NOT SalesLine.FIND('-') THEN
- L134 [validation] ERROR(Text001,"Document Type","No.");
- L136 [conditional_branch] IF InvtSetup."Location Mandatory" THEN BEGIN
- L138 [conditional_branch] IF SalesLine.FINDSET THEN
- L140 [conditional_branch] IF NOT SalesLine.IsServiceItem THEN
- L141 [validation] SalesLine.TESTFIELD("Location Code");
- L150 [conditional_branch] IF SalesSetup."Calc. Inv. Discount" THEN BEGIN
- L156 [conditional_branch] IF PostingDate <> "Posting Date" THEN
- L157 [record_update] VALIDATE("Posting Date",PostingDate);
- L160 [conditional_branch] IF TestPrepayment(Rec) AND ("Document Type" = "Document Type"::Order) THEN BEGIN
- L161 [state_transition] Status := Status::"Pending Prepayment";
- L162 [record_update] MODIFY(TRUE);
- L168 [conditional_branch] IF "Released Date Time" = 0DT THEN
- L174 [state_transition] Status := Status::Released;
- L184 [record_update] MODIFY(TRUE);
- L186 [conditional_branch] IF NotOnlyDropShipment THEN
- L187 [conditional_branch] IF "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"] THEN

### Codeunit 414 / Reopen
Source: codeunit/Codeunit414.txt
- L210 [conditional_branch] IF Status = Status::Open THEN
- L212 [state_transition] Status := Status::Open;
- L214 [conditional_branch] IF "Document Type" <> "Document Type"::Order THEN
- L221 [record_update] MODIFY(TRUE);
- L222 [conditional_branch] IF "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"] THEN

### Codeunit 414 / PerformManualRelease
Source: codeunit/Codeunit414.txt
- L236 [conditional_branch] IF "End User Information" = '' THEN
- L237 [conditional_branch] IF  "Responsibility Center" IN ['MAS JKT','KPC DAERAH'] THEN
- L242 [conditional_branch] IF SlsLine.FIND('-') THEN
- L244 [conditional_branch] IF COPYSTR(SlsLine."Item Category Code",1,3) = '103' THEN
- L245 [validation] ERROR('End User Information must be filled');
- L249 [conditional_branch] IF ApprovalManagement.TestSalesPrepayment(SalesHeader) THEN
- L250 [validation] ERROR(STRSUBSTNO(Text004,"Document Type","No."));
- L251 [conditional_branch] IF ("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader) THEN BEGIN
- L252 [conditional_branch] IF Status <> Status::"Pending Prepayment" THEN BEGIN
- L253 [state_transition] Status := Status::"Pending Prepayment";
- L255 [transaction_boundary] COMMIT;
- L257 [validation] ERROR(STRSUBSTNO(Text005,"Document Type","No."));
- L260 [conditional_branch] IF ApprovalManagement.CheckApprSalesDocument(SalesHeader) THEN BEGIN
- L261 [conditional_branch] CASE Status OF
- L263 [validation] ERROR(Text002);
- L274 [conditional_branch] IF ApprovalEntry.FINDSET THEN BEGIN
- L276 [conditional_branch] IF ApprovalEntry.Status <> ApprovalEntry.Status::Approved THEN
- L280 [conditional_branch] IF ApprovedOnly AND TestApprovalLimit(SalesHeader) THEN
- L285 [conditional_branch] ELSE
- L286 [validation] ERROR(Text002);
- L287 [conditional_branch] END ELSE
- L288 [validation] ERROR(Text002);
- L291 [conditional_branch] END ELSE
- L293 [conditional_branch] IF Status<>Status::Released THEN //----HSL

### Codeunit 414 / PerformManualReopen
Source: codeunit/Codeunit414.txt
- L305 [conditional_branch] IF ApprovalManagement.CheckApprSalesDocument(SalesHeader) THEN BEGIN
- L306 [conditional_branch] CASE Status OF
- L308 [validation] ERROR(Text003);
- L312 [conditional_branch] END ELSE

### Codeunit 414 / TestPrepayment
Source: codeunit/Codeunit414.txt
- L324 [conditional_branch] IF SalesLines.FIND('-') THEN
- L326 [conditional_branch] IF SalesLines."Prepmt. Amt. Inv." <> SalesLines."Prepmt. Line Amount" THEN

### Codeunit 414 / TestApprovalLimit
Source: codeunit/Codeunit414.txt
- L340 [conditional_branch] IF UserSetup."Unlimited Sales Approval" THEN
- L343 [conditional_branch] IF AppAmountLCY > UserSetup."Sales Amount Approval Limit" THEN
- L344 [validation] ERROR(Text002);

### Codeunit 414 / ReleaseATOs
Source: codeunit/Codeunit414.txt
- L356 [conditional_branch] IF SalesLine.FINDSET THEN
- L358 [conditional_branch] IF SalesLine.AsmToOrderExists(AsmHeader) THEN

### Codeunit 414 / ReopenATOs
Source: codeunit/Codeunit414.txt
- L371 [conditional_branch] IF SalesLine.FINDSET THEN
- L373 [conditional_branch] IF SalesLine.AsmToOrderExists(AsmHeader) THEN

### Codeunit 414 / CheckSO
Source: codeunit/Codeunit414.txt
- L385 [conditional_branch] IF "Document Type" = "Document Type"::"Return Order" THEN
- L386 [validation, conditional_branch] IF CONFIRM('Apakah RSO ini memiliki COS Pengganti ?') THEN BEGIN
- L392 [conditional_branch] IF PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK THEN
- L394 [conditional_branch] ELSE
- L399 [conditional_branch] IF Flag THEN BEGIN
- L403 [conditional_branch] END ELSE BEGIN

### Codeunit 414 / CheckDept
Source: codeunit/Codeunit414.txt
- L416 [conditional_branch] IF (recSalesHeader."Shortcut Dimension 1 Code" = '') THEN
- L417 [validation] ERROR('Dept. Code masih kosong');
- L427 [validation] ERROR('Dept Code %1 hanya bisa dipakai di tahun 2019',recSalesHeader."Shortcut Dimension 1 Code");  }

### Codeunit 415 / OnRun
Source: codeunit/Codeunit415.txt
- L27 [conditional_branch] IF Status = Status::Released THEN
- L31 [conditional_branch] IF "Document Type" IN ["Document Type"::Order] THEN
- L37 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order"] THEN
- L39 [conditional_branch] IF ("Gen. Bus. Posting Group" IN ['P-LOKAL']) THEN BEGIN
- L41 [record_update] MODIFY(TRUE);
- L46 [validation] TESTFIELD("Buy-from Vendor No.");
- L52 [conditional_branch] IF NOT PurchLine.FIND('-') THEN
- L53 [validation] ERROR(Text001,"Document Type","No.");
- L55 [conditional_branch] IF InvtSetup."Location Mandatory" THEN BEGIN
- L57 [conditional_branch] IF PurchLine.FIND('-') THEN
- L59 [conditional_branch] IF NOT PurchLine.IsServiceItem THEN
- L60 [validation] PurchLine.TESTFIELD("Location Code");
- L69 [conditional_branch] IF PurchSetup."Calc. Inv. Discount" THEN BEGIN
- L75 [conditional_branch] IF PostingDate <> "Posting Date" THEN
- L76 [record_update] VALIDATE("Posting Date",PostingDate);
- L80 [conditional_branch] IF "Approval Now" = 'COMPLETED APPROVAL' THEN
- L87 [conditional_branch] IF TestPrepayment(Rec) AND ("Document Type" = "Document Type"::Order) THEN BEGIN
- L88 [state_transition] Status := Status::"Pending Prepayment";
- L89 [record_update] MODIFY(TRUE);
- L93 [state_transition] Status := Status::Released;
- L96 [conditional_branch] IF NOT IsFromWMSGlobal THEN
- L98 [conditional_branch] IF Status = Status::Released THEN
- L109 [record_update] MODIFY(TRUE);
- L111 [conditional_branch] IF NotOnlyDropShipment THEN
- L112 [conditional_branch] IF "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"] THEN
- L116 [conditional_branch] IF Status = Status::Released THEN
- L120 [conditional_branch] IF ("Responsibility Center"='DIVISI III') AND ("Buy-from Vendor No."='101') THEN
- L123 [conditional_branch] ELSE
- L127 [conditional_branch] IF RespCenter.FINDFIRST THEN
- L129 [conditional_branch] IF RespCenter."Approval PO" THEN
- L132 [conditional_branch] IF "Document Type" = "Document Type"::Order THEN
- L134 [conditional_branch] IF UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'') THEN
- L135 [conditional_branch] IF ("Pay-to Country/Region Code" <> '') AND (Country.GET("Pay-to Country/Region Code")) AND (Country."Default User (Purchase)" <> '') THEN
- L139 [conditional_branch] IF UserSetup1."E-Mail" = '' THEN
- L140 [validation] ERROR('Email untuk user setup %1 harus diisi',UserSetup1."User ID")
- L141 [conditional_branch] ELSE
- L142 [conditional_branch] IF UserSetup2."E-Mail" = '' THEN
- L143 [validation] ERROR('Email untuk user setup %1 harus diisi',UserSetup2."User ID")
- L144 [conditional_branch] ELSE
- L146 [conditional_branch] IF STRPOS(UserSetup."E-Mail",';') <> 0 THEN
- L148 [conditional_branch] ELSE
- L152 [conditional_branch] ELSE
- L154 [conditional_branch] IF PurchSetup."Default User Purchaser" <> '' THEN
- L158 [conditional_branch] IF UserSetup1."E-Mail" = '' THEN
- L159 [validation] ERROR('Email untuk user setup %1 harus diisi',UserSetup1."User ID")
- L160 [conditional_branch] ELSE
- L161 [conditional_branch] IF UserSetup2."E-Mail" = '' THEN
- L162 [validation] ERROR('Email untuk user setup %1 harus diisi',UserSetup2."User ID")
- L163 [conditional_branch] ELSE
- L165 [conditional_branch] IF STRPOS(UserSetup."E-Mail",';') <> 0 THEN
- L167 [conditional_branch] ELSE

### Codeunit 415 / Reopen
Source: codeunit/Codeunit415.txt
- L199 [conditional_branch] IF Status = Status::Open THEN
- L203 [conditional_branch] IF (PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL') THEN
- L204 [validation] ERROR('Untuk reopen PO ini silakan terlebih dahulu minta reject kepada %1',PurchHeader."Approval Now" );
- L207 [conditional_branch] IF "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"] THEN
- L209 [state_transition] Status := Status::Open;
- L211 [record_update] MODIFY(TRUE);

### Codeunit 415 / PerformManualRelease
Source: codeunit/Codeunit415.txt
- L223 [conditional_branch] IF PurchHeader."Shortcut Dimension 1 Code"='' THEN
- L224 [validation] ERROR('Department Code harus diisi');
- L233 [conditional_branch] IF PurchLine.FINDFIRST THEN
- L237 [conditional_branch] IF ((PurchLine.Type=PurchLine.Type::Item) AND (PurchLine.Quantity>0)) THEN
- L238 [conditional_branch] IF PurchLine.Amount=0 THEN
- L239 [conditional_branch] IF PurchLine."Return Reason Code" = '' THEN
- L240 [validation] ERROR(Text006)
- L241 [conditional_branch] ELSE ;
- L250 [conditional_branch] IF ApprovalManagement.TestPurchasePrepayment(PurchHeader) THEN
- L251 [validation] ERROR(STRSUBSTNO(Text004,"Document Type","No."));
- L252 [conditional_branch] IF ("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader) THEN BEGIN
- L253 [conditional_branch] IF Status <> Status::"Pending Prepayment" THEN BEGIN
- L254 [state_transition] Status := Status::"Pending Prepayment";
- L256 [transaction_boundary] COMMIT;
- L258 [validation] ERROR(STRSUBSTNO(Text005,"Document Type","No."));
- L261 [conditional_branch] IF ApprovalManagement.CheckApprPurchaseDocument(PurchHeader) THEN BEGIN
- L262 [conditional_branch] CASE Status OF
- L264 [validation] ERROR(Text002);
- L275 [conditional_branch] IF ApprovalEntry.FINDSET THEN BEGIN
- L277 [conditional_branch] IF ApprovalEntry.Status <> ApprovalEntry.Status::Approved THEN
- L281 [conditional_branch] IF ApprovedOnly AND TestApprovalLimit(PurchHeader) THEN
- L283 [conditional_branch] ELSE
- L284 [validation] ERROR(Text002);
- L285 [conditional_branch] END ELSE
- L286 [validation] ERROR(Text002);
- L289 [conditional_branch] END ELSE

### Codeunit 415 / PerformManualReopen
Source: codeunit/Codeunit415.txt
- L299 [conditional_branch] IF ApprovalManagement.CheckApprPurchaseDocument(PurchHeader) THEN BEGIN
- L300 [conditional_branch] CASE Status OF
- L302 [validation] ERROR(Text003);
- L306 [conditional_branch] END ELSE

### Codeunit 415 / TestPrepayment
Source: codeunit/Codeunit415.txt
- L318 [conditional_branch] IF PurchaseLines.FIND('-') THEN
- L320 [conditional_branch] IF PurchaseLines."Prepmt. Amt. Inv." <> PurchaseLines."Prepmt. Line Amount" THEN

### Codeunit 415 / TestApprovalLimit
Source: codeunit/Codeunit415.txt
- L334 [conditional_branch] IF UserSetup."Unlimited Purchase Approval" THEN
- L337 [conditional_branch] IF AppAmountLCY > UserSetup."Purchase Amount Approval Limit" THEN
- L338 [validation] ERROR(Text002);

### Codeunit 415 / SendEmailPORelease
Source: codeunit/Codeunit415.txt
- L354 [conditional_branch] IF PurchHdr.Status = PurchHdr.Status::Released THEN
- L359 [conditional_branch] IF (PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101') THEN
- L362 [conditional_branch] ELSE
- L366 [conditional_branch] IF RespCenter.FINDFIRST THEN
- L368 [conditional_branch] IF RespCenter."Approval PO" THEN BEGIN
- L371 [conditional_branch] IF Vendor.FINDFIRST THEN
- L372 [conditional_branch] IF Vendor."Not Include Approval PO"=FALSE THEN
- L376 [conditional_branch] IF PurchHdr."Document Type" = PurchHdr."Document Type"::Order THEN
- L378 [conditional_branch] IF UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'') THEN
- L379 [conditional_branch] IF (PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code")) AND (Country."Default User (Purchase)" <> '') THEN
- L383 [conditional_branch] IF UserSetup1."E-Mail" = '' THEN
- L384 [validation] ERROR('Email untuk user setup %1 harus diisi',UserSetup1."User ID")
- L385 [conditional_branch] ELSE
- L386 [conditional_branch] IF UserSetup2."E-Mail" = '' THEN
- L387 [validation] ERROR('Email untuk user setup %1 harus diisi',UserSetup2."User ID")
- L388 [conditional_branch] ELSE
- L390 [conditional_branch] IF STRPOS(UserSetup."E-Mail",';') <> 0 THEN
- L392 [conditional_branch] ELSE
- L396 [conditional_branch] ELSE
- L398 [conditional_branch] IF PurchSetup."Default User Purchaser" <> '' THEN
- L402 [conditional_branch] IF UserSetup1."E-Mail" = '' THEN
- L403 [validation] ERROR('Email untuk user setup %1 harus diisi',UserSetup1."User ID")
- L404 [conditional_branch] ELSE
- L405 [conditional_branch] IF UserSetup2."E-Mail" = '' THEN
- L406 [validation] ERROR('Email untuk user setup %1 harus diisi',UserSetup2."User ID")
- L407 [conditional_branch] ELSE
- L409 [conditional_branch] IF STRPOS(UserSetup."E-Mail",';') <> 0 THEN
- L411 [conditional_branch] ELSE

### Codeunit 415 / CheckDept
Source: codeunit/Codeunit415.txt
- L433 [conditional_branch] IF (recPurchaseHeader."Shortcut Dimension 1 Code" = '') THEN
- L434 [validation] ERROR('Dept. Code masih kosong');
- L445 [validation] ERROR('Dept Code %1 hanya bisa dipakai di tahun 2019',recPurchaseHeader."Shortcut Dimension 1 Code");     }

### Codeunit 416 / OnRun
Source: codeunit/Codeunit416.txt
- L17 [conditional_branch] IF "Release Status" = "Release Status"::"Released to Ship" THEN
- L19 [conditional_branch] IF "Document Type" = "Document Type"::Quote THEN
- L20 [validation] TESTFIELD("Bill-to Customer No.");
- L25 [conditional_branch] IF ServLine.ISEMPTY THEN
- L26 [validation] ERROR(Text001,"Document Type","No.");
- L28 [conditional_branch] IF InvtSetup."Location Mandatory" THEN BEGIN
- L31 [conditional_branch] IF ServLine.FINDSET THEN
- L33 [validation] ServLine.TESTFIELD("Location Code");
- L38 [record_update] VALIDATE("Release Status","Release Status"::"Released to Ship");
- L44 [record_update] MODIFY(TRUE);
- L46 [conditional_branch] IF "Document Type" = "Document Type"::Order THEN

### Codeunit 416 / Reopen
Source: codeunit/Codeunit416.txt
- L63 [conditional_branch] IF "Release Status" = "Release Status"::Open THEN
- L65 [record_update] VALIDATE("Release Status","Release Status"::Open);
- L71 [conditional_branch] IF ServLine.FINDSET THEN
- L80 [record_update] MODIFY(TRUE);
- L81 [conditional_branch] IF "Document Type" IN ["Document Type"::Order] THEN

### Codeunit 80 / OnRun
Source: codeunit/Codeunit80.txt
- L88 [conditional_branch] IF PostingDateExists AND (ReplacePostingDate OR ("Posting Date" = 0D)) THEN BEGIN
- L90 [record_update] VALIDATE("Currency Code");
- L93 [conditional_branch] IF PostingDateExists AND (ReplaceDocumentDate OR ("Document Date" = 0D)) THEN
- L94 [record_update] VALIDATE("Document Date",PostingDate);
- L101 [validation] TESTFIELD("Document Type");
- L102 [validation] TESTFIELD("Sell-to Customer No.");
- L103 [validation] TESTFIELD("Bill-to Customer No.");
- L104 [validation] TESTFIELD("Posting Date");
- L105 [validation] TESTFIELD("Document Date");
- L109 [conditional_branch] IF ("Document Type" = "Document Type"::Order) THEN
- L110 [conditional_branch] IF Invoice AND ("Tipe FP." = "Tipe FP."::Parsial) THEN
- L111 [validation] TESTFIELD("Completely Shipped",TRUE);
- L119 [validation] TESTFIELD("Reason Code");
- L126 [validation] TESTFIELD("Reason Code");    } // tutup code karena tidak ada field "Enable GST (Australia)" di table "General Ledger Setup"
- L129 [conditional_branch] IF GenJnlCheckLine.DateNotAllowed("Posting Date") THEN
- L132 [conditional_branch] CASE "Document Type" OF
- L151 [conditional_branch] IF NOT (Ship OR Invoice OR Receive) THEN
- L152 [validation] ERROR(
- L159 [conditional_branch] IF Invoice THEN
- L170 [conditional_branch] IF "Bill-to Customer No." <> "Sell-to Customer No." THEN
- L173 [conditional_branch] IF Invoice THEN BEGIN
- L178 [conditional_branch] IF ("Code Transaction" = '') AND ("Tax Invoice No. Series"=SalesSetup."Standard Invoice Tax Nos.") THEN
- L179 [conditional_branch] IF LCustomer.GET("Sell-to Customer No.") THEN
- L180 [conditional_branch] IF LCustomer."Transaction Code" <> '' THEN
- L182 [conditional_branch] ELSE
- L183 [validation] ERROR('Kode Transaksi Customer No ' + LCustomer."No." + ' belum diisi ...');
- L192 [conditional_branch] IF "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"] THEN
- L195 [conditional_branch] IF Invoice AND (NOT Ship) AND ("Document Type" = "Document Type"::Order) THEN BEGIN
- L201 [conditional_branch] END ELSE
- L202 [conditional_branch] IF Invoice AND (NOT Receive) AND ("Document Type" = "Document Type"::"Return Order") THEN BEGIN
- L212 [conditional_branch] IF Invoice THEN
- L215 [conditional_branch] IF Invoice AND NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN
- L216 [validation] TESTFIELD("Due Date");
- L218 [conditional_branch] IF Ship THEN BEGIN
- L225 [conditional_branch] IF "Document Type" = "Document Type"::Order THEN
- L230 [conditional_branch] IF SalesLine.FINDSET THEN
- L239 [conditional_branch] IF Ship THEN
- L241 [conditional_branch] IF (SalesLine.Type = SalesLine.Type::Item) AND (SalesLine."Document Type" <> SalesLine."Document Type"::Invoice) THEN
- L243 [conditional_branch] IF Ship = FALSE THEN
- L244 [validation] ERROR('Quantity to ship untuk item ' + SalesLine."No." +
- L252 [conditional_branch] IF Ship THEN
- L254 [conditional_branch] IF Ship AND NOT (WhseShip OR WhseReceive OR InvtPickPutaway) THEN
- L258 [conditional_branch] IF Receive THEN BEGIN
- L269 [conditional_branch] IF Receive THEN
- L271 [conditional_branch] IF Receive AND NOT (WhseReceive OR WhseShip OR InvtPickPutaway) THEN
- L275 [conditional_branch] IF NOT (Ship OR Invoice OR Receive) THEN
- L276 [conditional_branch] IF NOT OnlyAssgntPosting THEN
- L277 [validation] ERROR(Text001);
- L279 [conditional_branch] IF ("Shipping Advice" = "Shipping Advice"::Complete) AND Ship THEN
- L287 [conditional_branch] IF Ship AND ("Shipping No." = '') THEN
- L291 [validation] TESTFIELD("Shipping No. Series");
- L296 [conditional_branch] IF Receive AND ("Return Receipt No." = '') THEN
- L300 [validation] TESTFIELD("Return Receipt No. Series");
- L307 [conditional_branch] IF Invoice AND ("Posting No." = '') THEN
- L309 [conditional_branch] IF ("No. Series" <> '') OR ("Document Type" = "Document Type"::Order) THEN
- L310 [validation] TESTFIELD("Posting No. Series");
- L312 [conditional_branch] IF ("No. Series" <> "Posting No. Series") OR ("Document Type" = "Document Type"::Order) THEN
- L325 [conditional_branch] IF "Tax Invoice No. Series" = SalesSetup."Standard Invoice Tax Nos." THEN  //AGC
- L330 [conditional_branch] IF "LSales Header".FIND('-') THEN
- L335 [conditional_branch] IF "LStarting Date" < "LNo. Series Line"."Starting Date" THEN
- L338 [conditional_branch] IF "LSales Header".FIND('-') THEN
- L351 [conditional_branch] IF ("Posting No." = '') THEN
- L356 [conditional_branch] IF (("Document Type" = "Document Type"::Order)OR("Document Type" = "Document Type"::Invoice)) THEN
- L360 [conditional_branch] IF ("Tax Invoice No. Series"<>'') THEN
- L365 [conditional_branch] IF "Tax Invoice No. Series" = SalesSetup."Standard Invoice Tax Nos."  THEN //AGC
- L375 [conditional_branch] ELSE IF Invoice AND ("Posting No." <> '') THEN
- L381 [conditional_branch] IF ("Tax Invoice No. Series"<>'') THEN
- L386 [conditional_branch] IF "Tax Invoice No. Series" = SalesSetup."Standard Invoice Tax Nos."  THEN //AGC
- L397 [conditional_branch] IF ("Tax Invoice No. Series" <> '') AND ("Tax Invoice No." <> '') AND ("Document Type" = "Document Type"::Order) THEN BEGIN
- L403 [conditional_branch] IF NOT ItemChargeAssgntOnly THEN BEGIN
- L408 [conditional_branch] IF NOT SalesLine.ISEMPTY THEN BEGIN
- L410 [conditional_branch] IF Ship THEN BEGIN
- L413 [conditional_branch] IF PurchOrderHeader."No." <> SalesLine."Purchase Order No." THEN BEGIN
- L417 [validation] PurchOrderHeader.TESTFIELD("Pay-to Vendor No.");
- L420 [conditional_branch] IF PurchOrderHeader."Receiving No." = '' THEN BEGIN
- L421 [validation] PurchOrderHeader.TESTFIELD("Receiving No. Series");
- L434 [conditional_branch] IF "Code Status" = '' THEN
- L438 [conditional_branch] IF ModifyHeader THEN BEGIN
- L440 [transaction_boundary] COMMIT;
- L459 [transaction_boundary] COMMIT;
- L463 [conditional_branch] IF Ship OR Receive THEN
- L464 [transaction_boundary] ArchiveUnpostedOrder; // has a COMMIT;
- L466 [conditional_branch] IF ("Sell-to IC Partner Code" <> '') AND ICPartner.GET("Sell-to IC Partner Code") THEN
- L467 [validation] ICPartner.TESTFIELD(Blocked,FALSE);
- L468 [conditional_branch] IF ("Bill-to IC Partner Code" <> '') AND ICPartner.GET("Bill-to IC Partner Code") THEN
- L469 [validation] ICPartner.TESTFIELD(Blocked,FALSE);
- L477 [conditional_branch] IF "IC Direction" = "IC Direction"::Incoming THEN BEGIN
- L482 [conditional_branch] IF ICHandledInboxTransaction.FINDFIRST THEN BEGIN
- L483 [state_transition] ICHandledInboxTransaction.Status := ICHandledInboxTransaction.Status::Posted;
- L493 [conditional_branch] IF ("Currency Code" = '') THEN BEGIN
- L494 [conditional_branch] IF ("Document Type" = "Document Type"::Order) AND Invoice THEN BEGIN
- L497 [conditional_branch] IF SalesLine_var_new.FINDFIRST THEN
- L500 [conditional_branch] IF (SalesLine_var_new.Quantity > 0) THEN BEGIN
- L510 [conditional_branch] IF ("Document Type" = "Document Type"::Order) AND Invoice THEN BEGIN
- L511 [conditional_branch] IF (vat_allcalculate > 250000) AND (vat_allcalculate <= 1000000) THEN BEGIN
- L513 [conditional_branch] END ELSE IF (vat_allcalculate > 1000000) THEN BEGIN
- L515 [conditional_branch] END ELSE
- L524 [conditional_branch] IF RECORDLEVELLOCKING THEN BEGIN
- L525 [conditional_branch] IF WhseReceive THEN
- L527 [conditional_branch] IF WhseShip THEN
- L530 [conditional_branch] IF WhseReference <> 0 THEN
- L538 [conditional_branch] IF GLEntry.FINDLAST THEN;
- L540 [conditional_branch] IF ("Currency Code" = '') THEN BEGIN
- L541 [conditional_branch] IF ("Document Type" = "Document Type"::Order) AND Invoice THEN BEGIN
- L542 [conditional_branch] IF (beamaterai <> 0) THEN BEGIN
- L543 [record_update] GLEntry.VALIDATE(GLEntry.Amount,(GLEntry.Amount + beamaterai));
- L544 [record_update] GLEntry.VALIDATE(GLEntry."Debit Amount",(GLEntry."Debit Amount" + beamaterai));
- L559 [conditional_branch] IF Ship THEN BEGIN
- L563 [conditional_branch] IF DropShipOrder THEN BEGIN
- L582 [conditional_branch] IF tCust.FINDFIRST THEN
- L595 [conditional_branch] IF "Document Type" = "Document Type"::Order THEN BEGIN
- L598 [conditional_branch] IF SalesSetup."Ext. Doc. No. Mandatory" THEN
- L599 [validation] TESTFIELD("External Document No.");
- L607 [conditional_branch] IF WhseShip THEN
- L648 [conditional_branch] IF (SalesHeader.IsDtm = TRUE) THEN BEGIN
- L667 [conditional_branch] IF WhseShip THEN
- L669 [conditional_branch] ELSE
- L676 [conditional_branch] IF SalesSetup."Copy Comments Order to Shpt." THEN BEGIN
- L678 [conditional_branch] IF WhseShip THEN
- L685 [conditional_branch] IF tWCL.FIND('-') THEN
- L700 [conditional_branch] ELSE
- L707 [conditional_branch] IF WhseShip THEN BEGIN
- L712 [conditional_branch] IF WhseReceive THEN BEGIN
- L730 [conditional_branch] IF Receive THEN
- L737 [conditional_branch] IF "Document Type" = "Document Type"::"Return Order" THEN BEGIN
- L743 [conditional_branch] IF tPBH.FINDFIRST THEN
- L749 [conditional_branch] IF SalesSetup."Ext. Doc. No. Mandatory" THEN
- L750 [validation] TESTFIELD("External Document No.");
- L756 [record_insert] ReturnRcptHeader.INSERT(TRUE);
- L762 [conditional_branch] IF SalesSetup."Copy Cmts Ret.Ord. to Ret.Rcpt" THEN BEGIN
- L768 [conditional_branch] IF WhseReceive THEN BEGIN
- L772 [conditional_branch] IF WhseShip THEN BEGIN
- L779 [conditional_branch] IF Invoice THEN
- L780 [conditional_branch] IF "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] THEN BEGIN
- L786 [conditional_branch] IF (SalesHeader.TTF) OR (SalesHeader.CODJT) THEN
- L794 [conditional_branch] IF "Document Type" = "Document Type"::Order THEN BEGIN
- L796 [conditional_branch] IF SalesSetup."Ext. Doc. No. Mandatory" THEN
- L797 [validation] TESTFIELD("External Document No.");
- L802 [conditional_branch] END ELSE BEGIN
- L805 [conditional_branch] IF "Posting No." <> '' THEN BEGIN
- L817 [conditional_branch] IF Cust.GET("Sell-to Customer No.") AND (Cust."Collector Code"<>'') THEN
- L822 [conditional_branch] IF Cust."Coordinator Code" <> ''  THEN
- L840 [conditional_branch] IF SalesSetup."Copy Comments Order to Invoice" THEN BEGIN
- L849 [conditional_branch] END ELSE BEGIN // Credit Memo
- L852 [conditional_branch] IF "Document Type" = "Document Type"::"Return Order" THEN BEGIN
- L854 [conditional_branch] IF SalesSetup."Ext. Doc. No. Mandatory" THEN
- L855 [validation] TESTFIELD("External Document No.");
- L860 [conditional_branch] END ELSE BEGIN
- L863 [conditional_branch] IF "Posting No." <> '' THEN BEGIN
- L877 [conditional_branch] IF SalesSetup."Copy Cmts Ret.Ord. to Cr. Memo" THEN BEGIN
- L913 [conditional_branch] IF SalesLine.FINDSET THEN
- L915 [conditional_branch] IF SalesLine.Type = SalesLine.Type::Item THEN
- L922 [conditional_branch] IF SalesLine.Type = SalesLine.Type::"Charge (Item)" THEN BEGIN
- L923 [validation] SalesLine.TESTFIELD(Amount);
- L924 [validation] SalesLine.TESTFIELD("Job No.",'');
- L925 [validation] SalesLine.TESTFIELD("Job Contract Entry No.",0);
- L927 [conditional_branch] IF SalesLine.Type = SalesLine.Type::Item THEN
- L929 [conditional_branch] IF SalesLine."Qty. per Unit of Measure" = 0 THEN
- L931 [conditional_branch] CASE "Document Type" OF
- L933 [validation] SalesLine.TESTFIELD("Return Qty. to Receive",0);
- L936 [conditional_branch] IF SalesLine."Shipment No." = '' THEN
- L937 [validation] SalesLine.TESTFIELD("Qty. to Ship",SalesLine.Quantity);
- L938 [validation] SalesLine.TESTFIELD("Return Qty. to Receive",0);
- L939 [validation] SalesLine.TESTFIELD("Qty. to Invoice",SalesLine.Quantity);
- L942 [validation] SalesLine.TESTFIELD("Qty. to Ship",0);
- L945 [conditional_branch] IF SalesLine."Return Receipt No." = '' THEN
- L946 [validation] SalesLine.TESTFIELD("Return Qty. to Receive",SalesLine.Quantity);
- L947 [validation] SalesLine.TESTFIELD("Qty. to Ship",0);
- L948 [validation] SalesLine.TESTFIELD("Qty. to Invoice",SalesLine.Quantity);
- L954 [conditional_branch] IF Ship THEN
- L957 [conditional_branch] IF NOT (Ship OR RoundingLineInserted) THEN BEGIN
- L961 [conditional_branch] IF NOT (Receive OR RoundingLineInserted) THEN BEGIN
- L971 [conditional_branch] IF SalesLine."Job Contract Entry No." > 0 THEN
- L973 [conditional_branch] IF SalesLine.Type = SalesLine.Type::Resource THEN
- L976 [conditional_branch] IF SalesLine.Type = SalesLine.Type::"Fixed Asset" THEN BEGIN
- L977 [validation] SalesLine.TESTFIELD("Job No.",'');
- L978 [validation] SalesLine.TESTFIELD("Depreciation Book Code");
- L980 [validation] DeprBook.TESTFIELD("G/L Integration - Disposal",TRUE);
- L982 [validation] FA.TESTFIELD("Budgeted Asset",FALSE);
- L983 [conditional_branch] END ELSE BEGIN
- L984 [validation] SalesLine.TESTFIELD("Depreciation Book Code",'');
- L985 [validation] SalesLine.TESTFIELD("Depr. until FA Posting Date",FALSE);
- L986 [validation] SalesLine.TESTFIELD("FA Posting Date",0D);
- L987 [validation] SalesLine.TESTFIELD("Duplicate in Depreciation Book",'');
- L988 [validation] SalesLine.TESTFIELD("Use Duplication List",FALSE);
- L991 [conditional_branch] IF ("Document Type" = "Document Type"::Invoice) AND (SalesLine."Shipment No." <> '') THEN BEGIN
- L998 [conditional_branch] IF ("Document Type" = "Document Type"::"Credit Memo") AND (SalesLine."Return Receipt No." <> '') THEN BEGIN
- L1005 [conditional_branch] IF Invoice THEN BEGIN
- L1006 [conditional_branch] IF ABS(SalesLine."Qty. to Invoice") > ABS(SalesLine.MaxQtyToInvoice) THEN
- L1008 [conditional_branch] END ELSE BEGIN
- L1013 [conditional_branch] IF (SalesLine.Type = SalesLine.Type::Item) AND (SalesLine."No." <> '') THEN BEGIN
- L1015 [conditional_branch] IF (Item."Costing Method" = Item."Costing Method"::Standard) AND NOT SalesLine.IsShipment THEN
- L1019 [conditional_branch] IF SalesLine."Qty. to Invoice" + SalesLine."Quantity Invoiced" <> SalesLine.Quantity THEN
- L1022 [conditional_branch] IF SalesLine.Quantity = 0 THEN
- L1023 [validation] SalesLine.TESTFIELD(Amount,0)
- L1024 [conditional_branch] ELSE BEGIN
- L1025 [validation] SalesLine.TESTFIELD("No.");
- L1026 [validation] SalesLine.TESTFIELD(Type);
- L1027 [validation] SalesLine.TESTFIELD("Gen. Bus. Posting Group");
- L1028 [validation] SalesLine.TESTFIELD("Gen. Prod. Posting Group");
- L1036 [conditional_branch] IF SalesLine."Drop Shipment" THEN BEGIN
- L1037 [conditional_branch] IF SalesLine.Type <> SalesLine.Type::Item THEN
- L1038 [validation] SalesLine.TESTFIELD("Drop Shipment",FALSE);
- L1039 [conditional_branch] IF (SalesLine."Qty. to Ship" <> 0) AND (SalesLine."Purch. Order Line No." = 0) THEN
- L1040 [validation] ERROR(
- L1049 [conditional_branch] IF NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN BEGIN
- L1058 [conditional_branch] IF NOT SalesLine."Prepayment Line" THEN BEGIN
- L1059 [conditional_branch] IF Invoice THEN
- L1060 [conditional_branch] IF SalesLine."Qty. to Invoice" = 0 THEN
- L1062 [conditional_branch] ELSE
- L1067 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN BEGIN
- L1068 [conditional_branch] IF ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Return Qty. to Receive") THEN BEGIN
- L1070 [conditional_branch] CASE "Document Type" OF
- L1084 [conditional_branch] IF ReturnRcptLine.FIND('-') THEN BEGIN
- L1087 [conditional_branch] IF TrackingSpecificationExists THEN BEGIN  // Item Tracking
- L1090 [conditional_branch] END ELSE
- L1092 [validation] ReturnRcptLine.TESTFIELD("Sell-to Customer No.",SalesLine."Sell-to Customer No.");
- L1093 [validation] ReturnRcptLine.TESTFIELD(Type,SalesLine.Type);
- L1094 [validation] ReturnRcptLine.TESTFIELD("No.",SalesLine."No.");
- L1095 [validation] ReturnRcptLine.TESTFIELD("Gen. Bus. Posting Group",SalesLine."Gen. Bus. Posting Group");
- L1096 [validation] ReturnRcptLine.TESTFIELD("Gen. Prod. Posting Group",SalesLine."Gen. Prod. Posting Group");
- L1097 [validation] ReturnRcptLine.TESTFIELD("Job No.",SalesLine."Job No.");
- L1098 [validation] ReturnRcptLine.TESTFIELD("Unit of Measure Code",SalesLine."Unit of Measure Code");
- L1099 [validation] ReturnRcptLine.TESTFIELD("Variant Code",SalesLine."Variant Code");
- L1100 [conditional_branch] IF SalesLine."Qty. to Invoice" * ReturnRcptLine.Quantity < 0 THEN
- L1102 [conditional_branch] IF TrackingSpecificationExists THEN BEGIN  // Item Tracking
- L1105 [conditional_branch] END ELSE BEGIN
- L1116 [conditional_branch] IF TrackingSpecificationExists THEN
- L1130 [conditional_branch] IF SalesLine.Type = SalesLine.Type::Item THEN
- L1138 [conditional_branch] IF TrackingSpecificationExists THEN
- L1140 [conditional_branch] ELSE
- L1144 [conditional_branch] END ELSE
- L1145 [validation] ERROR(
- L1150 [conditional_branch] IF ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Return Qty. to Receive") THEN BEGIN
- L1151 [conditional_branch] IF "Document Type" = "Document Type"::"Credit Memo" THEN
- L1152 [validation] ERROR(
- L1155 [validation] ERROR(Text037);
- L1157 [conditional_branch] END ELSE BEGIN
- L1158 [conditional_branch] IF ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Qty. to Ship") THEN BEGIN
- L1160 [conditional_branch] CASE "Document Type" OF
- L1174 [conditional_branch] IF NOT TrackingSpecificationExists THEN
- L1178 [conditional_branch] IF SalesShptLine.FINDFIRST THEN BEGIN
- L1188 [validation] SalesShptLine.TESTFIELD("Sell-to Customer No.",SalesLine."Sell-to Customer No.");
- L1189 [validation] SalesShptLine.TESTFIELD(Type,SalesLine.Type);
- L1190 [validation] SalesShptLine.TESTFIELD("No.",SalesLine."No.");
- L1191 [validation] SalesShptLine.TESTFIELD("Gen. Bus. Posting Group",SalesLine."Gen. Bus. Posting Group");
- L1192 [validation] SalesShptLine.TESTFIELD("Gen. Prod. Posting Group",SalesLine."Gen. Prod. Posting Group");
- L1193 [validation] SalesShptLine.TESTFIELD("Job No.",SalesLine."Job No.");
- L1194 [validation] SalesShptLine.TESTFIELD("Unit of Measure Code",SalesLine."Unit of Measure Code");
- L1195 [validation] SalesShptLine.TESTFIELD("Variant Code",SalesLine."Variant Code");
- L1196 [conditional_branch] IF -SalesLine."Qty. to Invoice" * SalesShptLine.Quantity < 0 THEN
- L1205 [conditional_branch] IF TrackingSpecificationExists OR HasATOShippedNotInvoiced THEN
- L1213 [conditional_branch] IF SalesLine.Type = SalesLine.Type::Item THEN
- L1224 [conditional_branch] END ELSE
- L1225 [validation] ERROR(
- L1230 [conditional_branch] IF ABS(RemQtyToBeInvoiced) > ABS(SalesLine."Qty. to Ship") THEN BEGIN
- L1231 [conditional_branch] IF "Document Type" = "Document Type"::Invoice THEN

### Codeunit 80 / PostItemJnlLine
Source: codeunit/Codeunit80.txt
- L2682 [conditional_branch] IF NOT ItemJnlRollRndg THEN BEGIN
- L2706 [conditional_branch] IF IsATO THEN
- L2708 [conditional_branch] ELSE
- L2738 [conditional_branch] IF QtyToBeShipped = 0 THEN BEGIN
- L2739 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L2741 [conditional_branch] ELSE
- L2746 [conditional_branch] IF QtyToBeInvoiced <> 0 THEN
- L2748 [conditional_branch] END ELSE BEGIN
- L2749 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN BEGIN
- L2754 [conditional_branch] END ELSE BEGIN
- L2760 [conditional_branch] IF QtyToBeInvoiced <> 0 THEN BEGIN
- L2763 [conditional_branch] IF ItemJnlLine."Document No." = '' THEN BEGIN
- L2764 [conditional_branch] IF "Document Type" = "Document Type"::"Credit Memo" THEN
- L2766 [conditional_branch] ELSE
- L2775 [state_transition] ItemJnlLine.Quantity := -QtyToBeShipped;
- L2784 [conditional_branch] IF ItemChargeNo <> '' THEN BEGIN
- L2787 [conditional_branch] END ELSE
- L2790 [conditional_branch] IF QtyToBeInvoiced <> 0 THEN BEGIN
- L2792 [conditional_branch] IF SalesHeader."Prices Including VAT" THEN
- L2796 [conditional_branch] ELSE
- L2803 [conditional_branch] END ELSE BEGIN
- L2804 [conditional_branch] IF SalesHeader."Prices Including VAT" THEN
- L2807 [conditional_branch] ELSE
- L2811 [conditional_branch] IF SalesHeader."Currency Code" <> '' THEN
- L2817 [conditional_branch] ELSE
- L2827 [conditional_branch] IF NOT JobContractLine THEN BEGIN
- L2828 [conditional_branch] IF SalesSetup."Exact Cost Reversing Mandatory" AND (Type = Type::Item) THEN
- L2829 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L2831 [conditional_branch] ELSE
- L2834 [conditional_branch] IF ("Location Code" <> '') AND (Type = Type::Item) AND (ItemJnlLine.Quantity <> 0) THEN
- L2835 [conditional_branch] IF ShouldPostWhseJnlLine(SalesLine) THEN BEGIN
- L2840 [conditional_branch] IF QtyToBeShippedBase <> 0 THEN BEGIN
- L2841 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L2844 [conditional_branch] ELSE
- L2848 [conditional_branch] IF CheckApplFromItemEntry AND (NOT IsServiceItem) THEN
- L2849 [validation] TESTFIELD("Appl.-from Item Entry");
- L2854 [conditional_branch] IF ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification) THEN
- L2855 [conditional_branch] IF TempHandlingSpecification.FINDSET THEN
- L2864 [conditional_branch] IF TempTrackingSpecification.INSERT THEN;
- L2865 [conditional_branch] IF QtyToBeInvoiced <> 0 THEN BEGIN
- L2867 [conditional_branch] IF TempTrackingSpecificationInv.INSERT THEN;
- L2869 [conditional_branch] IF PostWhseJnlLine THEN BEGIN
- L2871 [conditional_branch] IF TempWhseTrackingSpecification.INSERT THEN;
- L2874 [conditional_branch] IF PostWhseJnlLine THEN BEGIN
- L2876 [conditional_branch] IF TempWhseJnlLine2.FINDSET THEN
- L2883 [conditional_branch] IF (Type = Type::Item) AND SalesHeader.Invoice THEN BEGIN
- L2890 [conditional_branch] IF TempItemChargeAssgntSales.FINDSET THEN
- L2892 [validation] TESTFIELD("Allow Item Charge Assignment");

### Codeunit 80 / PostItemChargePerOrder
Source: codeunit/Codeunit80.txt
- L2934 [validation] SalesLine.TESTFIELD("Job No.",'');
- L2935 [validation] SalesLine.TESTFIELD("Allow Item Charge Assignment",TRUE);
- L2943 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L2946 [conditional_branch] ELSE
- L2949 [conditional_branch] IF ItemJnlLine2."Invoiced Quantity" = 0 THEN BEGIN
- L2956 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L2963 [conditional_branch] IF SalesHeader."Currency Code" <> '' THEN BEGIN
- L2968 [conditional_branch] END ELSE
- L2977 [conditional_branch] IF SalesHeader."Currency Code" <> '' THEN
- L2984 [conditional_branch] ELSE
- L2990 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L3003 [conditional_branch] IF ISEMPTY THEN
- L3005 [conditional_branch] ELSE BEGIN
- L3011 [conditional_branch] IF ("Quantity (Base)" / OriginalQty) > 0 THEN
- L3013 [conditional_branch] ELSE
- L3017 [conditional_branch] IF ABS("Quantity (Base)") < ABS(NonDistrItemJnlLine."Quantity (Base)") THEN BEGIN
- L3036 [conditional_branch] END ELSE BEGIN // the last time

### Codeunit 80 / PostItemChargePerShpt
Source: codeunit/Codeunit80.txt
- L3070 [validation] ERROR(Text013);
- L3071 [validation] SalesShptLine.TESTFIELD("Job No.",'');
- L3073 [conditional_branch] IF SalesShptLine."Item Shpt. Entry No." <> 0 THEN
- L3077 [conditional_branch] ELSE BEGIN
- L3083 [validation] ERROR(Text040);
- L3086 [conditional_branch] IF DistributeCharge THEN BEGIN
- L3095 [conditional_branch] IF Factor < 1 THEN BEGIN
- L3102 [conditional_branch] END ELSE // the last time
- L3107 [conditional_branch] END ELSE

### Codeunit 80 / PostItemChargePerRetRcpt
Source: codeunit/Codeunit80.txt
- L3130 [validation] ERROR(Text013);
- L3131 [validation] ReturnRcptLine.TESTFIELD("Job No.",'');
- L3133 [conditional_branch] IF ReturnRcptLine."Item Rcpt. Entry No." <> 0 THEN
- L3137 [conditional_branch] ELSE BEGIN
- L3143 [validation] ERROR(Text040);
- L3146 [conditional_branch] IF DistributeCharge THEN BEGIN
- L3155 [conditional_branch] IF Factor < 1 THEN BEGIN
- L3162 [conditional_branch] END ELSE // the last time
- L3167 [conditional_branch] END ELSE

### Codeunit 80 / PostAssocItemJnlLine
Source: codeunit/Codeunit80.txt
- L3215 [state_transition] ItemJnlLine.Quantity := QtyToBeShipped;
- L3233 [conditional_branch] IF PurchOrderLine."Prod. Order No." <> '' THEN BEGIN
- L3242 [conditional_branch] IF PurchOrderLine."Job No." = '' THEN BEGIN
- L3247 [conditional_branch] IF ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2) THEN BEGIN
- L3248 [conditional_branch] IF TempHandlingSpecification2.FINDSET THEN
- L3257 [conditional_branch] IF TempTrackingSpecification.INSERT THEN;

### Codeunit 80 / UpdateAssocOrder
Source: codeunit/Codeunit80.txt
- L3281 [conditional_branch] IF DropShipPostBuffer.ISEMPTY THEN
- L3286 [conditional_branch] IF PurchOrderHeader."No." <> DropShipPostBuffer."Order No." THEN BEGIN

### Codeunit 80 / FillInvPostingBuffer
Source: codeunit/Codeunit80.txt
- L3341 [conditional_branch] IF SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT" THEN
- L3345 [conditional_branch] ELSE
- L3353 [validation] GenPostingSetup.TESTFIELD("Sales Inv. Disc. Account");
- L3367 [conditional_branch] IF SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT" THEN
- L3371 [conditional_branch] ELSE
- L3379 [validation] GenPostingSetup.TESTFIELD("Sales Line Disc. Account");
- L3397 [conditional_branch] IF (SalesLine.Type = SalesLine.Type::"G/L Account") OR (SalesLine.Type = SalesLine.Type::"Fixed Asset") THEN
- L3404 [conditional_branch] ELSE
- L3405 [conditional_branch] IF SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::"Credit Memo"] THEN BEGIN
- L3406 [validation] GenPostingSetup.TESTFIELD("Sales Credit Memo Account");
- L3413 [conditional_branch] END ELSE BEGIN
- L3414 [validation] GenPostingSetup.TESTFIELD("Sales Account");

### Codeunit 80 / UpdInvPostingBuffer
Source: codeunit/Codeunit80.txt
- L3434 [conditional_branch] IF InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset" THEN BEGIN
- L3437 [conditional_branch] IF ForceGLAccountType THEN BEGIN
- L3443 [conditional_branch] IF SalesLine."Line Discount %" = 100 THEN BEGIN
- L3450 [conditional_branch] IF InvPostingBuffer[2].FIND THEN BEGIN
- L3465 [state_transition] InvPostingBuffer[2].Quantity :=
- L3467 [conditional_branch] IF NOT InvPostingBuffer[1]."System-Created Entry" THEN
- L3470 [conditional_branch] END ELSE
- L3473 [conditional_branch] IF RestoreFAType THEN

### Codeunit 80 / InsertPrepmtAdjInvPostingBuf
Source: codeunit/Codeunit80.txt
- L3483 [conditional_branch] IF "Prepayment Line" THEN
- L3484 [conditional_branch] IF "Prepmt. Amount Inv. (LCY)" <> 0 THEN BEGIN
- L3491 [conditional_branch] END ELSE
- L3492 [conditional_branch] IF ("Prepayment %" = 100) AND ("Prepmt. VAT Amount Inv. (LCY)" <> 0) THEN

### Codeunit 80 / FillPrepmtAdjInvPostingBuffer
Source: codeunit/Codeunit80.txt
- L3507 [conditional_branch] IF RoundingEntry THEN
- L3509 [conditional_branch] ELSE
- L3518 [conditional_branch] IF InvPostingBuffer[2].FIND THEN BEGIN
- L3523 [conditional_branch] END ELSE

### Codeunit 80 / GetCurrency
Source: codeunit/Codeunit80.txt
- L3531 [conditional_branch] IF "Currency Code" = '' THEN
- L3533 [conditional_branch] ELSE BEGIN
- L3535 [validation] Currency.TESTFIELD("Amount Rounding Precision");

### Codeunit 80 / DivideAmount
Source: codeunit/Codeunit80.txt
- L3541 [conditional_branch] IF RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.") THEN
- L3544 [conditional_branch] IF (SalesLineQty = 0) OR ("Unit Price" = 0) THEN BEGIN
- L3551 [conditional_branch] END ELSE BEGIN
- L3553 [conditional_branch] IF "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax" THEN
- L3556 [conditional_branch] IF NOT TempVATAmountLineRemainder.FIND THEN BEGIN
- L3561 [conditional_branch] IF SalesLineQty <> Quantity THEN
- L3565 [conditional_branch] IF "Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0) THEN
- L3566 [conditional_branch] IF QtyType = QtyType::Invoicing THEN
- L3568 [conditional_branch] ELSE BEGIN
- L3580 [conditional_branch] IF SalesHeader."Prices Including VAT" THEN BEGIN
- L3586 [conditional_branch] END ELSE BEGIN
- L3598 [conditional_branch] IF "Line Discount %" <> 100 THEN
- L3601 [conditional_branch] ELSE
- L3613 [conditional_branch] END ELSE BEGIN
- L3614 [conditional_branch] IF "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT" THEN BEGIN
- L3615 [conditional_branch] IF "Line Discount %" <> 100 THEN
- L3617 [conditional_branch] ELSE
- L3621 [conditional_branch] END ELSE BEGIN
- L3626 [conditional_branch] IF TempVATAmountLine."VAT Base" = 0 THEN
- L3628 [conditional_branch] ELSE
- L3634 [conditional_branch] IF "Line Discount %" <> 100 THEN
- L3637 [conditional_branch] ELSE

### Codeunit 80 / RoundAmount
Source: codeunit/Codeunit80.txt
- L3658 [conditional_branch] IF "Units per Parcel" > 0 THEN
- L3666 [conditional_branch] IF SalesHeader."Currency Code" <> '' THEN BEGIN
- L3667 [conditional_branch] IF SalesHeader."Posting Date" = 0D THEN
- L3669 [conditional_branch] ELSE
- L3682 [conditional_branch] IF Type <> Type::" " THEN
- L3683 [conditional_branch] IF ("No." <> '') THEN
- L3696 [conditional_branch] IF NoVAT THEN
- L3698 [conditional_branch] ELSE

### Codeunit 80 / InvoiceRounding
Source: codeunit/Codeunit80.txt
- L3759 [validation] Currency.TESTFIELD("Invoice Rounding Precision");
- L3768 [conditional_branch] IF InvoiceRoundingAmount <> 0 THEN BEGIN
- L3770 [validation] CustPostingGr.TESTFIELD("Invoice Rounding Account");
- L3775 [conditional_branch] IF UseTempData THEN BEGIN
- L3778 [conditional_branch] END ELSE BEGIN
- L3780 [record_update] VALIDATE(Type,Type::"G/L Account");
- L3782 [record_update] VALIDATE("No.",CustPostingGr."Invoice Rounding Account");
- L3783 [record_update] VALIDATE(Quantity,1);
- L3784 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L3785 [record_update] VALIDATE("Return Qty. to Receive",Quantity)
- L3786 [conditional_branch] ELSE
- L3787 [record_update] VALIDATE("Qty. to Ship",Quantity);
- L3788 [conditional_branch] IF SalesHeader."Prices Including VAT" THEN
- L3789 [record_update] VALIDATE("Unit Price",InvoiceRoundingAmount)
- L3790 [conditional_branch] ELSE
- L3791 [record_update] VALIDATE(
- L3797 [record_update] VALIDATE("Amount Including VAT",InvoiceRoundingAmount);
- L3799 [conditional_branch] IF NOT UseTempData THEN

### Codeunit 80 / GetSalesLines
Source: codeunit/Codeunit80.txt
- L3844 [conditional_branch] IF QtyType = QtyType::Invoicing THEN BEGIN
- L3848 [conditional_branch] END ELSE

### Codeunit 80 / SumSalesLinesTemp
Source: codeunit/Codeunit80.txt
- L3878 [conditional_branch] IF TotalSalesLineLCY.Amount = 0 THEN
- L3880 [conditional_branch] ELSE
- L3883 [conditional_branch] IF TotalSalesLine."VAT %" = 0 THEN
- L3885 [conditional_branch] ELSE

### Codeunit 80 / SumSalesLines2
Source: codeunit/Codeunit80.txt
- L3908 [conditional_branch] IF OldSalesLine.FINDSET THEN
- L3910 [conditional_branch] IF NOT RoundingLineInserted THEN
- L3912 [conditional_branch] CASE QtyType OF
- L3919 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L3921 [conditional_branch] ELSE
- L3926 [state_transition] SalesLine.Quantity := SalesLineQty;
- L3927 [conditional_branch] IF SalesLineQty <> 0 THEN BEGIN
- L3928 [conditional_branch] IF (SalesLine.Amount <> 0) AND NOT RoundingLineInserted THEN
- L3929 [conditional_branch] IF TotalSalesLine.Amount = 0 THEN
- L3931 [conditional_branch] ELSE
- L3932 [conditional_branch] IF TotalSalesLine."VAT %" <> SalesLine."VAT %" THEN
- L3945 [conditional_branch] IF InsertSalesLine THEN BEGIN
- L3949 [conditional_branch] IF RoundingLineInserted THEN
- L3951 [conditional_branch] ELSE BEGIN
- L3954 [conditional_branch] IF LastLineRetrieved AND SalesSetup."Invoice Rounding" THEN

### Codeunit 80 / GetSalesLineAdjCostLCY
Source: codeunit/Codeunit80.txt
- L3964 [conditional_branch] IF "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] THEN
- L3967 [conditional_branch] CASE TRUE OF
- L3974 [conditional_branch] IF "Qty. to Invoice" > "Qty. to Ship" THEN
- L3980 [conditional_branch] IF "Qty. to Invoice" > "Return Qty. to Receive" THEN

### Codeunit 80 / TestDeleteHeader
Source: codeunit/Codeunit80.txt
- L3998 [validation] SourceCodeSetup.TESTFIELD("Deleted Document");
- L4001 [conditional_branch] IF ("Shipping No. Series" <> '') AND ("Shipping No." <> '') THEN BEGIN
- L4009 [conditional_branch] IF ("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '') THEN BEGIN
- L4024 [conditional_branch] IF "Posting No." <> '' THEN BEGIN  //T30.01
- L4029 [conditional_branch] IF "Document Type" = "Document Type"::Invoice THEN BEGIN
- L4032 [conditional_branch] END ELSE BEGIN
- L4050 [conditional_branch] IF "Posting No." <> '' THEN
- L4058 [conditional_branch] IF ("Prepayment No. Series" <> '') AND ("Prepayment No." <> '') THEN BEGIN
- L4059 [validation] TESTFIELD("Document Type","Document Type"::Order);
- L4072 [conditional_branch] IF ("Prepmt. Cr. Memo No. Series" <> '') AND ("Prepmt. Cr. Memo No." <> '') THEN BEGIN
- L4073 [validation] TESTFIELD("Document Type","Document Type"::Order);

### Codeunit 80 / DeleteHeader
Source: codeunit/Codeunit80.txt
- L4093 [conditional_branch] IF SalesShptHeader."No." <> '' THEN BEGIN
- L4102 [conditional_branch] IF ReturnRcptHeader."No." <> '' THEN BEGIN
- L4111 [conditional_branch] IF SalesInvHeader."No." <> '' THEN BEGIN
- L4120 [conditional_branch] IF SalesCrMemoHeader."No." <> '' THEN BEGIN
- L4129 [conditional_branch] IF SalesInvHeaderPrePmt."No." <> '' THEN BEGIN
- L4137 [conditional_branch] IF SalesCrMemoHeaderPrePmt."No." <> '' THEN BEGIN

### Codeunit 80 / UpdateBlanketOrderLine
Source: codeunit/Codeunit80.txt
- L4155 [conditional_branch] IF SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::"Credit Memo"] THEN
- L4166 [validation] BlanketOrderSalesLine.TESTFIELD(Type,SalesLine.Type);
- L4167 [validation] BlanketOrderSalesLine.TESTFIELD("No.",SalesLine."No.");
- L4168 [validation] BlanketOrderSalesLine.TESTFIELD("Sell-to Customer No.",SalesLine."Sell-to Customer No.");
- L4171 [conditional_branch] CASE SalesLine."Document Type" OF
- L4179 [conditional_branch] IF Ship AND (SalesLine."Shipment No." = '') THEN BEGIN
- L4187 [conditional_branch] ELSE
- L4201 [conditional_branch] IF Receive AND (SalesLine."Return Receipt No." = '') THEN BEGIN
- L4207 [conditional_branch] ELSE
- L4219 [conditional_branch] IF Invoice THEN BEGIN
- L4225 [conditional_branch] ELSE
- L4238 [conditional_branch] IF ModifyLine THEN BEGIN

### Codeunit 80 / CopyCommentLines
Source: codeunit/Codeunit80.txt
- L4285 [conditional_branch] IF SalesCommentLine.FINDSET THEN

### Codeunit 80 / CheckDim
Source: codeunit/Codeunit80.txt
- L4310 [conditional_branch] IF SalesLine2.FINDSET THEN
- L4318 [conditional_branch] IF SalesHeader."Shortcut Dimension 1 Code" <> SalesLine2."Shortcut Dimension 1 Code" THEN //T28.02 -- DEPARTMENT
- L4319 [validation] ERROR('Check %1 dimension in line no. %2',SalesHeader.FIELDNAME("Shortcut Dimension 1 Code"),SalesLine2."Line No."); //T28.02

### Codeunit 80 / CheckDimComb
Source: codeunit/Codeunit80.txt
- L4326 [conditional_branch] IF SalesLine."Line No." = 0 THEN
- L4327 [conditional_branch] IF NOT DimMgt.CheckDimIDComb(SalesHeader."Dimension Set ID") THEN
- L4328 [validation] ERROR(
- L4332 [conditional_branch] IF SalesLine."Line No." <> 0 THEN
- L4333 [conditional_branch] IF NOT DimMgt.CheckDimIDComb(SalesLine."Dimension Set ID") THEN
- L4334 [validation] ERROR(

### Codeunit 80 / CheckDimValuePosting
Source: codeunit/Codeunit80.txt
- L4344 [conditional_branch] IF SalesLine2."Line No." = 0 THEN BEGIN
- L4353 [conditional_branch] IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesHeader."Dimension Set ID") THEN
- L4354 [validation] ERROR(
- L4357 [conditional_branch] END ELSE BEGIN
- L4362 [conditional_branch] IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesLine2."Dimension Set ID") THEN
- L4363 [validation] ERROR(

### Codeunit 80 / CopyAprvlToTempApprvl
Source: codeunit/Codeunit80.txt
- L4376 [conditional_branch] IF ApprovalEntry.FINDSET THEN

### Codeunit 80 / DeleteItemChargeAssgnt
Source: codeunit/Codeunit80.txt
- L4390 [conditional_branch] IF NOT ItemChargeAssgntSales.ISEMPTY THEN

### Codeunit 80 / UpdateItemChargeAssgnt
Source: codeunit/Codeunit80.txt
- L4401 [conditional_branch] IF FINDSET THEN

### Codeunit 80 / UpdateSalesOrderChargeAssgnt
Source: codeunit/Codeunit80.txt
- L4425 [conditional_branch] IF TempItemChargeAssgntSales.FINDSET THEN
- L4427 [conditional_branch] IF TempItemChargeAssgntSales."Applies-to Doc. Type" = "Document Type" THEN BEGIN
- L4437 [conditional_branch] IF SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order THEN BEGIN
- L4441 [validation] ERROR(Text013);
- L4445 [conditional_branch] END ELSE BEGIN
- L4449 [validation] ERROR(Text037);
- L4461 [conditional_branch] END ELSE

### Codeunit 80 / UpdateSalesChargeAssgntLines
Source: codeunit/Codeunit80.txt
- L4485 [conditional_branch] IF ItemChargeAssgntSales.FINDFIRST THEN BEGIN
- L4490 [conditional_branch] END ELSE BEGIN
- L4505 [conditional_branch] IF ItemChargeAssgntSales.FINDLAST THEN
- L4508 [conditional_branch] IF SalesOrderLine.Quantity < TotalToAssign THEN

### Codeunit 80 / CopyAndCheckItemCharge
Source: codeunit/Codeunit80.txt
- L4568 [conditional_branch] IF SalesLine2.ISEMPTY THEN
- L4578 [conditional_branch] IF ItemChargeAssgntSales.FINDSET THEN
- L4585 [conditional_branch] IF SalesLine2."Qty. to Invoice" <> 0 THEN BEGIN
- L4586 [validation] SalesLine.TESTFIELD("Job No.",'');
- L4587 [validation] SalesLine2.TESTFIELD("Job Contract Entry No.",0);
- L4594 [validation] SalesLine2.TESTFIELD("Line Amount");
- L4596 [conditional_branch] IF NOT SalesHeader.Ship THEN
- L4598 [conditional_branch] IF NOT SalesHeader.Receive THEN
- L4614 [validation] ERROR(Text032,
- L4623 [conditional_branch] IF SalesLine2."Qty. to Assign" <> 0 THEN BEGIN
- L4624 [conditional_branch] IF SalesLine2.Quantity = SalesLine2."Quantity Invoiced" THEN BEGIN
- L4627 [conditional_branch] IF TempItemChargeAssgntSales.FINDSET THEN
- L4633 [conditional_branch] IF SalesLine3.Quantity = SalesLine3."Quantity Invoiced" THEN
- L4634 [validation] ERROR(Text034,SalesLine3.TABLECAPTION,
- L4641 [conditional_branch] IF SalesLine2.Quantity <> SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned" THEN
- L4648 [validation] ERROR(Text052,SalesLine2."No.");
- L4653 [conditional_branch] IF TempItemChargeAssgntSales.FINDSET THEN
- L4659 [conditional_branch] ELSE BEGIN
- L4664 [conditional_branch] IF ItemLedgerEntryExist(SalesLine3) THEN
- L4669 [conditional_branch] IF QtyNeeded > 0 THEN
- L4670 [validation] ERROR(Text053,SalesLine2."No.");
- L4675 [conditional_branch] IF AssignError THEN
- L4680 [conditional_branch] ELSE BEGIN
- L4685 [conditional_branch] IF SalesLine2.FINDSET THEN
- L4687 [conditional_branch] IF SalesHeader.Ship OR SalesHeader.Receive THEN
- L4690 [conditional_branch] ELSE
- L4698 [conditional_branch] IF InvoiceEverything AND AssignError THEN
- L4699 [validation] ERROR(Text033);

### Codeunit 80 / GetItemChargeLine
Source: codeunit/Codeunit80.txt
- L4724 [conditional_branch] IF NOT SalesHeader.Ship THEN
- L4726 [conditional_branch] IF NOT SalesHeader.Receive THEN
- L4728 [conditional_branch] IF ItemChargeSalesLine."Shipment No." <> '' THEN BEGIN
- L4731 [conditional_branch] END ELSE
- L4733 [conditional_branch] IF ItemChargeSalesLine."Return Receipt No." <> '' THEN BEGIN
- L4736 [conditional_branch] END ELSE

### Codeunit 80 / OnlyAssgntPosting
Source: codeunit/Codeunit80.txt
- L4762 [conditional_branch] IF SalesLine.FINDSET THEN
- L4765 [conditional_branch] IF SalesLine."Quantity Invoiced" > SalesLine."Qty. Assigned" THEN
- L4769 [conditional_branch] IF QtyLeftToAssign THEN
- L4777 [conditional_branch] IF SalesLine.FINDSET THEN
- L4782 [conditional_branch] ELSE

### Codeunit 80 / CalcQtyToInvoice
Source: codeunit/Codeunit80.txt
- L4790 [conditional_branch] IF ABS(QtyToHandle) > ABS(QtyToInvoice) THEN

### Codeunit 80 / CheckWarehouse
Source: codeunit/Codeunit80.txt
- L4805 [conditional_branch] IF SalesLine2.FINDSET THEN
- L4808 [conditional_branch] CASE SalesLine2."Document Type" OF
- L4815 [conditional_branch] IF Location."Directed Put-away and Pick" THEN
- L4817 [conditional_branch] ELSE
- L4834 [conditional_branch] IF Location."Directed Put-away and Pick" THEN
- L4836 [conditional_branch] ELSE
- L4848 [conditional_branch] IF Location."Directed Put-away and Pick" THEN
- L4849 [validation] Location.TESTFIELD("Adjustment Bin Code");
- L4851 [conditional_branch] IF ShowError THEN
- L4852 [validation] ERROR(

### Codeunit 80 / CreateWhseJnlLine
Source: codeunit/Codeunit80.txt
- L4876 [conditional_branch] CASE "Document Type" OF

### Codeunit 80 / WhseHandlingRequired
Source: codeunit/Codeunit80.txt
- L4901 [conditional_branch] IF SalesLine."Location Code" = '' THEN BEGIN
- L4903 [conditional_branch] IF SalesLine."Document Type" = SalesLine."Document Type"::"Return Order" THEN
- L4910 [conditional_branch] IF SalesLine."Document Type" = SalesLine."Document Type"::"Return Order" THEN

### Codeunit 80 / GetLocation
Source: codeunit/Codeunit80.txt
- L4921 [conditional_branch] IF LocationCode = '' THEN
- L4923 [conditional_branch] ELSE
- L4924 [conditional_branch] IF Location.Code <> LocationCode THEN

### Codeunit 80 / InsertShptEntryRelation
Source: codeunit/Codeunit80.txt
- L4933 [conditional_branch] IF TempTrackingSpecificationInv.FINDSET THEN BEGIN
- L4936 [conditional_branch] IF TempHandlingSpecification.INSERT THEN;
- L4942 [conditional_branch] IF TempHandlingSpecification.FINDSET THEN BEGIN

### Codeunit 80 / InsertReturnEntryRelation
Source: codeunit/Codeunit80.txt
- L4962 [conditional_branch] IF TempTrackingSpecificationInv.FINDSET THEN BEGIN
- L4965 [conditional_branch] IF TempHandlingSpecification.INSERT THEN;
- L4971 [conditional_branch] IF TempHandlingSpecification.FINDSET THEN BEGIN

### Codeunit 80 / CheckTrackingSpecification
Source: codeunit/Codeunit80.txt
- L5016 [conditional_branch] IF SalesHeader.Ship THEN BEGIN
- L5019 [conditional_branch] END ELSE BEGIN
- L5024 [conditional_branch] IF SalesLineToCheck.FINDSET THEN BEGIN
- L5031 [conditional_branch] IF Item."Item Tracking Code" <> '' THEN BEGIN
- L5042 [conditional_branch] IF CheckSalesLine THEN
- L5044 [conditional_branch] END ELSE
- L5049 [conditional_branch] IF CheckSalesLine THEN BEGIN
- L5052 [conditional_branch] IF SalesHeader.Ship THEN
- L5054 [conditional_branch] ELSE
- L5056 [conditional_branch] IF TrackingQtyToHandle <> SalesLineQtyToHandle THEN
- L5057 [validation] ERROR(STRSUBSTNO(Text046,ErrorFieldCaption));

### Codeunit 80 / GetTrackingQuantities
Source: codeunit/Codeunit80.txt
- L5090 [conditional_branch] CASE FunctionType OF
- L5094 [conditional_branch] IF NOT TrackingSpecification.ISEMPTY THEN
- L5097 [conditional_branch] IF NOT ReservEntry.ISEMPTY THEN
- L5101 [conditional_branch] IF NOT ReservEntry.ISEMPTY THEN
- L5106 [conditional_branch] IF ReservEntry.FINDSET THEN
- L5108 [conditional_branch] IF (ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '') THEN

### Codeunit 80 / SaveInvoiceSpecification
Source: codeunit/Codeunit80.txt
- L5118 [conditional_branch] IF TempInvoicingSpecification.FINDSET THEN BEGIN
- L5123 [conditional_branch] IF NOT TempTrackingSpecification.INSERT THEN BEGIN
- L5126 [conditional_branch] IF TempInvoicingSpecification."Qty. to Invoice (Base)" = TempInvoicingSpecification."Quantity Invoiced (Base)" THEN
- L5128 [conditional_branch] ELSE

### Codeunit 80 / InsertTrackingSpecification
Source: codeunit/Codeunit80.txt
- L5143 [conditional_branch] IF TempTrackingSpecification.FINDSET THEN BEGIN
- L5150 [conditional_branch] IF TempTrackingSpecification."Buffer Status" = TempTrackingSpecification."Buffer Status"::MODIFY THEN
- L5152 [conditional_branch] ELSE

### Codeunit 80 / InsertValueEntryRelation
Source: codeunit/Codeunit80.txt
- L5166 [conditional_branch] IF TempValueEntryRelation.FINDSET THEN BEGIN

### Codeunit 80 / PostItemCharge
Source: codeunit/Codeunit80.txt
- L5184 [conditional_branch] IF NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN
- L5186 [conditional_branch] ELSE
- L5189 [conditional_branch] IF SalesLineToPost."Currency Code" <> '' THEN
- L5192 [conditional_branch] ELSE
- L5197 [conditional_branch] IF SalesHeader."Currency Code" <> '' THEN
- L5213 [state_transition] SalesLine.Quantity := SalesLine.Quantity - QtyToAssign;
- L5215 [conditional_branch] IF SalesHeader."Currency Code" <> '' THEN

### Codeunit 80 / SaveTempWhseSplitSpec
Source: codeunit/Codeunit80.txt
- L5232 [conditional_branch] IF TempHandlingSpecification.FINDSET THEN

### Codeunit 80 / TransferReservToItemJnlLine
Source: codeunit/Codeunit80.txt
- L5246 [conditional_branch] IF QtyToBeShippedBase = 0 THEN
- L5250 [conditional_branch] IF NOT SalesOrderLine."Drop Shipment" THEN
- L5251 [conditional_branch] IF NOT HasSpecificTracking(SalesOrderLine."No.") AND HasInvtPickLine(SalesOrderLine) THEN
- L5258 [conditional_branch] ELSE
- L5261 [conditional_branch] ELSE BEGIN
- L5269 [conditional_branch] IF TempTrackingSpecification2.ISEMPTY THEN
- L5276 [conditional_branch] ELSE BEGIN
- L5281 [conditional_branch] IF TempTrackingSpecification2."Quantity (Base)" / QtyToBeShippedBase < 0 THEN
- L5282 [validation] ERROR(Text043);

### Codeunit 80 / TransferReservFromPurchLine
Source: codeunit/Codeunit80.txt
- L5307 [conditional_branch] IF QtyToBeShippedBase = 0 THEN
- L5320 [conditional_branch] IF NOT ReservEntry.ISEMPTY THEN
- L5323 [conditional_branch] IF TempTrackingSpecification2.ISEMPTY THEN
- L5326 [conditional_branch] ELSE BEGIN
- L5330 [conditional_branch] IF -TempTrackingSpecification2."Quantity (Base)" / QtyToBeShippedBase < 0 THEN
- L5331 [validation] ERROR(Text043);
- L5339 [conditional_branch] IF RemainingQuantity <> 0 THEN
- L5340 [validation] ERROR(Text044);

### Codeunit 80 / CopyPurchCommentLines
Source: codeunit/Codeunit80.txt
- L5369 [conditional_branch] IF PurchCommentLine.FINDSET THEN

### Codeunit 80 / GetItem
Source: codeunit/Codeunit80.txt
- L5381 [validation] TESTFIELD(Type,Type::Item);
- L5382 [validation] TESTFIELD("No.");
- L5383 [conditional_branch] IF "No." <> Item."No." THEN

### Codeunit 80 / GetNextSalesline
Source: codeunit/Codeunit80.txt
- L5390 [conditional_branch] IF NOT SalesLinesProcessed THEN
- L5391 [conditional_branch] IF SalesLine.NEXT = 1 THEN
- L5394 [conditional_branch] IF TempPrepaymentSalesLine.FIND('-') THEN BEGIN

### Codeunit 80 / CreatePrepaymentLines
Source: codeunit/Codeunit80.txt
- L5419 [conditional_branch] IF NOT FIND('+') THEN
- L5425 [conditional_branch] IF FIND('-') THEN
- L5427 [conditional_branch] IF CompleteFunctionality THEN BEGIN
- L5428 [conditional_branch] IF SalesHeader."Document Type" <> SalesHeader."Document Type"::Invoice THEN BEGIN
- L5429 [conditional_branch] IF NOT SalesHeader.Ship AND ("Qty. to Invoice" = Quantity - "Quantity Invoiced") THEN
- L5430 [conditional_branch] IF "Qty. Shipped Not Invoiced" < "Qty. to Invoice" THEN
- L5431 [record_update] VALIDATE("Qty. to Invoice","Qty. Shipped Not Invoiced");
- L5434 [conditional_branch] IF "Prepayment %" <> 100 THEN
- L5435 [conditional_branch] CASE TRUE OF
- L5456 [conditional_branch] END ELSE
- L5457 [conditional_branch] IF NOT PrePmtTestRun THEN BEGIN
- L5462 [conditional_branch] IF "Prepmt Amt to Deduct" <> 0 THEN BEGIN
- L5467 [validation] GenPostingSetup.TESTFIELD("Sales Prepayments Account");
- L5471 [conditional_branch] IF SalesHeader."Compress Prepayment" THEN BEGIN
- L5476 [conditional_branch] IF TempLineFound THEN BEGIN
- L5481 [record_update] TempPrepmtSalesLine.VALIDATE(
- L5483 [record_update] TempPrepmtSalesLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");
- L5485 [conditional_branch] IF "Prepayment %" < TempPrepmtSalesLine."Prepayment %" THEN
- L5488 [conditional_branch] END ELSE BEGIN
- L5494 [conditional_branch] IF CompleteFunctionality THEN
- L5495 [record_update] TempPrepmtSalesLine.VALIDATE(Type,TempPrepmtSalesLine.Type::"G/L Account")
- L5496 [conditional_branch] ELSE
- L5498 [record_update] TempPrepmtSalesLine.VALIDATE("No.",GenPostingSetup."Sales Prepayments Account");
- L5500 [record_update] TempPrepmtSalesLine.VALIDATE(Quantity,-1);
- L5504 [record_update] TempPrepmtSalesLine.VALIDATE("Unit Price","Prepmt Amt to Deduct");
- L5505 [record_update] TempPrepmtSalesLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");
- L5519 [conditional_branch] IF TempExtTextLine.FIND('-') THEN

### Codeunit 80 / InsertedPrepmtVATBaseToDeduct
Source: codeunit/Codeunit80.txt
- L5541 [conditional_branch] IF SalesHeader."Prices Including VAT" THEN
- L5549 [conditional_branch] ELSE
- L5554 [conditional_branch] IF "Document Type" = "Document Type"::Order THEN
- L5556 [conditional_branch] ELSE

### Codeunit 80 / DividePrepmtAmountLCY
Source: codeunit/Codeunit80.txt
- L5574 [conditional_branch] IF FINDSET THEN
- L5576 [conditional_branch] IF SalesHeader."Currency Code" <> '' THEN
- L5585 [conditional_branch] ELSE

### Codeunit 80 / UpdatePrepmtAmountInvBuf
Source: codeunit/Codeunit80.txt
- L5600 [conditional_branch] IF FINDSET(TRUE) THEN

### Codeunit 80 / AdjustPrepmtAmountLCY
Source: codeunit/Codeunit80.txt
- L5621 [conditional_branch] IF PrepmtSalesLine."Prepayment Line" THEN BEGIN
- L5628 [conditional_branch] IF FINDSET(TRUE) THEN BEGIN
- L5633 [conditional_branch] IF "Document Type" = "Document Type"::Invoice THEN BEGIN
- L5638 [conditional_branch] IF SalesLine."Qty. to Invoice" <> "Qty. to Invoice" THEN
- L5646 [conditional_branch] IF ("Prepayment %" <> 100) OR IsFinalInvoice THEN
- L5650 [conditional_branch] IF SalesHeader."Prices Including VAT" THEN
- L5651 [conditional_branch] IF (("Prepayment %" <> 100) OR IsFinalInvoice) AND (DeductionFactor = 1) THEN BEGIN
- L5656 [conditional_branch] IF "VAT Calculation Type" <> "VAT Calculation Type"::"Full VAT" THEN

### Codeunit 80 / GetQtyToInvoice
Source: codeunit/Codeunit80.txt
- L5685 [conditional_branch] IF SalesHeader.Ship THEN
- L5687 [conditional_branch] IF "Qty. to Invoice" > AllowedQtyToInvoice THEN

### Codeunit 80 / GetLineDataFromOrder
Source: codeunit/Codeunit80.txt
- L5702 [state_transition] Quantity := SalesOrderLine.Quantity;

### Codeunit 80 / CalcPrepmtRoundingAmounts
Source: codeunit/Codeunit80.txt
- L5716 [conditional_branch] IF "VAT Calculation Type" <> "VAT Calculation Type"::"Full VAT" THEN BEGIN

### Codeunit 80 / UpdatePrepmtSalesLineWithRounding
Source: codeunit/Codeunit80.txt
- L5735 [conditional_branch] IF ABS(TotalRoundingAmount[1]) <= GLSetup."Amount Rounding Precision" THEN BEGIN
- L5736 [conditional_branch] IF "Prepayment %" = 100 THEN
- L5743 [conditional_branch] IF (PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0) THEN BEGIN
- L5754 [conditional_branch] IF ("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0) THEN
- L5759 [conditional_branch] IF (PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0) THEN BEGIN
- L5772 [conditional_branch] IF "Currency Code" = '' THEN

### Codeunit 80 / DecrementPrepmtAmtInvLCY
Source: codeunit/Codeunit80.txt
- L5801 [conditional_branch] IF TempPrepmtDeductLCYSalesLine.FIND THEN BEGIN

### Codeunit 80 / AdjustFinalInvWith100PctPrepmt
Source: codeunit/Codeunit80.txt
- L5814 [conditional_branch] IF FINDSET(TRUE) THEN
- L5816 [conditional_branch] IF IsFinalInvoice THEN BEGIN
- L5818 [conditional_branch] IF "Document Type" = "Document Type"::Order THEN
- L5820 [conditional_branch] IF DiffToLineDiscAmt <> 0 THEN BEGIN

### Codeunit 80 / GetPrepmtDiffToLineAmount
Source: codeunit/Codeunit80.txt
- L5837 [conditional_branch] IF SalesLine."Prepayment %" = 100 THEN
- L5838 [conditional_branch] IF GET(SalesLine."Document Type",SalesLine."Document No.",SalesLine."Line No.") THEN

### Codeunit 80 / MergeSaleslines
Source: codeunit/Codeunit80.txt
- L5848 [conditional_branch] IF FIND('-') THEN
- L5857 [conditional_branch] IF FIND('-') THEN

### Codeunit 80 / PostJobContractLine
Source: codeunit/Codeunit80.txt
- L5867 [conditional_branch] IF SalesLine."Job Contract Entry No." = 0 THEN
- L5872 [validation] SalesLine.TESTFIELD("Job Contract Entry No.",0);
- L5874 [validation] SalesLine.TESTFIELD("Job No.");
- L5875 [validation] SalesLine.TESTFIELD("Job Task No.");
- L5877 [conditional_branch] IF SalesHeader."Document Type" = SalesHeader."Document Type"::Invoice THEN
- L5879 [conditional_branch] IF SalesHeader."Document Type" = SalesHeader."Document Type"::"Credit Memo" THEN

### Codeunit 80 / InsertICGenJnlLine
Source: codeunit/Codeunit80.txt
- L5891 [validation] SalesHeader.TESTFIELD("Sell-to IC Partner Code",'');
- L5892 [validation] SalesHeader.TESTFIELD("Bill-to IC Partner Code",'');
- L5893 [validation] SalesLine.TESTFIELD("IC Partner Ref. Type",SalesLine."IC Partner Ref. Type"::"G/L Account");
- L5898 [record_update] TempICGenJnlLine.VALIDATE("Posting Date",SalesHeader."Posting Date");
- L5905 [record_update] TempICGenJnlLine.VALIDATE("Account Type",TempICGenJnlLine."Account Type"::"IC Partner");
- L5906 [record_update] TempICGenJnlLine.VALIDATE("Account No.",SalesLine."IC Partner Code");
- L5916 [record_update] TempICGenJnlLine.VALIDATE("Bal. Account Type",TempICGenJnlLine."Bal. Account Type"::"G/L Account");
- L5917 [record_update] TempICGenJnlLine.VALIDATE("Bal. Account No.",SalesLine."No.");
- L5922 [conditional_branch] IF Vend.FINDFIRST THEN BEGIN
- L5923 [record_update] TempICGenJnlLine.VALIDATE("Bal. Gen. Bus. Posting Group",Vend."Gen. Bus. Posting Group");
- L5924 [record_update] TempICGenJnlLine.VALIDATE("Bal. VAT Bus. Posting Group",Vend."VAT Bus. Posting Group");
- L5926 [record_update] TempICGenJnlLine.VALIDATE("Bal. VAT Prod. Posting Group",SalesLine."VAT Prod. Posting Group");
- L5931 [conditional_branch] IF ICPartner."Cost Distribution in LCY" AND (SalesLine."Currency Code" <> '') THEN BEGIN
- L5943 [conditional_branch] ELSE
- L5949 [conditional_branch] END ELSE BEGIN
- L5953 [conditional_branch] IF SalesHeader."Document Type" IN [SalesHeader."Document Type"::"Return Order",SalesHeader."Document Type"::"Credit Memo"] THEN
- L5955 [conditional_branch] ELSE
- L5958 [conditional_branch] IF TempICGenJnlLine."Bal. VAT %" <> 0 THEN
- L5961 [record_update] TempICGenJnlLine.VALIDATE(Amount);

### Codeunit 80 / PostICGenJnl
Source: codeunit/Codeunit80.txt
- L5972 [conditional_branch] IF TempICGenJnlLine.FIND('-') THEN
- L5976 [conditional_branch] IF TempICGenJnlLine.Amount <> 0 THEN

### Codeunit 80 / TestGetShipmentPPmtAmtToDeduct
Source: codeunit/Codeunit80.txt
- L5995 [conditional_branch] IF SalesLine2.ISEMPTY THEN
- L5999 [conditional_branch] IF SalesLine2.FINDSET THEN
- L6001 [conditional_branch] IF SalesShptLine.GET(SalesLine2."Shipment No.",SalesLine2."Shipment Line No.") THEN BEGIN
- L6005 [conditional_branch] IF TempSalesShptLine.INSERT THEN;
- L6007 [conditional_branch] IF NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLine."Order Line No.") THEN BEGIN
- L6021 [conditional_branch] IF TempSalesLine3.FINDSET THEN
- L6023 [conditional_branch] IF TempSalesShptLine.GET(TempSalesLine3."Shipment No.",TempSalesLine3."Shipment Line No.") THEN BEGIN
- L6024 [conditional_branch] IF SalesLine2.GET(TempSalesLine3."Document Type"::Order,TempSalesShptLine."Order No.",TempSalesShptLine."Order Line No.") THEN
- L6030 [conditional_branch] IF TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct THEN
- L6031 [validation] ERROR(STRSUBSTNO(Text050,SalesLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));
- L6036 [validation] ERROR(STRSUBSTNO(Text051,SalesLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));

### Codeunit 80 / AdjustInvLineWith100PctPrepmt
Source: codeunit/Codeunit80.txt
- L6047 [conditional_branch] IF SalesInvoiceLine."Prepayment %" = 100 THEN BEGIN
- L6050 [conditional_branch] IF TempTotalSalesLine."Qty. to Invoice" = SalesOrderLine.Quantity - SalesOrderLine."Quantity Invoiced" THEN BEGIN
- L6053 [conditional_branch] IF DiffAmtToDeduct <> 0 THEN BEGIN

### Codeunit 80 / ArchiveUnpostedOrder
Source: codeunit/Codeunit80.txt
- L6068 [conditional_branch] IF NOT SalesSetup."Archive Quotes and Orders" THEN
- L6070 [conditional_branch] IF NOT (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order,SalesHeader."Document Type"::"Return Order"]) THEN
- L6076 [conditional_branch] IF SalesHeader."Document Type" = SalesHeader."Document Type"::Order THEN
- L6078 [conditional_branch] ELSE
- L6080 [conditional_branch] IF NOT SalesLine.ISEMPTY THEN BEGIN
- L6082 [transaction_boundary] COMMIT;

### Codeunit 80 / SynchBOMSerialNo
Source: codeunit/Codeunit80.txt
- L6097 [conditional_branch] IF NOT ServItemTmpCmp3.FIND('-') THEN
- L6100 [conditional_branch] IF NOT ServItemTmp3.FIND('-') THEN
- L6108 [conditional_branch] IF TempSalesShipMntLine.INSERT THEN;
- L6111 [conditional_branch] IF NOT TempSalesShipMntLine.FIND('-') THEN
- L6123 [conditional_branch] IF ServItemTmp3.FIND('-') THEN
- L6127 [conditional_branch] IF ServItemTmpCmp3.FIND('-') THEN
- L6137 [conditional_branch] IF ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4.FIND('-') THEN BEGIN
- L6142 [conditional_branch] IF ItemLedgEntry2."Item No." = ServItemTmpCmp4."No." THEN
- L6144 [conditional_branch] ELSE
- L6145 [conditional_branch] IF ItemLedgEntry2.NEXT = 0 THEN
- L6149 [conditional_branch] IF ItemLedgEntry2.FINDSET THEN
- L6161 [conditional_branch] IF TempItemLedgEntry2.FINDFIRST THEN BEGIN

### Codeunit 80 / GetGLSetup
Source: codeunit/Codeunit80.txt
- L6174 [conditional_branch] IF NOT GLSetupRead THEN

### Codeunit 80 / LockTables
Source: codeunit/Codeunit80.txt
- L6186 [conditional_branch] IF NOT GLSetup.OptimGLEntLockForMultiuserEnv THEN BEGIN
- L6188 [conditional_branch] IF GLEntry.FINDLAST THEN;

### Codeunit 80 / PostCustomerEntry
Source: codeunit/Codeunit80.txt
- L6215 [conditional_branch] IF "Currency Code" = '' THEN
- L6217 [conditional_branch] ELSE

### Codeunit 80 / UpdateSalesHeader
Source: codeunit/Codeunit80.txt
- L6250 [conditional_branch] CASE GenJnlLineDocType OF

### Codeunit 80 / CaptureOrRefundCreditCardPmnt
Source: codeunit/Codeunit80.txt
- L6271 [conditional_branch] IF NOT IsOnlinePayment(SalesHeader) THEN
- L6274 [conditional_branch] IF NOT Invoice THEN
- L6277 [conditional_branch] IF "Document Type" = "Document Type"::"Credit Memo" THEN

### Codeunit 80 / AuthorizeCreditCard
Source: codeunit/Codeunit80.txt
- L6292 [conditional_branch] IF DOPaymentMgt.IsValidPaymentMethod("Payment Method Code") THEN BEGIN
- L6293 [conditional_branch] IF DOPaymentMgt.IsAuthorizationRequired OR AuthorizationRequired THEN
- L6295 [validation] TESTFIELD("Credit Card No.");

### Codeunit 80 / MAX
Source: codeunit/Codeunit80.txt
- L6303 [conditional_branch] IF number1 > number2 THEN

### Codeunit 80 / PostBalanceEntry
Source: codeunit/Codeunit80.txt
- L6327 [conditional_branch] IF "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] THEN
- L6329 [conditional_branch] ELSE
- L6333 [conditional_branch] IF "Bal. Account Type" = "Bal. Account Type"::"Bank Account" THEN
- L6343 [conditional_branch] IF CustLedgEntry.Amount = 0 THEN
- L6345 [conditional_branch] ELSE
- L6351 [conditional_branch] IF "Currency Code" = '' THEN
- L6353 [conditional_branch] ELSE
- L6367 [conditional_branch] IF TransactionLogEntryNo <> 0 THEN BEGIN
- L6368 [conditional_branch] CASE "Document Type" OF

### Codeunit 80 / IsOnlinePayment
Source: codeunit/Codeunit80.txt
- L6390 [conditional_branch] IF DOPaymentMgt.IsValidPaymentMethod(SalesHeader."Payment Method Code") THEN

### Codeunit 80 / SortLines
Source: codeunit/Codeunit80.txt
- L6398 [conditional_branch] IF GLSetup.OptimGLEntLockForMultiuserEnv THEN
- L6400 [conditional_branch] ELSE

### Codeunit 80 / ItemLedgerEntryExist
Source: codeunit/Codeunit80.txt
- L6413 [conditional_branch] IF SalesHeader.Ship OR SalesHeader.Receive THEN
- L6419 [conditional_branch] ELSE

### Codeunit 80 / CheckCustBlockage
Source: codeunit/Codeunit80.txt
- L6433 [conditional_branch] IF SalesHeader.Receive THEN
- L6435 [conditional_branch] ELSE BEGIN
- L6436 [conditional_branch] IF SalesHeader.Ship AND CheckDocumentType(ExecuteDocCheck) THEN BEGIN
- L6442 [conditional_branch] IF NOT SalesLine.ISEMPTY THEN
- L6444 [conditional_branch] END ELSE

### Codeunit 80 / CheckDocumentType
Source: codeunit/Codeunit80.txt
- L6451 [conditional_branch] IF ExecuteDocCheck THEN BEGIN

### Codeunit 80 / UpdateWonOpportunities
Source: codeunit/Codeunit80.txt
- L6467 [conditional_branch] IF "Document Type" = "Document Type"::Order THEN BEGIN
- L6473 [conditional_branch] IF Opp.FINDFIRST THEN BEGIN
- L6481 [conditional_branch] IF OpportunityEntry.FINDFIRST THEN BEGIN

### Codeunit 80 / UpdateQtyToBeInvoiced
Source: codeunit/Codeunit80.txt
- L6491 [conditional_branch] IF TrackingSpecificationExists THEN BEGIN
- L6494 [conditional_branch] END ELSE
- L6495 [conditional_branch] IF HasATOShippedNotInvoiced THEN BEGIN
- L6497 [conditional_branch] IF ABS(QtyToBeInvoicedBase) > ABS(RemQtyToBeInvoicedBase) THEN
- L6500 [conditional_branch] END ELSE BEGIN
- L6505 [conditional_branch] IF ABS(QtyToBeInvoiced) > ABS(SalesShptLine.Quantity - SalesShptLine."Quantity Invoiced") THEN BEGIN

### Codeunit 80 / UpdateRemainingQtyToBeInvoiced
Source: codeunit/Codeunit80.txt
- L6515 [conditional_branch] IF RemQtyToInvoiceCurrLine < RemQtyToBeInvoiced THEN BEGIN

### Codeunit 80 / IsEndLoopForShippedNotInvoiced
Source: codeunit/Codeunit80.txt
- L6523 [conditional_branch] IF TrackingSpecificationExists THEN
- L6526 [conditional_branch] IF HasATOShippedNotInvoiced THEN BEGIN
- L6528 [conditional_branch] IF NOT HasATOShippedNotInvoiced THEN

### Codeunit 80 / SetItemEntryRelation
Source: codeunit/Codeunit80.txt
- L6538 [conditional_branch] IF TrackingSpecificationExists THEN BEGIN
- L6541 [conditional_branch] END ELSE
- L6542 [conditional_branch] IF HasATOShippedNotInvoiced THEN BEGIN
- L6545 [conditional_branch] END ELSE

### Codeunit 80 / PostATOAssocItemJnlLine
Source: codeunit/Codeunit80.txt
- L6555 [conditional_branch] IF SalesLine."Document Type" = SalesLine."Document Type"::Order THEN BEGIN
- L6558 [conditional_branch] IF ABS(RemQtyToBeInvoiced) >= ABS("Assembled Quantity") THEN BEGIN
- L6567 [conditional_branch] END ELSE BEGIN
- L6568 [conditional_branch] IF RemQtyToBeInvoiced <> 0 THEN

### Codeunit 80 / GetOpenLinkedATOs
Source: codeunit/Codeunit80.txt
- L6600 [conditional_branch] IF SalesLine2.FIND('-') THEN
- L6602 [conditional_branch] IF SalesLine2.AsmToOrderExists(AsmHeader) THEN
- L6603 [conditional_branch] IF AsmHeader.Status = AsmHeader.Status::Open THEN BEGIN

### Codeunit 80 / ReopenAsmOrders
Source: codeunit/Codeunit80.txt
- L6614 [conditional_branch] IF TempAsmHeader.FIND('-') THEN
- L6617 [state_transition] AsmHeader.Status := AsmHeader.Status::Open;

### Codeunit 80 / InitPostATO
Source: codeunit/Codeunit80.txt
- L6627 [conditional_branch] IF SalesLine.AsmToOrderExists(AsmHeader) THEN BEGIN
- L6635 [conditional_branch] IF NOT HasQtyToAsm(SalesLine,AsmHeader) THEN

### Codeunit 80 / PostATO
Source: codeunit/Codeunit80.txt
- L6651 [conditional_branch] IF SalesLine.AsmToOrderExists(AsmHeader) THEN BEGIN
- L6659 [conditional_branch] IF NOT HasQtyToAsm(SalesLine,AsmHeader) THEN
- L6661 [conditional_branch] IF AsmHeader."Remaining Quantity (Base)" = 0 THEN

### Codeunit 80 / FinalizePostATO
Source: codeunit/Codeunit80.txt
- L6694 [conditional_branch] IF SalesLine.AsmToOrderExists(AsmHeader) THEN BEGIN
- L6702 [validation] AsmHeader.TESTFIELD("Remaining Quantity (Base)",0);

### Codeunit 80 / CheckATOLink
Source: codeunit/Codeunit80.txt
- L6715 [conditional_branch] IF SalesLine."Qty. to Asm. to Order (Base)" = 0 THEN
- L6717 [conditional_branch] IF SalesLine.AsmToOrderExists(AsmHeader) THEN

### Codeunit 80 / DeleteATOLinks
Source: codeunit/Codeunit80.txt
- L6730 [conditional_branch] IF NOT ISEMPTY THEN

### Codeunit 80 / HasQtyToAsm
Source: codeunit/Codeunit80.txt
- L6737 [conditional_branch] IF SalesLine."Qty. to Asm. to Order (Base)" = 0 THEN
- L6739 [conditional_branch] IF SalesLine."Qty. to Ship (Base)" = 0 THEN
- L6741 [conditional_branch] IF AsmHeader."Quantity to Assemble (Base)" = 0 THEN

### Codeunit 80 / GetATOItemLedgEntriesNotInvoiced
Source: codeunit/Codeunit80.txt
- L6753 [conditional_branch] IF PostedATOLink.FindLinksFromSalesLine(SalesLine) THEN
- L6761 [conditional_branch] IF ItemLedgEntry.FINDSET THEN
- L6763 [conditional_branch] IF ItemLedgEntry.Quantity <> ItemLedgEntry."Invoiced Quantity" THEN BEGIN

### Codeunit 80 / PostWhseShptLines
Source: codeunit/Codeunit80.txt
- L6787 [conditional_branch] IF ATOLineFound THEN
- L6789 [conditional_branch] IF NonATOLineFound THEN
- L6791 [validation] SalesShptLine2.TESTFIELD(Quantity,TotalSalesShptLineQty);
- L6796 [conditional_branch] IF ATOLineFound AND (ATOWhseShptLine."Qty. to Ship (Base)" > 0) THEN
- L6799 [conditional_branch] IF NonATOLineFound AND (NonATOWhseShptLine."Qty. to Ship (Base)" > 0) THEN

### Codeunit 80 / GetCountryCode
Source: codeunit/Codeunit80.txt
- L6808 [conditional_branch] IF SalesLine."Shipment No." <> '' THEN BEGIN

### Codeunit 80 / GetCountryRegionCode
Source: codeunit/Codeunit80.txt
- L6827 [conditional_branch] IF ShipToCode <> '' THEN BEGIN

### Codeunit 80 / CheckItemCharge
Source: codeunit/Codeunit80.txt
- L6846 [conditional_branch] CASE "Applies-to Doc. Type" OF
- L6857 [validation] ERROR(Text061Err);
- L6868 [validation] ERROR(Text061Err);

### Codeunit 80 / CheckItemReservDisruption
Source: codeunit/Codeunit80.txt
- L6907 [validation] ERROR('');

### Codeunit 80 / InitProgressWindow
Source: codeunit/Codeunit80.txt
- L6925 [conditional_branch] IF SalesHeader.Invoice THEN
- L6932 [conditional_branch] ELSE

### Codeunit 80 / CheckCertificateOfSupplyStatus
Source: codeunit/Codeunit80.txt
- L6945 [conditional_branch] IF SalesShptLine.Quantity <> 0 THEN

### Codeunit 80 / HasSpecificTracking
Source: codeunit/Codeunit80.txt
- L6960 [conditional_branch] IF Item."Item Tracking Code" <> '' THEN BEGIN

### Codeunit 80 / ValidateQuantity
Source: codeunit/Codeunit80.txt
- L7008 [conditional_branch] IF STRPOS(PItemNo,'&') > 0 THEN
- L7010 [conditional_branch] ELSE
- L7015 [conditional_branch] IF LItemLedgerEntry.FIND('-') THEN
- L7020 [conditional_branch] IF (USERID = 'AD') AND (PItemNo = 'ER 012000') THEN

### Codeunit 80 / SendEmailFP
Source: codeunit/Codeunit80.txt
- L7053 [conditional_branch] IF StartDate > D THEN BEGIN
- L7059 [conditional_branch] IF StartDate = 0D THEN
- L7065 [conditional_branch] IF NoSeriesLine.FINDLAST THEN BEGIN
- L7072 [conditional_branch] IF NoSeriesLine.FINDLAST THEN
- L7077 [conditional_branch] IF MaxNoSeries <> '' THEN
- L7099 [conditional_branch] IF(int_maxseries - int_taxseries) = 5000 THEN BEGIN
- L7109 [conditional_branch] IF NoSeries.FINDFIRST THEN
- L7113 [conditional_branch] IF UserSetup.FINDFIRST THEN

### Codeunit 80 / CopyExternalDocumentLine
Source: codeunit/Codeunit80.txt
- L7143 [conditional_branch] IF WMS THEN
- L7145 [conditional_branch] ELSE
- L7150 [conditional_branch] IF ExternalDocumentLine.FIND('-') THEN

### Codeunit 80 / CalcSlsChrgLineAmt
Source: codeunit/Codeunit80.txt
- L7179 [conditional_branch] IF SalesLine.FIND('-') THEN
- L7186 [conditional_branch] IF SalesLine.Quantity <> 0 THEN

### Codeunit 80 / UpdateSlsChrgInvAmt
Source: codeunit/Codeunit80.txt
- L7211 [conditional_branch] IF SalesLine.FIND('-') THEN

### Codeunit 80 / CalcSlsChrgLineAmt2
Source: codeunit/Codeunit80.txt
- L7247 [conditional_branch] IF SalesLine.FIND('-') THEN
- L7249 [conditional_branch] IF SalesLine.Quantity * SalesLine."Qty. to Invoice" <> 0 THEN

### Codeunit 80 / UpdateSlsChrgRemLineAmt
Source: codeunit/Codeunit80.txt
- L7268 [conditional_branch] IF SlsLine.FIND('-') THEN

### Codeunit 80 / CalcInsentifTambahanLineAmt
Source: codeunit/Codeunit80.txt
- L7299 [conditional_branch] IF SalesLine.FIND('-') THEN
- L7304 [conditional_branch] IF SalesLine.Quantity <> 0 THEN
- L7312 [conditional_branch] IF SlsInvHeader.FIND('-')THEN
- L7320 [conditional_branch] IF SlsInvLine.FINDFIRST THEN

### Codeunit 80 / CalcInsentifTambahanLineAmt2
Source: codeunit/Codeunit80.txt
- L7365 [conditional_branch] IF SalesLine.FIND('-') THEN BEGIN
- L7367 [conditional_branch] IF SalesLine.Quantity <> 0 THEN
- L7371 [conditional_branch] IF tipe = 2 THEN BEGIN   //MPT - tipe 2 digunakan untuk posting invoic
- L7382 [conditional_branch] IF tipe = 2 THEN BEGIN

### Codeunit 80 / UpdateInsentifTambahanHdr
Source: codeunit/Codeunit80.txt
- L7405 [conditional_branch] IF SalesLine.FIND('-') THEN

### Codeunit 80 / PostInsentifTambahanEntry
Source: codeunit/Codeunit80.txt
- L7440 [conditional_branch] IF "Currency Code" = '' THEN
- L7442 [conditional_branch] ELSE
- L7452 [conditional_branch] IF "Document Type" = "Document Type"::Order THEN
- L7458 [conditional_branch] ELSE

### Codeunit 80 / PostStampDutyEntry
Source: codeunit/Codeunit80.txt
- L7505 [conditional_branch] IF "Currency Code" = '' THEN
- L7507 [conditional_branch] ELSE

### Codeunit 80 / InsUpdSalesItemCustRegister
Source: codeunit/Codeunit80.txt
- L7541 [conditional_branch] IF PItemNo = '' THEN
- L7543 [conditional_branch] IF LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate) THEN
- L7545 [conditional_branch] ELSE
- L7548 [conditional_branch] IF LModeInsert THEN
- L7555 [conditional_branch] IF LItem.GET(PItemNo) THEN
- L7560 [conditional_branch] ELSE
- L7561 [conditional_branch] IF LResource.GET(PItemNo) THEN
- L7567 [conditional_branch] CASE PTransaction OF
- L7571 [conditional_branch] IF PLCY THEN
- L7578 [conditional_branch] ELSE
- L7589 [conditional_branch] IF PLCY THEN
- L7596 [conditional_branch] ELSE
- L7607 [conditional_branch] IF PLCY THEN
- L7609 [conditional_branch] ELSE
- L7614 [conditional_branch] IF LModeInsert THEN
- L7616 [conditional_branch] ELSE

### Codeunit 80 / UpdateSalesInvoiceCreditMemo
Source: codeunit/Codeunit80.txt
- L7648 [conditional_branch] CASE PType OF
- L7651 [conditional_branch] IF LSalesInvHeader.GET(PDocNo) THEN
- L7654 [conditional_branch] IF LSalesInvHeader."Currency Code" <> '' THEN
- L7655 [conditional_branch] IF LSalesInvHeader."Currency Factor" <> 0 THEN
- L7657 [conditional_branch] IF LSalesInvHeader."VAT Bus. Posting Group" = 'TD' THEN
- L7665 [conditional_branch] IF LValEntry.FIND('-') THEN
- L7672 [conditional_branch] ELSE
- L7678 [conditional_branch] IF LSalesInvLine.FIND('-') THEN
- L7680 [conditional_branch] CASE LSalesInvLine.Type OF
- L7684 [conditional_branch] IF LCurrRate = 1 THEN
- L7693 [conditional_branch] ELSE
- L7708 [conditional_branch] IF LSalesCrMemoHeader.GET(PDocNo) THEN
- L7711 [conditional_branch] IF LSalesCrMemoHeader."Currency Code" <> '' THEN
- L7712 [conditional_branch] IF LSalesCrMemoHeader."Currency Factor" <> 0 THEN
- L7714 [conditional_branch] IF LSalesCrMemoHeader."Pre-Assigned No." = '' THEN
- L7720 [conditional_branch] IF LSalesCrMemoLine.FIND('-') THEN
- L7722 [conditional_branch] CASE LSalesCrMemoLine.Type OF
- L7726 [conditional_branch] IF LCurrRate = 1 THEN
- L7735 [conditional_branch] ELSE
- L7746 [conditional_branch] ELSE
- L7754 [conditional_branch] IF LValEntry.FIND('-') THEN

### Codeunit 80 / CheckDeptMAS
Source: codeunit/Codeunit80.txt
- L7772 [conditional_branch] IF sls_header."Document Type" = sls_header."Document Type"::Order THEN
- L7774 [conditional_branch] IF (sls_header."Shortcut Dimension 1 Code" = '') THEN
- L7775 [validation] ERROR('Dept. Code masih kosong');
- L7777 [conditional_branch] IF NOT (sls_header."No." IN ['371-16-01582']) THEN
- L7787 [conditional_branch] IF recSalesHeader.COUNT > 0 THEN
- L7788 [validation] ERROR('Dept Code kepala 4 baru digunakan mulai 2 Jan 2017');
- L7796 [conditional_branch] IF recSalesHeader.COUNT > 0 THEN
- L7797 [validation] ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');

### Codeunit 5704 / OnRun
Source: codeunit/Codeunit5704.txt
- L29 [conditional_branch] IF Status = Status::Open THEN BEGIN
- L30 [validation] ERROR('Status must be Released.');
- L33 [state_transition] Status := Status::Open;
- L35 [transaction_boundary] COMMIT;
- L36 [state_transition] Status := Status::Released;
- L43 [validation] TESTFIELD("Transfer-from Code");
- L44 [validation] TESTFIELD("Transfer-to Code");
- L45 [conditional_branch] IF "Transfer-from Code" = "Transfer-to Code" THEN
- L49 [validation] TESTFIELD("In-Transit Code");
- L50 [validation] TESTFIELD(Status,Status::Released);
- L51 [validation] TESTFIELD("Posting Date");
- L54 [conditional_branch] IF ("Transfer Type" = "Transfer Type"::Loan) THEN
- L56 [validation] TESTFIELD("Salesperson Code");
- L57 [validation] TESTFIELD("Purchaser Code");
- L64 [conditional_branch] IF "Shipping Advice" = "Shipping Advice"::Complete THEN
- L65 [conditional_branch] IF NOT GetShippingAdvice THEN
- L66 [validation] ERROR(Text008);
- L75 [conditional_branch] IF TransLine.ISEMPTY THEN
- L76 [validation] ERROR(Text001);
- L83 [conditional_branch] IF Location."Bin Mandatory" AND NOT (WhseShip OR InvtPickPutaway) THEN
- L95 [validation] InvtSetup.TESTFIELD("Posted Transfer Shpt. Nos.");
- L102 [conditional_branch] IF NoSeriesLine.FINDLAST THEN;
- L103 [conditional_branch] IF InvtSetup."Automatic Cost Posting" THEN BEGIN
- L105 [conditional_branch] IF GLEntry.FINDLAST THEN;
- L202 [conditional_branch] IF InvtSetup."Copy Comments Order to Shpt." THEN BEGIN
- L207 [conditional_branch] IF WhseShip THEN BEGIN
- L214 [conditional_branch] IF WhseShip THEN
- L216 [conditional_branch] IF InvtPickPutaway THEN
- L221 [conditional_branch] IF TransLine.FIND('-') THEN
- L226 [conditional_branch] IF TransLine."Item No." <> '' THEN BEGIN
- L228 [validation] Item.TESTFIELD(Blocked,FALSE);
- L237 [state_transition] TransShptLine.Quantity := TransLine."Qty. to Ship";
- L265 [conditional_branch] IF TransLine."Qty. to Ship" > 0 THEN BEGIN
- L270 [conditional_branch] IF WhseShip THEN BEGIN
- L278 [validation] WhseShptLine.TESTFIELD("Qty. to Ship",TransShptLine.Quantity);
- L282 [conditional_branch] IF WhsePosting THEN
- L296 [conditional_branch] IF WhseShip THEN
- L301 [conditional_branch] IF TransLine.FIND('-') THEN BEGIN
- L311 [state_transition] TransLine2.Quantity := TransLine."Qty. to Ship";
- L329 [record_update] TransLine.VALIDATE("Quantity Shipped",TransLine."Quantity Shipped" + TransLine."Qty. to Ship");
- L337 [conditional_branch] IF WhseShip THEN
- L340 [conditional_branch] IF WhseShip THEN BEGIN
- L351 [conditional_branch] IF NOT HeaderDeleted THEN BEGIN
- L357 [conditional_branch] IF NOT InvtPickPutaway THEN
- L358 [transaction_boundary] COMMIT;

### Codeunit 5704 / PostItemJnlLine
Source: codeunit/Codeunit5704.txt
- L425 [conditional_branch] IF Rec_Loc.GET(TransShptHeader2."Transfer-from Code") AND Rec_Loc.Ownership THEN
- L426 [conditional_branch] IF (TransShptLine2.Owner <> '') THEN
- L428 [conditional_branch] ELSE
- L452 [state_transition] ItemJnlLine.Quantity := TransShptLine2.Quantity;
- L484 [conditional_branch] IF (Rec_Item."Item Tracking Code" <> '') THEN
- L486 [conditional_branch] ELSE

### Codeunit 5704 / CopyCommentLines
Source: codeunit/Codeunit5704.txt
- L502 [conditional_branch] IF InvtCommentLine.FIND('-') THEN

### Codeunit 5704 / CheckDim
Source: codeunit/Codeunit5704.txt
- L518 [conditional_branch] IF TransLine.FINDFIRST THEN BEGIN

### Codeunit 5704 / CheckDimComb
Source: codeunit/Codeunit5704.txt
- L526 [conditional_branch] IF TransferLine."Line No." = 0 THEN
- L527 [conditional_branch] IF NOT DimMgt.CheckDimIDComb(TransferHeader."Dimension Set ID") THEN
- L528 [validation] ERROR(
- L531 [conditional_branch] IF TransferLine."Line No." <> 0 THEN
- L532 [conditional_branch] IF NOT DimMgt.CheckDimIDComb(TransferLine."Dimension Set ID") THEN
- L533 [validation] ERROR(

### Codeunit 5704 / CheckDimValuePosting
Source: codeunit/Codeunit5704.txt
- L545 [conditional_branch] IF TransferLine."Line No." = 0 THEN
- L546 [conditional_branch] IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferHeader."Dimension Set ID") THEN
- L547 [validation] ERROR(Text007,TransHeader."No.",TransferLine."Line No.",DimMgt.GetDimValuePostingErr);
- L549 [conditional_branch] IF TransferLine."Line No." <> 0 THEN
- L550 [conditional_branch] IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferLine."Dimension Set ID") THEN
- L551 [validation] ERROR(Text007,TransHeader."No.",TransferLine."Line No.",DimMgt.GetDimValuePostingErr);

### Codeunit 5704 / AssignLineNo
Source: codeunit/Codeunit5704.txt
- L564 [conditional_branch] IF TransLine3.FINDLAST THEN

### Codeunit 5704 / InsertShptEntryRelation
Source: codeunit/Codeunit5704.txt
- L576 [conditional_branch] IF WhsePosting THEN BEGIN
- L582 [conditional_branch] IF ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2) THEN BEGIN
- L584 [conditional_branch] IF TempHandlingSpecification2.FIND('-') THEN BEGIN
- L586 [conditional_branch] IF WhsePosting OR WhseShip OR InvtPickPutaway THEN BEGIN
- L589 [conditional_branch] IF WhseSNRequired OR WhseLNRequired THEN BEGIN
- L611 [conditional_branch] END ELSE

### Codeunit 5704 / TransferTracking
Source: codeunit/Codeunit5704.txt
- L621 [conditional_branch] IF TempHandlingSpecification.FIND('-') THEN BEGIN
- L630 [conditional_branch] IF TransferQty > 0 THEN

### Codeunit 5704 / CheckWarehouse
Source: codeunit/Codeunit5704.txt
- L641 [conditional_branch] IF Location."Require Pick" OR Location."Require Shipment" THEN BEGIN
- L642 [conditional_branch] IF Location."Bin Mandatory" THEN
- L644 [conditional_branch] ELSE
- L655 [conditional_branch] IF ShowError THEN
- L656 [validation] ERROR(

### Codeunit 5704 / GetLocation
Source: codeunit/Codeunit5704.txt
- L666 [conditional_branch] IF LocationCode = '' THEN
- L668 [conditional_branch] ELSE
- L669 [conditional_branch] IF Location.Code <> LocationCode THEN

### Codeunit 5704 / PostWhseJnlLine
Source: codeunit/Codeunit5704.txt
- L682 [state_transition] Quantity := OriginalQuantity;
- L685 [conditional_branch] IF Location."Bin Mandatory" THEN
- L686 [conditional_branch] IF WMSMgmt.CreateWhseJnlLine(ItemJnlLine,1,WhseJnlLine,FALSE) THEN BEGIN
- L690 [conditional_branch] IF TempWhseJnlLine2.FIND('-') THEN

### Codeunit 5704 / GetShippingAdvice
Source: codeunit/Codeunit5704.txt
- L711 [conditional_branch] IF TransLine.FIND('-') THEN

### Codeunit 5704 / CheckItemInInventory
Source: codeunit/Codeunit5704.txt
- L730 [conditional_branch] IF Inventory <= 0 THEN
- L731 [validation] ERROR(Text009,TransLine."Item No.");

### Codeunit 5704 / CheckItemInInventoryAndWarehouse
Source: codeunit/Codeunit5704.txt
- L743 [conditional_branch] IF  NeedCheckWarehouse THEN

### Codeunit 5980 / PostWithLines
Source: codeunit/Codeunit5980.txt
- L83 [conditional_branch] IF PostingDateExists AND (ReplacePostingDate OR (ServiceHeader."Posting Date" = 0D)) THEN BEGIN
- L85 [record_update] ServiceHeader.VALIDATE("Currency Code");
- L87 [conditional_branch] IF PostingDateExists AND (ReplaceDocumentDate OR (ServiceHeader."Document Date" = 0D)) THEN
- L88 [record_update] ServiceHeader.VALIDATE("Document Date",PostingDate);
- L92 [conditional_branch] IF Invoice THEN
- L94 [conditional_branch] ELSE
- L98 [conditional_branch] IF ServDocumentsMgt.SetNoSeries(ServiceHeader) THEN
- L117 [conditional_branch] IF Ship THEN BEGIN
- L121 [conditional_branch] IF Invoice THEN
- L122 [conditional_branch] IF "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] THEN
- L124 [conditional_branch] ELSE
- L127 [conditional_branch] IF WhseShip THEN BEGIN
- L144 [conditional_branch] IF WhseShip THEN BEGIN
- L145 [conditional_branch] IF TempWarehouseShipmentLine.FINDSET THEN
- L152 [conditional_branch] IF WarehouseShipmentHeaderLocal.GET(WarehouseShipmentHeader."No.") THEN
- L159 [conditional_branch] IF WhseShip THEN
- L161 [transaction_boundary] COMMIT;

### Codeunit 5980 / CheckAndSetPostingConstants
Source: codeunit/Codeunit5980.txt
- L199 [conditional_branch] CASE "Document Type" OF
- L214 [conditional_branch] IF NOT (PassedShip OR PassedInvoice OR PassedConsume) THEN
- L215 [validation] ERROR(Text001);
- L217 [conditional_branch] IF Invoice AND ("Document Type" <> "Document Type"::"Credit Memo") THEN
- L218 [validation] TESTFIELD("Due Date");

### Codeunit 5980 / TestMandatoryFields
Source: codeunit/Codeunit5980.txt
- L228 [validation] TESTFIELD("Document Type");
- L229 [validation] TESTFIELD("Customer No.");
- L230 [validation] TESTFIELD("Bill-to Customer No.");
- L231 [validation] TESTFIELD("Posting Date");
- L232 [validation] TESTFIELD("Document Date");
- L233 [conditional_branch] IF PassedServiceLine.ISEMPTY THEN
- L235 [conditional_branch] ELSE BEGIN
- L236 [conditional_branch] IF "Posting Date" <> PassedServiceLine."Posting Date" THEN BEGIN
- L237 [conditional_branch] IF GenJnlCheckLine.DateNotAllowed(PassedServiceLine."Posting Date") THEN
- L240 [conditional_branch] IF GenJnlCheckLine.DateNotAllowed("Posting Date") THEN

### Codeunit 5980 / TestDeleteHeader
Source: codeunit/Codeunit5980.txt
- L279 [validation] SourceCodeSetup.TESTFIELD("Deleted Document");
- L282 [conditional_branch] IF ("Shipping No. Series" <> '') AND ("Shipping No." <> '') THEN BEGIN
- L297 [conditional_branch] IF "Posting No." <> '' THEN
- L299 [conditional_branch] IF "Document Type" = "Document Type"::Invoice THEN BEGIN
- L302 [conditional_branch] END ELSE BEGIN
- L320 [conditional_branch] IF "Posting No." <> '' THEN

### Codeunit 5980 / LockTables
Source: codeunit/Codeunit5980.txt
- L338 [conditional_branch] IF NOT GLSetup.OptimGLEntLockForMultiuserEnv THEN BEGIN
- L340 [conditional_branch] IF GLEntry.FIND('+') THEN;

### Codeunit 5980 / DeleteHeader
Source: codeunit/Codeunit5980.txt
- L348 [conditional_branch] IF ServiceShptHeader."No." <> '' THEN BEGIN
- L357 [conditional_branch] IF ServiceInvHeader."No." <> '' THEN BEGIN
- L366 [conditional_branch] IF ServiceCrMemoHeader."No." <> '' THEN BEGIN

### Codeunit 5980 / CollectWhseShipmentInformation
Source: codeunit/Codeunit5980.txt
- L390 [conditional_branch] IF NOT ServiceLine.FINDSET THEN
- L398 [conditional_branch] IF WarehouseShipmentLineLocal.FINDSET THEN
- L400 [conditional_branch] IF WarehouseShipmentLineLocal."Qty. to Ship" <> 0 THEN BEGIN
- L406 [conditional_branch] IF TempWarehouseShipmentHeader.INSERT THEN;

### Codeunit 5980 / CollectItemTrackingInformationFromWhseShptLine
Source: codeunit/Codeunit5980.txt
- L422 [conditional_branch] IF NOT FINDSET THEN

### Codeunit 5980 / SaveItemTrackingInformationForWhseShptLine
Source: codeunit/Codeunit5980.txt
- L446 [conditional_branch] IF NOT FINDSET THEN
- L452 [conditional_branch] IF EntriesExist THEN

### Codeunit 5980 / TestServLinePostingDate
Source: codeunit/Codeunit5980.txt
- L468 [conditional_branch] IF FINDSET THEN
- L470 [conditional_branch] IF GenJnlCheckLine.DateNotAllowed("Posting Date") THEN

## Semantic evidence summary (static observations, not execution order)
### Conditional Branch (1845)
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
### Record Delete (2)
- codeunit/Codeunit90.txt:6292 DELETEALL(TRUE);
- codeunit/Codeunit70.txt:146 PurchLine2.DELETE(TRUE);
### Record Insert (3)
- codeunit/Codeunit90.txt:709 PurchCrMemoHeader.INSERT(TRUE);
- codeunit/Codeunit90.txt:3988 PurchCrMemoHeader.INSERT(TRUE);
- codeunit/Codeunit80.txt:756 ReturnRcptHeader.INSERT(TRUE);
### Record Update (112)
- codeunit/Codeunit90.txt:82 VALIDATE("Currency Code");
- codeunit/Codeunit90.txt:86 VALIDATE("Document Date",PostingDate);
- codeunit/Codeunit90.txt:3703 VALIDATE(Type,Type::"G/L Account");
- codeunit/Codeunit90.txt:3705 VALIDATE("No.",VendPostingGr."Invoice Rounding Account");
- codeunit/Codeunit90.txt:3706 VALIDATE(Quantity,1);
- codeunit/Codeunit90.txt:3708 VALIDATE("Return Qty. to Ship",Quantity)
- codeunit/Codeunit90.txt:3710 VALIDATE("Qty. to Receive",Quantity);
- codeunit/Codeunit90.txt:3712 VALIDATE("Direct Unit Cost",InvoiceRoundingAmount)
- codeunit/Codeunit90.txt:3714 VALIDATE(
- codeunit/Codeunit90.txt:3720 VALIDATE("Amount Including VAT",InvoiceRoundingAmount);
- codeunit/Codeunit90.txt:5267 VALIDATE("Qty. to Invoice","Qty. Rcd. Not Invoiced");
- codeunit/Codeunit90.txt:5322 TempPrepmtPurchLine.VALIDATE(
- codeunit/Codeunit90.txt:5324 TempPrepmtPurchLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");
- codeunit/Codeunit90.txt:5336 TempPrepmtPurchLine.VALIDATE(Type,TempPrepmtPurchLine.Type::"G/L Account")
- codeunit/Codeunit90.txt:5339 TempPrepmtPurchLine.VALIDATE("No.",GenPostingSetup."Purch. Prepayments Account");
- codeunit/Codeunit90.txt:5340 TempPrepmtPurchLine.VALIDATE(Quantity,-1);
- codeunit/Codeunit90.txt:5344 TempPrepmtPurchLine.VALIDATE("Direct Unit Cost","Prepmt Amt to Deduct");
- codeunit/Codeunit90.txt:5345 TempPrepmtPurchLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");
- codeunit/Codeunit90.txt:5722 TempICGenJnlLine.VALIDATE("Posting Date",PurchHeader."Posting Date");
- codeunit/Codeunit90.txt:5729 TempICGenJnlLine.VALIDATE("Account Type",TempICGenJnlLine."Account Type"::"IC Partner");
- codeunit/Codeunit90.txt:5730 TempICGenJnlLine.VALIDATE("Account No.",PurchLine."IC Partner Code");
- codeunit/Codeunit90.txt:5740 TempICGenJnlLine.VALIDATE("Bal. Account Type",TempICGenJnlLine."Bal. Account Type"::"G/L Account");
- codeunit/Codeunit90.txt:5741 TempICGenJnlLine.VALIDATE("Bal. Account No.",PurchLine."No.");
- codeunit/Codeunit90.txt:5747 TempICGenJnlLine.VALIDATE("Bal. Gen. Bus. Posting Group",Cust."Gen. Bus. Posting Group");
- codeunit/Codeunit90.txt:5748 TempICGenJnlLine.VALIDATE("Bal. VAT Bus. Posting Group",Cust."VAT Bus. Posting Group");
- Further observations appear in source-level reconstruction above.
### State Transition (40)
- codeunit/Codeunit90.txt:440 Status := PrevStatus;
- codeunit/Codeunit90.txt:446 Status := Status::Released;
- codeunit/Codeunit90.txt:478 ICHandledInboxTransaction.Status := ICHandledInboxTransaction.Status::Posted;
- codeunit/Codeunit90.txt:1113 DropShptPostBuffer.Quantity := PurchLine."Qty. to Receive";
- codeunit/Codeunit90.txt:1182 PurchRcptLine.Quantity := TempPurchLine."Qty. to Receive";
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
- codeunit/Codeunit414.txt:161 Status := Status::"Pending Prepayment";
- codeunit/Codeunit414.txt:174 Status := Status::Released;
- codeunit/Codeunit414.txt:212 Status := Status::Open;
- codeunit/Codeunit414.txt:253 Status := Status::"Pending Prepayment";
- codeunit/Codeunit415.txt:88 Status := Status::"Pending Prepayment";
- codeunit/Codeunit415.txt:93 Status := Status::Released;
- codeunit/Codeunit415.txt:209 Status := Status::Open;
- Further observations appear in source-level reconstruction above.
### Transaction Boundary (16)
- codeunit/Codeunit90.txt:411 COMMIT;
- codeunit/Codeunit90.txt:430 COMMIT;
- codeunit/Codeunit90.txt:445 COMMIT;
- codeunit/Codeunit90.txt:450 ArchiveUnpostedOrder; // has a COMMIT;
- codeunit/Codeunit90.txt:5907 COMMIT;
- codeunit/Codeunit5763.txt:114 COMMIT;
- codeunit/Codeunit5763.txt:129 COMMIT;
- codeunit/Codeunit414.txt:255 COMMIT;
- codeunit/Codeunit415.txt:256 COMMIT;
- codeunit/Codeunit80.txt:440 COMMIT;
- codeunit/Codeunit80.txt:459 COMMIT;
- codeunit/Codeunit80.txt:464 ArchiveUnpostedOrder; // has a COMMIT;
- codeunit/Codeunit80.txt:6082 COMMIT;
- codeunit/Codeunit5704.txt:35 COMMIT;
- codeunit/Codeunit5704.txt:358 COMMIT;
- codeunit/Codeunit5980.txt:161 COMMIT;
### Validation (391)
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
- Codeunit 90:1208 → Codeunit 90.SaveTempWhseSplitSpec (local)
- Codeunit 90:1222 → Codeunit 90.SaveTempWhseSplitSpec (local)
- Codeunit 90:1228 → Codeunit 90.InsertRcptEntryRelation (local)
- Codeunit 90:2315 → Codeunit 90.CalcBaseQty (local)
- Codeunit 90:2316 → Codeunit 90.CalcBaseQty (local)
- Codeunit 90:2350 → Codeunit 90.GetLocation (local)
- Codeunit 90:2355 → Codeunit 90.CreateWhseJnlLine (local)
- Codeunit 90:2390 → Codeunit 90.PostItemJrnlLineJobConsumption (local)
- Codeunit 90:2427 → Codeunit 90.PostItemJrnlLineJobConsumption (local)
- Codeunit 90:2440 → Codeunit 90.CreatePositiveEntry (local)
- Codeunit 90:2442 → Codeunit 90.RevertWarehouseEntry (local)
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
- Codeunit 90:6175 → Codeunit 90.GetCountryRegionCode (local)
- Codeunit 90:6181 → Codeunit 90.GetCountryRegionCode (local)
- Codeunit 90:6229 → Codeunit 90.InsertTempSKU (local)
- Codeunit 5763:21 → Codeunit 5763.CheckDeptMAS (local)
- Codeunit 5763:84 → Codeunit 5763.GetLocation (local)
- Codeunit 5763:86 → Codeunit 5763.CheckItemTrkgPicked (local)
- Codeunit 5763:103 → Codeunit 5763.GetLocation (local)
- Codeunit 5763:126 → Codeunit 5763.EnsureAuthorization (local)
- Codeunit 5763:127 → Codeunit 5763.InitSourceDocumentLines (local)
- Codeunit 5763:132 → Codeunit 5763.PostSourceDocument (local)
- Codeunit 5763:189 → Codeunit 414 (typed_variable)
- Codeunit 5763:235 → Codeunit 415 (typed_variable)
- Codeunit 5763:305 → Codeunit 416 (typed_variable)
- Codeunit 5763:308 → Codeunit 5763.ModifyIfDifferent (local)
- Codeunit 5763:309 → Codeunit 5763.ModifyIfDifferent (local)
- Codeunit 5763:310 → Codeunit 5763.ModifyIfDifferent (local)
- Codeunit 5763:324 → Codeunit 5763.HandleSalesLine (local)
- Codeunit 5763:326 → Codeunit 5763.HandlePurchaseLine (local)
- Codeunit 5763:328 → Codeunit 5763.HandleTransferLine (local)
- Codeunit 5763:330 → Codeunit 5763.HandleServiceLine (local)
- Codeunit 5763:385 → Codeunit 80 (typed_variable)
- Codeunit 5763:390 → Codeunit 80 (typed_variable)
- Codeunit 5763:399 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:403 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:420 → Codeunit 90 (typed_variable)
- Codeunit 5763:425 → Codeunit 90 (typed_variable)
- Codeunit 5763:434 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:438 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:449 → Codeunit 5704 (typed_variable)
- Codeunit 5763:454 → Codeunit 5704 (typed_variable)
- Codeunit 5763:472 → Codeunit 5980 (typed_variable)
- Codeunit 5763:477 → Codeunit 5980 (typed_variable)
- Codeunit 5763:485 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:489 → Codeunit 5763.PrintReport (local)
- Codeunit 5763:672 → Codeunit 5763.UpdateWhseShptLineBuf (local)
- Codeunit 5763:706 → Codeunit 5763.PostWhseJnlLine (local)
- Codeunit 5763:727 → Codeunit 5763.GetLocation (local)
- Codeunit 5763:729 → Codeunit 5763.CreateWhseJnlLine (local)
- Codeunit 5763:767 → Codeunit 5763.GetItemUnitOfMeasure2 (local)
- Codeunit 5763:1235 → Codeunit 5763.code (local)
- Codeunit 70:20 → Codeunit 70.CalculateInvoiceDiscount (local)
- Codeunit 70:150 → Codeunit 70.VendInvDiscRecExists (local)
- Codeunit 70:188 → Codeunit 70.CalculateInvoiceDiscount (local)
- Codeunit 414:35 → Codeunit 414.CheckDept (local)
- Codeunit 414:153 → "Sales-Calc. Discount" (symbolic_unresolved)
- Codeunit 414:160 → Codeunit 414.TestPrepayment (local)
- Codeunit 414:182 → Codeunit 414.ReleaseATOs (local)
- Codeunit 414:215 → Codeunit 414.ReopenATOs (local)
- Codeunit 414:265 → "Release Sales Document" (symbolic_unresolved)
- Codeunit 414:280 → Codeunit 414.TestApprovalLimit (local)
- Codeunit 414:283 → "Release Sales Document" (symbolic_unresolved)
- Codeunit 414:294 → Codeunit 414.CheckSO (local)
- Codeunit 414:295 → "Release Sales Document" (symbolic_unresolved)
- Codeunit 414:310 → Codeunit 414.Reopen (local)
- Codeunit 414:313 → Codeunit 414.Reopen (local)
- Codeunit 414:359 → "Release Assembly Document" (symbolic_unresolved)
- Codeunit 415:33 → Codeunit 415.CheckDept (local)
- Codeunit 415:72 → "Purch.-Calc.Discount" (symbolic_unresolved)
- Codeunit 415:87 → Codeunit 415.TestPrepayment (local)
- Codeunit 415:266 → "Release Purchase Document" (symbolic_unresolved)
- Codeunit 415:281 → Codeunit 415.TestApprovalLimit (local)
- Codeunit 415:282 → "Release Purchase Document" (symbolic_unresolved)
- Codeunit 415:290 → "Release Purchase Document" (symbolic_unresolved)
- Codeunit 415:304 → Codeunit 415.Reopen (local)
- Codeunit 415:307 → Codeunit 415.Reopen (local)
- Codeunit 416:88 → "Release Service Document" (symbolic_unresolved)
- Codeunit 416:93 → Codeunit 416.Reopen (local)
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
- Codeunit 80:454 → Codeunit 60 (typed_variable)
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
- Codeunit 80:1212 → Codeunit 80.UpdateInvoicedQtyOnShipmentLine (local)
- Codeunit 80:1214 → Codeunit 80.PostItemJnlLine (local)
- Codeunit 80:1221 → Codeunit 80.IsEndLoopForShippedNotInvoiced (local)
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
- Codeunit 80:7809 → Codeunit 80.OnRun (local)
- Codeunit 80:7813 → Codeunit 80.ValidateQuantity (local)
- Codeunit 80:7813 → Codeunit 80.SendEmailFP (local)
- Codeunit 80:7813 → Codeunit 80.CopyExternalDocumentLine (local)
- Codeunit 80:7841 → Codeunit 80.OnRun (local)
- Codeunit 5704:32 → "Release Transfer Document" (symbolic_unresolved)
- Codeunit 5704:80 → Codeunit 5704.CheckItemInInventoryAndWarehouse (local)
- Codeunit 5704:82 → Codeunit 5704.GetLocation (local)
- Codeunit 5704:203 → Codeunit 5704.CopyCommentLines (local)
- Codeunit 5704:268 → Codeunit 5704.PostItemJnlLine (local)
- Codeunit 5704:269 → Codeunit 5704.InsertShptEntryRelation (local)
- Codeunit 5704:283 → Codeunit 5704.PostWhseJnlLine (local)
- Codeunit 5704:302 → Codeunit 5704.AssignLineNo (local)
- Codeunit 5704:327 → Codeunit 5704.TransferTracking (local)
- Codeunit 5704:514 → Codeunit 5704.CheckDimComb (local)
- Codeunit 5704:515 → Codeunit 5704.CheckDimValuePosting (local)
- Codeunit 5704:519 → Codeunit 5704.CheckDimComb (local)
- Codeunit 5704:520 → Codeunit 5704.CheckDimValuePosting (local)
- Codeunit 5704:640 → Codeunit 5704.GetLocation (local)
- Codeunit 5704:684 → Codeunit 5704.GetLocation (local)
- Codeunit 5704:693 → Codeunit 7301 (typed_variable)
- Codeunit 5704:742 → Codeunit 5704.CheckItemInInventory (local)
- Codeunit 5704:744 → Codeunit 5704.CheckWarehouse (local)
- Codeunit 5980:26 → Codeunit 5980.PostWithLines (local)
- Codeunit 5980:89 → Codeunit 5980.Initialize (local)
- Codeunit 5980:104 → Codeunit 5980.CollectWhseShipmentInformation (local)
- Codeunit 5980:106 → Codeunit 5980.LockTables (local)
- Codeunit 5980:147 → Codeunit 5980.CollectItemTrackingInformationFromWhseShptLine (local)
- Codeunit 5980:156 → Codeunit 5980.Finalize (local)
- Codeunit 5980:171 → Codeunit 5980.SetPostingOptions (local)
- Codeunit 5980:172 → Codeunit 5980.TestMandatoryFields (local)
- Codeunit 5980:177 → Codeunit 5980.CheckAndSetPostingConstants (local)
- Codeunit 5980:220 → Codeunit 5980.SetPostingOptions (local)
- Codeunit 5980:234 → Codeunit 5980.TestServLinePostingDate (local)
- Codeunit 5980:347 → Codeunit 5980.TestDeleteHeader (local)
- Codeunit 5980:403 → Codeunit 5980.SaveItemTrackingInformationForWhseShptLine (local)

## Source-order evidence links
- Adjacent source observations (not CFG or runtime reachability): 3180

## Source traversal limitations
- Traversal truncated: false
- Unresolved targets: 0
- Discovered procedures in loaded objects: 360
- Visited procedures: 360
- Pending nodes at cap: 0
- Source statements line-verified: 3483
- Invalid source evidence: 0
- Variable-typed and event-based dispatch may not resolve statically.

## Coverage metrics
- Source nodes visited: 369
- Source call edges: 3592
- Source statements: 3483
- Unresolved source nodes: 0
- Discovered procedures: 360
- Visited procedures: 360
- Pending at cap: 0
- Source lines verified: 3483

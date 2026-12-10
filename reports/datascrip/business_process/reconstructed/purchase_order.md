# Purchase Order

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

### Codeunit 12
Candidate: candidates/Codeunit_12.md
Source object: codeunit/Codeunit12.txt
Candidate SHA256: e7161f6e39fe5e5cfb169ff6d8d12a92a4931e26b75b864d744d464461d40f3b
Trace excerpts (not yet source-line verified):
- > transaction commit, or actual business outcome.
- - Maximum call depth: `5`
- - CALL edges: `768`
- - Procedures with condition analysis: `447`
- | Call edges | 768 |
- | Unresolved call targets | 0 |
- | Source effect commit | 1 |
- | Source effect error | 90 |
- ## 3. Procedure call paths
- - Call path: Codeunit 12.ABSMax
- - Condition analysis: analyzed
- **Source-level effects by branch**

### Codeunit 22
Candidate: candidates/Codeunit_22.md
Source object: codeunit/Codeunit22.txt
Candidate SHA256: 85ff6922282b0c9759e1f7fde316c2297260125d2e8e02c20daef9c802ee3805
Trace excerpts (not yet source-line verified):
- > transaction commit, or actual business outcome.
- - Maximum call depth: `5`
- - CALL edges: `1000`
- - Procedures with condition analysis: `592`
- | Call edges | 1000 |
- | Unresolved call targets | 0 |
- | Source effect error | 88 |
- ## 3. Procedure call paths
- - Call path: Codeunit 22.AllowAdjmtOnPosting
- - Condition analysis: analyzed
- **Source-level effects by branch**
- - Call path: Codeunit 22.AllowProdApplication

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

### Codeunit 5760 / object scope
Source: codeunit/Codeunit5760.txt

### Codeunit 12 / object scope
Source: codeunit/Codeunit12.txt

### Codeunit 22 / object scope
Source: codeunit/Codeunit22.txt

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
- codeunit/Codeunit5760.txt:96 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit5760.txt:99 [data_or_transaction] `FINDSET(TRUE,TRUE);`
- codeunit/Codeunit5760.txt:100 [branch] `REPEAT`
- codeunit/Codeunit5760.txt:101 [data_or_transaction] `SETRANGE("Source Type","Source Type");`
- codeunit/Codeunit5760.txt:102 [data_or_transaction] `SETRANGE("Source Subtype","Source Subtype");`
- codeunit/Codeunit5760.txt:103 [data_or_transaction] `SETRANGE("Source No.","Source No.");`
- codeunit/Codeunit5760.txt:108 [data_or_transaction] `COMMIT;`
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

### Codeunit 12 / GetGLReg
Source: codeunit/Codeunit12.txt

### Codeunit 12 / RunWithCheck
Source: codeunit/Codeunit12.txt

### Codeunit 12 / RunWithoutCheck
Source: codeunit/Codeunit12.txt

### Codeunit 12 / Code
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:124 [branch] `IF EmptyLine THEN BEGIN`
- codeunit/Codeunit12.txt:129 [branch] `IF CheckLine THEN BEGIN`
- codeunit/Codeunit12.txt:130 [branch] `IF OverrideDimErr THEN`
- codeunit/Codeunit12.txt:137 [branch] `IF "Bill-to/Pay-to No." = '' THEN`
- codeunit/Codeunit12.txt:138 [branch] `CASE TRUE OF`
- codeunit/Codeunit12.txt:144 [branch] `IF "Document Date" = 0D THEN`
- codeunit/Codeunit12.txt:146 [branch] `IF "Due Date" = 0D THEN`
- codeunit/Codeunit12.txt:153 [branch] `IF NextEntryNo = 0 THEN`
- codeunit/Codeunit12.txt:155 [branch] `ELSE`
- codeunit/Codeunit12.txt:158 [branch] `IF "Account No." <> '' THEN BEGIN`
- codeunit/Codeunit12.txt:170 [branch] `IF "Bal. Account No." <> '' THEN BEGIN`

### Codeunit 12 / PostGenJnlLine
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:183 [branch] `CASE "Account Type" OF`

### Codeunit 12 / InitAmounts
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:204 [branch] `IF "Currency Code" = '' THEN BEGIN`
- codeunit/Codeunit12.txt:209 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:211 [data_or_transaction] `Currency.TESTFIELD("Amount Rounding Precision");`
- codeunit/Codeunit12.txt:212 [branch] `IF NOT "System-Created Entry" THEN BEGIN`
- codeunit/Codeunit12.txt:219 [branch] `IF "Additional-Currency Posting" = "Additional-Currency Posting"::None THEN BEGIN`
- codeunit/Codeunit12.txt:220 [branch] `IF Amount <> ROUND(Amount,Currency."Amount Rounding Precision") THEN`
- codeunit/Codeunit12.txt:224 [branch] `IF "Amount (LCY)" <> ROUND("Amount (LCY)") THEN`

### Codeunit 12 / InitLastDocDate
Source: codeunit/Codeunit12.txt

### Codeunit 12 / InitVAT
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:249 [branch] `IF "Gen. Posting Type" <> 0 THEN BEGIN // None`
- codeunit/Codeunit12.txt:251 [data_or_transaction] `TESTFIELD("VAT Calculation Type",VATPostingSetup."VAT Calculation Type");`
- codeunit/Codeunit12.txt:252 [branch] `CASE "VAT Posting" OF`
- codeunit/Codeunit12.txt:256 [branch] `CASE "VAT Calculation Type" OF`
- codeunit/Codeunit12.txt:258 [branch] `IF "VAT Difference" <> 0 THEN BEGIN`
- codeunit/Codeunit12.txt:262 [branch] `IF "Source Currency Code" = AddCurrencyCode THEN`
- codeunit/Codeunit12.txt:264 [branch] `ELSE`
- codeunit/Codeunit12.txt:266 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:272 [branch] `IF "Source Currency Code" = AddCurrencyCode THEN`
- codeunit/Codeunit12.txt:277 [branch] `ELSE`
- codeunit/Codeunit12.txt:282 [branch] `CASE "Gen. Posting Type" OF`
- codeunit/Codeunit12.txt:284 [branch] `IF "VAT Difference" <> 0 THEN BEGIN`
- codeunit/Codeunit12.txt:286 [branch] `IF "Source Currency Code" = AddCurrencyCode THEN`
- codeunit/Codeunit12.txt:288 [branch] `ELSE`
- codeunit/Codeunit12.txt:290 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:295 [branch] `IF "Source Currency Code" = AddCurrencyCode THEN`
- codeunit/Codeunit12.txt:300 [branch] `ELSE`
- codeunit/Codeunit12.txt:311 [branch] `CASE "Gen. Posting Type" OF`
- codeunit/Codeunit12.txt:314 [data_or_transaction] `VATPostingSetup.TESTFIELD("Sales VAT Account");`
- codeunit/Codeunit12.txt:315 [data_or_transaction] `TESTFIELD("Account No.",VATPostingSetup."Sales VAT Account");`
- codeunit/Codeunit12.txt:319 [data_or_transaction] `VATPostingSetup.TESTFIELD("Purchase VAT Account");`
- codeunit/Codeunit12.txt:320 [data_or_transaction] `TESTFIELD("Account No.",VATPostingSetup."Purchase VAT Account");`
- codeunit/Codeunit12.txt:326 [branch] `IF "Source Currency Code" = AddCurrencyCode THEN`
- codeunit/Codeunit12.txt:328 [branch] `ELSE`
- codeunit/Codeunit12.txt:342 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:351 [branch] `IF "Source Currency Code" = AddCurrencyCode THEN`
- codeunit/Codeunit12.txt:353 [branch] `ELSE`
- codeunit/Codeunit12.txt:359 [branch] `IF "Gen. Posting Type" <> "Gen. Posting Type"::Settlement THEN BEGIN`
- codeunit/Codeunit12.txt:362 [branch] `IF "Source Currency Code" = AddCurrencyCode THEN`
- codeunit/Codeunit12.txt:364 [branch] `ELSE`

### Codeunit 12 / PostVAT
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:391 [branch] `CASE "VAT Calculation Type" OF`
- codeunit/Codeunit12.txt:396 [branch] `IF "VAT Posting" = "VAT Posting"::"Automatic VAT Entry" THEN`
- codeunit/Codeunit12.txt:398 [branch] `IF "Gen. Posting Type" = "Gen. Posting Type"::Settlement THEN`
- codeunit/Codeunit12.txt:418 [branch] `CASE "VAT Posting" OF`
- codeunit/Codeunit12.txt:440 [branch] `ELSE BEGIN`
- codeunit/Codeunit12.txt:449 [branch] `WHILE SalesTaxCalculate.GetSalesTaxLine(TaxDetail2,VATAmount,VATBase) DO BEGIN`
- codeunit/Codeunit12.txt:451 [branch] `IF TaxDetailFound THEN`
- codeunit/Codeunit12.txt:472 [branch] `IF TaxDetailFound THEN`

### Codeunit 12 / InsertVAT
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:516 [branch] `IF VATEntry.Type = VATEntry.Type::Sale THEN BEGIN`
- codeunit/Codeunit12.txt:517 [branch] `IF lRec_SalesPostedInvoice.GET(VATEntry."Document No.") THEN BEGIN`
- codeunit/Codeunit12.txt:520 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:521 [branch] `IF lRec_SalesPostedCrMemo.GET(VATEntry."Document No.") THEN BEGIN`
- codeunit/Codeunit12.txt:529 [branch] `IF "VAT Difference" = 0 THEN`
- codeunit/Codeunit12.txt:531 [branch] `ELSE`
- codeunit/Codeunit12.txt:532 [branch] `IF "Currency Code" = '' THEN`
- codeunit/Codeunit12.txt:534 [branch] `ELSE`
- codeunit/Codeunit12.txt:541 [branch] `IF "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax" THEN BEGIN`
- codeunit/Codeunit12.txt:542 [branch] `IF TaxDetail."Tax Jurisdiction Code" <> '' THEN`
- codeunit/Codeunit12.txt:544 [branch] `IF "Gen. Posting Type" <> "Gen. Posting Type"::Settlement THEN BEGIN`
- codeunit/Codeunit12.txt:552 [branch] `IF AddCurrencyCode <> '' THEN`
- codeunit/Codeunit12.txt:553 [branch] `IF AddCurrencyCode <> SrcCurrCode THEN BEGIN`
- codeunit/Codeunit12.txt:570 [branch] `END ELSE`
- codeunit/Codeunit12.txt:589 [branch] `IF "Gen. Posting Type" <> 0 THEN BEGIN`
- codeunit/Codeunit12.txt:590 [branch] `CASE "VAT Posting" OF`
- codeunit/Codeunit12.txt:600 [branch] `IF "Gen. Posting Type" = "Gen. Posting Type"::Settlement THEN BEGIN`
- codeunit/Codeunit12.txt:604 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:613 [branch] `IF UnrealizedVAT THEN BEGIN`
- codeunit/Codeunit12.txt:620 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:629 [branch] `IF AddCurrencyCode = '' THEN BEGIN`
- codeunit/Codeunit12.txt:634 [branch] `END ELSE`
- codeunit/Codeunit12.txt:635 [branch] `IF UnrealizedVAT THEN BEGIN`
- codeunit/Codeunit12.txt:640 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:660 [branch] `CASE "Gen. Posting Type" OF`
- codeunit/Codeunit12.txt:662 [branch] `CASE VATPostingSetup."VAT Calculation Type" OF`
- codeunit/Codeunit12.txt:675 [branch] `IF "Use Tax" THEN BEGIN`
- codeunit/Codeunit12.txt:680 [branch] `END ELSE`
- codeunit/Codeunit12.txt:685 [branch] `CASE VATPostingSetup."VAT Calculation Type" OF`

### Codeunit 12 / SummarizeVAT
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:705 [branch] `IF SummarizeGLEntries THEN`
- codeunit/Codeunit12.txt:706 [branch] `IF TempGLEntryVAT.FINDSET THEN`
- codeunit/Codeunit12.txt:707 [branch] `REPEAT`
- codeunit/Codeunit12.txt:717 [branch] `UNTIL (TempGLEntryVAT.NEXT = 0) OR InsertedTempVAT;`
- codeunit/Codeunit12.txt:718 [branch] `IF NOT InsertedTempVAT OR NOT SummarizeGLEntries THEN BEGIN`

### Codeunit 12 / InsertSummarizedVAT
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:729 [branch] `IF TempGLEntryVAT.FINDSET THEN BEGIN`
- codeunit/Codeunit12.txt:730 [branch] `REPEAT`
- codeunit/Codeunit12.txt:732 [branch] `UNTIL TempGLEntryVAT.NEXT = 0;`

### Codeunit 12 / PostGLAcc
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:751 [branch] `IF NOT "System-Created Entry" THEN`
- codeunit/Codeunit12.txt:752 [branch] `IF "Posting Date" = NORMALDATE("Posting Date") THEN`
- codeunit/Codeunit12.txt:753 [data_or_transaction] `GLAcc.TESTFIELD("Direct Posting",TRUE);`
- codeunit/Codeunit12.txt:754 [branch] `IF GLAcc."Omit Default Descr. in Jnl." THEN`
- codeunit/Codeunit12.txt:755 [branch] `IF DELCHR(Description,'=',' ') = '' THEN`
- codeunit/Codeunit12.txt:756 [data_or_transaction] `ERROR(`

### Codeunit 12 / PostCust
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:795 [branch] `IF "Posting Group" = '' THEN BEGIN`
- codeunit/Codeunit12.txt:796 [data_or_transaction] `Cust.TESTFIELD("Customer Posting Group");`
- codeunit/Codeunit12.txt:807 [branch] `IF NOT Cust."Block Payment Tolerance" THEN`
- codeunit/Codeunit12.txt:823 [branch] `IF "Currency Code" <> '' THEN BEGIN`
- codeunit/Codeunit12.txt:824 [data_or_transaction] `TESTFIELD("Currency Factor");`
- codeunit/Codeunit12.txt:826 [branch] `END ELSE`
- codeunit/Codeunit12.txt:831 [branch] `IF "Recurring Method" = 0 THEN`
- codeunit/Codeunit12.txt:832 [branch] `IF IsNotPayment("Document Type") THEN BEGIN`
- codeunit/Codeunit12.txt:853 [branch] `IF DtldLedgEntryInserted THEN`
- codeunit/Codeunit12.txt:854 [branch] `IF IsTempGLEntryBufEmpty THEN`

### Codeunit 12 / PostVend
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:875 [branch] `IF "Posting Group" = '' THEN BEGIN`
- codeunit/Codeunit12.txt:876 [data_or_transaction] `Vend.TESTFIELD("Vendor Posting Group");`
- codeunit/Codeunit12.txt:887 [branch] `IF NOT Vend."Block Payment Tolerance" THEN`
- codeunit/Codeunit12.txt:903 [branch] `IF "Currency Code" <> '' THEN BEGIN`
- codeunit/Codeunit12.txt:904 [data_or_transaction] `TESTFIELD("Currency Factor");`
- codeunit/Codeunit12.txt:906 [branch] `END ELSE`
- codeunit/Codeunit12.txt:911 [branch] `IF "Recurring Method" = 0 THEN`
- codeunit/Codeunit12.txt:912 [branch] `IF IsNotPayment("Document Type") THEN BEGIN`
- codeunit/Codeunit12.txt:930 [branch] `IF DtldLedgEntryInserted THEN`
- codeunit/Codeunit12.txt:931 [branch] `IF IsTempGLEntryBufEmpty THEN`

### Codeunit 12 / PostBankAcc
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:946 [data_or_transaction] `BankAcc.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit12.txt:947 [branch] `IF "Currency Code" = '' THEN`
- codeunit/Codeunit12.txt:948 [data_or_transaction] `BankAcc.TESTFIELD("Currency Code",'')`
- codeunit/Codeunit12.txt:949 [branch] `ELSE`
- codeunit/Codeunit12.txt:950 [branch] `IF BankAcc."Currency Code" <> '' THEN`
- codeunit/Codeunit12.txt:951 [data_or_transaction] `TESTFIELD("Currency Code",BankAcc."Currency Code");`
- codeunit/Codeunit12.txt:953 [data_or_transaction] `BankAcc.TESTFIELD("Bank Acc. Posting Group");`
- codeunit/Codeunit12.txt:962 [branch] `IF BankAcc."Currency Code" <> '' THEN`
- codeunit/Codeunit12.txt:964 [branch] `ELSE`
- codeunit/Codeunit12.txt:982 [branch] `IF BankAcc."Currency Code" <> "Currency Code" THEN`
- codeunit/Codeunit12.txt:983 [data_or_transaction] `ERROR(BankPaymentTypeMustNotBeFilledErr);`
- codeunit/Codeunit12.txt:984 [branch] `CASE "Bank Payment Type" OF`
- codeunit/Codeunit12.txt:987 [data_or_transaction] `TESTFIELD("Check Printed",TRUE);`
- codeunit/Codeunit12.txt:992 [data_or_transaction] `CheckLedgEntry.SETRANGE("Bank Account No.","Account No.");`
- codeunit/Codeunit12.txt:993 [data_or_transaction] `CheckLedgEntry.SETRANGE("Entry Status",CheckLedgEntry."Entry Status"::Printed);`
- codeunit/Codeunit12.txt:995 [data_or_transaction] `CheckLedgEntry.SETRANGE("Document No.","Document No.");  //T02.01`
- codeunit/Codeunit12.txt:996 [branch] `IF CheckLedgEntry.FINDSET THEN`
- codeunit/Codeunit12.txt:997 [branch] `REPEAT`
- codeunit/Codeunit12.txt:1002 [branch] `UNTIL CheckLedgEntry.NEXT = 0;`
- codeunit/Codeunit12.txt:1006 [branch] `IF "Document No." = '' THEN`
- codeunit/Codeunit12.txt:1007 [data_or_transaction] `ERROR(DocNoMustBeEnteredErr,"Bank Payment Type");`
- codeunit/Codeunit12.txt:1009 [branch] `IF NextCheckEntryNo = 0 THEN BEGIN`
- codeunit/Codeunit12.txt:1011 [branch] `IF CheckLedgEntry.FINDLAST THEN`
- codeunit/Codeunit12.txt:1013 [branch] `ELSE`
- codeunit/Codeunit12.txt:1017 [data_or_transaction] `CheckLedgEntry.SETRANGE("Bank Account No.","Account No.");`
- codeunit/Codeunit12.txt:1018 [data_or_transaction] `CheckLedgEntry.SETFILTER(`
- codeunit/Codeunit12.txt:1024 [data_or_transaction] `CheckLedgEntry.SETRANGE("Document No.","Document No.");   //T02.01`
- codeunit/Codeunit12.txt:1025 [branch] `IF CheckLedgEntry.FINDFIRST THEN`
- codeunit/Codeunit12.txt:1026 [data_or_transaction] `ERROR(CheckAlreadyExistsErr,"Document No.");`
- codeunit/Codeunit12.txt:1031 [branch] `IF BankAcc."Currency Code" <> '' THEN`
- codeunit/Codeunit12.txt:1033 [branch] `ELSE`
- codeunit/Codeunit12.txt:1041 [data_or_transaction] `BankAccPostingGr.TESTFIELD("G/L Bank Account No.");`

### Codeunit 12 / PostFixedAsset
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1079 [branch] `IF FAJnlPostLine.FindFirstGLAcc(TempFAGLPostBuf) THEN`
- codeunit/Codeunit12.txt:1080 [branch] `REPEAT`
- codeunit/Codeunit12.txt:1087 [branch] `IF "Original General Journal Line" THEN`
- codeunit/Codeunit12.txt:1089 [branch] `ELSE BEGIN`
- codeunit/Codeunit12.txt:1100 [branch] `IF "Net Disposal" THEN`
- codeunit/Codeunit12.txt:1102 [branch] `ELSE`
- codeunit/Codeunit12.txt:1104 [branch] `IF "Automatic Entry" AND NOT "Net Disposal" THEN`
- codeunit/Codeunit12.txt:1106 [branch] `IF NetDisposalNo > 1 THEN`
- codeunit/Codeunit12.txt:1108 [branch] `IF "FA Posting Group" <> '' THEN BEGIN`
- codeunit/Codeunit12.txt:1114 [branch] `UNTIL FAJnlPostLine.GetNextGLAcc(TempFAGLPostBuf) = 0;`

### Codeunit 12 / PostICPartner
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1132 [branch] `IF "Account No." <> ICPartner.Code THEN`
- codeunit/Codeunit12.txt:1134 [branch] `IF ("Document Type" = "Document Type"::"Credit Memo") XOR (Amount > 0) THEN BEGIN`
- codeunit/Codeunit12.txt:1135 [data_or_transaction] `ICPartner.TESTFIELD("Receivables Account");`
- codeunit/Codeunit12.txt:1137 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:1138 [data_or_transaction] `ICPartner.TESTFIELD("Payables Account");`

### Codeunit 12 / PostJob
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1152 [branch] `IF JobLine THEN BEGIN`

### Codeunit 12 / StartPosting
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1165 [branch] `IF GlobalGLEntry.FINDLAST THEN BEGIN`
- codeunit/Codeunit12.txt:1168 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:1178 [data_or_transaction] `AccountingPeriod.SETRANGE(Closed,FALSE);`
- codeunit/Codeunit12.txt:1184 [branch] `IF NOT GenJnlTemplate.GET("Journal Template Name") THEN`
- codeunit/Codeunit12.txt:1188 [branch] `IF VATEntry.FINDLAST THEN`
- codeunit/Codeunit12.txt:1190 [branch] `ELSE`
- codeunit/Codeunit12.txt:1196 [branch] `IF GLReg.FINDLAST THEN`
- codeunit/Codeunit12.txt:1198 [branch] `ELSE`

### Codeunit 12 / ContinuePosting
Source: codeunit/Codeunit12.txt

### Codeunit 12 / FinishPosting
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1239 [branch] `IF TempGLEntryBuf.FINDSET THEN BEGIN`
- codeunit/Codeunit12.txt:1240 [branch] `REPEAT`
- codeunit/Codeunit12.txt:1242 [branch] `IF AddCurrencyCode = '' THEN BEGIN`
- codeunit/Codeunit12.txt:1249 [branch] `UNTIL TempGLEntryBuf.NEXT = 0;`
- codeunit/Codeunit12.txt:1252 [branch] `IF GLReg."To Entry No." = 0 THEN BEGIN`
- codeunit/Codeunit12.txt:1255 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:1264 [branch] `IF CostAccSetup.GET THEN`
- codeunit/Codeunit12.txt:1265 [branch] `IF CostAccSetup."Auto Transfer from G/L" THEN`

### Codeunit 12 / PostUnrealizedVAT
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1271 [branch] `IF CheckUnrealizedCust THEN BEGIN`
- codeunit/Codeunit12.txt:1275 [branch] `IF CheckUnrealizedVend THEN BEGIN`

### Codeunit 12 / CheckPostUnrealizedVAT
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1283 [branch] `IF CheckCurrentBalance AND (CurrentBalance = 0) OR NOT CheckCurrentBalance THEN`

### Codeunit 12 / ExchangeAccounts
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1337 [branch] `IF ("Currency Code" <> '') AND NOT "System-Created Entry" THEN BEGIN`

### Codeunit 12 / InitGLEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1349 [branch] `IF GLAccNo <> '' THEN BEGIN`
- codeunit/Codeunit12.txt:1351 [data_or_transaction] `GLAcc.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit12.txt:1352 [data_or_transaction] `GLAcc.TESTFIELD("Account Type",GLAcc."Account Type"::Posting);`

### Codeunit 12 / InitGLEntryVAT
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1380 [branch] `IF UseAmtAddCurr THEN`
- codeunit/Codeunit12.txt:1382 [branch] `ELSE BEGIN`

### Codeunit 12 / InitGLEntryVATCopy
Source: codeunit/Codeunit12.txt

### Codeunit 12 / InsertGLEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1404 [data_or_transaction] `TESTFIELD("G/L Account No.");`
- codeunit/Codeunit12.txt:1406 [branch] `IF Amount <> ROUND(Amount) THEN`
- codeunit/Codeunit12.txt:1423 [branch] `IF CalcAddCurrResiduals THEN`

### Codeunit 12 / CreateGLEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1431 [branch] `IF UseAmountAddCurr THEN`
- codeunit/Codeunit12.txt:1433 [branch] `ELSE BEGIN`

### Codeunit 12 / CreateGLEntryBalAcc
Source: codeunit/Codeunit12.txt

### Codeunit 12 / CreateGLEntryGainLoss
Source: codeunit/Codeunit12.txt

### Codeunit 12 / CreateGLEntryVAT
Source: codeunit/Codeunit12.txt

### Codeunit 12 / CreateGLEntryVATCollectAdj
Source: codeunit/Codeunit12.txt

### Codeunit 12 / CreateGLEntryFromVATEntry
Source: codeunit/Codeunit12.txt

### Codeunit 12 / UpdateCheckAmounts
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1495 [branch] `IF PostingDate = NORMALDATE(PostingDate) THEN BEGIN`
- codeunit/Codeunit12.txt:1500 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:1507 [branch] `IF AddCurrencyCode <> '' THEN`
- codeunit/Codeunit12.txt:1508 [branch] `IF PostingDate = NORMALDATE(PostingDate) THEN BEGIN`
- codeunit/Codeunit12.txt:1513 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:1521 [branch] `ELSE BEGIN`

### Codeunit 12 / CalcPmtDiscPossible
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1530 [branch] `IF "Amount (LCY)" <> 0 THEN BEGIN`
- codeunit/Codeunit12.txt:1534 [branch] `IF GLSetup."Pmt. Disc. Excl. VAT" THEN BEGIN`
- codeunit/Codeunit12.txt:1535 [branch] `IF "Sales/Purch. (LCY)" = 0 THEN`
- codeunit/Codeunit12.txt:1538 [branch] `ELSE`
- codeunit/Codeunit12.txt:1540 [branch] `END ELSE`

### Codeunit 12 / CalcPmtTolerancePossible
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1553 [branch] `IF "Document Type" IN ["Document Type"::Invoice,"Document Type"::"Credit Memo"] THEN BEGIN`
- codeunit/Codeunit12.txt:1554 [branch] `IF PmtDiscountDate <> 0D THEN`
- codeunit/Codeunit12.txt:1557 [branch] `ELSE`
- codeunit/Codeunit12.txt:1560 [branch] `CASE "Account Type" OF`

### Codeunit 12 / CalcPmtTolerance
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1577 [branch] `IF OldCVLedgEntryBuf2."Accepted Payment Tolerance" = 0 THEN`
- codeunit/Codeunit12.txt:1590 [branch] `IF NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode THEN`
- codeunit/Codeunit12.txt:1592 [branch] `ELSE`
- codeunit/Codeunit12.txt:1595 [branch] `IF NOT GLSetup."Pmt. Disc. Excl. VAT" AND GLSetup."Adjust for Payment Disc." AND (PmtTolLCY <> 0) THEN`

### Codeunit 12 / CalcPmtDisc
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1631 [branch] `IF (NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) AND (AddCurrencyCode <> '') THEN`
- codeunit/Codeunit12.txt:1633 [branch] `ELSE`

### Codeunit 12 / CalcPmtDiscIfAdjVAT
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1668 [branch] `IF OldCVLedgEntryBuf."Original Amt. (LCY)" = 0 THEN`
- codeunit/Codeunit12.txt:1671 [branch] `IF (AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code") THEN`
- codeunit/Codeunit12.txt:1673 [branch] `ELSE`
- codeunit/Codeunit12.txt:1678 [branch] `IF OriginalAmountAddCurr <> 0 THEN`
- codeunit/Codeunit12.txt:1680 [branch] `ELSE`
- codeunit/Codeunit12.txt:1684 [data_or_transaction] `VATEntry2.SETRANGE("Transaction No.",OldCVLedgEntryBuf."Transaction No.");`
- codeunit/Codeunit12.txt:1685 [branch] `IF OldCVLedgEntryBuf."Transaction No." = NextTransactionNo THEN`
- codeunit/Codeunit12.txt:1686 [data_or_transaction] `VATEntry2.SETRANGE("Entry No.",0,FirstNewVATEntryNo - 1);`
- codeunit/Codeunit12.txt:1687 [branch] `IF VATEntry2.FINDSET THEN BEGIN`
- codeunit/Codeunit12.txt:1690 [branch] `REPEAT`
- codeunit/Codeunit12.txt:1699 [branch] `IF VATPostingSetup."Adjust for Payment Discount" THEN BEGIN`
- codeunit/Codeunit12.txt:1700 [branch] `IF LastConnectionNo <> VATEntry2."Sales Tax Connection No." THEN BEGIN`
- codeunit/Codeunit12.txt:1701 [branch] `IF LastConnectionNo <> 0 THEN BEGIN`
- codeunit/Codeunit12.txt:1725 [branch] `CASE EntryType OF`
- codeunit/Codeunit12.txt:1749 [branch] `IF (PmtDiscAddCurr2 <> 0) AND (PmtDiscLCY2 = 0) THEN BEGIN`
- codeunit/Codeunit12.txt:1756 [branch] `IF VATEntry2.Type <> 0 THEN`
- codeunit/Codeunit12.txt:1767 [branch] `UNTIL VATEntry2.NEXT = 0;`
- codeunit/Codeunit12.txt:1769 [branch] `IF LastConnectionNo <> 0 THEN BEGIN`

### Codeunit 12 / CalcPmtDiscTolerance
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1784 [branch] `IF NOT OldCVLedgEntryBuf2."Accepted Pmt. Disc. Tolerance" THEN`
- codeunit/Codeunit12.txt:1795 [branch] `IF NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode THEN`
- codeunit/Codeunit12.txt:1797 [branch] `ELSE`
- codeunit/Codeunit12.txt:1800 [branch] `IF NOT GLSetup."Pmt. Disc. Excl. VAT" AND GLSetup."Adjust for Payment Disc." AND (PmtDiscTolLCY <> 0) THEN`

### Codeunit 12 / CalcPmtDiscVATBases
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1814 [branch] `CASE VATEntry2."VAT Calculation Type" OF`
- codeunit/Codeunit12.txt:1829 [data_or_transaction] `VATEntry.SETRANGE("Transaction No.",VATEntry2."Transaction No.");`
- codeunit/Codeunit12.txt:1830 [data_or_transaction] `VATEntry.SETRANGE("Sales Tax Connection No.",VATEntry2."Sales Tax Connection No.");`
- codeunit/Codeunit12.txt:1832 [branch] `REPEAT`
- codeunit/Codeunit12.txt:1833 [branch] `IF VATEntry.Base < 0 THEN`
- codeunit/Codeunit12.txt:1834 [data_or_transaction] `VATEntry.SETFILTER(Base,'>%1',VATEntry.Base)`
- codeunit/Codeunit12.txt:1835 [branch] `ELSE`
- codeunit/Codeunit12.txt:1836 [data_or_transaction] `VATEntry.SETFILTER(Base,'<%1',VATEntry.Base);`
- codeunit/Codeunit12.txt:1837 [branch] `UNTIL NOT VATEntry.FINDLAST;`

### Codeunit 12 / CalcPmtDiscVATAmounts
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1850 [branch] `CASE VATEntry2."VAT Calculation Type" OF`
- codeunit/Codeunit12.txt:1860 [branch] `ELSE BEGIN`
- codeunit/Codeunit12.txt:1871 [branch] `ELSE BEGIN`
- codeunit/Codeunit12.txt:1875 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:1886 [branch] `IF (VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax" THEN BEGIN`
- codeunit/Codeunit12.txt:1890 [branch] `END ELSE`
- codeunit/Codeunit12.txt:1894 [branch] `IF VATBase = 0 THEN`
- codeunit/Codeunit12.txt:1896 [branch] `ELSE BEGIN`
- codeunit/Codeunit12.txt:1904 [branch] `IF VATBaseAddCurr = 0 THEN`
- codeunit/Codeunit12.txt:1906 [branch] `ELSE BEGIN`
- codeunit/Codeunit12.txt:1910 [branch] `END ELSE BEGIN`

### Codeunit 12 / InsertPmtDiscVATForVATEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1922 [data_or_transaction] `TempVATEntry.SETRANGE("Entry No.",VATEntryModifier,VATEntryModifier + 999999);`
- codeunit/Codeunit12.txt:1923 [branch] `IF TempVATEntry.FINDLAST THEN`
- codeunit/Codeunit12.txt:1925 [branch] `ELSE`
- codeunit/Codeunit12.txt:1951 [branch] `IF VATEntry2."Tax on Tax" THEN BEGIN`
- codeunit/Codeunit12.txt:1959 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:1964 [branch] `IF AddCurrencyCode = '' THEN BEGIN`

### Codeunit 12 / InsertPmtDiscVATForGLEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:1977 [branch] `CASE EntryType OF`
- codeunit/Codeunit12.txt:2000 [branch] `CASE VATEntry2.Type OF`
- codeunit/Codeunit12.txt:2002 [branch] `CASE VATEntry2."VAT Calculation Type" OF`
- codeunit/Codeunit12.txt:2020 [branch] `IF VATEntry2."Use Tax" THEN BEGIN`
- codeunit/Codeunit12.txt:2025 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:2034 [branch] `CASE VATEntry2."VAT Calculation Type" OF`

### Codeunit 12 / CalcCurrencyApplnRounding
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2074 [branch] `IF (ApplnRounding = 0) OR (ABS(ApplnRounding) > ApplnRoundingPrecision) THEN`

### Codeunit 12 / FindAmtForAppln
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2084 [branch] `IF OldCVLedgEntryBuf2.GETFILTER(Positive) <> '' THEN BEGIN`
- codeunit/Codeunit12.txt:2085 [branch] `IF OldCVLedgEntryBuf2."Amount to Apply" <> 0 THEN BEGIN`
- codeunit/Codeunit12.txt:2091 [branch] `ELSE`
- codeunit/Codeunit12.txt:2093 [branch] `END ELSE`
- codeunit/Codeunit12.txt:2095 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:2096 [branch] `IF OldCVLedgEntryBuf2."Amount to Apply" <> 0 THEN`
- codeunit/Codeunit12.txt:2109 [branch] `END ELSE`
- codeunit/Codeunit12.txt:2111 [branch] `ELSE`
- codeunit/Codeunit12.txt:2121 [branch] `IF NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code" THEN BEGIN`
- codeunit/Codeunit12.txt:2124 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:2126 [branch] `IF AppliedAmount = -OldCVLedgEntryBuf2."Remaining Amount" THEN`
- codeunit/Codeunit12.txt:2128 [branch] `ELSE`
- codeunit/Codeunit12.txt:2134 [branch] `IF NewCVLedgEntryBuf."Currency Code" <> '' THEN`
- codeunit/Codeunit12.txt:2137 [branch] `ELSE`

### Codeunit 12 / CalcCurrencyUnrealizedGainLoss
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2149 [branch] `IF (CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0) THEN`
- codeunit/Codeunit12.txt:2153 [branch] `IF GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer THEN`
- codeunit/Codeunit12.txt:2158 [branch] `ELSE`
- codeunit/Codeunit12.txt:2164 [branch] `IF UnRealizedGainLossLCY <> 0 THEN`
- codeunit/Codeunit12.txt:2165 [branch] `IF UnRealizedGainLossLCY < 0 THEN`
- codeunit/Codeunit12.txt:2169 [branch] `ELSE`

### Codeunit 12 / CalcCurrencyRealizedGainLoss
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2179 [branch] `IF CVLedgEntryBuf."Currency Code" = '' THEN`
- codeunit/Codeunit12.txt:2185 [branch] `IF RealizedGainLossLCY <> 0 THEN`
- codeunit/Codeunit12.txt:2186 [branch] `IF RealizedGainLossLCY < 0 THEN`
- codeunit/Codeunit12.txt:2190 [branch] `ELSE`

### Codeunit 12 / CalcApplication
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2198 [branch] `IF AppliedAmount = 0 THEN`
- codeunit/Codeunit12.txt:2208 [branch] `IF NOT OldCVLedgEntryBuf.Open THEN BEGIN`
- codeunit/Codeunit12.txt:2215 [branch] `END ELSE`
- codeunit/Codeunit12.txt:2225 [branch] `IF NOT NewCVLedgEntryBuf.Open AND NOT AllApplied THEN BEGIN`

### Codeunit 12 / CalcAmtLCYAdjustment
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2239 [branch] `IF CVLedgEntryBuf."Currency Code" = '' THEN`
- codeunit/Codeunit12.txt:2245 [branch] `IF AdjustedAmountLCY <> CVLedgEntryBuf."Remaining Amt. (LCY)" THEN BEGIN`

### Codeunit 12 / InitBankAccLedgEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2259 [branch] `IF GenJnlLine."Transaction Information" <> '' THEN                                  // BNY 20.09.22`

### Codeunit 12 / InitCheckLedgEntry
Source: codeunit/Codeunit12.txt

### Codeunit 12 / InitCustLedgEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2276 [branch] `IF GenJnlLine."Transaction Information" <> '' THEN                               // BNY 20.09.22`

### Codeunit 12 / InitVendLedgEntry
Source: codeunit/Codeunit12.txt

### Codeunit 12 / InsertDtldCustLedgEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2294 [data_or_transaction] `TRANSFERFIELDS(DtldCVLedgEntryBuf);`
- codeunit/Codeunit12.txt:2306 [data_or_transaction] `INSERT(TRUE);`

### Codeunit 12 / InsertDtldVendLedgEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2314 [data_or_transaction] `TRANSFERFIELDS(DtldCVLedgEntryBuf);`
- codeunit/Codeunit12.txt:2321 [data_or_transaction] `INSERT(TRUE);`

### Codeunit 12 / ApplyCustLedgEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2339 [branch] `IF NewCVLedgEntryBuf."Amount to Apply" = 0 THEN`
- codeunit/Codeunit12.txt:2356 [branch] `IF NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate) THEN`
- codeunit/Codeunit12.txt:2361 [branch] `REPEAT`
- codeunit/Codeunit12.txt:2362 [data_or_transaction] `TempOldCustLedgEntry.CALCFIELDS(`
- codeunit/Codeunit12.txt:2372 [branch] `IF NOT OldCVLedgEntryBuf.Open THEN BEGIN`
- codeunit/Codeunit12.txt:2387 [branch] `IF IsNotPayment(TempOldCustLedgEntry."Document Type") THEN BEGIN`
- codeunit/Codeunit12.txt:2401 [branch] `IF GenJnlLine."Applies-to Doc. No." <> '' THEN`
- codeunit/Codeunit12.txt:2403 [branch] `ELSE`
- codeunit/Codeunit12.txt:2404 [branch] `IF TempOldCustLedgEntry.GETFILTER(Positive) <> '' THEN`
- codeunit/Codeunit12.txt:2405 [branch] `IF TempOldCustLedgEntry.NEXT = 1 THEN`
- codeunit/Codeunit12.txt:2407 [branch] `ELSE BEGIN`
- codeunit/Codeunit12.txt:2408 [data_or_transaction] `TempOldCustLedgEntry.SETRANGE(Positive);`
- codeunit/Codeunit12.txt:2409 [data_or_transaction] `TempOldCustLedgEntry.FIND('-');`
- codeunit/Codeunit12.txt:2410 [data_or_transaction] `TempOldCustLedgEntry.CALCFIELDS("Remaining Amount");`
- codeunit/Codeunit12.txt:2413 [branch] `ELSE`
- codeunit/Codeunit12.txt:2414 [branch] `IF NewCVLedgEntryBuf.Open THEN`
- codeunit/Codeunit12.txt:2416 [branch] `ELSE`
- codeunit/Codeunit12.txt:2418 [branch] `UNTIL Completed;`
- codeunit/Codeunit12.txt:2421 [data_or_transaction] `DtldCVLedgEntryBuf.SETRANGE("CV Ledger Entry No.",NewCVLedgEntryBuf."Entry No.");`
- codeunit/Codeunit12.txt:2422 [data_or_transaction] `DtldCVLedgEntryBuf.SETRANGE(`
- codeunit/Codeunit12.txt:2435 [branch] `IF NOT NewCVLedgEntryBuf.Open THEN`
- codeunit/Codeunit12.txt:2447 [data_or_transaction] `UnrealizedCustLedgEntry.CALCFIELDS("Amount (LCY)","Original Amt. (LCY)");`

### Codeunit 12 / CustPostApplyCustLedgEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2464 [data_or_transaction] `CustLedgEntry.TRANSFERFIELDS(CustLedgEntryPostApply);`
- codeunit/Codeunit12.txt:2471 [branch] `IF NextEntryNo = 0 THEN`
- codeunit/Codeunit12.txt:2473 [branch] `ELSE`
- codeunit/Codeunit12.txt:2479 [branch] `IF "Posting Group" = '' THEN BEGIN`
- codeunit/Codeunit12.txt:2480 [data_or_transaction] `Cust.TESTFIELD("Customer Posting Group");`
- codeunit/Codeunit12.txt:2490 [data_or_transaction] `CustLedgEntry.CALCFIELDS(`
- codeunit/Codeunit12.txt:2503 [branch] `IF DtldLedgEntryInserted THEN`
- codeunit/Codeunit12.txt:2504 [branch] `IF IsTempGLEntryBufEmpty THEN`

### Codeunit 12 / PrepareTempCustLedgEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2518 [branch] `IF GenJnlLine."Applies-to Doc. No." <> '' THEN BEGIN`
- codeunit/Codeunit12.txt:2522 [data_or_transaction] `OldCustLedgEntry.SETRANGE("Document No.",GenJnlLine."Applies-to Doc. No.");`
- codeunit/Codeunit12.txt:2523 [data_or_transaction] `OldCustLedgEntry.SETRANGE("Document Type",GenJnlLine."Applies-to Doc. Type");`
- codeunit/Codeunit12.txt:2524 [data_or_transaction] `OldCustLedgEntry.SETRANGE("Customer No.",NewCVLedgEntryBuf."CV No.");`
- codeunit/Codeunit12.txt:2525 [data_or_transaction] `OldCustLedgEntry.SETRANGE(Open,TRUE);`
- codeunit/Codeunit12.txt:2528 [data_or_transaction] `OldCustLedgEntry.TESTFIELD(Positive,NOT NewCVLedgEntryBuf.Positive);`
- codeunit/Codeunit12.txt:2529 [branch] `IF OldCustLedgEntry."Posting Date" > ApplyingDate THEN`
- codeunit/Codeunit12.txt:2535 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:2540 [data_or_transaction] `OldCustLedgEntry.SETRANGE("Customer No.",NewCVLedgEntryBuf."CV No.");`
- codeunit/Codeunit12.txt:2541 [data_or_transaction] `OldCustLedgEntry.SETRANGE("Applies-to ID",GenJnlLine."Applies-to ID");`
- codeunit/Codeunit12.txt:2542 [data_or_transaction] `OldCustLedgEntry.SETRANGE(Open,TRUE);`
- codeunit/Codeunit12.txt:2543 [data_or_transaction] `OldCustLedgEntry.SETFILTER("Entry No.",'<>%1',NewCVLedgEntryBuf."Entry No.");`
- codeunit/Codeunit12.txt:2544 [branch] `IF NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") THEN`
- codeunit/Codeunit12.txt:2545 [data_or_transaction] `OldCustLedgEntry.SETFILTER("Amount to Apply",'<>%1',0);`
- codeunit/Codeunit12.txt:2547 [branch] `IF Cust."Application Method" = Cust."Application Method"::"Apply to Oldest" THEN`
- codeunit/Codeunit12.txt:2548 [data_or_transaction] `OldCustLedgEntry.SETFILTER("Posting Date",'..%1',GenJnlLine."Posting Date");`
- codeunit/Codeunit12.txt:2552 [branch] `IF SalesSetup."Appln. between Currencies" = SalesSetup."Appln. between Currencies"::None THEN`
- codeunit/Codeunit12.txt:2553 [data_or_transaction] `OldCustLedgEntry.SETRANGE("Currency Code",NewCVLedgEntryBuf."Currency Code");`
- codeunit/Codeunit12.txt:2554 [data_or_transaction, branch] `IF OldCustLedgEntry.FINDSET(FALSE,FALSE) THEN`
- codeunit/Codeunit12.txt:2555 [branch] `REPEAT`
- codeunit/Codeunit12.txt:2559 [branch] `IF (OldCustLedgEntry."Posting Date" > ApplyingDate) AND (OldCustLedgEntry."Applies-to ID" <> '') THEN`
- codeunit/Codeunit12.txt:2564 [branch] `UNTIL OldCustLedgEntry.NEXT = 0;`
- codeunit/Codeunit12.txt:2566 [data_or_transaction] `TempOldCustLedgEntry.SETRANGE(Positive,NewCVLedgEntryBuf."Remaining Amount" > 0);`
- codeunit/Codeunit12.txt:2568 [data_or_transaction, branch] `IF TempOldCustLedgEntry.FIND('-') THEN BEGIN`
- codeunit/Codeunit12.txt:2570 [data_or_transaction] `TempOldCustLedgEntry.SETRANGE(Positive);`
- codeunit/Codeunit12.txt:2571 [data_or_transaction] `TempOldCustLedgEntry.FIND('-');`
- codeunit/Codeunit12.txt:2572 [branch] `REPEAT`
- codeunit/Codeunit12.txt:2573 [data_or_transaction] `TempOldCustLedgEntry.CALCFIELDS("Remaining Amount");`
- codeunit/Codeunit12.txt:2576 [branch] `IF PaymentToleranceMgt.CheckCalcPmtDiscCVCust(NewCVLedgEntryBuf,TempOldCustLedgEntry,0,FALSE,FALSE) THEN`
- codeunit/Codeunit12.txt:2579 [branch] `UNTIL TempOldCustLedgEntry.NEXT = 0;`
- codeunit/Codeunit12.txt:2580 [data_or_transaction] `TempOldCustLedgEntry.SETRANGE(Positive,RemainingAmount < 0);`
- codeunit/Codeunit12.txt:2581 [branch] `END ELSE`
- codeunit/Codeunit12.txt:2582 [data_or_transaction] `TempOldCustLedgEntry.SETRANGE(Positive);`
- codeunit/Codeunit12.txt:2584 [data_or_transaction] `EXIT(TempOldCustLedgEntry.FIND('-'));`

### Codeunit 12 / PostDtldCustLedgEntries
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2598 [branch] `IF GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer THEN`
- codeunit/Codeunit12.txt:2601 [branch] `IF DtldCustLedgEntry.FINDLAST THEN`
- codeunit/Codeunit12.txt:2603 [branch] `ELSE`
- codeunit/Codeunit12.txt:2607 [branch] `IF DtldCVLedgEntryBuf.FINDSET THEN BEGIN`
- codeunit/Codeunit12.txt:2608 [branch] `IF LedgEntryInserted THEN BEGIN`
- codeunit/Codeunit12.txt:2612 [branch] `REPEAT`
- codeunit/Codeunit12.txt:2626 [branch] `UNTIL DtldCVLedgEntryBuf.NEXT = 0;`

### Codeunit 12 / PostDtldCustLedgEntry
Source: codeunit/Codeunit12.txt

### Codeunit 12 / PostDtldCustLedgEntryUnapply
Source: codeunit/Codeunit12.txt

### Codeunit 12 / GetDtldCustLedgEntryAccNo
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2666 [branch] `IF Unapply THEN BEGIN`
- codeunit/Codeunit12.txt:2669 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:2673 [branch] `CASE "Entry Type" OF`
- codeunit/Codeunit12.txt:2691 [data_or_transaction] `TESTFIELD("Gen. Prod. Posting Group");`
- codeunit/Codeunit12.txt:2700 [branch] `CASE GLSetup."Pmt. Disc. Tolerance Posting" OF`
- codeunit/Codeunit12.txt:2707 [branch] `CASE GLSetup."Payment Tolerance Posting" OF`
- codeunit/Codeunit12.txt:2715 [data_or_transaction] `TESTFIELD("Gen. Prod. Posting Group");`
- codeunit/Codeunit12.txt:2717 [branch] `CASE GLSetup."Payment Tolerance Posting" OF`
- codeunit/Codeunit12.txt:2727 [branch] `CASE GLSetup."Pmt. Disc. Tolerance Posting" OF`
- codeunit/Codeunit12.txt:2737 [branch] `IF Unapply THEN`
- codeunit/Codeunit12.txt:2739 [branch] `ELSE`

### Codeunit 12 / CustUnrealizedVAT
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2765 [data_or_transaction] `VATEntry2.SETRANGE("Transaction No.",CustLedgEntry2."Transaction No.");`
- codeunit/Codeunit12.txt:2766 [branch] `IF VATEntry2.FINDSET THEN`
- codeunit/Codeunit12.txt:2767 [branch] `REPEAT`
- codeunit/Codeunit12.txt:2777 [branch] `UNTIL VATEntry2.NEXT = 0;`
- codeunit/Codeunit12.txt:2778 [branch] `IF VATEntry2.FINDSET THEN BEGIN`
- codeunit/Codeunit12.txt:2780 [branch] `REPEAT`
- codeunit/Codeunit12.txt:2782 [branch] `IF LastConnectionNo <> VATEntry2."Sales Tax Connection No." THEN BEGIN`
- codeunit/Codeunit12.txt:2795 [branch] `IF VATPart > 0 THEN BEGIN`
- codeunit/Codeunit12.txt:2796 [branch] `CASE VATEntry2."VAT Calculation Type" OF`
- codeunit/Codeunit12.txt:2812 [branch] `IF VATPart = 1 THEN BEGIN`
- codeunit/Codeunit12.txt:2817 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:2837 [branch] `UNTIL VATEntry2.NEXT = 0;`

### Codeunit 12 / ApplyVendLedgEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2857 [branch] `IF NewCVLedgEntryBuf."Amount to Apply" = 0 THEN`
- codeunit/Codeunit12.txt:2874 [branch] `IF NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate) THEN`
- codeunit/Codeunit12.txt:2879 [branch] `REPEAT`
- codeunit/Codeunit12.txt:2880 [data_or_transaction] `TempOldVendLedgEntry.CALCFIELDS(`
- codeunit/Codeunit12.txt:2901 [branch] `IF IsNotPayment(TempOldVendLedgEntry."Document Type") THEN BEGIN`
- codeunit/Codeunit12.txt:2915 [branch] `IF GenJnlLine."Applies-to Doc. No." <> '' THEN`
- codeunit/Codeunit12.txt:2917 [branch] `ELSE`
- codeunit/Codeunit12.txt:2918 [branch] `IF TempOldVendLedgEntry.GETFILTER(Positive) <> '' THEN`
- codeunit/Codeunit12.txt:2919 [branch] `IF TempOldVendLedgEntry.NEXT = 1 THEN`
- codeunit/Codeunit12.txt:2921 [branch] `ELSE BEGIN`
- codeunit/Codeunit12.txt:2922 [data_or_transaction] `TempOldVendLedgEntry.SETRANGE(Positive);`
- codeunit/Codeunit12.txt:2923 [data_or_transaction] `TempOldVendLedgEntry.FIND('-');`
- codeunit/Codeunit12.txt:2924 [data_or_transaction] `TempOldVendLedgEntry.CALCFIELDS("Remaining Amount");`
- codeunit/Codeunit12.txt:2927 [branch] `ELSE`
- codeunit/Codeunit12.txt:2928 [branch] `IF NewCVLedgEntryBuf.Open THEN`
- codeunit/Codeunit12.txt:2930 [branch] `ELSE`
- codeunit/Codeunit12.txt:2932 [branch] `UNTIL Completed;`
- codeunit/Codeunit12.txt:2935 [data_or_transaction] `DtldCVLedgEntryBuf.SETRANGE("CV Ledger Entry No.",NewCVLedgEntryBuf."Entry No.");`
- codeunit/Codeunit12.txt:2936 [data_or_transaction] `DtldCVLedgEntryBuf.SETRANGE(`
- codeunit/Codeunit12.txt:2958 [data_or_transaction] `UnrealizedVendLedgEntry.CALCFIELDS("Amount (LCY)","Original Amt. (LCY)");`

### Codeunit 12 / VendPostApplyVendLedgEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:2975 [data_or_transaction] `VendLedgEntry.TRANSFERFIELDS(VendLedgEntryPostApply);`
- codeunit/Codeunit12.txt:2982 [branch] `IF NextEntryNo = 0 THEN`
- codeunit/Codeunit12.txt:2984 [branch] `ELSE`
- codeunit/Codeunit12.txt:2990 [branch] `IF "Posting Group" = '' THEN BEGIN`
- codeunit/Codeunit12.txt:2991 [data_or_transaction] `Vend.TESTFIELD("Vendor Posting Group");`
- codeunit/Codeunit12.txt:3001 [data_or_transaction] `VendLedgEntry.CALCFIELDS(`
- codeunit/Codeunit12.txt:3008 [data_or_transaction] `VendLedgEntry.MODIFY(TRUE);`
- codeunit/Codeunit12.txt:3015 [branch] `IF DtldLedgEntryInserted THEN`
- codeunit/Codeunit12.txt:3016 [branch] `IF IsTempGLEntryBufEmpty THEN`

### Codeunit 12 / PrepareTempVendLedgEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:3030 [branch] `IF GenJnlLine."Applies-to Doc. No." <> '' THEN BEGIN`
- codeunit/Codeunit12.txt:3034 [data_or_transaction] `OldVendLedgEntry.SETRANGE("Document No.",GenJnlLine."Applies-to Doc. No.");`
- codeunit/Codeunit12.txt:3035 [data_or_transaction] `OldVendLedgEntry.SETRANGE("Document Type",GenJnlLine."Applies-to Doc. Type");`
- codeunit/Codeunit12.txt:3036 [data_or_transaction] `OldVendLedgEntry.SETRANGE("Vendor No.",NewCVLedgEntryBuf."CV No.");`
- codeunit/Codeunit12.txt:3037 [data_or_transaction] `OldVendLedgEntry.SETRANGE(Open,TRUE);`
- codeunit/Codeunit12.txt:3039 [data_or_transaction] `OldVendLedgEntry.TESTFIELD(Positive,NOT NewCVLedgEntryBuf.Positive);`
- codeunit/Codeunit12.txt:3040 [branch] `IF OldVendLedgEntry."Posting Date" > ApplyingDate THEN`
- codeunit/Codeunit12.txt:3046 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:3051 [data_or_transaction] `OldVendLedgEntry.SETRANGE("Vendor No.",NewCVLedgEntryBuf."CV No.");`
- codeunit/Codeunit12.txt:3052 [data_or_transaction] `OldVendLedgEntry.SETRANGE("Applies-to ID",GenJnlLine."Applies-to ID");`
- codeunit/Codeunit12.txt:3053 [data_or_transaction] `OldVendLedgEntry.SETRANGE(Open,TRUE);`
- codeunit/Codeunit12.txt:3054 [data_or_transaction] `OldVendLedgEntry.SETFILTER("Entry No.",'<>%1',NewCVLedgEntryBuf."Entry No.");`
- codeunit/Codeunit12.txt:3055 [branch] `IF NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") THEN`
- codeunit/Codeunit12.txt:3056 [data_or_transaction] `OldVendLedgEntry.SETFILTER("Amount to Apply",'<>%1',0);`
- codeunit/Codeunit12.txt:3058 [branch] `IF Vend."Application Method" = Vend."Application Method"::"Apply to Oldest" THEN`
- codeunit/Codeunit12.txt:3059 [data_or_transaction] `OldVendLedgEntry.SETFILTER("Posting Date",'..%1',GenJnlLine."Posting Date");`
- codeunit/Codeunit12.txt:3063 [branch] `IF PurchSetup."Appln. between Currencies" = PurchSetup."Appln. between Currencies"::None THEN`
- codeunit/Codeunit12.txt:3064 [data_or_transaction] `OldVendLedgEntry.SETRANGE("Currency Code",NewCVLedgEntryBuf."Currency Code");`
- codeunit/Codeunit12.txt:3065 [data_or_transaction, branch] `IF OldVendLedgEntry.FINDSET(FALSE,FALSE) THEN`
- codeunit/Codeunit12.txt:3066 [branch] `REPEAT`
- codeunit/Codeunit12.txt:3070 [branch] `IF (OldVendLedgEntry."Posting Date" > ApplyingDate) AND (OldVendLedgEntry."Applies-to ID" <> '') THEN`
- codeunit/Codeunit12.txt:3075 [branch] `UNTIL OldVendLedgEntry.NEXT = 0;`
- codeunit/Codeunit12.txt:3077 [data_or_transaction] `TempOldVendLedgEntry.SETRANGE(Positive,NewCVLedgEntryBuf."Remaining Amount" > 0);`
- codeunit/Codeunit12.txt:3079 [data_or_transaction, branch] `IF TempOldVendLedgEntry.FIND('-') THEN BEGIN`
- codeunit/Codeunit12.txt:3081 [data_or_transaction] `TempOldVendLedgEntry.SETRANGE(Positive);`
- codeunit/Codeunit12.txt:3082 [data_or_transaction] `TempOldVendLedgEntry.FIND('-');`
- codeunit/Codeunit12.txt:3083 [branch] `REPEAT`
- codeunit/Codeunit12.txt:3084 [data_or_transaction] `TempOldVendLedgEntry.CALCFIELDS("Remaining Amount");`
- codeunit/Codeunit12.txt:3087 [branch] `IF PaymentToleranceMgt.CheckCalcPmtDiscCVVend(NewCVLedgEntryBuf,TempOldVendLedgEntry,0,FALSE,FALSE) THEN`
- codeunit/Codeunit12.txt:3090 [branch] `UNTIL TempOldVendLedgEntry.NEXT = 0;`
- codeunit/Codeunit12.txt:3091 [data_or_transaction] `TempOldVendLedgEntry.SETRANGE(Positive,RemainingAmount < 0);`
- codeunit/Codeunit12.txt:3092 [branch] `END ELSE`
- codeunit/Codeunit12.txt:3093 [data_or_transaction] `TempOldVendLedgEntry.SETRANGE(Positive);`
- codeunit/Codeunit12.txt:3094 [data_or_transaction] `EXIT(TempOldVendLedgEntry.FIND('-'));`

### Codeunit 12 / PostDtldVendLedgEntries
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:3108 [branch] `IF GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Vendor THEN`
- codeunit/Codeunit12.txt:3111 [branch] `IF DtldVendLedgEntry.FINDLAST THEN`
- codeunit/Codeunit12.txt:3113 [branch] `ELSE`
- codeunit/Codeunit12.txt:3117 [branch] `IF DtldCVLedgEntryBuf.FINDSET THEN BEGIN`
- codeunit/Codeunit12.txt:3118 [branch] `IF LedgEntryInserted THEN BEGIN`
- codeunit/Codeunit12.txt:3122 [branch] `REPEAT`
- codeunit/Codeunit12.txt:3136 [branch] `UNTIL DtldCVLedgEntryBuf.NEXT = 0;`

### Codeunit 12 / PostDtldVendLedgEntry
Source: codeunit/Codeunit12.txt

### Codeunit 12 / PostDtldVendLedgEntryUnapply
Source: codeunit/Codeunit12.txt

### Codeunit 12 / GetDtldVendLedgEntryAccNo
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:3176 [branch] `IF Unapply THEN BEGIN`
- codeunit/Codeunit12.txt:3179 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:3183 [branch] `CASE "Entry Type" OF`
- codeunit/Codeunit12.txt:3209 [branch] `CASE GLSetup."Pmt. Disc. Tolerance Posting" OF`
- codeunit/Codeunit12.txt:3216 [branch] `CASE GLSetup."Payment Tolerance Posting" OF`
- codeunit/Codeunit12.txt:3225 [branch] `CASE GLSetup."Payment Tolerance Posting" OF`
- codeunit/Codeunit12.txt:3235 [branch] `CASE GLSetup."Pmt. Disc. Tolerance Posting" OF`
- codeunit/Codeunit12.txt:3245 [branch] `IF Unapply THEN`
- codeunit/Codeunit12.txt:3247 [branch] `ELSE`

### Codeunit 12 / PostDtldCVLedgEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:3256 [branch] `CASE "Entry Type" OF`
- codeunit/Codeunit12.txt:3267 [branch] `IF NOT Unapply THEN`
- codeunit/Codeunit12.txt:3275 [branch] `IF NOT Unapply THEN`
- codeunit/Codeunit12.txt:3282 [branch] `IF NOT Unapply THEN`
- codeunit/Codeunit12.txt:3286 [branch] `ELSE`
- codeunit/Codeunit12.txt:3291 [branch] `IF "Amount (LCY)" <> 0 THEN BEGIN`
- codeunit/Codeunit12.txt:3293 [branch] `IF NOT Unapply THEN`
- codeunit/Codeunit12.txt:3297 [branch] `IF "Amount (LCY)" <> 0 THEN BEGIN`
- codeunit/Codeunit12.txt:3299 [branch] `IF NOT Unapply THEN`
- codeunit/Codeunit12.txt:3306 [branch] `ELSE`

### Codeunit 12 / PostDtldCustVATAdjustment
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:3319 [data_or_transaction] `VATEntry.SETRANGE("Transaction No.",OriginalTransactionNo);`
- codeunit/Codeunit12.txt:3320 [data_or_transaction] `VATEntry.SETRANGE("VAT Bus. Posting Group","VAT Bus. Posting Group");`
- codeunit/Codeunit12.txt:3321 [data_or_transaction] `VATEntry.SETRANGE("VAT Prod. Posting Group","VAT Prod. Posting Group");`
- codeunit/Codeunit12.txt:3324 [branch] `CASE VATPostingSetup."VAT Calculation Type" OF`
- codeunit/Codeunit12.txt:3329 [data_or_transaction] `VATPostingSetup.TESTFIELD("VAT Calculation Type",VATEntry."VAT Calculation Type");`
- codeunit/Codeunit12.txt:3337 [data_or_transaction] `TESTFIELD("Tax Jurisdiction Code");`

### Codeunit 12 / PostDtldVendVATAdjustment
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:3354 [data_or_transaction] `VATEntry.SETRANGE("Transaction No.",OriginalTransactionNo);`
- codeunit/Codeunit12.txt:3355 [data_or_transaction] `VATEntry.SETRANGE("VAT Bus. Posting Group","VAT Bus. Posting Group");`
- codeunit/Codeunit12.txt:3356 [data_or_transaction] `VATEntry.SETRANGE("VAT Prod. Posting Group","VAT Prod. Posting Group");`
- codeunit/Codeunit12.txt:3359 [branch] `CASE VATPostingSetup."VAT Calculation Type" OF`
- codeunit/Codeunit12.txt:3364 [data_or_transaction] `VATPostingSetup.TESTFIELD("VAT Calculation Type",VATEntry."VAT Calculation Type");`
- codeunit/Codeunit12.txt:3371 [data_or_transaction] `VATPostingSetup.TESTFIELD("VAT Calculation Type",VATEntry."VAT Calculation Type");`
- codeunit/Codeunit12.txt:3380 [branch] `IF "Use Tax" THEN BEGIN`
- codeunit/Codeunit12.txt:3385 [branch] `END ELSE`

### Codeunit 12 / VendUnrealizedVAT
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:3414 [data_or_transaction] `VATEntry2.SETRANGE("Transaction No.",VendLedgEntry2."Transaction No.");`
- codeunit/Codeunit12.txt:3416 [branch] `IF VATEntry2.FINDSET THEN`
- codeunit/Codeunit12.txt:3417 [branch] `REPEAT`
- codeunit/Codeunit12.txt:3427 [branch] `UNTIL VATEntry2.NEXT = 0;`
- codeunit/Codeunit12.txt:3428 [branch] `IF VATEntry2.FINDSET THEN BEGIN`
- codeunit/Codeunit12.txt:3430 [branch] `REPEAT`
- codeunit/Codeunit12.txt:3432 [branch] `IF LastConnectionNo <> VATEntry2."Sales Tax Connection No." THEN BEGIN`
- codeunit/Codeunit12.txt:3445 [branch] `IF VATPart > 0 THEN BEGIN`
- codeunit/Codeunit12.txt:3446 [branch] `CASE VATEntry2."VAT Calculation Type" OF`
- codeunit/Codeunit12.txt:3461 [branch] `IF (VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax" THEN BEGIN`
- codeunit/Codeunit12.txt:3467 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:3474 [branch] `IF VATPart = 1 THEN BEGIN`
- codeunit/Codeunit12.txt:3479 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:3511 [branch] `UNTIL VATEntry2.NEXT = 0;`

### Codeunit 12 / PostUnrealVATEntry
Source: codeunit/Codeunit12.txt

### Codeunit 12 / PostApply
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:3580 [branch] `IF NOT BlockPaymentTolerance THEN`
- codeunit/Codeunit12.txt:3589 [branch] `IF NOT BlockPaymentTolerance THEN`

### Codeunit 12 / UnapplyCustLedgEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:3639 [data_or_transaction] `GenJnlLine.TRANSFERFIELDS(GenJnlLine2);`
- codeunit/Codeunit12.txt:3640 [branch] `IF GenJnlLine."Document Date" = 0D THEN`
- codeunit/Codeunit12.txt:3643 [branch] `IF NextEntryNo = 0 THEN`
- codeunit/Codeunit12.txt:3645 [branch] `ELSE`
- codeunit/Codeunit12.txt:3659 [data_or_transaction] `DtldCustLedgEntry.TESTFIELD("Entry Type",DtldCustLedgEntry."Entry Type"::Application);`
- codeunit/Codeunit12.txt:3664 [branch] `IF DtldCustLedgEntry."Transaction No." = 0 THEN BEGIN`
- codeunit/Codeunit12.txt:3666 [data_or_transaction] `DtldCustLedgEntry2.SETRANGE("Application No.",DtldCustLedgEntry."Application No.");`
- codeunit/Codeunit12.txt:3667 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:3669 [data_or_transaction] `DtldCustLedgEntry2.SETRANGE("Transaction No.",DtldCustLedgEntry."Transaction No.");`
- codeunit/Codeunit12.txt:3671 [data_or_transaction] `DtldCustLedgEntry2.SETRANGE("Customer No.",DtldCustLedgEntry."Customer No.");`
- codeunit/Codeunit12.txt:3672 [data_or_transaction] `DtldCustLedgEntry2.SETFILTER("Entry Type",'>%1',DtldCustLedgEntry."Entry Type"::"Initial Entry");`
- codeunit/Codeunit12.txt:3673 [branch] `IF DtldCustLedgEntry."Transaction No." <> 0 THEN BEGIN`
- codeunit/Codeunit12.txt:3676 [branch] `REPEAT`
- codeunit/Codeunit12.txt:3677 [data_or_transaction] `DtldCustLedgEntry2.TESTFIELD(Unapplied,FALSE);`
- codeunit/Codeunit12.txt:3678 [branch] `IF IsVATAdjustment(DtldCustLedgEntry2."Entry Type") THEN`
- codeunit/Codeunit12.txt:3680 [branch] `UNTIL DtldCustLedgEntry2.NEXT = 0;`
- codeunit/Codeunit12.txt:3687 [branch] `REPEAT`
- codeunit/Codeunit12.txt:3689 [data_or_transaction] `DtldCVLedgEntryBuf.TRANSFERFIELDS(DtldCustLedgEntry2);`
- codeunit/Codeunit12.txt:3692 [branch] `UNTIL DtldCustLedgEntry2.NEXT = 0;`
- codeunit/Codeunit12.txt:3698 [branch] `REPEAT`
- codeunit/Codeunit12.txt:3699 [data_or_transaction] `DtldCustLedgEntry2.TESTFIELD(Unapplied,FALSE);`
- codeunit/Codeunit12.txt:3703 [data_or_transaction] `DtldCVLedgEntryBuf.TRANSFERFIELDS(NewDtldCustLedgEntry);`
- codeunit/Codeunit12.txt:3707 [branch] `IF (DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type") THEN BEGIN`
- codeunit/Codeunit12.txt:3708 [data_or_transaction] `TempVATEntry2.SETRANGE("VAT Bus. Posting Group",DtldCustLedgEntry2."VAT Bus. Posting Group");`
- codeunit/Codeunit12.txt:3709 [data_or_transaction] `TempVATEntry2.SETRANGE("VAT Prod. Posting Group",DtldCustLedgEntry2."VAT Prod. Posting Group");`
- codeunit/Codeunit12.txt:3710 [data_or_transaction] `TempVATEntry2.SETRANGE("Gen. Prod. Posting Group",DtldCustLedgEntry2."Gen. Prod. Posting Group");`
- codeunit/Codeunit12.txt:3711 [branch] `IF NOT TempVATEntry2.FINDFIRST THEN BEGIN`
- codeunit/Codeunit12.txt:3713 [branch] `IF TempVATEntry2.FINDLAST THEN`
- codeunit/Codeunit12.txt:3715 [branch] `ELSE`
- codeunit/Codeunit12.txt:3722 [data_or_transaction] `VATEntry.SETRANGE("Transaction No.",DtldCustLedgEntry2."Transaction No.");`
- codeunit/Codeunit12.txt:3723 [data_or_transaction] `VATEntry.SETRANGE("VAT Bus. Posting Group",DtldCustLedgEntry2."VAT Bus. Posting Group");`
- codeunit/Codeunit12.txt:3724 [data_or_transaction] `VATEntry.SETRANGE("VAT Prod. Posting Group",DtldCustLedgEntry2."VAT Prod. Posting Group");`
- codeunit/Codeunit12.txt:3725 [data_or_transaction] `VATEntry.SETRANGE("Gen. Prod. Posting Group",DtldCustLedgEntry2."Gen. Prod. Posting Group");`
- codeunit/Codeunit12.txt:3726 [branch] `IF VATEntry.FINDSET THEN`
- codeunit/Codeunit12.txt:3727 [branch] `REPEAT`
- codeunit/Codeunit12.txt:3728 [branch] `IF VATEntry."Unrealized VAT Entry No." = 0 THEN BEGIN`
- codeunit/Codeunit12.txt:3732 [branch] `UNTIL VATEntry.NEXT = 0;`
- codeunit/Codeunit12.txt:3758 [branch] `UNTIL DtldCustLedgEntry2.NEXT = 0;`
- codeunit/Codeunit12.txt:3762 [branch] `IF IsTempGLEntryBufEmpty THEN`

### Codeunit 12 / UnapplyVendLedgEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:3786 [data_or_transaction] `GenJnlLine.TRANSFERFIELDS(GenJnlLine2);`
- codeunit/Codeunit12.txt:3787 [branch] `IF GenJnlLine."Document Date" = 0D THEN`
- codeunit/Codeunit12.txt:3790 [branch] `IF NextEntryNo = 0 THEN`
- codeunit/Codeunit12.txt:3792 [branch] `ELSE`
- codeunit/Codeunit12.txt:3806 [data_or_transaction] `DtldVendLedgEntry.TESTFIELD("Entry Type",DtldVendLedgEntry."Entry Type"::Application);`
- codeunit/Codeunit12.txt:3811 [branch] `IF DtldVendLedgEntry."Transaction No." = 0 THEN BEGIN`
- codeunit/Codeunit12.txt:3813 [data_or_transaction] `DtldVendLedgEntry2.SETRANGE("Application No.",DtldVendLedgEntry."Application No.");`
- codeunit/Codeunit12.txt:3814 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:3816 [data_or_transaction] `DtldVendLedgEntry2.SETRANGE("Transaction No.",DtldVendLedgEntry."Transaction No.");`
- codeunit/Codeunit12.txt:3818 [data_or_transaction] `DtldVendLedgEntry2.SETRANGE("Vendor No.",DtldVendLedgEntry."Vendor No.");`
- codeunit/Codeunit12.txt:3819 [data_or_transaction] `DtldVendLedgEntry2.SETFILTER("Entry Type",'>%1',DtldVendLedgEntry."Entry Type"::"Initial Entry");`
- codeunit/Codeunit12.txt:3820 [branch] `IF DtldVendLedgEntry."Transaction No." <> 0 THEN BEGIN`
- codeunit/Codeunit12.txt:3823 [branch] `REPEAT`
- codeunit/Codeunit12.txt:3824 [data_or_transaction] `DtldVendLedgEntry2.TESTFIELD(Unapplied,FALSE);`
- codeunit/Codeunit12.txt:3825 [branch] `IF IsVATAdjustment(DtldVendLedgEntry2."Entry Type") THEN`
- codeunit/Codeunit12.txt:3827 [branch] `UNTIL DtldVendLedgEntry2.NEXT = 0;`
- codeunit/Codeunit12.txt:3834 [branch] `REPEAT`
- codeunit/Codeunit12.txt:3836 [data_or_transaction] `DtldCVLedgEntryBuf.TRANSFERFIELDS(DtldVendLedgEntry2);`
- codeunit/Codeunit12.txt:3838 [branch] `UNTIL DtldVendLedgEntry2.NEXT = 0;`
- codeunit/Codeunit12.txt:3844 [branch] `REPEAT`
- codeunit/Codeunit12.txt:3845 [data_or_transaction] `DtldVendLedgEntry2.TESTFIELD(Unapplied,FALSE);`
- codeunit/Codeunit12.txt:3849 [data_or_transaction] `DtldCVLedgEntryBuf.TRANSFERFIELDS(NewDtldVendLedgEntry);`
- codeunit/Codeunit12.txt:3853 [branch] `IF (DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type") THEN BEGIN`
- codeunit/Codeunit12.txt:3854 [data_or_transaction] `TempVATEntry2.SETRANGE("VAT Bus. Posting Group",DtldVendLedgEntry2."VAT Bus. Posting Group");`
- codeunit/Codeunit12.txt:3855 [data_or_transaction] `TempVATEntry2.SETRANGE("VAT Prod. Posting Group",DtldVendLedgEntry2."VAT Prod. Posting Group");`
- codeunit/Codeunit12.txt:3856 [data_or_transaction] `TempVATEntry2.SETRANGE("Gen. Prod. Posting Group",DtldVendLedgEntry2."Gen. Prod. Posting Group");`
- codeunit/Codeunit12.txt:3857 [branch] `IF NOT TempVATEntry2.FINDFIRST THEN BEGIN`
- codeunit/Codeunit12.txt:3859 [branch] `IF TempVATEntry2.FINDLAST THEN`
- codeunit/Codeunit12.txt:3861 [branch] `ELSE`
- codeunit/Codeunit12.txt:3868 [data_or_transaction] `VATEntry.SETRANGE("Transaction No.",DtldVendLedgEntry2."Transaction No.");`
- codeunit/Codeunit12.txt:3869 [data_or_transaction] `VATEntry.SETRANGE("VAT Bus. Posting Group",DtldVendLedgEntry2."VAT Bus. Posting Group");`
- codeunit/Codeunit12.txt:3870 [data_or_transaction] `VATEntry.SETRANGE("VAT Prod. Posting Group",DtldVendLedgEntry2."VAT Prod. Posting Group");`
- codeunit/Codeunit12.txt:3871 [data_or_transaction] `VATEntry.SETRANGE("Gen. Prod. Posting Group",DtldVendLedgEntry2."Gen. Prod. Posting Group");`
- codeunit/Codeunit12.txt:3872 [branch] `IF VATEntry.FINDSET THEN`
- codeunit/Codeunit12.txt:3873 [branch] `REPEAT`
- codeunit/Codeunit12.txt:3874 [branch] `IF VATEntry."Unrealized VAT Entry No." = 0 THEN BEGIN`
- codeunit/Codeunit12.txt:3878 [branch] `UNTIL VATEntry.NEXT = 0;`
- codeunit/Codeunit12.txt:3904 [branch] `UNTIL DtldVendLedgEntry2.NEXT = 0;`
- codeunit/Codeunit12.txt:3908 [branch] `IF IsTempGLEntryBufEmpty THEN`

### Codeunit 12 / PostUnrealVATByUnapply
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:3921 [branch] `CASE VATEntry.Type OF`

### Codeunit 12 / PostPmtDiscountVATByUnapply
Source: codeunit/Codeunit12.txt

### Codeunit 12 / PostUnapply
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:3972 [data_or_transaction] `VATEntry.SETRANGE(Type,VATEntryType);`
- codeunit/Codeunit12.txt:3973 [data_or_transaction] `VATEntry.SETRANGE("Bill-to/Pay-to No.",BilltoPaytoNo);`
- codeunit/Codeunit12.txt:3974 [data_or_transaction] `VATEntry.SETRANGE("Transaction No.",TransactionNo);`
- codeunit/Codeunit12.txt:3975 [branch] `IF VATEntry.FINDSET THEN BEGIN`
- codeunit/Codeunit12.txt:3981 [branch] `REPEAT`
- codeunit/Codeunit12.txt:3982 [branch] `IF UnapplyVATEntries OR (VATEntry."Unrealized VAT Entry No." <> 0) THEN BEGIN`
- codeunit/Codeunit12.txt:3984 [branch] `IF VATEntry."Unrealized VAT Entry No." <> 0 THEN BEGIN`
- codeunit/Codeunit12.txt:3991 [branch] `ELSE`
- codeunit/Codeunit12.txt:3992 [branch] `IF VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT" THEN BEGIN`
- codeunit/Codeunit12.txt:4000 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:4001 [data_or_transaction] `VATEntry.TESTFIELD("Tax Jurisdiction Code");`
- codeunit/Codeunit12.txt:4008 [branch] `IF VATEntry2."Unrealized VAT Entry No." = 0 THEN`
- codeunit/Codeunit12.txt:4019 [branch] `CASE VATEntryType OF`
- codeunit/Codeunit12.txt:4028 [branch] `UNTIL VATEntry.NEXT = 0;`

### Codeunit 12 / CalcAddCurrForUnapplication
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4037 [branch] `IF AddCurrencyCode = '' THEN`
- codeunit/Codeunit12.txt:4041 [data_or_transaction] `AddCurrency.TESTFIELD("Amount Rounding Precision");`

### Codeunit 12 / CalcVATAmountFromVATEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4053 [branch] `IF (AmountLCY = Base) OR (Base = 0) THEN BEGIN`
- codeunit/Codeunit12.txt:4056 [branch] `END ELSE BEGIN`

### Codeunit 12 / InsertDtldCustLedgEntryUnapply
Source: codeunit/Codeunit12.txt

### Codeunit 12 / InsertDtldVendLedgEntryUnapply
Source: codeunit/Codeunit12.txt

### Codeunit 12 / InsertTempVATEntry
Source: codeunit/Codeunit12.txt

### Codeunit 12 / ProcessTempVATEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4161 [data_or_transaction] `TempVATEntry.SETRANGE("Entry No.",0,999999);`
- codeunit/Codeunit12.txt:4162 [data_or_transaction] `TempVATEntry.SETRANGE("Gen. Bus. Posting Group",DtldCVLedgEntryBuf."Gen. Bus. Posting Group");`
- codeunit/Codeunit12.txt:4163 [data_or_transaction] `TempVATEntry.SETRANGE("Gen. Prod. Posting Group",DtldCVLedgEntryBuf."Gen. Prod. Posting Group");`
- codeunit/Codeunit12.txt:4164 [data_or_transaction] `TempVATEntry.SETRANGE("VAT Bus. Posting Group",DtldCVLedgEntryBuf."VAT Bus. Posting Group");`
- codeunit/Codeunit12.txt:4165 [data_or_transaction] `TempVATEntry.SETRANGE("VAT Prod. Posting Group",DtldCVLedgEntryBuf."VAT Prod. Posting Group");`
- codeunit/Codeunit12.txt:4166 [branch] `IF TempVATEntry.FINDSET THEN`
- codeunit/Codeunit12.txt:4167 [branch] `REPEAT`
- codeunit/Codeunit12.txt:4168 [branch] `CASE TRUE OF`
- codeunit/Codeunit12.txt:4177 [branch] `ELSE`
- codeunit/Codeunit12.txt:4180 [branch] `IF i > 0 THEN BEGIN`
- codeunit/Codeunit12.txt:4182 [branch] `IF i > 1 THEN BEGIN`
- codeunit/Codeunit12.txt:4183 [branch] `IF EntryNoBegin[i - 1] < TempVATEntry."Entry No." THEN`
- codeunit/Codeunit12.txt:4184 [data_or_transaction] `TempVATEntry.SETRANGE("Entry No.",EntryNoBegin[i - 1],TempVATEntry."Entry No.")`
- codeunit/Codeunit12.txt:4185 [branch] `ELSE`
- codeunit/Codeunit12.txt:4186 [data_or_transaction] `TempVATEntry.SETRANGE("Entry No.",TempVATEntry."Entry No.",EntryNoBegin[i - 1]);`
- codeunit/Codeunit12.txt:4187 [branch] `END ELSE`
- codeunit/Codeunit12.txt:4188 [data_or_transaction] `TempVATEntry.SETRANGE("Entry No.",TempVATEntry."Entry No.");`
- codeunit/Codeunit12.txt:4190 [branch] `REPEAT`
- codeunit/Codeunit12.txt:4192 [branch] `CASE DtldCVLedgEntryBuf."Entry Type" OF`
- codeunit/Codeunit12.txt:4199 [branch] `UNTIL TempVATEntry.NEXT = 0;`
- codeunit/Codeunit12.txt:4204 [data_or_transaction] `TempVATEntry.SETRANGE("Entry No.",0,999999);`
- codeunit/Codeunit12.txt:4205 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:4209 [branch] `IF EntryNoBegin[3] > 0 THEN`
- codeunit/Codeunit12.txt:4214 [branch] `UNTIL TempVATEntry.NEXT = 0;`

### Codeunit 12 / UpdateCustLedgEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4221 [branch] `IF DtldCustLedgEntry."Entry Type" <> DtldCustLedgEntry."Entry Type"::Application THEN`
- codeunit/Codeunit12.txt:4228 [branch] `IF NOT CustLedgEntry.Open THEN BEGIN`

### Codeunit 12 / UpdateVendLedgEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4247 [branch] `IF DtldVendLedgEntry."Entry Type" <> DtldVendLedgEntry."Entry Type"::Application THEN`
- codeunit/Codeunit12.txt:4254 [branch] `IF NOT VendLedgEntry.Open THEN BEGIN`

### Codeunit 12 / UpdateCalcInterest
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4274 [branch] `IF CustLedgEntry.GET("Closed by Entry No.") THEN BEGIN`
- codeunit/Codeunit12.txt:4275 [data_or_transaction] `CVLedgEntryBuf2.TRANSFERFIELDS(CustLedgEntry);`
- codeunit/Codeunit12.txt:4279 [data_or_transaction] `CustLedgEntry.SETRANGE("Closed by Entry No.","Entry No.");`
- codeunit/Codeunit12.txt:4280 [branch] `IF CustLedgEntry.FINDSET THEN`
- codeunit/Codeunit12.txt:4281 [branch] `REPEAT`
- codeunit/Codeunit12.txt:4282 [data_or_transaction] `CVLedgEntryBuf2.TRANSFERFIELDS(CustLedgEntry);`
- codeunit/Codeunit12.txt:4284 [branch] `UNTIL CustLedgEntry.NEXT = 0;`

### Codeunit 12 / UpdateCalcInterest2
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4291 [branch] `IF "Due Date" < CVLedgEntryBuf2."Document Date" THEN`

### Codeunit 12 / GLCalcAddCurrency
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4300 [branch] `IF (GenJnlLine."Source Currency Code" = AddCurrencyCode) AND UseAddCurrAmount THEN`

### Codeunit 12 / HandleAddCurrResidualGLEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4313 [branch] `IF AddCurrencyCode = '' THEN`
- codeunit/Codeunit12.txt:4335 [state_assignment] `GLEntry.Quantity := 0;`
- codeunit/Codeunit12.txt:4338 [branch] `IF TotalAddCurrAmount < 0 THEN`
- codeunit/Codeunit12.txt:4340 [branch] `ELSE`
- codeunit/Codeunit12.txt:4346 [data_or_transaction] `GLAcc.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit12.txt:4347 [data_or_transaction] `GLAcc.TESTFIELD("Account Type",GLAcc."Account Type"::Posting);`

### Codeunit 12 / CalcLCYToAddCurr
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4358 [branch] `IF AddCurrencyCode = '' THEN`

### Codeunit 12 / GetCurrencyExchRate
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4368 [branch] `IF AddCurrencyCode = '' THEN`
- codeunit/Codeunit12.txt:4372 [data_or_transaction] `AddCurrency.TESTFIELD("Amount Rounding Precision");`
- codeunit/Codeunit12.txt:4373 [data_or_transaction] `AddCurrency.TESTFIELD("Residual Gains Account");`
- codeunit/Codeunit12.txt:4374 [data_or_transaction] `AddCurrency.TESTFIELD("Residual Losses Account");`
- codeunit/Codeunit12.txt:4377 [branch] `IF GenJnlLine."Reversing Entry" THEN`

### Codeunit 12 / ExchangeAmtLCYToFCY2
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4398 [branch] `IF UseCurrFactorOnly THEN`

### Codeunit 12 / CheckNonAddCurrCodeOccurred
Source: codeunit/Codeunit12.txt

### Codeunit 12 / TotalVATAmountOnJnlLines
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4422 [data_or_transaction] `SETRANGE("Source Code",GenJnlLine."Source Code");`
- codeunit/Codeunit12.txt:4423 [data_or_transaction] `SETRANGE("Document No.",GenJnlLine."Document No.");`
- codeunit/Codeunit12.txt:4424 [data_or_transaction] `SETRANGE("Posting Date",GenJnlLine."Posting Date");`
- codeunit/Codeunit12.txt:4425 [branch] `IF FINDSET THEN`
- codeunit/Codeunit12.txt:4426 [branch] `REPEAT`
- codeunit/Codeunit12.txt:4428 [branch] `UNTIL NEXT = 0;`

### Codeunit 12 / SetGLRegReverse
Source: codeunit/Codeunit12.txt

### Codeunit 12 / InsertVATEntriesFromTemp
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4445 [data_or_transaction] `TempVATEntry.SETRANGE("Gen. Bus. Posting Group",GLEntry."Gen. Bus. Posting Group");`
- codeunit/Codeunit12.txt:4446 [data_or_transaction] `TempVATEntry.SETRANGE("Gen. Prod. Posting Group",GLEntry."Gen. Prod. Posting Group");`
- codeunit/Codeunit12.txt:4447 [data_or_transaction] `TempVATEntry.SETRANGE("VAT Bus. Posting Group",GLEntry."VAT Bus. Posting Group");`
- codeunit/Codeunit12.txt:4448 [data_or_transaction] `TempVATEntry.SETRANGE("VAT Prod. Posting Group",GLEntry."VAT Prod. Posting Group");`
- codeunit/Codeunit12.txt:4449 [branch] `CASE DtldCVLedgEntryBuf."Entry Type" OF`
- codeunit/Codeunit12.txt:4451 [data_or_transaction] `TempVATEntry.SETRANGE("Entry No.",0,999999);`
- codeunit/Codeunit12.txt:4453 [data_or_transaction] `TempVATEntry.SETRANGE("Entry No.",1000000,1999999);`
- codeunit/Codeunit12.txt:4455 [data_or_transaction] `TempVATEntry.SETRANGE("Entry No.",2000000,2999999)`
- codeunit/Codeunit12.txt:4457 [branch] `IF TempVATEntry.FINDSET THEN`
- codeunit/Codeunit12.txt:4458 [branch] `REPEAT`
- codeunit/Codeunit12.txt:4463 [branch] `IF VATEntry."Unrealized VAT Entry No." = 0 THEN`
- codeunit/Codeunit12.txt:4467 [branch] `UNTIL Complete OR (TempVATEntry.NEXT = 0);`

### Codeunit 12 / CaptureOrRefundCreditCardPmnt
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4477 [branch] `IF "Credit Card No." <> '' THEN BEGIN`
- codeunit/Codeunit12.txt:4479 [branch] `CASE "Document Type" OF`
- codeunit/Codeunit12.txt:4484 [branch] `ELSE`
- codeunit/Codeunit12.txt:4485 [data_or_transaction] `ERROR(IncorrectDocTypeErr,"Document Type");`

### Codeunit 12 / UpdateDOPaymentTransactEntry
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4496 [branch] `IF CustLedgEntryNo = 0 THEN`
- codeunit/Codeunit12.txt:4499 [branch] `IF CrCardTransactionEntryNo <> 0 THEN BEGIN`
- codeunit/Codeunit12.txt:4500 [branch] `CASE "Document Type" OF`
- codeunit/Codeunit12.txt:4505 [branch] `ELSE`
- codeunit/Codeunit12.txt:4506 [data_or_transaction] `ERROR(IncorrectDocTypeErr,"Document Type");`

### Codeunit 12 / ABSMin
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4515 [branch] `IF ABS(Decimal1) < ABS(Decimal2) THEN`

### Codeunit 12 / ABSMax
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4522 [branch] `IF ABS(Decimal1) > ABS(Decimal2) THEN`

### Codeunit 12 / GetApplnRoundPrecision
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4532 [branch] `IF NewCVLedgEntryBuf."Currency Code" <> '' THEN`
- codeunit/Codeunit12.txt:4534 [branch] `ELSE`
- codeunit/Codeunit12.txt:4538 [branch] `IF CurrencyCode = '' THEN`
- codeunit/Codeunit12.txt:4542 [branch] `IF ApplnCurrency.GET(CurrencyCode) AND (ApplnCurrency."Appln. Rounding Precision" <> 0) THEN`

### Codeunit 12 / GetGLSetup
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4550 [branch] `IF GLSetupRead THEN`

### Codeunit 12 / ReadGLSetup
Source: codeunit/Codeunit12.txt

### Codeunit 12 / CheckSalesExtDocNo
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4569 [branch] `IF NOT SalesSetup."Ext. Doc. No. Mandatory" THEN`
- codeunit/Codeunit12.txt:4579 [data_or_transaction] `GenJnlLine.TESTFIELD("External Document No.");`

### Codeunit 12 / CheckPurchExtDocNo
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4588 [branch] `IF NOT (PurchSetup."Ext. Doc. No. Mandatory" OR (GenJnlLine."External Document No." <> '')) THEN`
- codeunit/Codeunit12.txt:4591 [data_or_transaction] `GenJnlLine.TESTFIELD("External Document No.");`
- codeunit/Codeunit12.txt:4593 [data_or_transaction] `OldVendLedgEntry.SETRANGE("External Document No.",GenJnlLine."External Document No.");`
- codeunit/Codeunit12.txt:4594 [data_or_transaction] `OldVendLedgEntry.SETRANGE("Document Type",GenJnlLine."Document Type");`
- codeunit/Codeunit12.txt:4595 [data_or_transaction] `OldVendLedgEntry.SETRANGE("Vendor No.",GenJnlLine."Account No.");`
- codeunit/Codeunit12.txt:4596 [data_or_transaction] `OldVendLedgEntry.SETRANGE(Reversed,FALSE);`
- codeunit/Codeunit12.txt:4597 [branch] `IF NOT OldVendLedgEntry.ISEMPTY THEN`
- codeunit/Codeunit12.txt:4598 [data_or_transaction] `ERROR(`

### Codeunit 12 / CheckDimValueForDisposal
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4614 [branch] `IF NOT DimMgt.CheckDimValuePosting(TableID,AccNo,GenJnlLine."Dimension Set ID") THEN`
- codeunit/Codeunit12.txt:4615 [data_or_transaction] `ERROR(DimMgt.GetDimValuePostingErr);`

### Codeunit 12 / SetOverDimErr
Source: codeunit/Codeunit12.txt

### Codeunit 12 / CheckGLAccDimError
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4632 [branch] `IF DimMgt.CheckDimValuePosting(TableID,AccNo,GenJnlLine."Dimension Set ID") THEN`
- codeunit/Codeunit12.txt:4635 [branch] `IF GenJnlLine."Line No." <> 0 THEN`
- codeunit/Codeunit12.txt:4636 [data_or_transaction] `ERROR(`
- codeunit/Codeunit12.txt:4642 [data_or_transaction] `ERROR(DimMgt.GetDimValuePostingErr);`

### Codeunit 12 / CalculateCurrentBalance
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4647 [branch] `IF (AccountNo <> '') AND (BalAccountNo <> '') THEN`
- codeunit/Codeunit12.txt:4650 [branch] `IF AccountNo = BalAccountNo THEN`
- codeunit/Codeunit12.txt:4653 [branch] `IF NOT InclVATAmount THEN`
- codeunit/Codeunit12.txt:4656 [branch] `IF BalAccountNo <> '' THEN`
- codeunit/Codeunit12.txt:4658 [branch] `ELSE`

### Codeunit 12 / GetCurrency
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4664 [branch] `IF Currency.Code <> CurrencyCode THEN BEGIN`
- codeunit/Codeunit12.txt:4665 [branch] `IF CurrencyCode = '' THEN`
- codeunit/Codeunit12.txt:4667 [branch] `ELSE`

### Codeunit 12 / CollectAdjustment
Source: codeunit/Codeunit12.txt

### Codeunit 12 / HandleDtldAdjustment
Source: codeunit/Codeunit12.txt

### Codeunit 12 / PostDtldAdjustment
Source: codeunit/Codeunit12.txt

### Codeunit 12 / GetAdjAmountOffset
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4713 [branch] `IF (Amount > 0) OR (Amount = 0) AND (AmountACY > 0) THEN`

### Codeunit 12 / GetNextEntryNo
Source: codeunit/Codeunit12.txt

### Codeunit 12 / GetNextTransactionNo
Source: codeunit/Codeunit12.txt

### Codeunit 12 / GetNextVATEntryNo
Source: codeunit/Codeunit12.txt

### Codeunit 12 / IncrNextVATEntryNo
Source: codeunit/Codeunit12.txt

### Codeunit 12 / IsNotPayment
Source: codeunit/Codeunit12.txt

### Codeunit 12 / IsTempGLEntryBufEmpty
Source: codeunit/Codeunit12.txt

### Codeunit 12 / IsVATAdjustment
Source: codeunit/Codeunit12.txt

### Codeunit 12 / IsVATExcluded
Source: codeunit/Codeunit12.txt

### Codeunit 12 / UpdateGLEntryNo
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4771 [branch] `IF SavedEntryNo <> 0 THEN BEGIN`

### Codeunit 12 / UpdateTotalAmounts
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4781 [data_or_transaction] `SETRANGE("Dimension Set ID",DimSetID);`
- codeunit/Codeunit12.txt:4782 [branch] `IF FINDFIRST THEN BEGIN`
- codeunit/Codeunit12.txt:4786 [branch] `END ELSE BEGIN`

### Codeunit 12 / CreateGLEntriesForTotalAmountsUnapply
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4801 [data_or_transaction] `SETRANGE("Dimension Set ID");`
- codeunit/Codeunit12.txt:4802 [branch] `IF FINDSET THEN`
- codeunit/Codeunit12.txt:4803 [branch] `REPEAT`
- codeunit/Codeunit12.txt:4810 [branch] `UNTIL NEXT = 0;`

### Codeunit 12 / CreateGLEntriesForTotalAmounts
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4823 [branch] `IF FINDSET THEN`
- codeunit/Codeunit12.txt:4824 [branch] `REPEAT`
- codeunit/Codeunit12.txt:4825 [branch] `IF (Amount <> 0) OR ("Amount (ACY)" <> 0) AND (AddCurrencyCode <> '') THEN BEGIN`
- codeunit/Codeunit12.txt:4830 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit12.txt:4833 [branch] `IF NOT GLEntryInserted AND LedgEntryInserted THEN`

### Codeunit 12 / CreateGLEntryForTotalAmounts
Source: codeunit/Codeunit12.txt

### Codeunit 12 / SetAddCurrForUnapplication
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4859 [branch] `ELSE`

### Codeunit 12 / GetAppliedAmountFromBuffers
Source: codeunit/Codeunit12.txt

### Codeunit 12 / Fn_CalcAddCurrFactor
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4878 [branch] `IF Denominator = 0 THEN`
- codeunit/Codeunit12.txt:4881 [branch] `IF Numerator <> 0 THEN`
- codeunit/Codeunit12.txt:4883 [branch] `ELSE`
- codeunit/Codeunit12.txt:4884 [branch] `IF GLSetup."Additional Reporting Currency" <> '' THEN`
- codeunit/Codeunit12.txt:4886 [branch] `ELSE`

### Codeunit 12 / TransferCommentLine
Source: codeunit/Codeunit12.txt
- codeunit/Codeunit12.txt:4899 [data_or_transaction] `lRec_GenJnlLine_Comment.SETRANGE("Journal Template Name","Journal Template Name");`
- codeunit/Codeunit12.txt:4900 [data_or_transaction] `lRec_GenJnlLine_Comment.SETRANGE("Journal Batch Name","Journal Batch Name");`
- codeunit/Codeunit12.txt:4901 [data_or_transaction] `lRec_GenJnlLine_Comment.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit12.txt:4902 [data_or_transaction] `lRec_GenJnlLine_Comment.SETRANGE("Document No.","Document No.");`
- codeunit/Codeunit12.txt:4903 [data_or_transaction] `lRec_GenJnlLine_Comment.SETRANGE("Document Line No.","Line No.");`
- codeunit/Codeunit12.txt:4904 [branch] `IF lRec_GenJnlLine_Comment.FINDSET THEN`
- codeunit/Codeunit12.txt:4905 [branch] `REPEAT`
- codeunit/Codeunit12.txt:4917 [branch] `UNTIL lRec_GenJnlLine_Comment.NEXT = 0;`
- codeunit/Codeunit12.txt:4919 [data_or_transaction] `lRec_GenJnlLine_Comment.SETRANGE("Journal Template Name","Journal Template Name");`
- codeunit/Codeunit12.txt:4920 [data_or_transaction] `lRec_GenJnlLine_Comment.SETRANGE("Journal Batch Name","Journal Batch Name");`
- codeunit/Codeunit12.txt:4921 [data_or_transaction] `lRec_GenJnlLine_Comment.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit12.txt:4922 [data_or_transaction] `lRec_GenJnlLine_Comment.SETRANGE("Document No.","Document No.");`
- codeunit/Codeunit12.txt:4923 [data_or_transaction] `lRec_GenJnlLine_Comment.SETRANGE("Document Line No.","Line No.");`

### Codeunit 22 / RunWithCheck
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:137 [branch] `IF NOT PostItemJnlLine THEN`
- codeunit/Codeunit22.txt:140 [branch] `WHILE SplitJnlLine(ItemJnlLine,PostItemJnlLine) DO`
- codeunit/Codeunit22.txt:141 [branch] `IF PostItemJnlLine THEN`

### Codeunit 22 / Code
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:151 [branch] `IF EmptyLine AND NOT Correction AND NOT Adjustment THEN`
- codeunit/Codeunit22.txt:152 [branch] `IF NOT IsValueEntryForDeletedItem THEN`
- codeunit/Codeunit22.txt:160 [branch] `IF "Document Date" = 0D THEN`
- codeunit/Codeunit22.txt:163 [branch] `IF ItemLedgEntryNo = 0 THEN BEGIN`
- codeunit/Codeunit22.txt:165 [branch] `IF GlobalItemLedgEntry.FINDLAST THEN`
- codeunit/Codeunit22.txt:171 [branch] `IF "Document Type" = "Document Type"::"Transfer Receipt" THEN`
- codeunit/Codeunit22.txt:173 [branch] `ELSE`
- codeunit/Codeunit22.txt:179 [branch] `IF NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)  THEN //ari add 26 feb 16`
- codeunit/Codeunit22.txt:182 [branch] `{IF "Document Type" = "Document Type"::"Transfer Receipt" THEN`
- codeunit/Codeunit22.txt:184 [branch] `ELSE`
- codeunit/Codeunit22.txt:187 [branch] `IF NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL']) THEN   //17 maret 17 -ari`
- codeunit/Codeunit22.txt:189 [branch] `IF "Document Type" = "Document Type"::"Transfer Receipt" THEN`
- codeunit/Codeunit22.txt:191 [branch] `ELSE`
- codeunit/Codeunit22.txt:199 [branch] `IF ValueEntryNo = 0 THEN BEGIN`
- codeunit/Codeunit22.txt:201 [branch] `IF GlobalValueEntry.FINDLAST THEN`
- codeunit/Codeunit22.txt:205 [branch] `IF NOT CalledFromAdjustment THEN`
- codeunit/Codeunit22.txt:215 [branch] `IF Correction THEN`
- codeunit/Codeunit22.txt:223 [branch] `CASE "Entry Type" OF`
- codeunit/Codeunit22.txt:225 [data_or_transaction] `TESTFIELD("Order Type","Order Type"::Assembly);`
- codeunit/Codeunit22.txt:227 [data_or_transaction] `TESTFIELD("Order Type","Order Type"::Production);`
- codeunit/Codeunit22.txt:229 [data_or_transaction] `TESTFIELD("Order No.");`
- codeunit/Codeunit22.txt:230 [branch] `IF IsAssemblyOutputLine THEN`
- codeunit/Codeunit22.txt:231 [data_or_transaction] `TESTFIELD("Order Line No.",0)`
- codeunit/Codeunit22.txt:232 [branch] `ELSE`
- codeunit/Codeunit22.txt:233 [data_or_transaction] `TESTFIELD("Order Line No.");`
- codeunit/Codeunit22.txt:241 [branch] `IF "Qty. per Unit of Measure" = 0 THEN`
- codeunit/Codeunit22.txt:243 [branch] `IF "Qty. per Cap. Unit of Measure" = 0 THEN`
- codeunit/Codeunit22.txt:246 [state_assignment] `Quantity := "Quantity (Base)";`
- codeunit/Codeunit22.txt:259 [branch] `ELSE`
- codeunit/Codeunit22.txt:276 [branch] `CASE TRUE OF`
- codeunit/Codeunit22.txt:293 [branch] `IF Subcontracting THEN`
- codeunit/Codeunit22.txt:295 [branch] `ELSE`

### Codeunit 22 / PostConsumption
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:313 [data_or_transaction] `ItemJnlLine.TESTFIELD("Order Type",ItemJnlLine."Order Type"::Production);`
- codeunit/Codeunit22.txt:315 [data_or_transaction] `SETRANGE(Status,Status::Released);`
- codeunit/Codeunit22.txt:316 [data_or_transaction] `SETRANGE("Prod. Order No.",ItemJnlLine."Order No.");`
- codeunit/Codeunit22.txt:317 [data_or_transaction] `SETRANGE("Prod. Order Line No.",ItemJnlLine."Order Line No.");`
- codeunit/Codeunit22.txt:318 [data_or_transaction] `SETRANGE("Item No.",ItemJnlLine."Item No.");`
- codeunit/Codeunit22.txt:319 [branch] `IF ItemJnlLine."Prod. Order Comp. Line No." <> 0 THEN`
- codeunit/Codeunit22.txt:320 [data_or_transaction] `SETRANGE("Line No.",ItemJnlLine."Prod. Order Comp. Line No.");`
- codeunit/Codeunit22.txt:325 [branch] `IF FINDSET THEN BEGIN`
- codeunit/Codeunit22.txt:326 [branch] `IF ((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT THEN`
- codeunit/Codeunit22.txt:330 [branch] `IF UseItemTrackingApplication THEN BEGIN`
- codeunit/Codeunit22.txt:331 [data_or_transaction] `TempHandlingSpecification.SETRANGE("Serial No.",ItemJnlLine."Serial No.");`
- codeunit/Codeunit22.txt:332 [data_or_transaction] `TempHandlingSpecification.SETRANGE("Lot No.",ItemJnlLine."Lot No.");`
- codeunit/Codeunit22.txt:334 [branch] `END ELSE`
- codeunit/Codeunit22.txt:335 [branch] `IF ReservationExists(ItemJnlLine) THEN BEGIN`
- codeunit/Codeunit22.txt:336 [branch] `IF SNRequired AND (ItemJnlLine."Serial No." = '') THEN`
- codeunit/Codeunit22.txt:337 [data_or_transaction] `ERROR(SerialNoRequiredErr,ItemJnlLine."Item No.");`
- codeunit/Codeunit22.txt:338 [branch] `IF LotRequired AND (ItemJnlLine."Lot No." = '') THEN`
- codeunit/Codeunit22.txt:339 [data_or_transaction] `ERROR(LotNoRequiredErr,ItemJnlLine."Item No.");`
- codeunit/Codeunit22.txt:342 [branch] `REPEAT`
- codeunit/Codeunit22.txt:343 [branch] `IF UseItemTrackingApplication THEN BEGIN`
- codeunit/Codeunit22.txt:344 [data_or_transaction] `TempHandlingSpecification.SETRANGE("Source Ref. No.","Line No.");`
- codeunit/Codeunit22.txt:345 [branch] `IF LastLoop THEN BEGIN`
- codeunit/Codeunit22.txt:347 [branch] `IF TempHandlingSpecification.FINDSET THEN`
- codeunit/Codeunit22.txt:348 [branch] `REPEAT`
- codeunit/Codeunit22.txt:351 [branch] `UNTIL TempHandlingSpecification.NEXT = 0;`
- codeunit/Codeunit22.txt:352 [branch] `IF RemQtyToPostThisLine * RemQtyToPost < 0 THEN`
- codeunit/Codeunit22.txt:353 [data_or_transaction] `ERROR(Text001); // Assertion: Test signing`
- codeunit/Codeunit22.txt:354 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:355 [branch] `IF TempHandlingSpecification.FINDFIRST THEN BEGIN`
- codeunit/Codeunit22.txt:358 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:359 [data_or_transaction] `TempHandlingSpecification.SETRANGE("Serial No.");`
- codeunit/Codeunit22.txt:360 [data_or_transaction] `TempHandlingSpecification.SETRANGE("Lot No.");`
- codeunit/Codeunit22.txt:366 [branch] `IF RemQtyToPostThisLine > RemQtyToPost THEN`
- codeunit/Codeunit22.txt:368 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:374 [data_or_transaction] `CALCFIELDS("Act. Consumption (Qty)");`
- codeunit/Codeunit22.txt:377 [branch] `IF (NewRemainingQty * "Expected Qty. (Base)") < 0 THEN BEGIN`
- codeunit/Codeunit22.txt:380 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:381 [branch] `IF ("Remaining Qty. (Base)" * "Expected Qty. (Base)") >= 0 THEN`
- codeunit/Codeunit22.txt:383 [branch] `ELSE`
- codeunit/Codeunit22.txt:390 [branch] `IF QtyToPost <> 0 THEN BEGIN`
- codeunit/Codeunit22.txt:393 [branch] `IF ProdOrderCompModified THEN`
- codeunit/Codeunit22.txt:395 [branch] `ELSE`
- codeunit/Codeunit22.txt:399 [branch] `IF UseItemTrackingApplication THEN BEGIN`
- codeunit/Codeunit22.txt:400 [branch] `IF NEXT = 0 THEN BEGIN`
- codeunit/Codeunit22.txt:406 [branch] `END ELSE`
- codeunit/Codeunit22.txt:409 [branch] `UNTIL EndLoop OR (RemQtyToPost = 0);`
- codeunit/Codeunit22.txt:412 [branch] `IF RemQtyToPost <> 0 THEN`

### Codeunit 22 / PostOutput
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:436 [branch] `IF "Stop Time" <> 0 THEN BEGIN`
- codeunit/Codeunit22.txt:438 [branch] `IF OnlyStopTime THEN`
- codeunit/Codeunit22.txt:442 [branch] `IF OutputValuePosting THEN BEGIN`
- codeunit/Codeunit22.txt:447 [branch] `IF Subcontracting THEN`
- codeunit/Codeunit22.txt:449 [branch] `ELSE`
- codeunit/Codeunit22.txt:452 [branch] `IF Item.GET("Item No.") THEN`
- codeunit/Codeunit22.txt:453 [branch] `IF NOT CalledFromAdjustment THEN`
- codeunit/Codeunit22.txt:454 [data_or_transaction] `Item.TESTFIELD("Inventory Value Zero",FALSE);`
- codeunit/Codeunit22.txt:456 [branch] `IF "Item Shpt. Entry No." <> 0 THEN`
- codeunit/Codeunit22.txt:458 [branch] `ELSE BEGIN`
- codeunit/Codeunit22.txt:459 [data_or_transaction] `TESTFIELD("Order Type","Order Type"::Production);`
- codeunit/Codeunit22.txt:461 [data_or_transaction] `ProdOrder.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit22.txt:467 [data_or_transaction] `ProdOrderRtngLine.SETRANGE(Status,ProdOrderRtngLine.Status::Released);`
- codeunit/Codeunit22.txt:468 [data_or_transaction] `ProdOrderRtngLine.SETRANGE("Prod. Order No.","Order No.");`
- codeunit/Codeunit22.txt:469 [data_or_transaction] `ProdOrderRtngLine.SETRANGE("Routing Reference No.","Routing Reference No.");`
- codeunit/Codeunit22.txt:470 [data_or_transaction] `ProdOrderRtngLine.SETRANGE("Routing No.","Routing No.");`
- codeunit/Codeunit22.txt:471 [branch] `IF ProdOrderRtngLine.FINDFIRST THEN BEGIN`
- codeunit/Codeunit22.txt:472 [data_or_transaction] `TESTFIELD("Operation No.");`
- codeunit/Codeunit22.txt:473 [data_or_transaction] `TESTFIELD("No.");`
- codeunit/Codeunit22.txt:475 [branch] `IF Type = Type::"Machine Center" THEN BEGIN`
- codeunit/Codeunit22.txt:477 [data_or_transaction] `MachCenter.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit22.txt:480 [data_or_transaction] `WorkCenter.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit22.txt:485 [branch] `IF "Operation No." <> '' THEN BEGIN`
- codeunit/Codeunit22.txt:489 [branch] `IF Finished THEN`
- codeunit/Codeunit22.txt:491 [branch] `ELSE`
- codeunit/Codeunit22.txt:495 [branch] `END ELSE`
- codeunit/Codeunit22.txt:498 [branch] `IF Subcontracting THEN`
- codeunit/Codeunit22.txt:500 [branch] `ELSE`
- codeunit/Codeunit22.txt:511 [branch] `IF LastOperation AND ("Output Quantity" <> 0) THEN BEGIN`
- codeunit/Codeunit22.txt:513 [branch] `IF ("Output Quantity" < 0) AND NOT Adjustment THEN BEGIN`
- codeunit/Codeunit22.txt:514 [data_or_transaction] `TESTFIELD("Applies-to Entry");`
- codeunit/Codeunit22.txt:516 [data_or_transaction] `TESTFIELD("Lot No.",ItemLedgerEntry."Lot No.");`
- codeunit/Codeunit22.txt:517 [data_or_transaction] `TESTFIELD("Serial No.",ItemLedgerEntry."Serial No.");`
- codeunit/Codeunit22.txt:520 [data_or_transaction] `MfgItem.TESTFIELD("Gen. Prod. Posting Group");`
- codeunit/Codeunit22.txt:521 [branch] `IF MfgSKU.GET(ProdOrderLine."Location Code",ProdOrderLine."Item No.",ProdOrderLine."Variant Code") THEN`
- codeunit/Codeunit22.txt:523 [branch] `ELSE`
- codeunit/Codeunit22.txt:529 [branch] `IF "Output Quantity (Base)" * ProdOrderLine."Remaining Qty. (Base)" <= 0 THEN`
- codeunit/Codeunit22.txt:531 [branch] `ELSE`
- codeunit/Codeunit22.txt:532 [branch] `IF NOT CalledFromInvtPutawayPick THEN`
- codeunit/Codeunit22.txt:537 [branch] `IF Location."Bin Mandatory" AND (NOT CalledFromInvtPutawayPick) THEN BEGIN`
- codeunit/Codeunit22.txt:543 [branch] `IF Subcontracting THEN BEGIN`
- codeunit/Codeunit22.txt:551 [branch] `IF Location."Bin Mandatory" AND (NOT CalledFromInvtPutawayPick) THEN`

### Codeunit 22 / PostItem
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:561 [branch] `IF "Item Shpt. Entry No." <> 0 THEN BEGIN`
- codeunit/Codeunit22.txt:566 [branch] `IF Item.GET("Item No.") THEN BEGIN`
- codeunit/Codeunit22.txt:567 [branch] `IF NOT CalledFromAdjustment THEN`
- codeunit/Codeunit22.txt:568 [data_or_transaction] `Item.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit22.txt:572 [branch] `IF ("Inventory Posting Group" = '') AND (Item.Type = Item.Type::Inventory) THEN BEGIN`
- codeunit/Codeunit22.txt:573 [data_or_transaction] `Item.TESTFIELD("Inventory Posting Group");`
- codeunit/Codeunit22.txt:583 [branch] `END ELSE`
- codeunit/Codeunit22.txt:586 [branch] `IF "Job Contract Entry No." <> 0 THEN`
- codeunit/Codeunit22.txt:589 [branch] `IF Item."Costing Method" = Item."Costing Method"::Standard THEN BEGIN`
- codeunit/Codeunit22.txt:607 [branch] `ELSE BEGIN`
- codeunit/Codeunit22.txt:611 [branch] `IF "Value Entry Type" = "Value Entry Type"::"Direct Cost" THEN`
- codeunit/Codeunit22.txt:613 [branch] `ELSE`
- codeunit/Codeunit22.txt:619 [branch] `IF (Quantity <> 0) OR ("Invoiced Quantity" <> 0) THEN`

### Codeunit 22 / InsertConsumpEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:631 [state_assignment] `Quantity := QtyBase;`
- codeunit/Codeunit22.txt:636 [branch] `IF ModifyProdOrderComp THEN BEGIN`
- codeunit/Codeunit22.txt:637 [branch] `IF NOT CalledFromInvtPutawayPick THEN`
- codeunit/Codeunit22.txt:642 [branch] `IF "Value Entry Type" <> "Value Entry Type"::Revaluation THEN BEGIN`
- codeunit/Codeunit22.txt:644 [branch] `IF Location."Bin Mandatory" AND (NOT CalledFromInvtPutawayPick) THEN BEGIN`
- codeunit/Codeunit22.txt:653 [branch] `IF PostWhseJnlLine THEN`

### Codeunit 22 / CalcCapQty
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:662 [branch] `IF "Unit Cost Calculation" = "Unit Cost Calculation"::Time THEN BEGIN`
- codeunit/Codeunit22.txt:663 [branch] `IF MfgSetup."Cost Incl. Setup" THEN`
- codeunit/Codeunit22.txt:665 [branch] `ELSE`
- codeunit/Codeunit22.txt:667 [branch] `END ELSE`

### Codeunit 22 / CalcDirAndIndirCostAmts
Source: codeunit/Codeunit22.txt

### Codeunit 22 / ApplyCapNeed
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:691 [data_or_transaction] `ProdOrderCapNeed.SETRANGE(Status,ProdOrderCapNeed.Status::Released);`
- codeunit/Codeunit22.txt:692 [data_or_transaction] `ProdOrderCapNeed.SETRANGE("Prod. Order No.","Order No.");`
- codeunit/Codeunit22.txt:693 [data_or_transaction] `ProdOrderCapNeed.SETRANGE("Requested Only",FALSE);`
- codeunit/Codeunit22.txt:694 [data_or_transaction] `ProdOrderCapNeed.SETRANGE("Routing No.","Routing No.");`
- codeunit/Codeunit22.txt:695 [data_or_transaction] `ProdOrderCapNeed.SETRANGE("Routing Reference No.","Routing Reference No.");`
- codeunit/Codeunit22.txt:696 [data_or_transaction] `ProdOrderCapNeed.SETRANGE("Operation No.","Operation No.");`
- codeunit/Codeunit22.txt:698 [branch] `IF Finished THEN`
- codeunit/Codeunit22.txt:699 [data_or_transaction] `ProdOrderCapNeed.MODIFYALL("Allocated Time",0)`
- codeunit/Codeunit22.txt:700 [branch] `ELSE BEGIN`
- codeunit/Codeunit22.txt:701 [branch] `IF PostedSetupTime <> 0 THEN BEGIN`
- codeunit/Codeunit22.txt:702 [data_or_transaction] `ProdOrderCapNeed.SETRANGE("Time Type",ProdOrderCapNeed."Time Type"::Setup);`
- codeunit/Codeunit22.txt:703 [branch] `IF ProdOrderCapNeed.FINDSET THEN`
- codeunit/Codeunit22.txt:704 [branch] `REPEAT`
- codeunit/Codeunit22.txt:705 [branch] `IF ProdOrderCapNeed."Allocated Time" > PostedSetupTime THEN`
- codeunit/Codeunit22.txt:707 [branch] `ELSE`
- codeunit/Codeunit22.txt:713 [branch] `UNTIL (ProdOrderCapNeed.NEXT = 0) OR (PostedSetupTime = 0);`
- codeunit/Codeunit22.txt:716 [branch] `IF PostedRunTime <> 0 THEN BEGIN`
- codeunit/Codeunit22.txt:717 [data_or_transaction] `ProdOrderCapNeed.SETRANGE("Time Type",ProdOrderCapNeed."Time Type"::Run);`
- codeunit/Codeunit22.txt:718 [branch] `IF ProdOrderCapNeed.FINDSET THEN`
- codeunit/Codeunit22.txt:719 [branch] `REPEAT`
- codeunit/Codeunit22.txt:720 [branch] `IF ProdOrderCapNeed."Allocated Time" > PostedRunTime THEN`
- codeunit/Codeunit22.txt:722 [branch] `ELSE`
- codeunit/Codeunit22.txt:728 [branch] `UNTIL (ProdOrderCapNeed.NEXT = 0) OR (PostedRunTime = 0);`

### Codeunit 22 / UpdateProdOrderLine
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:739 [branch] `IF ItemJnlLine."Output Quantity (Base)" > "Remaining Qty. (Base)" THEN`
- codeunit/Codeunit22.txt:743 [branch] `IF "Finished Qty. (Base)" < 0 THEN`
- codeunit/Codeunit22.txt:746 [branch] `IF "Remaining Qty. (Base)" < 0 THEN`
- codeunit/Codeunit22.txt:751 [branch] `IF ReTrack THEN BEGIN`

### Codeunit 22 / InsertCapLedgEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:762 [branch] `IF CapLedgEntryNo = 0 THEN BEGIN`
- codeunit/Codeunit22.txt:764 [branch] `IF CapLedgEntry.FINDLAST THEN`
- codeunit/Codeunit22.txt:781 [state_assignment] `CapLedgEntry.Quantity := Qty;`
- codeunit/Codeunit22.txt:789 [branch] `IF "Unit Cost Calculation" = "Unit Cost Calculation"::Time THEN BEGIN`

### Codeunit 22 / InsertCapValueEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:837 [branch] `IF (InvdQty = 0) AND (AdjdCost = 0) THEN`
- codeunit/Codeunit22.txt:867 [branch] `IF Type = Type::Resource THEN`
- codeunit/Codeunit22.txt:868 [data_or_transaction] `TESTFIELD("Inventory Posting Group",'')`
- codeunit/Codeunit22.txt:869 [branch] `ELSE`
- codeunit/Codeunit22.txt:870 [data_or_transaction] `TESTFIELD("Inventory Posting Group");`
- codeunit/Codeunit22.txt:879 [branch] `IF ValueEntry."Expected Cost" OR ("Invoice No." = '') THEN`
- codeunit/Codeunit22.txt:881 [branch] `ELSE BEGIN`
- codeunit/Codeunit22.txt:903 [branch] `IF InvtPost.BufferInvtPosting(ValueEntry) THEN`
- codeunit/Codeunit22.txt:912 [branch] `IF Item."Item Tracking Code" <> '' THEN BEGIN`
- codeunit/Codeunit22.txt:921 [branch] `IF Subcontracting THEN`
- codeunit/Codeunit22.txt:923 [branch] `ELSE`

### Codeunit 22 / ItemQtyPosting
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:933 [branch] `IF Quantity <> "Invoiced Quantity" THEN`
- codeunit/Codeunit22.txt:934 [data_or_transaction] `TESTFIELD("Invoiced Quantity",0);`
- codeunit/Codeunit22.txt:935 [data_or_transaction] `TESTFIELD("Item Shpt. Entry No.",0);`
- codeunit/Codeunit22.txt:940 [branch] `IF Item.Type = Item.Type::Inventory THEN BEGIN`
- codeunit/Codeunit22.txt:943 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:948 [branch] `IF GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer THEN`
- codeunit/Codeunit22.txt:951 [branch] `IF GlobalItemLedgEntry.Quantity > 0 THEN`
- codeunit/Codeunit22.txt:952 [branch] `IF GlobalItemLedgEntry."Entry Type" <> GlobalItemLedgEntry."Entry Type"::Transfer THEN`
- codeunit/Codeunit22.txt:960 [branch] `IF ("Entry Type" = "Entry Type"::Transfer) AND AverageTransfer THEN`
- codeunit/Codeunit22.txt:963 [branch] `IF "Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"] THEN`
- codeunit/Codeunit22.txt:966 [branch] `IF (NOT "Phys. Inventory") OR (Quantity <> 0) THEN BEGIN`
- codeunit/Codeunit22.txt:968 [branch] `IF GlobalItemLedgEntry.Positive THEN`

### Codeunit 22 / ItemValuePosting
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:984 [branch] `IF (Quantity = 0) AND ("Invoiced Quantity" <> 0) THEN BEGIN`
- codeunit/Codeunit22.txt:989 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:990 [branch] `IF (GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer) THEN`
- codeunit/Codeunit22.txt:991 [branch] `IF Item."Costing Method" = Item."Costing Method"::Average THEN`
- codeunit/Codeunit22.txt:1001 [branch] `IF ("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment) THEN BEGIN`
- codeunit/Codeunit22.txt:1002 [branch] `IF GlobalItemLedgEntry.Positive THEN`
- codeunit/Codeunit22.txt:1018 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:1019 [branch] `IF IsBalanceExpectedCostFromRev(ItemJnlLine) THEN`

### Codeunit 22 / FlushOperation
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:1054 [branch] `IF ItemJnlLine."Operation No." = '' THEN`
- codeunit/Codeunit22.txt:1061 [branch] `IF TempSplitItemJnlLine.FINDSET THEN`
- codeunit/Codeunit22.txt:1062 [branch] `REPEAT`
- codeunit/Codeunit22.txt:1065 [branch] `UNTIL TempSplitItemJnlLine.NEXT = 0;`
- codeunit/Codeunit22.txt:1078 [branch] `IF ProdOrderRtngLine."Routing Link Code" <> '' THEN`
- codeunit/Codeunit22.txt:1081 [data_or_transaction] `SETRANGE("Flushing Method","Flushing Method"::Forward,"Flushing Method"::"Pick + Backward");`
- codeunit/Codeunit22.txt:1082 [data_or_transaction] `SETRANGE("Routing Link Code",ProdOrderRtngLine."Routing Link Code");`
- codeunit/Codeunit22.txt:1083 [data_or_transaction] `SETRANGE(Status,Status::Released);`
- codeunit/Codeunit22.txt:1084 [data_or_transaction] `SETRANGE("Prod. Order No.",OldItemJnlLine."Order No.");`
- codeunit/Codeunit22.txt:1085 [data_or_transaction] `SETRANGE("Prod. Order Line No.",OldItemJnlLine."Order Line No.");`
- codeunit/Codeunit22.txt:1086 [branch] `IF FINDSET THEN BEGIN`
- codeunit/Codeunit22.txt:1088 [branch] `REPEAT`
- codeunit/Codeunit22.txt:1093 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit22.txt:1101 [branch] `IF OldTempSplitItemJnlLine.FINDSET THEN`
- codeunit/Codeunit22.txt:1102 [branch] `REPEAT`
- codeunit/Codeunit22.txt:1105 [branch] `UNTIL OldTempSplitItemJnlLine.NEXT = 0;`

### Codeunit 22 / PostFlushedConsump
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:1122 [data_or_transaction] `CompItem.TESTFIELD("Rounding Precision");`
- codeunit/Codeunit22.txt:1129 [branch] `ELSE`
- codeunit/Codeunit22.txt:1133 [branch] `IF QtyToPost = 0 THEN`
- codeunit/Codeunit22.txt:1140 [data_or_transaction] `VALIDATE("Posting Date",PostingDate);`
- codeunit/Codeunit22.txt:1145 [data_or_transaction] `VALIDATE("Order Line No.",ProdOrderLine."Line No.");`
- codeunit/Codeunit22.txt:1146 [data_or_transaction] `VALIDATE("Item No.",ProdOrderComp."Item No.");`
- codeunit/Codeunit22.txt:1147 [data_or_transaction] `VALIDATE("Prod. Order Comp. Line No.",ProdOrderComp."Line No.");`
- codeunit/Codeunit22.txt:1148 [data_or_transaction] `VALIDATE("Unit of Measure Code",ProdOrderComp."Unit of Measure Code");`
- codeunit/Codeunit22.txt:1150 [data_or_transaction] `VALIDATE(Quantity,QtyToPost);`
- codeunit/Codeunit22.txt:1151 [data_or_transaction] `VALIDATE("Unit Cost",ProdOrderComp."Unit Cost");`
- codeunit/Codeunit22.txt:1162 [branch] `IF TempTrackingSpecification.FINDSET THEN`
- codeunit/Codeunit22.txt:1163 [branch] `REPEAT`
- codeunit/Codeunit22.txt:1166 [branch] `UNTIL TempTrackingSpecification.NEXT = 0;`
- codeunit/Codeunit22.txt:1170 [branch] `WHILE SplitJnlLine(ItemJnlLine,PostItemJnlLine2) DO BEGIN`
- codeunit/Codeunit22.txt:1171 [branch] `IF SNRequired AND ("Serial No." = '') THEN`
- codeunit/Codeunit22.txt:1172 [data_or_transaction] `ERROR(SerialNoRequiredErr,"Item No.");`
- codeunit/Codeunit22.txt:1173 [branch] `IF LotRequired AND ("Lot No." = '') THEN`
- codeunit/Codeunit22.txt:1174 [data_or_transaction] `ERROR(LotNoRequiredErr,"Item No.");`
- codeunit/Codeunit22.txt:1176 [branch] `IF NOT DimsAreTaken THEN BEGIN`
- codeunit/Codeunit22.txt:1182 [state_assignment] `Quantity := "Quantity (Base)";`
- codeunit/Codeunit22.txt:1197 [branch] `IF OldTempTrackingSpecification.FINDSET THEN`
- codeunit/Codeunit22.txt:1198 [branch] `REPEAT`
- codeunit/Codeunit22.txt:1201 [branch] `UNTIL OldTempTrackingSpecification.NEXT = 0;`

### Codeunit 22 / UpdateUnitCost
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:1211 [branch] `IF ("Valued Quantity" > 0) AND NOT ("Expected Cost" OR ItemJnlLine.Adjustment) THEN BEGIN`
- codeunit/Codeunit22.txt:1213 [branch] `IF NOT Item.FIND THEN`
- codeunit/Codeunit22.txt:1231 [branch] `IF "Drop Shipment" THEN BEGIN`
- codeunit/Codeunit22.txt:1232 [branch] `IF LastDirectCost <> 0 THEN BEGIN`
- codeunit/Codeunit22.txt:1238 [branch] `END ELSE BEGIN`

### Codeunit 22 / UnApply
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:1254 [branch] `IF NOT InventoryPeriod.IsValidDate(Application."Posting Date") THEN`
- codeunit/Codeunit22.txt:1261 [branch] `IF Application."Item Ledger Entry No." = Application."Inbound Item Entry No." THEN`
- codeunit/Codeunit22.txt:1262 [branch] `IF ItemLedgEntry1.Correction THEN`
- codeunit/Codeunit22.txt:1263 [data_or_transaction] `ERROR(Text025);`
- codeunit/Codeunit22.txt:1264 [branch] `IF Application."Item Ledger Entry No." = Application."Outbound Item Entry No." THEN`
- codeunit/Codeunit22.txt:1265 [branch] `IF ItemLedgEntry2.Correction THEN`
- codeunit/Codeunit22.txt:1266 [data_or_transaction] `ERROR(Text025);`
- codeunit/Codeunit22.txt:1268 [branch] `IF ItemLedgEntry1."Drop Shipment" AND ItemLedgEntry2."Drop Shipment" THEN`
- codeunit/Codeunit22.txt:1269 [data_or_transaction] `ERROR(Text024);`
- codeunit/Codeunit22.txt:1271 [branch] `IF ItemLedgEntry2."Entry Type" = ItemLedgEntry2."Entry Type"::Transfer THEN`
- codeunit/Codeunit22.txt:1272 [data_or_transaction] `ERROR(Text023);`
- codeunit/Codeunit22.txt:1274 [data_or_transaction] `Application.TESTFIELD("Transferred-from Entry No.",0);`
- codeunit/Codeunit22.txt:1280 [branch] `IF ItemLedgEntry1."Applies-to Entry" = ItemLedgEntry2."Entry No." THEN`
- codeunit/Codeunit22.txt:1283 [branch] `IF ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No." THEN`
- codeunit/Codeunit22.txt:1287 [branch] `IF NOT Application.CostApplication THEN BEGIN`
- codeunit/Codeunit22.txt:1295 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:1297 [branch] `IF ABS(ItemLedgEntry2."Shipped Qty. Not Returned") > ABS(ItemLedgEntry2.Quantity) THEN`
- codeunit/Codeunit22.txt:1302 [branch] `IF Application.Quantity > 0 THEN`
- codeunit/Codeunit22.txt:1303 [branch] `IF NOT ZeroApplication(Application."Item Ledger Entry No.") THEN`
- codeunit/Codeunit22.txt:1310 [branch] `IF Item."Costing Method" = Item."Costing Method"::Average THEN`
- codeunit/Codeunit22.txt:1311 [branch] `IF Application.Fixed THEN`
- codeunit/Codeunit22.txt:1316 [branch] `IF Application."Outbound Item Entry No." <> 0 THEN`
- codeunit/Codeunit22.txt:1321 [branch] `IF Valuationdate = 0D THEN`
- codeunit/Codeunit22.txt:1323 [branch] `ELSE`

### Codeunit 22 / ReApply
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:1342 [branch] `IF NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date") THEN`
- codeunit/Codeunit22.txt:1352 [branch] `IF ApplyWith <> 0 THEN BEGIN`
- codeunit/Codeunit22.txt:1354 [branch] `IF ItemLedgEntry2.Quantity > 0 THEN BEGIN`
- codeunit/Codeunit22.txt:1368 [branch] `IF (ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0) THEN`
- codeunit/Codeunit22.txt:1370 [branch] `IF CostApplication THEN`
- codeunit/Codeunit22.txt:1372 [branch] `ELSE BEGIN`
- codeunit/Codeunit22.txt:1374 [branch] `IF ApplyWith = ItemLedgEntry2."Entry No." THEN`
- codeunit/Codeunit22.txt:1376 [branch] `ELSE`
- codeunit/Codeunit22.txt:1388 [branch] `IF ItemApplnEntry.Fixed AND (ItemApplnEntry.CostReceiver <> 0) THEN`
- codeunit/Codeunit22.txt:1389 [branch] `IF Item.GET(ItemLedgEntry."Item No.") THEN`
- codeunit/Codeunit22.txt:1390 [branch] `IF Item."Costing Method" = Item."Costing Method"::Average THEN`
- codeunit/Codeunit22.txt:1392 [branch] `END ELSE BEGIN  // ApplyWith is 0`

### Codeunit 22 / CostApply
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:1411 [branch] `IF ItemLedgEntry.Quantity > 0 THEN BEGIN`
- codeunit/Codeunit22.txt:1415 [branch] `ELSE BEGIN`
- codeunit/Codeunit22.txt:1419 [branch] `IF NOT ItemApplnEntry.CheckIsCyclicalLoop(ApplyWithItemLedgEntry,GlobalItemLedgEntry) THEN BEGIN`

### Codeunit 22 / ZeroApplication
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:1441 [data_or_transaction] `Application.SETRANGE("Item Ledger Entry No.",EntryNo);`
- codeunit/Codeunit22.txt:1442 [data_or_transaction] `Application.SETRANGE("Inbound Item Entry No.",EntryNo);`
- codeunit/Codeunit22.txt:1443 [data_or_transaction] `Application.SETRANGE("Outbound Item Entry No.",0);`

### Codeunit 22 / ApplyItemLedgEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:1471 [branch] `REPEAT`
- codeunit/Codeunit22.txt:1472 [data_or_transaction] `ItemJnlLine.CALCFIELDS("Reserved Qty. (Base)");`
- codeunit/Codeunit22.txt:1473 [branch] `IF ItemJnlLine."Assemble to Order" THEN BEGIN`
- codeunit/Codeunit22.txt:1474 [data_or_transaction] `ItemJnlLine.TESTFIELD("Reserved Qty. (Base)");`
- codeunit/Codeunit22.txt:1475 [data_or_transaction] `ItemJnlLine.TESTFIELD("Applies-to Entry");`
- codeunit/Codeunit22.txt:1476 [branch] `END ELSE`
- codeunit/Codeunit22.txt:1477 [branch] `IF ItemJnlLine."Reserved Qty. (Base)" <> 0 THEN BEGIN`
- codeunit/Codeunit22.txt:1478 [branch] `IF ItemLedgEntry."Applies-to Entry" <> 0 THEN`
- codeunit/Codeunit22.txt:1483 [branch] `IF NOT CausedByTransfer AND NOT PostponeReservationHandling THEN BEGIN`
- codeunit/Codeunit22.txt:1484 [branch] `IF Item."Costing Method" = Item."Costing Method"::Specific THEN`
- codeunit/Codeunit22.txt:1485 [data_or_transaction] `ItemJnlLine.TESTFIELD("Serial No.");`
- codeunit/Codeunit22.txt:1487 [branch] `IF FirstReservation THEN BEGIN`
- codeunit/Codeunit22.txt:1493 [data_or_transaction] `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Reservation);`
- codeunit/Codeunit22.txt:1499 [branch] `IF NOT UseReservationApplication THEN BEGIN // No reservations exist`
- codeunit/Codeunit22.txt:1500 [data_or_transaction] `ReservEntry.SETRANGE(`
- codeunit/Codeunit22.txt:1503 [branch] `IF ReservEntry.FINDSET THEN`
- codeunit/Codeunit22.txt:1504 [branch] `REPEAT`
- codeunit/Codeunit22.txt:1506 [branch] `UNTIL ReservEntry.NEXT = 0;`
- codeunit/Codeunit22.txt:1510 [branch] `IF UseReservationApplication THEN BEGIN`
- codeunit/Codeunit22.txt:1512 [branch] `IF ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry" THEN`
- codeunit/Codeunit22.txt:1513 [branch] `IF ItemLedgEntry.Quantity < 0 THEN`
- codeunit/Codeunit22.txt:1514 [data_or_transaction] `ERROR(Text003,ReservEntry."Item No.");`
- codeunit/Codeunit22.txt:1516 [branch] `IF ItemLedgEntry.Quantity < 0 THEN`
- codeunit/Codeunit22.txt:1517 [branch] `IF OldItemLedgEntry."Remaining Quantity" < ReservEntry2."Quantity (Base)" THEN`
- codeunit/Codeunit22.txt:1518 [data_or_transaction] `ERROR(Text003,ReservEntry2."Item No.");`
- codeunit/Codeunit22.txt:1520 [data_or_transaction] `OldItemLedgEntry.TESTFIELD("Item No.",ItemJnlLine."Item No.");`
- codeunit/Codeunit22.txt:1521 [data_or_transaction] `OldItemLedgEntry.TESTFIELD("Variant Code",ItemJnlLine."Variant Code");`
- codeunit/Codeunit22.txt:1522 [data_or_transaction] `OldItemLedgEntry.TESTFIELD("Location Code",ItemJnlLine."Location Code");`
- codeunit/Codeunit22.txt:1524 [data_or_transaction] `OldItemLedgEntry.CALCFIELDS("Reserved Quantity");`
- codeunit/Codeunit22.txt:1525 [data_or_transaction] `ItemJnlLine.CALCFIELDS("Reserved Qty. (Base)");`
- codeunit/Codeunit22.txt:1528 [branch] `END ELSE`
- codeunit/Codeunit22.txt:1531 [branch] `IF StartApplication THEN BEGIN`
- codeunit/Codeunit22.txt:1532 [data_or_transaction] `ItemLedgEntry.CALCFIELDS("Reserved Quantity");`
- codeunit/Codeunit22.txt:1533 [branch] `IF ItemLedgEntry."Applies-to Entry" <> 0 THEN BEGIN`
- codeunit/Codeunit22.txt:1534 [branch] `IF FirstApplication THEN BEGIN`
- codeunit/Codeunit22.txt:1537 [data_or_transaction] `OldItemLedgEntry.TESTFIELD("Item No.",ItemLedgEntry."Item No.");`
- codeunit/Codeunit22.txt:1538 [data_or_transaction] `OldItemLedgEntry.TESTFIELD("Variant Code",ItemLedgEntry."Variant Code");`
- codeunit/Codeunit22.txt:1540 [data_or_transaction] `OldItemLedgEntry.TESTFIELD(Positive,NOT ItemLedgEntry.Positive);`
- codeunit/Codeunit22.txt:1541 [data_or_transaction] `OldItemLedgEntry.TESTFIELD("Location Code",ItemLedgEntry."Location Code");`
- codeunit/Codeunit22.txt:1542 [branch] `IF Location.GET(ItemLedgEntry."Location Code") THEN`
- codeunit/Codeunit22.txt:1543 [branch] `IF Location."Use As In-Transit" THEN BEGIN`
- codeunit/Codeunit22.txt:1544 [data_or_transaction] `OldItemLedgEntry.TESTFIELD("Order Type",OldItemLedgEntry."Order Type"::Transfer);`
- codeunit/Codeunit22.txt:1545 [data_or_transaction] `OldItemLedgEntry.TESTFIELD("Order No.",ItemLedgEntry."Order No.");`
- codeunit/Codeunit22.txt:1548 [branch] `IF ItemTrackingCode."SN Specific Tracking" OR ItemLedgEntry."Drop Shipment" THEN`
- codeunit/Codeunit22.txt:1549 [data_or_transaction] `OldItemLedgEntry.TESTFIELD("Serial No.",ItemLedgEntry."Serial No.");`
- codeunit/Codeunit22.txt:1550 [branch] `IF ItemTrackingCode."Lot Specific Tracking" OR ItemLedgEntry."Drop Shipment" THEN`
- codeunit/Codeunit22.txt:1551 [data_or_transaction] `OldItemLedgEntry.TESTFIELD("Lot No.",ItemLedgEntry."Lot No.");`
- codeunit/Codeunit22.txt:1560 [branch] `IF NOT MoveApplication(ItemLedgEntry,OldItemLedgEntry) THEN`
- codeunit/Codeunit22.txt:1563 [branch] `ELSE`
- codeunit/Codeunit22.txt:1564 [data_or_transaction] `OldItemLedgEntry.TESTFIELD(Open,TRUE);`
- codeunit/Codeunit22.txt:1567 [data_or_transaction] `OldItemLedgEntry.CALCFIELDS("Reserved Quantity");`
- codeunit/Codeunit22.txt:1570 [branch] `IF ABS(OldItemLedgEntry."Remaining Quantity") <= ABS(OldItemLedgEntry."Reserved Quantity") THEN`
- codeunit/Codeunit22.txt:1576 [branch] `IF NOT AllowProdApplication(OldItemLedgEntry,ItemLedgEntry) THEN`
- codeunit/Codeunit22.txt:1577 [data_or_transaction] `ERROR(`
- codeunit/Codeunit22.txt:1583 [branch] `END ELSE`
- codeunit/Codeunit22.txt:1585 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:1586 [branch] `IF FirstApplication THEN BEGIN`
- codeunit/Codeunit22.txt:1590 [data_or_transaction] `ItemLedgEntry2.SETRANGE("Item No.",ItemLedgEntry."Item No.");`
- codeunit/Codeunit22.txt:1591 [data_or_transaction] `ItemLedgEntry2.SETRANGE(Open,TRUE);`
- codeunit/Codeunit22.txt:1592 [data_or_transaction] `ItemLedgEntry2.SETRANGE("Variant Code",ItemLedgEntry."Variant Code");`
- codeunit/Codeunit22.txt:1593 [data_or_transaction] `ItemLedgEntry2.SETRANGE(Positive,NOT ItemLedgEntry.Positive);`
- codeunit/Codeunit22.txt:1594 [data_or_transaction] `ItemLedgEntry2.SETRANGE("Location Code",ItemLedgEntry."Location Code");`
- codeunit/Codeunit22.txt:1596 [branch] `IF ItemLedgEntry."Job Purchase" THEN BEGIN`
- codeunit/Codeunit22.txt:1597 [data_or_transaction] `ItemLedgEntry2.SETRANGE("Job No.",ItemLedgEntry."Job No.");`
- codeunit/Codeunit22.txt:1598 [data_or_transaction] `ItemLedgEntry2.SETRANGE("Job Task No.",ItemLedgEntry."Job Task No.");`
- codeunit/Codeunit22.txt:1599 [data_or_transaction] `ItemLedgEntry2.SETRANGE("Document Type",ItemLedgEntry."Document Type");`
- codeunit/Codeunit22.txt:1600 [data_or_transaction] `ItemLedgEntry2.SETRANGE("Document No.",ItemLedgEntry."Document No.");`
- codeunit/Codeunit22.txt:1603 [branch] `IF ItemTrackingCode."SN Specific Tracking" THEN`
- codeunit/Codeunit22.txt:1604 [data_or_transaction] `ItemLedgEntry2.SETRANGE("Serial No.",ItemLedgEntry."Serial No.");`
- codeunit/Codeunit22.txt:1605 [branch] `IF ItemTrackingCode."Lot Specific Tracking" THEN`
- codeunit/Codeunit22.txt:1606 [data_or_transaction] `ItemLedgEntry2.SETRANGE("Lot No.",ItemLedgEntry."Lot No.");`
- codeunit/Codeunit22.txt:1608 [branch] `IF Location.GET(ItemLedgEntry."Location Code") THEN`
- codeunit/Codeunit22.txt:1609 [branch] `IF Location."Use As In-Transit" THEN BEGIN`
- codeunit/Codeunit22.txt:1610 [data_or_transaction] `ItemLedgEntry2.SETRANGE("Order Type",ItemLedgEntry."Order Type"::Transfer);`
- codeunit/Codeunit22.txt:1611 [data_or_transaction] `ItemLedgEntry2.SETRANGE("Order No.",ItemLedgEntry."Order No.");`
- codeunit/Codeunit22.txt:1614 [branch] `IF Item."Costing Method" = Item."Costing Method"::LIFO THEN`
- codeunit/Codeunit22.txt:1616 [branch] `ELSE`
- codeunit/Codeunit22.txt:1618 [data_or_transaction, branch] `IF NOT ItemLedgEntry2.FIND(EntryFindMethod) THEN`
- codeunit/Codeunit22.txt:1620 [branch] `END ELSE`
- codeunit/Codeunit22.txt:1621 [branch] `CASE EntryFindMethod OF`
- codeunit/Codeunit22.txt:1623 [branch] `IF ItemLedgEntry2.NEXT = 0 THEN`
- codeunit/Codeunit22.txt:1626 [data_or_transaction, branch] `IF ItemLedgEntry2.NEXT(-1) = 0 THEN`
- codeunit/Codeunit22.txt:1632 [data_or_transaction] `OldItemLedgEntry.CALCFIELDS("Reserved Quantity");`
- codeunit/Codeunit22.txt:1638 [branch] `ELSE`
- codeunit/Codeunit22.txt:1641 [branch] `IF ItemLedgEntry."Entry Type" = ItemLedgEntry."Entry Type"::Transfer THEN`
- codeunit/Codeunit22.txt:1642 [branch] `IF (OldItemLedgEntry."Entry No." > ItemLedgEntry."Entry No.") AND NOT ItemLedgEntry.Positive THEN`
- codeunit/Codeunit22.txt:1647 [branch] `IF NOT AllowProdApplication(OldItemLedgEntry,ItemLedgEntry) THEN`
- codeunit/Codeunit22.txt:1649 [branch] `IF ItemJnlLine."Applies-from Entry" <> 0 THEN BEGIN`
- codeunit/Codeunit22.txt:1651 [branch] `IF ItemApplnEntry.CheckIsCyclicalLoop(AppliesFromItemLedgEntry,OldItemLedgEntry) THEN`
- codeunit/Codeunit22.txt:1656 [branch] `IF AppliedQty <> 0 THEN`
- codeunit/Codeunit22.txt:1657 [branch] `IF ItemLedgEntry.Positive THEN BEGIN`
- codeunit/Codeunit22.txt:1658 [branch] `IF ItemApplnEntry.CheckIsCyclicalLoop(ItemLedgEntry,OldItemLedgEntry) THEN`
- codeunit/Codeunit22.txt:1660 [branch] `END ELSE`
- codeunit/Codeunit22.txt:1661 [branch] `IF ItemApplnEntry.CheckIsCyclicalLoop(OldItemLedgEntry,ItemLedgEntry) THEN`
- codeunit/Codeunit22.txt:1664 [branch] `IF AppliedQty <> 0 THEN BEGIN`
- codeunit/Codeunit22.txt:1670 [data_or_transaction] `OldValueEntry.SETRANGE("Item Ledger Entry No.",OldItemLedgEntry."Entry No.");`
- codeunit/Codeunit22.txt:1671 [data_or_transaction, branch] `IF OldValueEntry.FIND('-') THEN`
- codeunit/Codeunit22.txt:1672 [branch] `REPEAT`
- codeunit/Codeunit22.txt:1673 [branch] `IF OldValueEntry."Valued By Average Cost" THEN BEGIN`
- codeunit/Codeunit22.txt:1677 [branch] `UNTIL OldValueEntry.NEXT = 0;`
- codeunit/Codeunit22.txt:1683 [branch] `IF ItemLedgEntry.Positive THEN BEGIN`
- codeunit/Codeunit22.txt:1684 [branch] `IF ItemLedgEntry."Posting Date" >= OldItemLedgEntry."Posting Date" THEN`
- codeunit/Codeunit22.txt:1688 [branch] `ELSE`
- codeunit/Codeunit22.txt:1693 [branch] `IF ItemApplnEntry."Cost Application" THEN`
- codeunit/Codeunit22.txt:1695 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:1699 [branch] `IF ItemLedgEntry."Posting Date" > OldItemLedgEntry."Expiration Date" THEN`
- codeunit/Codeunit22.txt:1709 [branch] `IF ItemApplnEntry."Cost Application" THEN`
- codeunit/Codeunit22.txt:1723 [branch] `IF ItemLedgEntry."Completely Invoiced" THEN`
- codeunit/Codeunit22.txt:1725 [branch] `IF AverageTransfer THEN`
- codeunit/Codeunit22.txt:1727 [branch] `ELSE`
- codeunit/Codeunit22.txt:1734 [data_or_transaction] `ItemLedgEntry.CALCFIELDS("Reserved Quantity");`
- codeunit/Codeunit22.txt:1735 [branch] `IF ItemLedgEntry."Remaining Quantity" + ItemLedgEntry."Reserved Quantity" = 0 THEN`
- codeunit/Codeunit22.txt:1738 [branch] `UNTIL FALSE;`

### Codeunit 22 / EnsureValueEntryLoaded
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:1744 [data_or_transaction] `ValueEntry.SETRANGE("Item Ledger Entry No.",ItemLedgEntry."Entry No.");`
- codeunit/Codeunit22.txt:1745 [data_or_transaction, branch] `IF ValueEntry.FIND('-') THEN;`

### Codeunit 22 / AllowProdApplication
Source: codeunit/Codeunit22.txt

### Codeunit 22 / InsertTransferEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:1767 [state_assignment] `NewItemLedgEntry.Quantity := -AppliedQty;`
- codeunit/Codeunit22.txt:1783 [branch] `IF Item."Item Tracking Code" <> '' THEN BEGIN`
- codeunit/Codeunit22.txt:1791 [branch] `IF AverageTransfer THEN BEGIN`
- codeunit/Codeunit22.txt:1796 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:1803 [branch] `IF NewItemLedgEntry.Quantity > 0 THEN`

### Codeunit 22 / InitItemLedgEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:1843 [branch] `IF ItemJnlLineOrigin."Applies-to Entry" <> 0 THEN BEGIN`
- codeunit/Codeunit22.txt:1845 [branch] `IF ("Lot No." <> '') AND ("Lot No." = Rec_ILE."Lot No.") THEN`
- codeunit/Codeunit22.txt:1853 [branch] `IF ("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '') THEN BEGIN`
- codeunit/Codeunit22.txt:1854 [branch] `IF NewLocation.Code <> "New Location Code" THEN`
- codeunit/Codeunit22.txt:1864 [branch] `IF ItemLedgEntry.Description = Item.Description THEN`
- codeunit/Codeunit22.txt:1893 [branch] `IF "Posted Transfer Receipt No." <> '' THEN BEGIN`
- codeunit/Codeunit22.txt:1906 [state_assignment] `ItemLedgEntry.Quantity := -Quantity;`
- codeunit/Codeunit22.txt:1908 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:1909 [state_assignment] `ItemLedgEntry.Quantity := Quantity;`
- codeunit/Codeunit22.txt:1912 [branch] `IF (ItemLedgEntry.Quantity < 0) AND ("Entry Type" <> "Entry Type"::Transfer) THEN`

### Codeunit 22 / InsertItemLedgEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:1920 [branch] `IF ItemLedgEntry.Open THEN BEGIN`
- codeunit/Codeunit22.txt:1928 [data_or_transaction] `ERROR(Text018,"Serial No.","Lot No.","Item No.","Variant Code");`
- codeunit/Codeunit22.txt:1930 [branch] `IF ItemTrackingCode."SN Specific Tracking" THEN BEGIN`
- codeunit/Codeunit22.txt:1931 [branch] `IF ItemLedgEntry.Quantity > 0 THEN`
- codeunit/Codeunit22.txt:1932 [branch] `IF "Entry Type" = "Entry Type"::Transfer THEN BEGIN`
- codeunit/Codeunit22.txt:1933 [branch] `IF ItemTrackingMgt.FindInInventory("Item No.","Variant Code","New Serial No.") THEN`
- codeunit/Codeunit22.txt:1934 [data_or_transaction] `ERROR(Text014,"New Serial No.");`
- codeunit/Codeunit22.txt:1935 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:1936 [branch] `IF ItemTrackingMgt.FindInInventory("Item No.","Variant Code","Serial No.") THEN`
- codeunit/Codeunit22.txt:1937 [data_or_transaction] `ERROR(Text014,"Serial No.");`
- codeunit/Codeunit22.txt:1940 [branch] `IF NOT (ItemLedgEntry.Quantity IN [-1,0,1]) THEN`
- codeunit/Codeunit22.txt:1941 [data_or_transaction] `ERROR(Text033);`
- codeunit/Codeunit22.txt:1944 [branch] `IF ("Document Type" <> "Document Type"::"Purchase Return Shipment") AND ("Job No." = '') THEN BEGIN`
- codeunit/Codeunit22.txt:1948 [data_or_transaction] `ERROR(Text012,ItemLedgEntry."Item No.");`
- codeunit/Codeunit22.txt:1952 [branch] `IF TransferItem THEN BEGIN`
- codeunit/Codeunit22.txt:1956 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:1972 [branch] `IF "Entry Type" = "Entry Type"::Consumption THEN`
- codeunit/Codeunit22.txt:1975 [branch] `IF "Job No." <> '' THEN BEGIN`

### Codeunit 22 / InsertItemReg
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:1991 [branch] `IF ItemReg."No." = 0 THEN BEGIN`
- codeunit/Codeunit22.txt:1993 [branch] `IF ItemReg.FINDLAST THEN`
- codeunit/Codeunit22.txt:1995 [branch] `ELSE`
- codeunit/Codeunit22.txt:2011 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:2016 [branch] `IF ItemLedgEntryNo > ItemReg."To Entry No." THEN`
- codeunit/Codeunit22.txt:2023 [branch] `IF PhysInvtEntryNo > ItemReg."To Phys. Inventory Entry No." THEN`
- codeunit/Codeunit22.txt:2030 [branch] `IF ValueEntryNo > ItemReg."To Value Entry No." THEN`
- codeunit/Codeunit22.txt:2036 [branch] `IF CapLedgEntryNo > ItemReg."To Capacity Entry No." THEN`

### Codeunit 22 / InsertPhysInventoryEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2049 [branch] `IF PhysInvtEntryNo = 0 THEN BEGIN`
- codeunit/Codeunit22.txt:2051 [branch] `IF PhysInvtLedgEntry.FINDLAST THEN`
- codeunit/Codeunit22.txt:2079 [branch] `IF PhysInvtLedgEntry.Description = Item.Description THEN`
- codeunit/Codeunit22.txt:2084 [state_assignment] `PhysInvtLedgEntry.Quantity := Quantity;`

### Codeunit 22 / PostInventoryToGL
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2104 [branch] `IF CalledFromAdjustment AND NOT PostToGL THEN`
- codeunit/Codeunit22.txt:2107 [branch] `IF InvtPost.BufferInvtPosting(ValueEntry) THEN`
- codeunit/Codeunit22.txt:2110 [branch] `IF "Expected Cost" THEN BEGIN`
- codeunit/Codeunit22.txt:2113 [branch] `IF InvtPost.BufferInvtPosting(ValueEntry) THEN`

### Codeunit 22 / SetValueEntry
Source: codeunit/Codeunit22.txt

### Codeunit 22 / InsertApplEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2134 [branch] `IF Item.Type = Item.Type::Service THEN`
- codeunit/Codeunit22.txt:2137 [branch] `IF ItemApplnEntryNo = 0 THEN BEGIN`
- codeunit/Codeunit22.txt:2140 [branch] `IF ItemApplnEntry.FINDLAST THEN BEGIN`
- codeunit/Codeunit22.txt:2145 [branch] `IF ItemApplHistoryEntry.FINDLAST THEN`
- codeunit/Codeunit22.txt:2146 [branch] `IF ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo THEN`
- codeunit/Codeunit22.txt:2149 [branch] `ELSE`
- codeunit/Codeunit22.txt:2153 [branch] `IF Quantity < 0 THEN BEGIN`
- codeunit/Codeunit22.txt:2155 [data_or_transaction] `OldItemApplnEntry.SETRANGE("Inbound Item Entry No.",InboundItemEntry);`
- codeunit/Codeunit22.txt:2156 [data_or_transaction] `OldItemApplnEntry.SETRANGE("Item Ledger Entry No.",ItemLedgEntryNo);`
- codeunit/Codeunit22.txt:2157 [data_or_transaction] `OldItemApplnEntry.SETRANGE("Outbound Item Entry No.",OutboundItemEntry);`
- codeunit/Codeunit22.txt:2158 [branch] `IF OldItemApplnEntry.FINDFIRST THEN BEGIN`
- codeunit/Codeunit22.txt:2160 [state_assignment] `ItemApplnEntry.Quantity := ItemApplnEntry.Quantity + Quantity;`
- codeunit/Codeunit22.txt:2168 [branch] `IF NOT ItemApplnEntryExists THEN BEGIN`
- codeunit/Codeunit22.txt:2176 [state_assignment] `ItemApplnEntry.Quantity := Quantity;`
- codeunit/Codeunit22.txt:2180 [branch] `IF AverageTransfer THEN BEGIN`
- codeunit/Codeunit22.txt:2181 [branch] `IF (Quantity > 0) OR (ItemJnlLine."Document Type" = ItemJnlLine."Document Type"::"Transfer Receipt") THEN`
- codeunit/Codeunit22.txt:2183 [branch] `END ELSE`
- codeunit/Codeunit22.txt:2184 [branch] `CASE TRUE OF`
- codeunit/Codeunit22.txt:2194 [branch] `ELSE`

### Codeunit 22 / UpdateItemApplnEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2212 [data_or_transaction] `SETRANGE("Item Ledger Entry No.",ItemLedgEntryNo);`
- codeunit/Codeunit22.txt:2213 [data_or_transaction] `SETRANGE("Output Completely Invd. Date",0D);`
- codeunit/Codeunit22.txt:2214 [branch] `IF NOT ISEMPTY THEN`
- codeunit/Codeunit22.txt:2215 [data_or_transaction] `MODIFYALL("Output Completely Invd. Date",PostingDate);`

### Codeunit 22 / GetOutputComplInvcdDate
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2224 [branch] `IF Quantity > 0 THEN`
- codeunit/Codeunit22.txt:2226 [branch] `IF OutbndItemLedgEntry.GET("Outbound Item Entry No.") THEN`
- codeunit/Codeunit22.txt:2227 [branch] `IF OutbndItemLedgEntry."Completely Invoiced" THEN`

### Codeunit 22 / InitValueEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2243 [branch] `IF "Value Entry Type" = "Value Entry Type"::Variance THEN`
- codeunit/Codeunit22.txt:2254 [branch] `IF "Partial Revaluation" THEN`
- codeunit/Codeunit22.txt:2270 [branch] `IF ValueEntry.Inventoriable AND ("Item Charge No." = '') THEN`
- codeunit/Codeunit22.txt:2274 [branch] `CASE TRUE OF`
- codeunit/Codeunit22.txt:2280 [branch] `IF "Posting Date" < DirCostValueEntry."Valuation Date" THEN`
- codeunit/Codeunit22.txt:2282 [branch] `ELSE`
- codeunit/Codeunit22.txt:2286 [branch] `ELSE`
- codeunit/Codeunit22.txt:2290 [branch] `IF Description = Item.Description THEN`
- codeunit/Codeunit22.txt:2292 [branch] `ELSE`
- codeunit/Codeunit22.txt:2297 [branch] `IF ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND ("Item Charge No." = '') THEN`
- codeunit/Codeunit22.txt:2299 [branch] `ELSE`
- codeunit/Codeunit22.txt:2316 [branch] `IF "Job No." <> '' THEN BEGIN`
- codeunit/Codeunit22.txt:2320 [branch] `IF "Invoiced Quantity" <> 0 THEN BEGIN`
- codeunit/Codeunit22.txt:2330 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:2336 [branch] `IF ValueEntry."Expected Cost" OR ("Invoice No." = '') THEN`
- codeunit/Codeunit22.txt:2338 [branch] `ELSE BEGIN`
- codeunit/Codeunit22.txt:2349 [branch] `IF Adjustment THEN BEGIN`
- codeunit/Codeunit22.txt:2355 [branch] `IF "Value Entry Type" <> "Value Entry Type"::Rounding THEN BEGIN`
- codeunit/Codeunit22.txt:2361 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:2363 [branch] `IF GLSetup."Additional Reporting Currency" <> '' THEN`
- codeunit/Codeunit22.txt:2372 [branch] `IF Item."Costing Method" = Item."Costing Method"::Standard THEN`
- codeunit/Codeunit22.txt:2385 [branch] `IF GLSetup."Additional Reporting Currency" <> '' THEN`
- codeunit/Codeunit22.txt:2389 [branch] `END ELSE`
- codeunit/Codeunit22.txt:2390 [branch] `IF NOT Adjustment THEN`
- codeunit/Codeunit22.txt:2392 [branch] `ELSE BEGIN`
- codeunit/Codeunit22.txt:2403 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:2408 [branch] `IF (ValueEntry."Entry Type" <> ValueEntry."Entry Type"::Revaluation) AND NOT Adjustment THEN`
- codeunit/Codeunit22.txt:2419 [branch] `IF ValueEntry."Item Ledger Entry Type" = ValueEntry."Item Ledger Entry Type"::Transfer THEN`
- codeunit/Codeunit22.txt:2421 [branch] `ELSE`
- codeunit/Codeunit22.txt:2424 [branch] `IF "Value Entry Type" <> "Value Entry Type"::Rounding THEN BEGIN`
- codeunit/Codeunit22.txt:2429 [branch] `IF NOT Adjustment THEN`
- codeunit/Codeunit22.txt:2442 [branch] `CASE TRUE OF`
- codeunit/Codeunit22.txt:2457 [branch] `IF NOT Adjustment AND ("Value Entry Type" = "Value Entry Type"::"Direct Cost") THEN`
- codeunit/Codeunit22.txt:2458 [branch] `CASE "Entry Type" OF`
- codeunit/Codeunit22.txt:2469 [branch] `IF NOT Adjustment THEN`
- codeunit/Codeunit22.txt:2470 [branch] `CASE "Entry Type" OF`
- codeunit/Codeunit22.txt:2480 [branch] `IF "Entry Type" = "Entry Type"::Sale THEN BEGIN`
- codeunit/Codeunit22.txt:2482 [branch] `IF Item.Type = Item.Type::Service THEN BEGIN`
- codeunit/Codeunit22.txt:2485 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:2489 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:2490 [branch] `IF "Entry Type" = "Entry Type"::Purchase THEN`

### Codeunit 22 / CalcOutboundCostAmt
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2503 [branch] `IF ItemJnlLine."Item Charge No." <> '' THEN BEGIN`
- codeunit/Codeunit22.txt:2505 [branch] `IF GLSetup."Additional Reporting Currency" <> '' THEN`
- codeunit/Codeunit22.txt:2507 [branch] `END ELSE BEGIN`

### Codeunit 22 / InsertValueEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2521 [branch] `IF TransferItem THEN BEGIN`
- codeunit/Codeunit22.txt:2525 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:2533 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:2541 [branch] `IF ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding THEN BEGIN`
- codeunit/Codeunit22.txt:2549 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:2550 [branch] `IF IsFirstValueEntry(ValueEntry."Item Ledger Entry No.") THEN`
- codeunit/Codeunit22.txt:2552 [branch] `ELSE`
- codeunit/Codeunit22.txt:2554 [branch] `IF ValueEntry."Cost per Unit" = 0 THEN BEGIN`
- codeunit/Codeunit22.txt:2559 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:2564 [branch] `IF "Source Currency Code" = GLSetup."Additional Reporting Currency" THEN`
- codeunit/Codeunit22.txt:2565 [branch] `IF ValueEntry."Expected Cost" THEN`
- codeunit/Codeunit22.txt:2568 [branch] `ELSE`
- codeunit/Codeunit22.txt:2569 [branch] `IF ValueEntry."Entry Type" = ValueEntry."Entry Type"::Revaluation THEN`
- codeunit/Codeunit22.txt:2573 [branch] `ELSE`
- codeunit/Codeunit22.txt:2577 [branch] `IF UpdateItemLedgEntry(ValueEntry,ItemLedgEntry) THEN`
- codeunit/Codeunit22.txt:2586 [branch] `IF ValueEntry."Invoiced Quantity" = 0 THEN BEGIN`
- codeunit/Codeunit22.txt:2587 [branch] `IF InvdValueEntry.GET(ValueEntry."Applies-to Entry") THEN`
- codeunit/Codeunit22.txt:2589 [branch] `ELSE`
- codeunit/Codeunit22.txt:2591 [branch] `END ELSE`
- codeunit/Codeunit22.txt:2605 [branch] `IF ValueEntry.Inventoriable THEN`
- codeunit/Codeunit22.txt:2616 [branch] `IF Item."Item Tracking Code" <> '' THEN BEGIN`

### Codeunit 22 / InsertOHValueEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2626 [branch] `IF Item."Inventory Value Zero" THEN`
- codeunit/Codeunit22.txt:2649 [branch] `IF GLSetup."Additional Reporting Currency" <> '' THEN`

### Codeunit 22 / InsertVarValueEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2658 [branch] `IF (NOT ValueEntry.Inventoriable) OR Item."Inventory Value Zero" THEN`
- codeunit/Codeunit22.txt:2660 [branch] `IF (VarianceAmount = 0) AND (VarianceAmountACY = 0) THEN`
- codeunit/Codeunit22.txt:2682 [branch] `IF GLSetup."Additional Reporting Currency" <> '' THEN BEGIN`
- codeunit/Codeunit22.txt:2687 [branch] `ELSE`

### Codeunit 22 / UpdateItemLedgEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2708 [branch] `IF ValueEntry.Inventoriable AND (NOT ItemJnlLine.Adjustment OR ("Entry Type" = "Entry Type"::"Assembly Output")) THEN`
- codeunit/Codeunit22.txt:2722 [branch] `IF ValueEntry."Invoiced Quantity" <> 0 THEN BEGIN`
- codeunit/Codeunit22.txt:2724 [branch] `IF ABS("Invoiced Quantity") > ABS(Quantity) THEN`
- codeunit/Codeunit22.txt:2725 [data_or_transaction] `ERROR(Text030,"Entry No.");`
- codeunit/Codeunit22.txt:2738 [branch] `IF "Last Invoice Date" < ValueEntry."Posting Date" THEN BEGIN`
- codeunit/Codeunit22.txt:2743 [branch] `IF ItemJnlLine."Applies-from Entry" <> 0 THEN`
- codeunit/Codeunit22.txt:2747 [branch] `IF (ValueEntry."Source Code" = SourceCodeSetup."Adjust Cost") AND NOT "Applied Entry to Adjust" THEN`

### Codeunit 22 / UpdateAvgCostAdjmtEntryPoint
Source: codeunit/Codeunit22.txt

### Codeunit 22 / UpdateOutboundItemLedgEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2781 [branch] `IF Quantity > 0 THEN`
- codeunit/Codeunit22.txt:2783 [branch] `IF GlobalItemLedgEntry.Quantity < 0 THEN`
- codeunit/Codeunit22.txt:2787 [branch] `IF "Shipped Qty. Not Returned" > 0 THEN`

### Codeunit 22 / InitTransValueEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2806 [branch] `IF AverageTransfer THEN BEGIN`
- codeunit/Codeunit22.txt:2815 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:2825 [branch] `IF GLSetup."Additional Reporting Currency" <> '' THEN`

### Codeunit 22 / ValuateAppliedAvgEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2847 [branch] `IF (ItemJnlLine.Quantity = 0) AND (ItemJnlLine."Invoiced Quantity" <> 0) THEN BEGIN`
- codeunit/Codeunit22.txt:2850 [branch] `END ELSE`
- codeunit/Codeunit22.txt:2853 [branch] `IF Item."Inventory Value Zero" THEN BEGIN`
- codeunit/Codeunit22.txt:2856 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:2857 [branch] `IF "Item Ledger Entry Type" = "Item Ledger Entry Type"::Transfer THEN BEGIN`
- codeunit/Codeunit22.txt:2858 [branch] `IF SKUExists AND (InvtSetup."Average Cost Calc. Type" <> InvtSetup."Average Cost Calc. Type"::Item) THEN`
- codeunit/Codeunit22.txt:2860 [branch] `ELSE`
- codeunit/Codeunit22.txt:2862 [branch] `END ELSE`
- codeunit/Codeunit22.txt:2865 [branch] `IF GLSetup."Additional Reporting Currency" <> '' THEN BEGIN`
- codeunit/Codeunit22.txt:2870 [branch] `ELSE`
- codeunit/Codeunit22.txt:2880 [branch] `IF "Expected Cost" THEN BEGIN`
- codeunit/Codeunit22.txt:2883 [branch] `END ELSE BEGIN`

### Codeunit 22 / CalcAdjustedCost
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2900 [data_or_transaction] `SETRANGE("Item Ledger Entry No.",PosItemLedgEntry."Entry No.");`
- codeunit/Codeunit22.txt:2902 [branch] `REPEAT`
- codeunit/Codeunit22.txt:2903 [branch] `IF "Partial Revaluation" THEN BEGIN`
- codeunit/Codeunit22.txt:2908 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:2913 [branch] `UNTIL NEXT = 0;`

### Codeunit 22 / GetMaxValuationDate
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2926 [data_or_transaction] `ValueEntry.SETRANGE("Item Ledger Entry No.",ItemLedgerEntry."Entry No.");`
- codeunit/Codeunit22.txt:2927 [data_or_transaction] `ValueEntry.SETRANGE("Entry Type",ValueEntry."Entry Type"::Revaluation);`
- codeunit/Codeunit22.txt:2928 [branch] `IF NOT ValueEntry.FINDLAST THEN BEGIN`
- codeunit/Codeunit22.txt:2929 [data_or_transaction] `ValueEntry.SETRANGE("Entry Type");`

### Codeunit 22 / GetValuationDate
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2941 [data_or_transaction] `OldValueEntry.SETRANGE("Item Ledger Entry No.","Entry No.");`
- codeunit/Codeunit22.txt:2942 [data_or_transaction] `OldValueEntry.SETRANGE("Entry Type",OldValueEntry."Entry Type"::Revaluation);`
- codeunit/Codeunit22.txt:2943 [branch] `IF NOT OldValueEntry.FINDLAST THEN BEGIN`
- codeunit/Codeunit22.txt:2944 [data_or_transaction] `OldValueEntry.SETRANGE("Entry Type");`
- codeunit/Codeunit22.txt:2947 [branch] `IF Positive THEN BEGIN`
- codeunit/Codeunit22.txt:2956 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:2963 [branch] `END ELSE`
- codeunit/Codeunit22.txt:2964 [branch] `IF OldValueEntry."Valuation Date" < ValueEntry."Valuation Date" THEN BEGIN`
- codeunit/Codeunit22.txt:2966 [data_or_transaction] `OldValueEntry.MODIFYALL("Valuation Date",ValueEntry."Valuation Date");`

### Codeunit 22 / UpdateLinkedValuationDate
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:2977 [branch] `IF FromInbound THEN BEGIN`
- codeunit/Codeunit22.txt:2979 [data_or_transaction] `SETRANGE("Inbound Item Entry No.",FromItemledgEntryNo);`
- codeunit/Codeunit22.txt:2980 [data_or_transaction] `SETFILTER("Outbound Item Entry No.",'<>%1',0);`
- codeunit/Codeunit22.txt:2981 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:2983 [data_or_transaction] `SETRANGE("Outbound Item Entry No.",FromItemledgEntryNo);`
- codeunit/Codeunit22.txt:2985 [data_or_transaction] `SETFILTER("Item Ledger Entry No.",'<>%1',FromItemledgEntryNo);`
- codeunit/Codeunit22.txt:2986 [branch] `IF FINDSET THEN`
- codeunit/Codeunit22.txt:2987 [branch] `REPEAT`
- codeunit/Codeunit22.txt:2988 [branch] `IF FromInbound OR ("Inbound Item Entry No." <> 0) THEN BEGIN`
- codeunit/Codeunit22.txt:2990 [branch] `IF DirCostValueEntry."Valuation Date" < FromValuationDate THEN BEGIN`
- codeunit/Codeunit22.txt:2995 [branch] `UNTIL NEXT = 0;`

### Codeunit 22 / UpdateLinkedValuationUnapply
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3005 [branch] `IF FromInbound THEN BEGIN`
- codeunit/Codeunit22.txt:3007 [data_or_transaction] `SETRANGE("Inbound Item Entry No.",FromItemLedgEntryNo);`
- codeunit/Codeunit22.txt:3008 [data_or_transaction] `SETFILTER("Outbound Item Entry No.",'<>%1',0);`
- codeunit/Codeunit22.txt:3009 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:3011 [data_or_transaction] `SETRANGE("Outbound Item Entry No.",FromItemLedgEntryNo);`
- codeunit/Codeunit22.txt:3013 [data_or_transaction] `SETFILTER("Item Ledger Entry No.",'<>%1',FromItemLedgEntryNo);`
- codeunit/Codeunit22.txt:3014 [data_or_transaction, branch] `IF FIND('-') THEN`
- codeunit/Codeunit22.txt:3015 [branch] `REPEAT`
- codeunit/Codeunit22.txt:3016 [branch] `IF FromInbound OR ("Inbound Item Entry No." <> 0) THEN BEGIN`
- codeunit/Codeunit22.txt:3018 [branch] `IF DirCostValueEntry."Valuation Date" < FromValuationDate THEN BEGIN`
- codeunit/Codeunit22.txt:3022 [branch] `ELSE BEGIN`
- codeunit/Codeunit22.txt:3025 [branch] `IF FromValuationDate < DirCostValueEntry."Valuation Date" THEN BEGIN`
- codeunit/Codeunit22.txt:3031 [branch] `UNTIL NEXT = 0;`

### Codeunit 22 / UpdateValuationDate
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3040 [data_or_transaction] `ToValueEntry2.SETRANGE("Item Ledger Entry No.",FromItemLedgEntryNo);`
- codeunit/Codeunit22.txt:3041 [data_or_transaction] `ToValueEntry2.FIND('-');`
- codeunit/Codeunit22.txt:3042 [branch] `IF FromInbound THEN BEGIN`
- codeunit/Codeunit22.txt:3043 [branch] `IF ToValueEntry2."Valuation Date" < FromValuationDate THEN`
- codeunit/Codeunit22.txt:3044 [data_or_transaction] `ToValueEntry2.MODIFYALL("Valuation Date",FromValuationDate);`
- codeunit/Codeunit22.txt:3045 [branch] `END ELSE`
- codeunit/Codeunit22.txt:3046 [branch] `REPEAT`
- codeunit/Codeunit22.txt:3047 [branch] `IF ToValueEntry2."Entry Type" = ToValueEntry2."Entry Type"::Revaluation THEN BEGIN`
- codeunit/Codeunit22.txt:3048 [branch] `IF ToValueEntry2."Valuation Date" < FromValuationDate THEN BEGIN`
- codeunit/Codeunit22.txt:3052 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:3056 [branch] `UNTIL ToValueEntry2.NEXT = 0;`

### Codeunit 22 / CreateItemJNLLinefromEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3064 [state_assignment] `Quantity := Signed(NewQuantity);`

### Codeunit 22 / GetAppliedFromValues
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3077 [data_or_transaction] `SETRANGE("Item Ledger Entry No.",ItemJnlLine."Applies-from Entry");`
- codeunit/Codeunit22.txt:3078 [data_or_transaction] `SETRANGE("Entry Type","Entry Type"::Revaluation);`
- codeunit/Codeunit22.txt:3079 [branch] `IF NOT FINDLAST THEN BEGIN`
- codeunit/Codeunit22.txt:3080 [data_or_transaction] `SETRANGE("Entry Type");`
- codeunit/Codeunit22.txt:3084 [branch] `IF "Valuation Date" > ValueEntry."Posting Date" THEN`
- codeunit/Codeunit22.txt:3086 [branch] `ELSE`

### Codeunit 22 / RoundAmtValueEntry
Source: codeunit/Codeunit22.txt

### Codeunit 22 / RetrieveCostPerUnit
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3117 [branch] `IF SKUExists THEN`

### Codeunit 22 / RetrieveCostPerUnitACY
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3136 [branch] `IF ("Value Entry Type" = "Value Entry Type"::Revaluation) AND ItemLedgerEntry.GET("Applies-to Entry") THEN`
- codeunit/Codeunit22.txt:3138 [branch] `ELSE`

### Codeunit 22 / CalcCostPerUnit
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3154 [branch] `IF IsACY THEN`
- codeunit/Codeunit22.txt:3156 [branch] `ELSE`
- codeunit/Codeunit22.txt:3159 [branch] `IF Quantity <> 0 THEN`

### Codeunit 22 / CalcPosShares
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3169 [branch] `IF Expected THEN BEGIN`
- codeunit/Codeunit22.txt:3175 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:3182 [branch] `IF CalcPurchVar THEN`
- codeunit/Codeunit22.txt:3184 [branch] `ELSE BEGIN`
- codeunit/Codeunit22.txt:3190 [branch] `IF GLSetup."Additional Reporting Currency" <> '' THEN BEGIN`

### Codeunit 22 / CalcPurchCorrShares
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3215 [data_or_transaction] `OldValueEntry.SETRANGE("Item Ledger Entry No.","Applies-to Entry");`
- codeunit/Codeunit22.txt:3216 [data_or_transaction] `OldValueEntry.SETRANGE("Entry Type",OldValueEntry."Entry Type"::"Indirect Cost");`
- codeunit/Codeunit22.txt:3217 [branch] `IF OldValueEntry.FINDSET THEN`
- codeunit/Codeunit22.txt:3218 [branch] `REPEAT`
- codeunit/Codeunit22.txt:3219 [branch] `IF NOT OldValueEntry."Partial Revaluation" THEN BEGIN`
- codeunit/Codeunit22.txt:3223 [branch] `UNTIL OldValueEntry.NEXT = 0;`
- codeunit/Codeunit22.txt:3224 [branch] `IF (CostAmt <> 0) OR (CostAmtACY <> 0) THEN BEGIN`
- codeunit/Codeunit22.txt:3232 [branch] `IF Item."Costing Method" = Item."Costing Method"::Standard THEN BEGIN`
- codeunit/Codeunit22.txt:3235 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:3239 [branch] `END ELSE`
- codeunit/Codeunit22.txt:3240 [branch] `IF Item."Costing Method" = Item."Costing Method"::Standard THEN BEGIN`
- codeunit/Codeunit22.txt:3241 [data_or_transaction] `OldValueEntry.SETRANGE("Entry Type",OldValueEntry."Entry Type"::Variance);`

### Codeunit 22 / GetLastDirectCostValEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3251 [branch] `IF ItemLedgEntryNo = DirCostValueEntry."Item Ledger Entry No." THEN`
- codeunit/Codeunit22.txt:3255 [data_or_transaction] `DirCostValueEntry.SETRANGE("Item Ledger Entry No.",ItemLedgEntryNo);`
- codeunit/Codeunit22.txt:3256 [data_or_transaction] `DirCostValueEntry.SETRANGE("Entry Type",DirCostValueEntry."Entry Type"::"Direct Cost");`
- codeunit/Codeunit22.txt:3257 [data_or_transaction] `DirCostValueEntry.SETFILTER("Item Charge No.",'%1','');`
- codeunit/Codeunit22.txt:3259 [data_or_transaction] `DirCostValueEntry.SETRANGE("Item Charge No.");`
- codeunit/Codeunit22.txt:3260 [branch] `IF NOT Found THEN`

### Codeunit 22 / IsFirstValueEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3269 [data_or_transaction] `ValueEntry.SETRANGE("Item Ledger Entry No.",ItemLedgEntryNo);`

### Codeunit 22 / CalcExpectedCost
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3284 [data_or_transaction] `SETRANGE("Item Ledger Entry No.",ItemLedgEntryNo);`
- codeunit/Codeunit22.txt:3285 [data_or_transaction] `SETFILTER("Entry Type",'<>%1',"Entry Type"::Revaluation);`
- codeunit/Codeunit22.txt:3286 [branch] `IF FINDSET AND "Expected Cost" THEN`
- codeunit/Codeunit22.txt:3287 [branch] `IF CalcReminder THEN BEGIN`
- codeunit/Codeunit22.txt:3293 [branch] `IF NOT CalledFromAdjustment THEN BEGIN`
- codeunit/Codeunit22.txt:3297 [branch] `END ELSE`
- codeunit/Codeunit22.txt:3303 [branch] `IF NOT CalledFromAdjustment THEN BEGIN`
- codeunit/Codeunit22.txt:3307 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:3308 [branch] `REPEAT`
- codeunit/Codeunit22.txt:3309 [branch] `IF "Expected Cost" AND NOT Adjustment THEN BEGIN`
- codeunit/Codeunit22.txt:3312 [branch] `IF NOT CalledFromAdjustment THEN BEGIN`
- codeunit/Codeunit22.txt:3317 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit22.txt:3322 [branch] `IF NOT CalledFromAdjustment THEN BEGIN`

### Codeunit 22 / CalcExpCostToBalance
Source: codeunit/Codeunit22.txt

### Codeunit 22 / MoveValEntryDimToValEntryDim
Source: codeunit/Codeunit22.txt

### Codeunit 22 / AutoTrack
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3348 [branch] `IF Item."Order Tracking Policy" = Item."Order Tracking Policy"::None THEN BEGIN`

### Codeunit 22 / SetPostponeReservationHandling
Source: codeunit/Codeunit22.txt

### Codeunit 22 / SetupSplitJnlLine
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3391 [branch] `IF Item.GET(ItemJnlLine2."Item No.") THEN BEGIN`
- codeunit/Codeunit22.txt:3392 [branch] `IF NOT CalledFromAdjustment THEN`
- codeunit/Codeunit22.txt:3393 [data_or_transaction] `Item.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit22.txt:3394 [branch] `END ELSE`
- codeunit/Codeunit22.txt:3404 [branch] `IF Item."Costing Method" = Item."Costing Method"::Specific THEN BEGIN`
- codeunit/Codeunit22.txt:3405 [data_or_transaction] `Item.TESTFIELD("Item Tracking Code");`
- codeunit/Codeunit22.txt:3406 [data_or_transaction] `ItemTrackingCode.TESTFIELD("SN Specific Tracking",TRUE);`
- codeunit/Codeunit22.txt:3415 [branch] `ELSE`
- codeunit/Codeunit22.txt:3422 [branch] `IF DisableItemTracking THEN BEGIN`
- codeunit/Codeunit22.txt:3423 [branch] `IF NOT TempTrackingSpecification.ISEMPTY THEN`
- codeunit/Codeunit22.txt:3424 [data_or_transaction] `ERROR(Text021,ItemJnlLine2.FIELDCAPTION("Operation No."),ItemJnlLine2."Operation No.");`
- codeunit/Codeunit22.txt:3425 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:3426 [branch] `IF TempTrackingSpecification.ISEMPTY THEN`
- codeunit/Codeunit22.txt:3427 [data_or_transaction] `ERROR(Text100);`
- codeunit/Codeunit22.txt:3428 [data_or_transaction] `ItemJnlLine2.TESTFIELD("Serial No.",'');`
- codeunit/Codeunit22.txt:3429 [data_or_transaction] `ItemJnlLine2.TESTFIELD("Lot No.",'');`
- codeunit/Codeunit22.txt:3430 [data_or_transaction] `ItemJnlLine2.TESTFIELD("New Serial No.",'');`
- codeunit/Codeunit22.txt:3431 [data_or_transaction] `ItemJnlLine2.TESTFIELD("New Lot No.",'');`
- codeunit/Codeunit22.txt:3433 [branch] `IF FORMAT(ItemTrackingCode."Warranty Date Formula") <> '' THEN`
- codeunit/Codeunit22.txt:3435 [branch] `IF FORMAT(Item."Expiration Calculation") <> '' THEN`
- codeunit/Codeunit22.txt:3438 [branch] `IF SignFactor * ItemJnlLine2.Quantity < 0 THEN // Demand`
- codeunit/Codeunit22.txt:3439 [branch] `IF ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking" THEN`
- codeunit/Codeunit22.txt:3447 [branch] `IF Invoice THEN`
- codeunit/Codeunit22.txt:3457 [branch] `REPEAT`
- codeunit/Codeunit22.txt:3458 [branch] `IF ItemTrackingCode."Man. Warranty Date Entry Reqd." THEN`
- codeunit/Codeunit22.txt:3459 [data_or_transaction] `TempTrackingSpecification.TESTFIELD("Warranty Date");`
- codeunit/Codeunit22.txt:3464 [branch] `IF TempTrackingSpecification."Warranty Date" = 0D THEN`
- codeunit/Codeunit22.txt:3471 [branch] `UNTIL TempTrackingSpecification.NEXT = 0;`
- codeunit/Codeunit22.txt:3473 [branch] `END ELSE BEGIN`

### Codeunit 22 / SplitJnlLine
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3497 [branch] `ELSE`
- codeunit/Codeunit22.txt:3500 [data_or_transaction] `TempTrackingSpecification.SETRANGE("Serial No.",ItemJnlLine2."Serial No.");`
- codeunit/Codeunit22.txt:3501 [data_or_transaction] `TempTrackingSpecification.SETRANGE("Lot No.",ItemJnlLine2."Lot No.");`
- codeunit/Codeunit22.txt:3502 [branch] `IF TempTrackingSpecification.FINDFIRST THEN BEGIN`
- codeunit/Codeunit22.txt:3505 [data_or_transaction] `ItemJnlLine2.TESTFIELD("Serial No.",TempTrackingSpecification."Serial No.");`
- codeunit/Codeunit22.txt:3506 [data_or_transaction] `ItemJnlLine2.TESTFIELD("Lot No.",TempTrackingSpecification."Lot No.");`
- codeunit/Codeunit22.txt:3519 [branch] `IF PostItemJnlLine THEN`
- codeunit/Codeunit22.txt:3522 [branch] `END ELSE`
- codeunit/Codeunit22.txt:3523 [branch] `IF (ItemJnlLine2."Item Charge No." = '') AND (ItemJnlLine2."Job No." = '') THEN`
- codeunit/Codeunit22.txt:3524 [branch] `IF NOT ItemJnlLine2.Correction THEN // Undo quantity posting.`
- codeunit/Codeunit22.txt:3525 [data_or_transaction] `ERROR(Text011);`
- codeunit/Codeunit22.txt:3528 [branch] `IF TempSplitItemJnlLine.FINDFIRST THEN BEGIN`
- codeunit/Codeunit22.txt:3535 [branch] `IF ItemJnlLine."Phys. Inventory" THEN`

### Codeunit 22 / CollectTrackingSpecification
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3546 [branch] `IF TempTrackingSpecification.FINDSET THEN`
- codeunit/Codeunit22.txt:3547 [branch] `REPEAT`
- codeunit/Codeunit22.txt:3550 [branch] `UNTIL TempTrackingSpecification.NEXT = 0`
- codeunit/Codeunit22.txt:3551 [branch] `ELSE`

### Codeunit 22 / CollectValueEntryRelation
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3564 [branch] `IF TempValueEntryRelation.FINDSET THEN`
- codeunit/Codeunit22.txt:3565 [branch] `REPEAT`
- codeunit/Codeunit22.txt:3569 [branch] `UNTIL TempValueEntryRelation.NEXT = 0`
- codeunit/Codeunit22.txt:3570 [branch] `ELSE`

### Codeunit 22 / CollectItemEntryRelation
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3583 [branch] `IF TempItemEntryRelation.FINDSET THEN`
- codeunit/Codeunit22.txt:3584 [branch] `REPEAT`
- codeunit/Codeunit22.txt:3587 [branch] `UNTIL TempItemEntryRelation.NEXT = 0`
- codeunit/Codeunit22.txt:3588 [branch] `ELSE`

### Codeunit 22 / CheckExpirationDate
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3612 [branch] `IF NOT (EntriesExist OR ExpirationDateChecked) THEN BEGIN`
- codeunit/Codeunit22.txt:3616 [branch] `IF ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer THEN`
- codeunit/Codeunit22.txt:3617 [branch] `IF TempTrackingSpecification."Expiration Date" = 0D THEN`
- codeunit/Codeunit22.txt:3621 [branch] `IF SignFactor * ItemJnlLine2.Quantity > 0 THEN BEGIN        // Only expiration dates on supply.`
- codeunit/Codeunit22.txt:3622 [branch] `IF NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) THEN`
- codeunit/Codeunit22.txt:3623 [branch] `IF ItemTrackingCode."Man. Expir. Date Entry Reqd." THEN`
- codeunit/Codeunit22.txt:3624 [branch] `IF NOT TempTrackingSpecification.Correction THEN`
- codeunit/Codeunit22.txt:3625 [data_or_transaction] `TempTrackingSpecification.TESTFIELD("Expiration Date");`
- codeunit/Codeunit22.txt:3627 [branch] `IF CalcExpirationDate <> 0D THEN`
- codeunit/Codeunit22.txt:3628 [branch] `IF ExistingExpirationDate <> 0D THEN`
- codeunit/Codeunit22.txt:3631 [branch] `IF ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer THEN`
- codeunit/Codeunit22.txt:3632 [branch] `IF TempTrackingSpecification."New Expiration Date" = 0D THEN`
- codeunit/Codeunit22.txt:3635 [branch] `IF TempTrackingSpecification."Expiration Date" = 0D THEN`
- codeunit/Codeunit22.txt:3638 [branch] `IF EntriesExist THEN`
- codeunit/Codeunit22.txt:3639 [data_or_transaction] `TempTrackingSpecification.TESTFIELD("Expiration Date",ExistingExpirationDate);`
- codeunit/Codeunit22.txt:3640 [branch] `END ELSE BEGIN  // Demand`
- codeunit/Codeunit22.txt:3641 [branch] `IF ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer THEN BEGIN`
- codeunit/Codeunit22.txt:3653 [branch] `IF TempTrackingSpecification."New Expiration Date" = 0D THEN`
- codeunit/Codeunit22.txt:3660 [branch] `IF TempTrackingSpecification."New Serial No." <> '' THEN`
- codeunit/Codeunit22.txt:3662 [branch] `ELSE`
- codeunit/Codeunit22.txt:3667 [data_or_transaction] `TempTrackingSpecification.TESTFIELD("New Expiration Date",ExistingExpirationDate);`
- codeunit/Codeunit22.txt:3677 [branch] `IF ItemTrackingCode."Man. Expir. Date Entry Reqd." THEN`
- codeunit/Codeunit22.txt:3678 [data_or_transaction] `TempTrackingSpecification.TESTFIELD("New Expiration Date");`

### Codeunit 22 / GetGLSetup
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3683 [branch] `IF NOT GLSetupRead THEN BEGIN`
- codeunit/Codeunit22.txt:3685 [branch] `IF GLSetup."Additional Reporting Currency" <> '' THEN BEGIN`
- codeunit/Codeunit22.txt:3687 [data_or_transaction] `Currency.TESTFIELD("Unit-Amount Rounding Precision");`
- codeunit/Codeunit22.txt:3688 [data_or_transaction] `Currency.TESTFIELD("Amount Rounding Precision");`

### Codeunit 22 / GetMfgSetup
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3696 [branch] `IF NOT MfgSetupRead THEN`

### Codeunit 22 / GetInvtSetup
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3703 [branch] `IF NOT InvtSetupRead THEN BEGIN`

### Codeunit 22 / UndoQuantityPosting
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3724 [branch] `IF ItemJnlLine."Applies-to Entry" <> 0 THEN BEGIN`
- codeunit/Codeunit22.txt:3726 [branch] `IF NOT OldItemLedgEntry.Positive THEN`
- codeunit/Codeunit22.txt:3728 [branch] `END ELSE`
- codeunit/Codeunit22.txt:3731 [branch] `IF Item.GET(OldItemLedgEntry."Item No.") THEN BEGIN`
- codeunit/Codeunit22.txt:3732 [data_or_transaction] `Item.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit22.txt:3743 [data_or_transaction] `OldValueEntry.SETRANGE("Item Ledger Entry No.",OldItemLedgEntry."Entry No.");`
- codeunit/Codeunit22.txt:3747 [branch] `IF OldValueEntry2.FINDSET THEN`
- codeunit/Codeunit22.txt:3748 [branch] `REPEAT`
- codeunit/Codeunit22.txt:3749 [branch] `IF OldValueEntry."Entry No." <> OldValueEntry2."Entry No." THEN BEGIN`
- codeunit/Codeunit22.txt:3753 [branch] `UNTIL OldValueEntry2.NEXT = 0;`
- codeunit/Codeunit22.txt:3755 [branch] `IF OldItemLedgEntry."Invoiced Quantity" = 0 THEN BEGIN`
- codeunit/Codeunit22.txt:3765 [branch] `END ELSE`
- codeunit/Codeunit22.txt:3773 [branch] `IF GlobalItemLedgEntry.Quantity > 0 THEN`
- codeunit/Codeunit22.txt:3777 [branch] `IF NOT ItemJnlLine.IsATOCorrection THEN BEGIN`
- codeunit/Codeunit22.txt:3785 [branch] `IF NewItemLedgEntry.Positive THEN BEGIN`

### Codeunit 22 / InitCorrItemLedgEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3798 [branch] `IF ItemLedgEntryNo = 0 THEN`
- codeunit/Codeunit22.txt:3805 [state_assignment] `NewItemLedgEntry.Quantity := -OldItemLedgEntry.Quantity;`
- codeunit/Codeunit22.txt:3807 [branch] `IF NewItemLedgEntry.Quantity > 0 THEN`
- codeunit/Codeunit22.txt:3809 [branch] `ELSE`
- codeunit/Codeunit22.txt:3818 [branch] `IF OldItemLedgEntry.Positive THEN`
- codeunit/Codeunit22.txt:3820 [branch] `ELSE`
- codeunit/Codeunit22.txt:3824 [branch] `IF NewItemLedgEntry."Item Tracking" <> NewItemLedgEntry."Item Tracking"::None THEN`

### Codeunit 22 / UpdateOldItemLedgEntry
Source: codeunit/Codeunit22.txt

### Codeunit 22 / InsertCorrValueEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3855 [branch] `IF NOT NewValueEntry."Expected Cost" THEN BEGIN`
- codeunit/Codeunit22.txt:3858 [branch] `IF QtyToShip = 0 THEN BEGIN`
- codeunit/Codeunit22.txt:3861 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:3867 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:3884 [branch] `IF NewValueEntry.Inventoriable THEN`

### Codeunit 22 / UpdateOrigAppliedFromEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3903 [data_or_transaction] `ItemApplEntry.SETRANGE("Outbound Item Entry No.",OldItemLedgEntryNo);`
- codeunit/Codeunit22.txt:3904 [data_or_transaction] `ItemApplEntry.SETFILTER("Item Ledger Entry No.",'<>%1',OldItemLedgEntryNo);`
- codeunit/Codeunit22.txt:3905 [branch] `IF ItemApplEntry.FINDSET THEN`
- codeunit/Codeunit22.txt:3906 [branch] `REPEAT`
- codeunit/Codeunit22.txt:3913 [branch] `UNTIL ItemApplEntry.NEXT = 0;`

### Codeunit 22 / GetLocation
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3918 [branch] `IF LocationCode = '' THEN`
- codeunit/Codeunit22.txt:3920 [branch] `ELSE`
- codeunit/Codeunit22.txt:3921 [branch] `IF Location.Code <> LocationCode THEN`

### Codeunit 22 / CheckItemTracking
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3927 [branch] `IF SNRequired AND (ItemJnlLine."Serial No." = '') THEN`
- codeunit/Codeunit22.txt:3928 [data_or_transaction] `ERROR(SerialNoRequiredErr,ItemJnlLine."Item No.");`
- codeunit/Codeunit22.txt:3929 [branch] `IF LotRequired AND (ItemJnlLine."Lot No." = '') THEN`
- codeunit/Codeunit22.txt:3930 [data_or_transaction] `ERROR(LotNoRequiredErr,ItemJnlLine."Item No.");`
- codeunit/Codeunit22.txt:3931 [branch] `IF ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::Transfer THEN BEGIN`
- codeunit/Codeunit22.txt:3932 [branch] `IF SNRequired THEN`
- codeunit/Codeunit22.txt:3933 [data_or_transaction] `ItemJnlLine.TESTFIELD("New Serial No.");`
- codeunit/Codeunit22.txt:3934 [branch] `IF LotRequired THEN`
- codeunit/Codeunit22.txt:3935 [data_or_transaction] `ItemJnlLine.TESTFIELD("New Lot No.");`

### Codeunit 22 / CheckItemTrackingInfo
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3944 [branch] `IF SNInfoRequired THEN BEGIN`
- codeunit/Codeunit22.txt:3947 [data_or_transaction] `SerialNoInfo.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit22.txt:3948 [branch] `IF TrackingSpecification."New Serial No." <> '' THEN BEGIN`
- codeunit/Codeunit22.txt:3951 [data_or_transaction] `SerialNoInfo.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit22.txt:3953 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:3957 [data_or_transaction] `SerialNoInfo.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit22.txt:3958 [branch] `IF TrackingSpecification."New Serial No." <> '' THEN BEGIN`
- codeunit/Codeunit22.txt:3962 [data_or_transaction] `SerialNoInfo.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit22.txt:3966 [branch] `IF LotInfoRequired THEN BEGIN`
- codeunit/Codeunit22.txt:3969 [data_or_transaction] `LotNoInfo.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit22.txt:3970 [branch] `IF TrackingSpecification."New Lot No." <> '' THEN BEGIN`
- codeunit/Codeunit22.txt:3973 [data_or_transaction] `LotNoInfo.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit22.txt:3975 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:3979 [data_or_transaction] `LotNoInfo.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit22.txt:3980 [branch] `IF TrackingSpecification."New Lot No." <> '' THEN BEGIN`
- codeunit/Codeunit22.txt:3984 [data_or_transaction] `LotNoInfo.TESTFIELD(Blocked,FALSE);`

### Codeunit 22 / InsertTempTrkgSpecification
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:3993 [branch] `IF NOT TempTrackingSpecification.INSERT THEN BEGIN`

### Codeunit 22 / IsNotInternalWhseMovement
Source: codeunit/Codeunit22.txt

### Codeunit 22 / SetCalledFromInvtPutawayPick
Source: codeunit/Codeunit22.txt

### Codeunit 22 / SetCalledFromAdjustment
Source: codeunit/Codeunit22.txt

### Codeunit 22 / NextOperationExist
Source: codeunit/Codeunit22.txt

### Codeunit 22 / GetPostItemJnlLine
Source: codeunit/Codeunit22.txt

### Codeunit 22 / UpdateAdjmtProp
Source: codeunit/Codeunit22.txt

### Codeunit 22 / SetAdjmtProp
Source: codeunit/Codeunit22.txt

### Codeunit 22 / SetItemAdjmtProp
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4058 [branch] `IF ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" " THEN`
- codeunit/Codeunit22.txt:4060 [branch] `IF Adjustment THEN`
- codeunit/Codeunit22.txt:4067 [branch] `IF GET(ItemNo) AND ("Allow Online Adjustment" OR "Cost is Adjusted") AND (Type = Type::Inventory) THEN BEGIN`
- codeunit/Codeunit22.txt:4069 [branch] `IF "Cost is Adjusted" THEN BEGIN`
- codeunit/Codeunit22.txt:4073 [branch] `IF "Allow Online Adjustment" THEN BEGIN`
- codeunit/Codeunit22.txt:4074 [branch] `IF "Costing Method" = "Costing Method"::Average THEN`
- codeunit/Codeunit22.txt:4076 [branch] `ELSE`
- codeunit/Codeunit22.txt:4080 [branch] `IF ModifyItem THEN`

### Codeunit 22 / SetOrderAdjmtProp
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4104 [branch] `IF GET(OrderType,OrderNo,OrderLineNo) THEN BEGIN`
- codeunit/Codeunit22.txt:4105 [branch] `IF "Allow Online Adjustment" OR "Cost is Adjusted" THEN BEGIN`
- codeunit/Codeunit22.txt:4107 [branch] `IF "Cost is Adjusted" THEN BEGIN`
- codeunit/Codeunit22.txt:4111 [branch] `IF "Allow Online Adjustment" THEN BEGIN`
- codeunit/Codeunit22.txt:4115 [branch] `IF ModifyOrderAdjmt THEN`
- codeunit/Codeunit22.txt:4118 [branch] `END ELSE`
- codeunit/Codeunit22.txt:4119 [branch] `CASE OrderType OF`
- codeunit/Codeunit22.txt:4128 [branch] `IF OrderLineNo = 0 THEN BEGIN`

### Codeunit 22 / AllowAdjmtOnPosting
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4142 [branch] `CASE "Automatic Cost Adjustment" OF`
- codeunit/Codeunit22.txt:4155 [branch] `ELSE`

### Codeunit 22 / InsertBalanceExpCostRevEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4167 [branch] `IF GlobalItemLedgEntry.Quantity - (GlobalItemLedgEntry."Invoiced Quantity" - ValueEntry."Invoiced Quantity") = 0 THEN`
- codeunit/Codeunit22.txt:4171 [data_or_transaction] `SETRANGE("Item Ledger Entry No.",ValueEntry."Item Ledger Entry No.");`
- codeunit/Codeunit22.txt:4172 [data_or_transaction] `SETRANGE("Entry Type","Entry Type"::Revaluation);`
- codeunit/Codeunit22.txt:4173 [data_or_transaction] `SETRANGE("Applies-to Entry",0);`
- codeunit/Codeunit22.txt:4174 [branch] `IF FINDSET THEN`
- codeunit/Codeunit22.txt:4175 [branch] `REPEAT`
- codeunit/Codeunit22.txt:4177 [branch] `IF (RevExpCostToBalance <> 0) OR (RevExpCostToBalanceACY <> 0) THEN BEGIN`
- codeunit/Codeunit22.txt:4205 [branch] `UNTIL NEXT = 0;`

### Codeunit 22 / IsBalanceExpectedCostFromRev
Source: codeunit/Codeunit22.txt

### Codeunit 22 / CalcRevExpCostToBalance
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4227 [data_or_transaction] `SETRANGE("Item Ledger Entry No.",ValueEntry."Item Ledger Entry No.");`
- codeunit/Codeunit22.txt:4228 [branch] `IF GlobalItemLedgEntry.Quantity <> GlobalItemLedgEntry."Invoiced Quantity" THEN BEGIN`
- codeunit/Codeunit22.txt:4229 [data_or_transaction] `SETRANGE("Entry Type","Entry Type"::"Direct Cost");`
- codeunit/Codeunit22.txt:4230 [data_or_transaction] `SETFILTER("Entry No.",'<%1',ValueEntry."Entry No.");`
- codeunit/Codeunit22.txt:4231 [data_or_transaction] `SETRANGE("Item Charge No.",'');`
- codeunit/Codeunit22.txt:4232 [branch] `IF FINDSET THEN`
- codeunit/Codeunit22.txt:4233 [branch] `REPEAT`
- codeunit/Codeunit22.txt:4235 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit22.txt:4239 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:4240 [data_or_transaction] `SETRANGE("Entry Type","Entry Type"::Revaluation);`
- codeunit/Codeunit22.txt:4241 [data_or_transaction] `SETRANGE("Applies-to Entry",ValueEntry."Entry No.");`
- codeunit/Codeunit22.txt:4242 [branch] `IF FINDSET THEN`
- codeunit/Codeunit22.txt:4243 [branch] `REPEAT`
- codeunit/Codeunit22.txt:4246 [branch] `UNTIL NEXT = 0;`

### Codeunit 22 / IsInterimRevaluation
Source: codeunit/Codeunit22.txt

### Codeunit 22 / InsertPostValueEntryToGL
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4261 [branch] `IF IsPostToGL(ValueEntry) THEN BEGIN`

### Codeunit 22 / IsPostToGL
Source: codeunit/Codeunit22.txt

### Codeunit 22 / MoveApplication
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4287 [data_or_transaction] `OldItemLedgEntry.TESTFIELD(Positive,TRUE);`
- codeunit/Codeunit22.txt:4295 [data_or_transaction] `Application.SETRANGE("Inbound Item Entry No.","Applies-to Entry");`
- codeunit/Codeunit22.txt:4296 [data_or_transaction] `Application.SETFILTER("Outbound Item Entry No.",'<>0');`
- codeunit/Codeunit22.txt:4298 [branch] `IF Application.FINDSET THEN BEGIN`
- codeunit/Codeunit22.txt:4299 [branch] `REPEAT`
- codeunit/Codeunit22.txt:4300 [branch] `IF NOT Application.Fixed THEN BEGIN`
- codeunit/Codeunit22.txt:4303 [data_or_transaction] `OldItemLedgEntry.CALCFIELDS("Reserved Quantity");`
- codeunit/Codeunit22.txt:4307 [branch] `END ELSE`
- codeunit/Codeunit22.txt:4309 [branch] `UNTIL (Application.NEXT = 0) OR Enough;`
- codeunit/Codeunit22.txt:4310 [branch] `END ELSE`
- codeunit/Codeunit22.txt:4312 [branch] `IF NOT Enough AND FixedApplication THEN`
- codeunit/Codeunit22.txt:4313 [data_or_transaction] `ERROR(Text027);`

### Codeunit 22 / CheckApplication
Source: codeunit/Codeunit22.txt

### Codeunit 22 / CheckApplFromInProduction
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4332 [branch] `IF AppliesFRomEntryNo = 0 THEN`
- codeunit/Codeunit22.txt:4336 [branch] `IF ("Order Type" = "Order Type"::Production) AND ("Order No." <> '') THEN BEGIN`
- codeunit/Codeunit22.txt:4338 [branch] `IF NOT AllowProdApplication(OldItemLedgerEntry,GlobalItemLedgEntry) THEN`
- codeunit/Codeunit22.txt:4339 [data_or_transaction] `ERROR(`
- codeunit/Codeunit22.txt:4346 [branch] `IF ItemApplnEntry.CheckIsCyclicalLoop(GlobalItemLedgerEntry,OldItemLedgerEntry) THEN`
- codeunit/Codeunit22.txt:4347 [data_or_transaction] `ERROR(`

### Codeunit 22 / RedoApplications
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4364 [data_or_transaction, branch] `IF TouchedItemLedgerEntries.FIND('-') THEN BEGIN`
- codeunit/Codeunit22.txt:4370 [branch] `REPEAT`
- codeunit/Codeunit22.txt:4374 [branch] `IF TouchedItemLedgEntry."Remaining Quantity" <> 0 THEN BEGIN`
- codeunit/Codeunit22.txt:4378 [branch] `UNTIL TouchedItemLedgerEntries.NEXT = 0;`
- codeunit/Codeunit22.txt:4379 [branch] `IF AnyTouchedEntries THEN`

### Codeunit 22 / UpdateValuedByAverageCost
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4390 [branch] `IF CostItemLedgEntryNo = 0 THEN`
- codeunit/Codeunit22.txt:4394 [data_or_transaction] `ValueEntry.SETRANGE("Item Ledger Entry No.",CostItemLedgEntryNo);`
- codeunit/Codeunit22.txt:4395 [data_or_transaction] `ValueEntry.SETRANGE("Valued By Average Cost",NOT ValuedByAverage);`
- codeunit/Codeunit22.txt:4396 [data_or_transaction] `ValueEntry.MODIFYALL("Valued By Average Cost",ValuedByAverage);`

### Codeunit 22 / CostAdjust
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4411 [branch] `IF Opendate <> 0D THEN`

### Codeunit 22 / TouchEntry
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4424 [branch] `IF NOT TouchedItemLedgerEntries.INSERT THEN ;`

### Codeunit 22 / TouchItemEntryCost
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4438 [branch] `IF NOT IsAdjustment THEN BEGIN`

### Codeunit 22 / AnyTouchedEntries
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4446 [data_or_transaction] `EXIT(TouchedItemLedgerEntries.FIND('-'))`

### Codeunit 22 / GetMaxAppliedValuationdate
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4460 [branch] `IF FromInbound THEN BEGIN`
- codeunit/Codeunit22.txt:4462 [data_or_transaction] `SETRANGE("Inbound Item Entry No.",FromItemledgEntryNo);`
- codeunit/Codeunit22.txt:4463 [data_or_transaction] `SETFILTER("Outbound Item Entry No.",'<>%1',0);`
- codeunit/Codeunit22.txt:4464 [data_or_transaction] `SETFILTER(Quantity,'>%1',0);`
- codeunit/Codeunit22.txt:4465 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:4467 [data_or_transaction] `SETRANGE("Outbound Item Entry No.",FromItemledgEntryNo);`
- codeunit/Codeunit22.txt:4468 [data_or_transaction] `SETFILTER(Quantity,'<%1',0);`
- codeunit/Codeunit22.txt:4470 [branch] `IF FINDSET THEN BEGIN`
- codeunit/Codeunit22.txt:4472 [branch] `REPEAT`
- codeunit/Codeunit22.txt:4473 [branch] `IF FromInbound THEN`
- codeunit/Codeunit22.txt:4475 [branch] `ELSE`
- codeunit/Codeunit22.txt:4479 [branch] `UNTIL NEXT = 0`

### Codeunit 22 / Max
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4487 [branch] `IF Date1 > Date2 THEN`

### Codeunit 22 / SetValuationDateAllValueEntrie
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4499 [data_or_transaction] `SETRANGE("Item Ledger Entry No.",ItemLedgerEntryNo);`
- codeunit/Codeunit22.txt:4500 [branch] `IF FINDSET THEN`
- codeunit/Codeunit22.txt:4501 [branch] `REPEAT`
- codeunit/Codeunit22.txt:4509 [branch] `UNTIL NEXT = 0;`

### Codeunit 22 / SetServUndoConsumption
Source: codeunit/Codeunit22.txt

### Codeunit 22 / SetProdOrderCompModified
Source: codeunit/Codeunit22.txt

### Codeunit 22 / InsertCountryCode
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4525 [branch] `IF ItemLedgEntry."Location Code" = '' THEN`
- codeunit/Codeunit22.txt:4527 [branch] `IF NewItemLedgEntry."Location Code" = '' THEN BEGIN`
- codeunit/Codeunit22.txt:4530 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:4532 [branch] `IF NOT Location."Use As In-Transit" THEN BEGIN`
- codeunit/Codeunit22.txt:4534 [branch] `IF NOT Location."Use As In-Transit" THEN`

### Codeunit 22 / ReservationPreventsApplication
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4548 [branch] `IF ReservationEntries.FINDFIRST THEN;`
- codeunit/Codeunit22.txt:4549 [data_or_transaction] `ERROR(`

### Codeunit 22 / CheckItemTrackingOfComp
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4560 [branch] `IF SNRequired THEN`
- codeunit/Codeunit22.txt:4561 [data_or_transaction] `ItemJnlLine.TESTFIELD("Serial No.",TempHandlingSpecification."Serial No.");`
- codeunit/Codeunit22.txt:4562 [branch] `IF LotRequired THEN`
- codeunit/Codeunit22.txt:4563 [data_or_transaction] `ItemJnlLine.TESTFIELD("Lot No.",TempHandlingSpecification."Lot No.");`

### Codeunit 22 / MaxConsumptionValuationDate
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4573 [data_or_transaction] `SETRANGE("Order Type","Order Type"::Production);`
- codeunit/Codeunit22.txt:4574 [data_or_transaction] `SETRANGE("Order No.",ProdOrderNo);`
- codeunit/Codeunit22.txt:4575 [data_or_transaction] `SETRANGE("Item Ledger Entry Type","Item Ledger Entry Type"::Consumption);`
- codeunit/Codeunit22.txt:4576 [data_or_transaction] `SETRANGE("Item No.",ItemNo);`
- codeunit/Codeunit22.txt:4577 [branch] `IF FINDSET THEN`
- codeunit/Codeunit22.txt:4578 [branch] `REPEAT`
- codeunit/Codeunit22.txt:4583 [branch] `UNTIL NEXT = 0;`

### Codeunit 22 / CorrectOutputValuationDate
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4595 [branch] `IF NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."Entry Type"::Output]) THEN`
- codeunit/Codeunit22.txt:4598 [branch] `IF ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.") THEN`
- codeunit/Codeunit22.txt:4601 [branch] `IF NOT ItemUsedInConsumptionAndOutput(ItemLedgerEntry."Order No.",ItemLedgerEntry."Item No.") THEN`
- codeunit/Codeunit22.txt:4607 [data_or_transaction] `ValueEntry.SETFILTER("Valuation Date",'<%1',ValuationDate);`
- codeunit/Codeunit22.txt:4608 [data_or_transaction] `ValueEntry.SETRANGE("Order No.",ItemLedgerEntry."Order No.");`
- codeunit/Codeunit22.txt:4609 [data_or_transaction] `ValueEntry.SETRANGE("Item Ledger Entry Type",ValueEntry."Item Ledger Entry Type"::Output);`
- codeunit/Codeunit22.txt:4610 [branch] `IF ValueEntry.FINDSET THEN`
- codeunit/Codeunit22.txt:4611 [branch] `REPEAT`
- codeunit/Codeunit22.txt:4614 [branch] `UNTIL ValueEntry.NEXT = 0;`

### Codeunit 22 / UpdateOutputEntryAndChain
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4625 [data_or_transaction, branch] `IF TempValueEntry.FIND('-') THEN`
- codeunit/Codeunit22.txt:4626 [branch] `REPEAT`
- codeunit/Codeunit22.txt:4628 [branch] `IF ValueEntry."Valuation Date" < ValuationDate THEN BEGIN`
- codeunit/Codeunit22.txt:4629 [branch] `IF ItemLedgerEntryNo <> TempValueEntry."Item Ledger Entry No." THEN BEGIN`
- codeunit/Codeunit22.txt:4636 [branch] `IF ValueEntry."Entry No." = DirCostValueEntry."Entry No." THEN`
- codeunit/Codeunit22.txt:4639 [branch] `UNTIL TempValueEntry.NEXT = 0;`

### Codeunit 22 / GetSourceNo
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4644 [branch] `IF ItemJnlLine."Invoice-to Source No." <> '' THEN`

### Codeunit 22 / PostAssemblyResourceConsump
Source: codeunit/Codeunit22.txt

### Codeunit 22 / InsertAsmItemEntryRelation
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4667 [branch] `IF Item."Item Tracking Code" <> '' THEN BEGIN`

### Codeunit 22 / VerifyInvoicedQty
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4682 [branch] `IF NOT (ItemLedgerEntry."Drop Shipment" AND (ItemLedgerEntry."Entry Type" = ItemLedgerEntry."Entry Type"::Purchase)) THEN`
- codeunit/Codeunit22.txt:4686 [data_or_transaction] `ItemApplnEntry.SETRANGE("Inbound Item Entry No.",ItemLedgerEntry."Entry No.");`
- codeunit/Codeunit22.txt:4687 [data_or_transaction] `ItemApplnEntry.SETFILTER("Item Ledger Entry No.",'<>%1',ItemLedgerEntry."Entry No.");`
- codeunit/Codeunit22.txt:4688 [branch] `IF ItemApplnEntry.FINDSET THEN BEGIN`
- codeunit/Codeunit22.txt:4689 [branch] `REPEAT`
- codeunit/Codeunit22.txt:4692 [branch] `UNTIL ItemApplnEntry.NEXT = 0;`
- codeunit/Codeunit22.txt:4693 [branch] `IF ItemLedgerEntry."Invoiced Quantity" > ABS(TotalInvoicedQty) THEN BEGIN`
- codeunit/Codeunit22.txt:4695 [branch] `IF ItemLedgerEntry."Item Tracking" = ItemLedgerEntry."Item Tracking"::None THEN`
- codeunit/Codeunit22.txt:4696 [data_or_transaction] `ERROR(Text032,ItemLedgerEntry."Item No.",SalesShipmentHeader."Order No.");`
- codeunit/Codeunit22.txt:4697 [data_or_transaction] `ERROR(`

### Codeunit 22 / TransReserveFromJobPlanningLine
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4708 [data_or_transaction] `JobPlanningLine.SETRANGE("Job Contract Entry No.",FromJobContractEntryNo);`
- codeunit/Codeunit22.txt:4711 [branch] `IF JobPlanningLine."Remaining Qty. (Base)" >= ToItemJnlLine."Quantity (Base)" THEN`
- codeunit/Codeunit22.txt:4713 [branch] `ELSE`

### Codeunit 22 / ItemUsedInConsumptionAndOutput
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4723 [data_or_transaction] `SETRANGE("Order Type","Order Type"::Production);`
- codeunit/Codeunit22.txt:4724 [data_or_transaction] `SETRANGE("Order No.",ProdOrderNo);`
- codeunit/Codeunit22.txt:4725 [data_or_transaction] `SETRANGE("Item No.",ItemNo);`
- codeunit/Codeunit22.txt:4726 [data_or_transaction] `SETRANGE("Item Ledger Entry Type","Item Ledger Entry Type"::Consumption);`
- codeunit/Codeunit22.txt:4727 [branch] `IF ISEMPTY THEN`
- codeunit/Codeunit22.txt:4730 [data_or_transaction] `SETRANGE("Item Ledger Entry Type","Item Ledger Entry Type"::Output);`

### Codeunit 22 / SetupTempSplitItemJnlLine
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4741 [state_assignment] `Quantity := SignFactor * TempTrackingSpecification."Qty. to Handle";`
- codeunit/Codeunit22.txt:4742 [branch] `IF Invoice THEN BEGIN`
- codeunit/Codeunit22.txt:4747 [branch] `IF ItemJnlLine2."Output Quantity" <> 0 THEN BEGIN`
- codeunit/Codeunit22.txt:4752 [branch] `IF ItemJnlLine2."Phys. Inventory" THEN`
- codeunit/Codeunit22.txt:4756 [branch] `IF FloatingFactor < 1 THEN BEGIN`
- codeunit/Codeunit22.txt:4775 [branch] `END ELSE BEGIN // the last record`
- codeunit/Codeunit22.txt:4781 [branch] `IF ROUND("Unit Amount" * Quantity,GLSetup."Amount Rounding Precision") <> Amount THEN`
- codeunit/Codeunit22.txt:4782 [branch] `IF "Unit Amount" = "Unit Cost" THEN BEGIN`
- codeunit/Codeunit22.txt:4786 [branch] `END ELSE`
- codeunit/Codeunit22.txt:4796 [branch] `IF NOT PostItemJnlLine THEN`
- codeunit/Codeunit22.txt:4806 [branch] `IF TempTrackingSpecification.Correction OR "Drop Shipment" OR IsServUndoConsumption THEN`
- codeunit/Codeunit22.txt:4808 [branch] `ELSE`

### Codeunit 22 / ReservationExists
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4821 [data_or_transaction] `SETRANGE("Source ID",ItemJnlLine."Order No.");`
- codeunit/Codeunit22.txt:4822 [branch] `IF ItemJnlLine."Prod. Order Comp. Line No." <> 0 THEN`
- codeunit/Codeunit22.txt:4823 [data_or_transaction] `SETRANGE("Source Ref. No.",ItemJnlLine."Prod. Order Comp. Line No.");`
- codeunit/Codeunit22.txt:4824 [data_or_transaction] `SETRANGE("Source Type",DATABASE::"Prod. Order Component");`
- codeunit/Codeunit22.txt:4825 [data_or_transaction] `SETRANGE("Source Subtype",ProductionOrder.Status::Released);`
- codeunit/Codeunit22.txt:4826 [data_or_transaction] `SETRANGE("Source Batch Name",'');`
- codeunit/Codeunit22.txt:4827 [data_or_transaction] `SETRANGE("Source Prod. Order Line",ItemJnlLine."Order Line No.");`
- codeunit/Codeunit22.txt:4828 [data_or_transaction] `SETFILTER("Qty. to Handle (Base)",'<>0');`

### Codeunit 22 / VerifyTouchedOnInventory
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4839 [branch] `REPEAT`
- codeunit/Codeunit22.txt:4842 [branch] `UNTIL NEXT = 0;`

### Codeunit 22 / InsertOwnership
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4852 [branch] `IF NOT Location.Ownership THEN EXIT;`
- codeunit/Codeunit22.txt:4856 [branch] `IF NOT ("Source Code" IN ['INVTADJMT','INVTPCOST']) AND ("Quantity (Base)" <> 0) THEN`
- codeunit/Codeunit22.txt:4860 [branch] `IF Ownership.FINDLAST THEN`
- codeunit/Codeunit22.txt:4872 [branch] `IF ("Entry Type" <> "Entry Type"::Transfer) THEN`
- codeunit/Codeunit22.txt:4881 [branch] `IF Dec_RemainingQty < "Quantity (Base)" THEN`
- codeunit/Codeunit22.txt:4882 [data_or_transaction] `ERROR(Text50000, Dec_RemainingQty, "Quantity (Base)")`
- codeunit/Codeunit22.txt:4883 [branch] `ELSE`
- codeunit/Codeunit22.txt:4885 [state_assignment] `Ownership.Quantity := -"Quantity (Base)";`
- codeunit/Codeunit22.txt:4886 [branch] `END ELSE`
- codeunit/Codeunit22.txt:4887 [state_assignment] `Ownership.Quantity := "Quantity (Base)";`
- codeunit/Codeunit22.txt:4889 [branch] `ELSE`
- codeunit/Codeunit22.txt:4891 [branch] `IF "Document Type" = "Document Type"::"Transfer Shipment" THEN BEGIN`
- codeunit/Codeunit22.txt:4894 [branch] `IF Dec_RemainingQty < "Quantity (Base)" THEN`
- codeunit/Codeunit22.txt:4895 [data_or_transaction] `ERROR(Text50000, Dec_RemainingQty, "Quantity (Base)")`
- codeunit/Codeunit22.txt:4896 [branch] `ELSE`
- codeunit/Codeunit22.txt:4898 [state_assignment] `Ownership.Quantity := -"Quantity (Base)";`
- codeunit/Codeunit22.txt:4899 [branch] `END ELSE`
- codeunit/Codeunit22.txt:4900 [state_assignment] `Ownership.Quantity := "Quantity (Base)";`
- codeunit/Codeunit22.txt:4906 [branch] `IF "Document Type" = "Document Type"::"Transfer Receipt" THEN`
- codeunit/Codeunit22.txt:4908 [branch] `ELSE`

### Codeunit 22 / CheckRemainingQty
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4924 [data_or_transaction] `Rec_OLE.SETRANGE("Item No.", Cod_Item);`
- codeunit/Codeunit22.txt:4925 [data_or_transaction] `Rec_OLE.SETRANGE("Location Code", Cod_Location);`
- codeunit/Codeunit22.txt:4926 [data_or_transaction] `Rec_OLE.SETRANGE(Owner, Cod_Owner);`
- codeunit/Codeunit22.txt:4927 [branch] `IF Rec_OLE.FINDSET THEN BEGIN`
- codeunit/Codeunit22.txt:4930 [branch] `END ELSE`

### Codeunit 22 / CopyCommentLines
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:4940 [data_or_transaction] `InvtCommentLine.SETRANGE("Document Type",FromDocumentType);`
- codeunit/Codeunit22.txt:4941 [data_or_transaction] `InvtCommentLine.SETRANGE("No.",FromNumber);`
- codeunit/Codeunit22.txt:4942 [data_or_transaction, branch] `IF InvtCommentLine.FIND('-') THEN`
- codeunit/Codeunit22.txt:4943 [branch] `REPEAT`
- codeunit/Codeunit22.txt:4948 [branch] `UNTIL InvtCommentLine.NEXT = 0;`

### Codeunit 7301 / object scope
Source: codeunit/Codeunit7301.txt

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

### Codeunit 7313 / object scope
Source: codeunit/Codeunit7313.txt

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

### Codeunit 7313 / Code
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:81 [branch] `IF NOT Location."Bin Mandatory" THEN BEGIN`
- codeunit/Codeunit7313.txt:87 [branch] `IF Location."Directed Put-away and Pick" THEN BEGIN`
- codeunit/Codeunit7313.txt:91 [branch] `IF PutAwayTemplHeader.Code = '' THEN BEGIN`
- codeunit/Codeunit7313.txt:97 [data_or_transaction] `PutAwayTemplLine.SETRANGE("Put-away Template Code",PutAwayTemplHeader.Code);`
- codeunit/Codeunit7313.txt:98 [data_or_transaction, branch] `IF NOT PutAwayTemplLine.FIND('-') THEN BEGIN`
- codeunit/Codeunit7313.txt:103 [branch] `IF "Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure" THEN`
- codeunit/Codeunit7313.txt:106 [branch] `IF RemQtyToPutAwayBase = 0 THEN`
- codeunit/Codeunit7313.txt:108 [branch] `END ELSE`
- codeunit/Codeunit7313.txt:114 [branch] `IF Location."Directed Put-away and Pick" THEN BEGIN`
- codeunit/Codeunit7313.txt:116 [branch] `REPEAT`
- codeunit/Codeunit7313.txt:125 [branch] `IF FindBinContent("Location Code","Item No.","Variant Code",WarehouseClassCode) THEN`
- codeunit/Codeunit7313.txt:126 [branch] `REPEAT`
- codeunit/Codeunit7313.txt:127 [branch] `IF BinContent."Bin Code" <> "Bin Code" THEN BEGIN`
- codeunit/Codeunit7313.txt:130 [data_or_transaction] `BinContent.CALCFIELDS("Quantity (Base)","Put-away Quantity (Base)","Positive Adjmt. Qty. (Base)");`
- codeunit/Codeunit7313.txt:141 [branch] `IF QtyToPutAwayBase > RemQtyToPutAwayBase THEN`
- codeunit/Codeunit7313.txt:149 [branch] `IF QtyToPutAwayBase > RemQtyToPutAwayBase THEN`
- codeunit/Codeunit7313.txt:157 [data_or_transaction, branch] `UNTIL (BinContent.NEXT(-1) = 0) OR EverythingHandled`
- codeunit/Codeunit7313.txt:158 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7313.txt:160 [branch] `IF FindBin("Location Code",WarehouseClassCode) THEN`
- codeunit/Codeunit7313.txt:161 [branch] `REPEAT`
- codeunit/Codeunit7313.txt:162 [branch] `IF Bin.Code <> "Bin Code" THEN BEGIN`
- codeunit/Codeunit7313.txt:167 [data_or_transaction] `BinContent.CALCFIELDS("Quantity (Base)","Put-away Quantity (Base)","Positive Adjmt. Qty. (Base)");`
- codeunit/Codeunit7313.txt:173 [branch] `IF BinContent."Max. Qty." <> 0 THEN BEGIN`
- codeunit/Codeunit7313.txt:175 [branch] `IF QtyToPutAwayBase > RemQtyToPutAwayBase THEN`
- codeunit/Codeunit7313.txt:180 [branch] `IF BinContent."Max. Qty." <> 0 THEN BEGIN`
- codeunit/Codeunit7313.txt:183 [branch] `IF QtyToPutAwayBase > RemQtyToPutAwayBase THEN`
- codeunit/Codeunit7313.txt:186 [branch] `END ELSE`
- codeunit/Codeunit7313.txt:189 [data_or_transaction, branch] `UNTIL (Bin.NEXT(-1) = 0) OR EverythingHandled`
- codeunit/Codeunit7313.txt:191 [branch] `UNTIL (PutAwayTemplLine.NEXT = 0) OR EverythingHandled;`
- codeunit/Codeunit7313.txt:192 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7313.txt:194 [branch] `IF WMSMgt.GetDefaultBin("Item No.","Variant Code","Location Code",Bin.Code) THEN`
- codeunit/Codeunit7313.txt:200 [branch] `IF NOT EverythingHandled AND Location."Always Create Put-away Line" THEN BEGIN`
- codeunit/Codeunit7313.txt:205 [branch] `IF QtyToPickBase > 0 THEN BEGIN`
- codeunit/Codeunit7313.txt:206 [branch] `IF InsertBreakPackageLines THEN BEGIN`
- codeunit/Codeunit7313.txt:209 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7313.txt:220 [branch] `END ELSE`
- codeunit/Codeunit7313.txt:221 [branch] `IF MessageText = '' THEN`
- codeunit/Codeunit7313.txt:222 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit7313.txt:224 [branch] `ELSE`

### Codeunit 7313 / CreateBreakPackageLines
Source: codeunit/Codeunit7313.txt

### Codeunit 7313 / InsertBreakPackageLines
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:248 [data_or_transaction, branch] `IF TempWhseActivLine.FIND('-') THEN BEGIN`
- codeunit/Codeunit7313.txt:249 [branch] `REPEAT`
- codeunit/Codeunit7313.txt:257 [branch] `UNTIL TempWhseActivLine.NEXT = 0;`

### Codeunit 7313 / CreateNewWhseActivity
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:266 [branch] `IF (WhseActivHeader."No." = '') AND InsertHeader THEN`
- codeunit/Codeunit7313.txt:279 [branch] `IF WhseActivLine."Source Type" = 0 THEN`
- codeunit/Codeunit7313.txt:281 [branch] `ELSE`
- codeunit/Codeunit7313.txt:291 [branch] `IF BreakbulkFilter THEN`
- codeunit/Codeunit7313.txt:293 [branch] `CASE ActionType OF`
- codeunit/Codeunit7313.txt:301 [branch] `IF NOT EmptyZoneBin THEN`
- codeunit/Codeunit7313.txt:304 [branch] `ELSE`
- codeunit/Codeunit7313.txt:310 [branch] `IF WhseActivLine."Bin Code" <> '' THEN BEGIN`
- codeunit/Codeunit7313.txt:328 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7313.txt:332 [data_or_transaction] `WhseActivLine.VALIDATE(Quantity,ROUND(QtyToHandleBase / WhseActivLine."Qty. per Unit of Measure",0.00001));`
- codeunit/Codeunit7313.txt:333 [branch] `IF QtyToHandleBase <> 0 THEN BEGIN`
- codeunit/Codeunit7313.txt:338 [branch] `IF DoNotFillQtytoHandle THEN BEGIN`
- codeunit/Codeunit7313.txt:344 [branch] `IF "Serial No." <> '' THEN`
- codeunit/Codeunit7313.txt:345 [data_or_transaction] `WhseActivLine.TESTFIELD("Qty. per Unit of Measure",1);`

### Codeunit 7313 / AssignPlaceBinZone
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:370 [data_or_transaction] `Bin2.SETRANGE("Location Code",Location.Code);`
- codeunit/Codeunit7313.txt:371 [data_or_transaction] `Bin2.SETFILTER(Code,'<>%1&<>%2&<>%3',Location."Receipt Bin Code",Location."Shipment Bin Code",`
- codeunit/Codeunit7313.txt:373 [branch] `IF Bin2.FINDFIRST THEN BEGIN`
- codeunit/Codeunit7313.txt:376 [branch] `END ELSE BEGIN`

### Codeunit 7313 / InsertWhseActivHeader
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:390 [data_or_transaction] `WhseActivHeader.VALIDATE("Assigned User ID",AssignedID);`
- codeunit/Codeunit7313.txt:397 [data_or_transaction] `WhseActivHeader.INSERT(TRUE);`
- codeunit/Codeunit7313.txt:398 [data_or_transaction] `COMMIT;`

### Codeunit 7313 / FindBinContent
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:408 [data_or_transaction] `SETRANGE("Location Code",LocationCode);`
- codeunit/Codeunit7313.txt:409 [data_or_transaction] `SETRANGE("Warehouse Class Code",WarehouseClassCode);`
- codeunit/Codeunit7313.txt:410 [branch] `IF PutAwayTemplLine."Find Fixed Bin" THEN`
- codeunit/Codeunit7313.txt:411 [data_or_transaction] `SETRANGE(Fixed,TRUE)`
- codeunit/Codeunit7313.txt:412 [branch] `ELSE`
- codeunit/Codeunit7313.txt:413 [data_or_transaction] `SETRANGE(Fixed,FALSE);`
- codeunit/Codeunit7313.txt:414 [data_or_transaction] `SETFILTER("Block Movement",'%1|%2',"Block Movement"::" ","Block Movement"::Outbound);`
- codeunit/Codeunit7313.txt:415 [data_or_transaction] `SETFILTER("Bin Type Code",BinTypeFilter);`
- codeunit/Codeunit7313.txt:416 [data_or_transaction] `SETRANGE("Cross-Dock Bin",FALSE);`
- codeunit/Codeunit7313.txt:417 [branch] `IF PutAwayTemplLine."Find Same Item" THEN BEGIN`
- codeunit/Codeunit7313.txt:420 [data_or_transaction] `SETRANGE("Item No.",ItemNo);`
- codeunit/Codeunit7313.txt:421 [data_or_transaction] `SETRANGE("Variant Code",VariantCode);`
- codeunit/Codeunit7313.txt:423 [branch] `IF PutAwayTemplLine."Find Unit of Measure Match" THEN`
- codeunit/Codeunit7313.txt:424 [data_or_transaction] `SETRANGE("Unit of Measure Code",PutAwayItemUOM.Code);`
- codeunit/Codeunit7313.txt:425 [data_or_transaction, branch] `IF FIND('+') THEN`

### Codeunit 7313 / FindBin
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:439 [data_or_transaction] `SETRANGE("Location Code",LocationCode);`
- codeunit/Codeunit7313.txt:440 [data_or_transaction] `SETRANGE("Warehouse Class Code",WarehouseClassCode);`
- codeunit/Codeunit7313.txt:441 [data_or_transaction] `SETRANGE("Adjustment Bin",FALSE);`
- codeunit/Codeunit7313.txt:442 [data_or_transaction] `SETFILTER("Block Movement",'%1|%2',"Block Movement"::" ","Block Movement"::Outbound);`
- codeunit/Codeunit7313.txt:443 [data_or_transaction] `SETFILTER("Bin Type Code",BinTypeFilter);`
- codeunit/Codeunit7313.txt:444 [data_or_transaction] `SETRANGE("Cross-Dock Bin",FALSE);`
- codeunit/Codeunit7313.txt:445 [branch] `IF PutAwayTemplLine."Find Empty Bin" THEN`
- codeunit/Codeunit7313.txt:446 [data_or_transaction] `SETRANGE(Empty,TRUE);`
- codeunit/Codeunit7313.txt:447 [data_or_transaction, branch] `IF FIND('+') THEN BEGIN`
- codeunit/Codeunit7313.txt:448 [branch] `IF NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin") THEN`
- codeunit/Codeunit7313.txt:450 [branch] `REPEAT`
- codeunit/Codeunit7313.txt:451 [branch] `IF PutAwayTemplLine."Find Empty Bin" THEN BEGIN`
- codeunit/Codeunit7313.txt:453 [data_or_transaction] `WhseActivLine.SETRANGE("Bin Code",Code);`
- codeunit/Codeunit7313.txt:454 [data_or_transaction] `WhseActivLine.SETRANGE("Location Code",LocationCode);`
- codeunit/Codeunit7313.txt:455 [data_or_transaction] `WhseActivLine.SETRANGE("Action Type",WhseActivLine."Action Type"::Place);`
- codeunit/Codeunit7313.txt:456 [branch] `IF WhseActivLine.ISEMPTY THEN`
- codeunit/Codeunit7313.txt:457 [branch] `IF NOT PutAwayTemplLine."Find Floating Bin" OR IsFloatingBin THEN`
- codeunit/Codeunit7313.txt:459 [branch] `END ELSE`
- codeunit/Codeunit7313.txt:460 [branch] `IF IsFloatingBin THEN`
- codeunit/Codeunit7313.txt:462 [data_or_transaction, branch] `UNTIL NEXT(-1) = 0;`

### Codeunit 7313 / CalcQtyToPutAway
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:472 [branch] `IF Location."Bin Mandatory" THEN BEGIN`
- codeunit/Codeunit7313.txt:474 [branch] `IF NOT EmptyZoneBin AND Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit7313.txt:476 [branch] `IF QtyToPutAwayBase >= RemQtyToPutAwayBase THEN BEGIN`
- codeunit/Codeunit7313.txt:479 [branch] `END ELSE`
- codeunit/Codeunit7313.txt:481 [branch] `END ELSE`
- codeunit/Codeunit7313.txt:485 [branch] `IF QtyToPutAwayBase > 0 THEN BEGIN`
- codeunit/Codeunit7313.txt:487 [branch] `IF NewBinContent AND Location."Directed Put-away and Pick" THEN`

### Codeunit 7313 / CalcAvailCubageAndWeight
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:501 [branch] `IF ("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0) THEN BEGIN`
- codeunit/Codeunit7313.txt:503 [branch] `IF ("Maximum Cubage" <> 0) AND (PutAwayItemUOM.Cubage <> 0) THEN BEGIN`
- codeunit/Codeunit7313.txt:505 [branch] `IF AvailPerCubageBase < 0 THEN`
- codeunit/Codeunit7313.txt:507 [branch] `IF AvailPerCubageBase < QtyToPutAwayBase THEN`
- codeunit/Codeunit7313.txt:510 [branch] `IF ("Maximum Weight" <> 0) AND (PutAwayItemUOM.Weight <> 0) THEN BEGIN`
- codeunit/Codeunit7313.txt:512 [branch] `IF AvailPerWeightBase < 0 THEN`
- codeunit/Codeunit7313.txt:514 [branch] `IF AvailPerWeightBase < QtyToPutAwayBase THEN`

### Codeunit 7313 / CreateBinContent
Source: codeunit/Codeunit7313.txt

### Codeunit 7313 / GetSpecEquipmentCode
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:553 [branch] `CASE Location."Special Equipment" OF`
- codeunit/Codeunit7313.txt:557 [branch] `IF Bin."Special Equipment Code" <> '' THEN`
- codeunit/Codeunit7313.txt:560 [branch] `IF SKU."Special Equipment Code" <> '' THEN`
- codeunit/Codeunit7313.txt:567 [branch] `IF SKU."Special Equipment Code" <> '' THEN`
- codeunit/Codeunit7313.txt:570 [branch] `IF Item."Special Equipment Code" <> '' THEN`

### Codeunit 7313 / GetLocation
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:581 [branch] `IF LocationCode <> Location.Code THEN`

### Codeunit 7313 / GetBin
Source: codeunit/Codeunit7313.txt

### Codeunit 7313 / GetItemAndSKU
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:595 [branch] `IF Item."No." <> ItemNo THEN BEGIN`
- codeunit/Codeunit7313.txt:603 [branch] `IF NOT SKU.GET(Location.Code,Item."No.",PostedWhseRcptLine."Variant Code") THEN`

### Codeunit 7313 / GetWarehouseClassCode
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:613 [branch] `IF ProductGroup.GET(Item."Item Category Code",Item."Product Group Code") THEN`
- codeunit/Codeunit7313.txt:615 [branch] `ELSE`

### Codeunit 7313 / GetPutAwayUOM
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:622 [branch] `IF NOT Location."Directed Put-away and Pick" THEN BEGIN`
- codeunit/Codeunit7313.txt:637 [branch] `IF NOT PutAwayItemUOM.GET(Item."No.",SKU."Put-away Unit of Measure Code") THEN`
- codeunit/Codeunit7313.txt:638 [branch] `IF NOT PutAwayItemUOM.GET(Item."No.",Item."Put-away Unit of Measure Code") THEN`
- codeunit/Codeunit7313.txt:640 [branch] `END ELSE`
- codeunit/Codeunit7313.txt:644 [branch] `IF NOT PutAwayItemUOM.GET(Item."No.",Item."Put-away Unit of Measure Code") THEN`

### Codeunit 7313 / GetPutAwayTemplate
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:650 [branch] `IF SKU."Put-away Template Code" <> '' THEN BEGIN`
- codeunit/Codeunit7313.txt:651 [branch] `IF SKU."Put-away Template Code" <> PutAwayTemplHeader.Code THEN`
- codeunit/Codeunit7313.txt:652 [branch] `IF NOT PutAwayTemplHeader.GET(SKU."Put-away Template Code") THEN`
- codeunit/Codeunit7313.txt:656 [branch] `IF NOT PutAwayTemplHeader.GET(Item."Put-away Template Code") THEN`
- codeunit/Codeunit7313.txt:660 [branch] `END ELSE`
- codeunit/Codeunit7313.txt:664 [branch] `IF NOT PutAwayTemplHeader.GET(Item."Put-away Template Code") THEN`
- codeunit/Codeunit7313.txt:668 [branch] `END ELSE`

### Codeunit 7313 / SetValues
Source: codeunit/Codeunit7313.txt

### Codeunit 7313 / GetWhseActivHeaderNo
Source: codeunit/Codeunit7313.txt

### Codeunit 7313 / EverythingIsHandled
Source: codeunit/Codeunit7313.txt

### Codeunit 7313 / InsertTempWhseActivHeader
Source: codeunit/Codeunit7313.txt

### Codeunit 7313 / GetFirstPutAwayDocument
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:703 [data_or_transaction] `Found := TempWhseActivHeader.FIND('-');`
- codeunit/Codeunit7313.txt:704 [branch] `IF Found THEN BEGIN`
- codeunit/Codeunit7313.txt:706 [data_or_transaction] `WhseActivLine.SETRANGE("Activity Type",WhseActivHeader.Type);`
- codeunit/Codeunit7313.txt:707 [data_or_transaction] `WhseActivLine.SETRANGE("No.",WhseActivHeader."No.");`

### Codeunit 7313 / GetNextPutAwayDocument
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:719 [branch] `IF Found THEN BEGIN`
- codeunit/Codeunit7313.txt:721 [data_or_transaction] `WhseActivLine.SETRANGE("Activity Type",WhseActivHeader.Type);`
- codeunit/Codeunit7313.txt:722 [data_or_transaction] `WhseActivLine.SETRANGE("No.",WhseActivHeader."No.");`

### Codeunit 7313 / GetMessage
Source: codeunit/Codeunit7313.txt

### Codeunit 7313 / UpdateTempWhseItemTrkgLines
Source: codeunit/Codeunit7313.txt

### Codeunit 7313 / GetQtyHandledBase
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:752 [data_or_transaction, branch] `IF TempWhseItemTrkgLine.FIND('-') THEN`
- codeunit/Codeunit7313.txt:753 [branch] `REPEAT`
- codeunit/Codeunit7313.txt:757 [branch] `UNTIL TempWhseItemTrkgLine.NEXT = 0;`

### Codeunit 7313 / MakeCrossDockPutAway
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:769 [branch] `IF NOT CrossDock THEN`
- codeunit/Codeunit7313.txt:772 [branch] `IF NOT UseCrossDock THEN`
- codeunit/Codeunit7313.txt:774 [branch] `IF "Qty. Cross-Docked" <> 0 THEN BEGIN`
- codeunit/Codeunit7313.txt:775 [branch] `IF NOT Location."Bin Mandatory" THEN`
- codeunit/Codeunit7313.txt:777 [branch] `ELSE`
- codeunit/Codeunit7313.txt:781 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit7313.txt:782 [state_assignment] `Quantity := "Qty. Cross-Docked (Base)" / PutAwayItemUOM."Qty. per Unit of Measure"`
- codeunit/Codeunit7313.txt:783 [branch] `ELSE`
- codeunit/Codeunit7313.txt:784 [state_assignment] `Quantity := "Qty. Cross-Docked";`
- codeunit/Codeunit7313.txt:790 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit7313.txt:792 [branch] `ELSE`
- codeunit/Codeunit7313.txt:794 [branch] `IF CrossDockBinContent.GET("Location Code","Cross-Dock Bin Code","Item No.","Variant Code",UOMCode) THEN`
- codeunit/Codeunit7313.txt:796 [branch] `ELSE`
- codeunit/Codeunit7313.txt:798 [branch] `IF NOT Location."Bin Mandatory" THEN`
- codeunit/Codeunit7313.txt:804 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit7313.txt:805 [state_assignment] `Quantity := ("Qty. (Base)" - "Qty. Cross-Docked (Base)") / PutAwayItemUOM."Qty. per Unit of Measure"`
- codeunit/Codeunit7313.txt:806 [branch] `ELSE`
- codeunit/Codeunit7313.txt:807 [state_assignment] `Quantity := Quantity - "Qty. Cross-Docked";`

### Codeunit 7313 / SetCrossDockValues
Source: codeunit/Codeunit7313.txt

### Codeunit 7313 / IsFloatingBin
Source: codeunit/Codeunit7313.txt
- codeunit/Codeunit7313.txt:823 [branch] `IF Bin.Dedicated = TRUE THEN`
- codeunit/Codeunit7313.txt:827 [data_or_transaction] `SETRANGE("Location Code",Bin."Location Code");`
- codeunit/Codeunit7313.txt:828 [data_or_transaction] `SETRANGE("Zone Code",Bin."Zone Code");`
- codeunit/Codeunit7313.txt:829 [data_or_transaction] `SETRANGE("Bin Code",Bin.Code);`
- codeunit/Codeunit7313.txt:830 [branch] `IF FINDSET THEN`
- codeunit/Codeunit7313.txt:831 [branch] `REPEAT`
- codeunit/Codeunit7313.txt:832 [branch] `IF Fixed OR Default THEN`
- codeunit/Codeunit7313.txt:834 [branch] `UNTIL NEXT = 0;`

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
- Codeunit 5760 / Code: IF=6, CASE=0, diagnostics=[]
- Codeunit 5760 / InitSourceDocumentHeader: IF=6, CASE=0, diagnostics=[]
- Codeunit 5760 / InitSourceDocumentLines: IF=26, CASE=0, diagnostics=[]
- Codeunit 5760 / PostSourceDocument: IF=6, CASE=4, diagnostics=[]
- Codeunit 5760 / GetResultMessage: IF=1, CASE=0, diagnostics=[]
- Codeunit 5760 / PostUpdateWhseDocuments: IF=5, CASE=0, diagnostics=[]
- Codeunit 5760 / CreatePostedRcptHeader: IF=3, CASE=0, diagnostics=[]
- Codeunit 5760 / CreatePostedRcptLine: IF=1, CASE=1, diagnostics=[]
- Codeunit 5760 / UpdateWhseRcptLineBuf: IF=1, CASE=0, diagnostics=[]
- Codeunit 5760 / PostWhseJnlLine: IF=2, CASE=0, diagnostics=[]
- Codeunit 5760 / InsertWhseItemEntryRelation: IF=3, CASE=0, diagnostics=[]
- Codeunit 5760 / InsertTempWhseJnlLine: IF=3, CASE=1, diagnostics=[]
- Codeunit 5760 / CreatePutAwayDoc: IF=5, CASE=0, diagnostics=[]
- Codeunit 5760 / GetLocation: IF=2, CASE=0, diagnostics=[]
- Codeunit 5760 / GetItemUnitOfMeasure2: IF=2, CASE=0, diagnostics=[]
- Codeunit 5760 / SetItemEntryRelation: IF=1, CASE=0, diagnostics=[]
- Codeunit 5760 / PostUpdatePenerimaan: IF=2, CASE=0, diagnostics=[]
- Codeunit 12 / Code: IF=9, CASE=1, diagnostics=[]
- Codeunit 12 / InitAmounts: IF=4, CASE=0, diagnostics=[]
- Codeunit 12 / InitVAT: IF=11, CASE=4, diagnostics=[]
- Codeunit 12 / PostVAT: IF=4, CASE=0, diagnostics=[]
- Codeunit 12 / InsertVAT: IF=18, CASE=4, diagnostics=[]
- Codeunit 12 / SummarizeVAT: IF=3, CASE=0, diagnostics=[]
- Codeunit 12 / InsertSummarizedVAT: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / PostGLAcc: IF=5, CASE=0, diagnostics=[]
- Codeunit 12 / PostCust: IF=7, CASE=0, diagnostics=[]
- Codeunit 12 / PostVend: IF=7, CASE=0, diagnostics=[]
- Codeunit 12 / PostBankAcc: IF=11, CASE=1, diagnostics=[]
- Codeunit 12 / PostFixedAsset: IF=5, CASE=0, diagnostics=[]
- Codeunit 12 / PostICPartner: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / PostJob: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / StartPosting: IF=4, CASE=0, diagnostics=[]
- Codeunit 12 / FinishPosting: IF=5, CASE=0, diagnostics=[]
- Codeunit 12 / PostUnrealizedVAT: IF=2, CASE=0, diagnostics=[]
- Codeunit 12 / CheckPostUnrealizedVAT: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / ExchangeAccounts: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / InitGLEntry: IF=2, CASE=0, diagnostics=[]
- Codeunit 12 / InitGLEntryVAT: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / InsertGLEntry: IF=2, CASE=0, diagnostics=[]
- Codeunit 12 / CreateGLEntry: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / UpdateCheckAmounts: IF=3, CASE=0, diagnostics=[]
- Codeunit 12 / CalcPmtTolerancePossible: IF=0, CASE=1, diagnostics=[]
- Codeunit 12 / CalcPmtTolerance: IF=3, CASE=0, diagnostics=[]
- Codeunit 12 / CalcPmtDisc: IF=3, CASE=0, diagnostics=[]
- Codeunit 12 / CalcPmtDiscIfAdjVAT: IF=12, CASE=1, diagnostics=[]
- Codeunit 12 / CalcPmtDiscTolerance: IF=3, CASE=0, diagnostics=[]
- Codeunit 12 / CalcPmtDiscVATBases: IF=0, CASE=1, diagnostics=[]
- Codeunit 12 / CalcPmtDiscVATAmounts: IF=7, CASE=1, diagnostics=[]
- Codeunit 12 / InsertPmtDiscVATForVATEntry: IF=3, CASE=0, diagnostics=[]
- Codeunit 12 / InsertPmtDiscVATForGLEntry: IF=1, CASE=4, diagnostics=[]
- Codeunit 12 / CalcCurrencyApplnRounding: IF=2, CASE=0, diagnostics=[]
- Codeunit 12 / FindAmtForAppln: IF=9, CASE=0, diagnostics=[]
- Codeunit 12 / CalcCurrencyUnrealizedGainLoss: IF=4, CASE=0, diagnostics=[]
- Codeunit 12 / CalcCurrencyRealizedGainLoss: IF=3, CASE=0, diagnostics=[]
- Codeunit 12 / CalcApplication: IF=3, CASE=0, diagnostics=[]
- Codeunit 12 / CalcAmtLCYAdjustment: IF=2, CASE=0, diagnostics=[]
- Codeunit 12 / InitBankAccLedgEntry: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / InitCustLedgEntry: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / ApplyCustLedgEntry: IF=13, CASE=0, diagnostics=[]
- Codeunit 12 / CustPostApplyCustLedgEntry: IF=4, CASE=0, diagnostics=[]
- Codeunit 12 / PrepareTempCustLedgEntry: IF=8, CASE=0, diagnostics=[]
- Codeunit 12 / PostDtldCustLedgEntries: IF=5, CASE=0, diagnostics=[]
- Codeunit 12 / PostDtldCustLedgEntryUnapply: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / GetDtldCustLedgEntryAccNo: IF=1, CASE=5, diagnostics=[]
- Codeunit 12 / CustUnrealizedVAT: IF=7, CASE=1, diagnostics=[]
- Codeunit 12 / ApplyVendLedgEntry: IF=11, CASE=0, diagnostics=[]
- Codeunit 12 / VendPostApplyVendLedgEntry: IF=4, CASE=0, diagnostics=[]
- Codeunit 12 / PrepareTempVendLedgEntry: IF=8, CASE=0, diagnostics=[]
- Codeunit 12 / PostDtldVendLedgEntries: IF=5, CASE=0, diagnostics=[]
- Codeunit 12 / PostDtldVendLedgEntryUnapply: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / GetDtldVendLedgEntryAccNo: IF=1, CASE=5, diagnostics=[]
- Codeunit 12 / PostDtldCVLedgEntry: IF=4, CASE=0, diagnostics=[]
- Codeunit 12 / PostDtldCustVATAdjustment: IF=0, CASE=1, diagnostics=[]
- Codeunit 12 / PostDtldVendVATAdjustment: IF=1, CASE=1, diagnostics=[]
- Codeunit 12 / VendUnrealizedVAT: IF=9, CASE=1, diagnostics=[]
- Codeunit 12 / PostApply: IF=2, CASE=0, diagnostics=[]
- Codeunit 12 / UnapplyCustLedgEntry: IF=11, CASE=0, diagnostics=[]
- Codeunit 12 / UnapplyVendLedgEntry: IF=11, CASE=0, diagnostics=[]
- Codeunit 12 / PostUnrealVATByUnapply: IF=0, CASE=1, diagnostics=[]
- Codeunit 12 / PostUnapply: IF=7, CASE=1, diagnostics=[]
- Codeunit 12 / CalcAddCurrForUnapplication: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / ProcessTempVATEntry: IF=6, CASE=1, diagnostics=[]
- Codeunit 12 / UpdateCustLedgEntry: IF=2, CASE=0, diagnostics=[]
- Codeunit 12 / UpdateVendLedgEntry: IF=2, CASE=0, diagnostics=[]
- Codeunit 12 / UpdateCalcInterest: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / GLCalcAddCurrency: IF=2, CASE=0, diagnostics=[]
- Codeunit 12 / HandleAddCurrResidualGLEntry: IF=3, CASE=0, diagnostics=[]
- Codeunit 12 / CalcLCYToAddCurr: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / GetCurrencyExchRate: IF=4, CASE=0, diagnostics=[]
- Codeunit 12 / ExchangeAmtLCYToFCY2: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / TotalVATAmountOnJnlLines: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / InsertVATEntriesFromTemp: IF=2, CASE=1, diagnostics=[]
- Codeunit 12 / CaptureOrRefundCreditCardPmnt: IF=0, CASE=1, diagnostics=[]
- Codeunit 12 / UpdateDOPaymentTransactEntry: IF=1, CASE=1, diagnostics=[]
- Codeunit 12 / ABSMin: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / ABSMax: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / GetApplnRoundPrecision: IF=3, CASE=0, diagnostics=[]
- Codeunit 12 / GetGLSetup: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / CheckSalesExtDocNo: IF=2, CASE=0, diagnostics=[]
- Codeunit 12 / CheckPurchExtDocNo: IF=2, CASE=0, diagnostics=[]
- Codeunit 12 / CheckDimValueForDisposal: IF=2, CASE=0, diagnostics=[]
- Codeunit 12 / CheckGLAccDimError: IF=2, CASE=0, diagnostics=[]
- Codeunit 12 / CalculateCurrentBalance: IF=4, CASE=0, diagnostics=[]
- Codeunit 12 / GetCurrency: IF=2, CASE=0, diagnostics=[]
- Codeunit 12 / HandleDtldAdjustment: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / PostDtldAdjustment: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / GetAdjAmountOffset: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / UpdateGLEntryNo: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / UpdateTotalAmounts: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / CreateGLEntriesForTotalAmountsUnapply: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / CreateGLEntriesForTotalAmounts: IF=2, CASE=0, diagnostics=[]
- Codeunit 12 / GetAppliedAmountFromBuffers: IF=1, CASE=0, diagnostics=[]
- Codeunit 12 / Fn_CalcAddCurrFactor: IF=3, CASE=0, diagnostics=[]
- Codeunit 12 / TransferCommentLine: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / RunWithCheck: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / Code: IF=18, CASE=2, diagnostics=[]
- Codeunit 22 / PostConsumption: IF=19, CASE=0, diagnostics=[]
- Codeunit 22 / PostOutput: IF=19, CASE=0, diagnostics=[]
- Codeunit 22 / PostItem: IF=12, CASE=0, diagnostics=[]
- Codeunit 22 / InsertConsumpEntry: IF=5, CASE=0, diagnostics=[]
- Codeunit 22 / ApplyCapNeed: IF=5, CASE=0, diagnostics=[]
- Codeunit 22 / UpdateProdOrderLine: IF=3, CASE=0, diagnostics=[]
- Codeunit 22 / InsertCapLedgEntry: IF=2, CASE=0, diagnostics=[]
- Codeunit 22 / InsertCapValueEntry: IF=7, CASE=0, diagnostics=[]
- Codeunit 22 / ItemQtyPosting: IF=8, CASE=0, diagnostics=[]
- Codeunit 22 / ItemValuePosting: IF=11, CASE=0, diagnostics=[]
- Codeunit 22 / FlushOperation: IF=5, CASE=0, diagnostics=[]
- Codeunit 22 / PostFlushedConsump: IF=6, CASE=0, diagnostics=[]
- Codeunit 22 / UpdateUnitCost: IF=4, CASE=0, diagnostics=[]
- Codeunit 22 / UnApply: IF=17, CASE=0, diagnostics=[]
- Codeunit 22 / ReApply: IF=10, CASE=0, diagnostics=[]
- Codeunit 22 / CostApply: IF=2, CASE=0, diagnostics=[]
- Codeunit 22 / ApplyItemLedgEntry: IF=62, CASE=1, diagnostics=[]
- Codeunit 22 / EnsureValueEntryLoaded: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / InsertTransferEntry: IF=3, CASE=0, diagnostics=[]
- Codeunit 22 / InitItemLedgEntry: IF=8, CASE=0, diagnostics=[]
- Codeunit 22 / InsertItemLedgEntry: IF=15, CASE=0, diagnostics=[]
- Codeunit 22 / InsertItemReg: IF=9, CASE=0, diagnostics=[]
- Codeunit 22 / InsertPhysInventoryEntry: IF=2, CASE=0, diagnostics=[]
- Codeunit 22 / PostInventoryToGL: IF=3, CASE=0, diagnostics=[]
- Codeunit 22 / InsertApplEntry: IF=11, CASE=1, diagnostics=[]
- Codeunit 22 / UpdateItemApplnEntry: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / GetOutputComplInvcdDate: IF=2, CASE=0, diagnostics=[]
- Codeunit 22 / InitValueEntry: IF=35, CASE=4, diagnostics=[]
- Codeunit 22 / CalcOutboundCostAmt: IF=2, CASE=0, diagnostics=[]
- Codeunit 22 / InsertValueEntry: IF=13, CASE=0, diagnostics=[]
- Codeunit 22 / InsertOHValueEntry: IF=2, CASE=0, diagnostics=[]
- Codeunit 22 / InsertVarValueEntry: IF=4, CASE=0, diagnostics=[]
- Codeunit 22 / UpdateItemLedgEntry: IF=9, CASE=0, diagnostics=[]
- Codeunit 22 / UpdateOutboundItemLedgEntry: IF=3, CASE=0, diagnostics=[]
- Codeunit 22 / InitTransValueEntry: IF=2, CASE=0, diagnostics=[]
- Codeunit 22 / ValuateAppliedAvgEntry: IF=6, CASE=0, diagnostics=[]
- Codeunit 22 / GetMaxValuationDate: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / GetValuationDate: IF=4, CASE=0, diagnostics=[]
- Codeunit 22 / UpdateLinkedValuationDate: IF=2, CASE=0, diagnostics=[]
- Codeunit 22 / UpdateLinkedValuationUnapply: IF=3, CASE=0, diagnostics=[]
- Codeunit 22 / UpdateValuationDate: IF=2, CASE=0, diagnostics=[]
- Codeunit 22 / GetAppliedFromValues: IF=2, CASE=0, diagnostics=[]
- Codeunit 22 / RetrieveCostPerUnitACY: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / CalcCostPerUnit: IF=2, CASE=0, diagnostics=[]
- Codeunit 22 / CalcPosShares: IF=2, CASE=0, diagnostics=[]
- Codeunit 22 / CalcPurchCorrShares: IF=4, CASE=0, diagnostics=[]
- Codeunit 22 / GetLastDirectCostValEntry: IF=2, CASE=0, diagnostics=[]
- Codeunit 22 / CalcExpectedCost: IF=7, CASE=0, diagnostics=[]
- Codeunit 22 / AutoTrack: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / SetupSplitJnlLine: IF=14, CASE=0, diagnostics=[]
- Codeunit 22 / SplitJnlLine: IF=8, CASE=0, diagnostics=[]
- Codeunit 22 / CollectTrackingSpecification: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / CollectValueEntryRelation: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / CollectItemEntryRelation: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / CheckExpirationDate: IF=21, CASE=0, diagnostics=[]
- Codeunit 22 / GetGLSetup: IF=2, CASE=0, diagnostics=[]
- Codeunit 22 / GetMfgSetup: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / GetInvtSetup: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / UndoQuantityPosting: IF=9, CASE=0, diagnostics=[]
- Codeunit 22 / InitCorrItemLedgEntry: IF=4, CASE=0, diagnostics=[]
- Codeunit 22 / InsertCorrValueEntry: IF=3, CASE=0, diagnostics=[]
- Codeunit 22 / UpdateOrigAppliedFromEntry: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / GetLocation: IF=2, CASE=0, diagnostics=[]
- Codeunit 22 / CheckItemTracking: IF=5, CASE=0, diagnostics=[]
- Codeunit 22 / CheckItemTrackingInfo: IF=10, CASE=0, diagnostics=[]
- Codeunit 22 / InsertTempTrkgSpecification: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / SetItemAdjmtProp: IF=7, CASE=0, diagnostics=[]
- Codeunit 22 / SetOrderAdjmtProp: IF=6, CASE=1, diagnostics=[]
- Codeunit 22 / InsertBalanceExpCostRevEntry: IF=3, CASE=0, diagnostics=[]
- Codeunit 22 / CalcRevExpCostToBalance: IF=3, CASE=0, diagnostics=[]
- Codeunit 22 / InsertPostValueEntryToGL: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / MoveApplication: IF=3, CASE=0, diagnostics=[]
- Codeunit 22 / CheckApplication: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / CheckApplFromInProduction: IF=3, CASE=0, diagnostics=[]
- Codeunit 22 / RedoApplications: IF=3, CASE=0, diagnostics=[]
- Codeunit 22 / UpdateValuedByAverageCost: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / CostAdjust: IF=2, CASE=0, diagnostics=[]
- Codeunit 22 / TouchEntry: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / TouchItemEntryCost: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / GetMaxAppliedValuationdate: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / Max: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / SetValuationDateAllValueEntrie: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / InsertCountryCode: IF=4, CASE=0, diagnostics=[]
- Codeunit 22 / ReservationPreventsApplication: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / CheckItemTrackingOfComp: IF=2, CASE=0, diagnostics=[]
- Codeunit 22 / MaxConsumptionValuationDate: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / CorrectOutputValuationDate: IF=4, CASE=0, diagnostics=[]
- Codeunit 22 / UpdateOutputEntryAndChain: IF=4, CASE=0, diagnostics=[]
- Codeunit 22 / GetSourceNo: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / InsertAsmItemEntryRelation: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / VerifyInvoicedQty: IF=4, CASE=0, diagnostics=[]
- Codeunit 22 / TransReserveFromJobPlanningLine: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / ItemUsedInConsumptionAndOutput: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / SetupTempSplitItemJnlLine: IF=8, CASE=0, diagnostics=[]
- Codeunit 22 / ReservationExists: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / InsertOwnership: IF=8, CASE=0, diagnostics=[]
- Codeunit 22 / CheckRemainingQty: IF=1, CASE=0, diagnostics=[]
- Codeunit 22 / CopyCommentLines: IF=1, CASE=0, diagnostics=[]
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
- Codeunit 7313 / Code: IF=27, CASE=0, diagnostics=[]
- Codeunit 7313 / InsertBreakPackageLines: IF=1, CASE=0, diagnostics=[]
- Codeunit 7313 / CreateNewWhseActivity: IF=9, CASE=1, diagnostics=[]
- Codeunit 7313 / AssignPlaceBinZone: IF=2, CASE=0, diagnostics=[]
- Codeunit 7313 / FindBinContent: IF=4, CASE=0, diagnostics=[]
- Codeunit 7313 / FindBin: IF=6, CASE=0, diagnostics=[]
- Codeunit 7313 / CalcQtyToPutAway: IF=5, CASE=0, diagnostics=[]
- Codeunit 7313 / CalcAvailCubageAndWeight: IF=6, CASE=0, diagnostics=[]
- Codeunit 7313 / GetSpecEquipmentCode: IF=4, CASE=1, diagnostics=[]
- Codeunit 7313 / GetLocation: IF=1, CASE=0, diagnostics=[]
- Codeunit 7313 / GetBin: IF=1, CASE=0, diagnostics=[]
- Codeunit 7313 / GetItemAndSKU: IF=3, CASE=0, diagnostics=[]
- Codeunit 7313 / GetWarehouseClassCode: IF=2, CASE=0, diagnostics=[]
- Codeunit 7313 / GetPutAwayUOM: IF=7, CASE=0, diagnostics=[]
- Codeunit 7313 / GetPutAwayTemplate: IF=9, CASE=0, diagnostics=[]
- Codeunit 7313 / GetFirstPutAwayDocument: IF=1, CASE=0, diagnostics=[]
- Codeunit 7313 / GetNextPutAwayDocument: IF=1, CASE=0, diagnostics=[]
- Codeunit 7313 / GetQtyHandledBase: IF=1, CASE=0, diagnostics=[]
- Codeunit 7313 / MakeCrossDockPutAway: IF=8, CASE=0, diagnostics=[]
- Codeunit 7313 / IsFloatingBin: IF=2, CASE=0, diagnostics=[]

## Guarded ledger/record effects (static provenance, not execution)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines -> Table 252.TESTFIELD [guards: unavailable] (target source line 5307, static only)
- Codeunit 90:263 -> Codeunit 90.CopyAndCheckItemCharge -> Table 39.TESTFIELD [guards: unavailable] (target source line 4477, static only)
- Codeunit 90:263 -> Codeunit 90.CopyAndCheckItemCharge -> Table 39.TESTFIELD [guards: unavailable] (target source line 4485, static only)
- Codeunit 90:283 -> Codeunit 90.CheckWarehouse -> Table 14.TESTFIELD [guards: unavailable] (target source line 4737, static only)
- Codeunit 90:300 -> Codeunit 90.CheckWarehouse -> Table 14.TESTFIELD [guards: unavailable] (target source line 4737, static only)
- Codeunit 90:425 -> Codeunit 70 -> Table 93.TESTFIELD [guards: unavailable] (target source line 91, static only)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> Table 38.TESTFIELD [guards: unavailable] (target source line 5715, static only)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> Table 38.TESTFIELD [guards: unavailable] (target source line 5716, static only)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> Table 39.TESTFIELD [guards: unavailable] (target source line 5717, static only)
- Codeunit 90:1144 -> Codeunit 90.PostItemChargePerRetShpt -> Table 6651.TESTFIELD [guards: unavailable] (target source line 2694, static only)
- Codeunit 90:1149 -> Codeunit 90.PostItemChargePerSalesShpt -> Table 111.TESTFIELD [guards: unavailable] (target source line 2894, static only)
- Codeunit 90:1154 -> Codeunit 90.PostItemChargePerRetRcpt -> Table 6661.TESTFIELD [guards: unavailable] (target source line 2957, static only)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> Table 252.TESTFIELD [guards: unavailable] (target source line 3187, static only)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> Table 252.TESTFIELD [guards: unavailable] (target source line 3190, static only)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> Table 252.TESTFIELD [guards: unavailable] (target source line 3261, static only)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> Table 252.TESTFIELD [guards: unavailable] (target source line 3264, static only)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> Table 252.TESTFIELD [guards: unavailable] (target source line 3336, static only)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> Table 252.TESTFIELD [guards: unavailable] (target source line 3344, static only)
- Codeunit 90:2464 -> Codeunit 90.PostItemChargePerOrder -> Table 39.TESTFIELD [guards: (if_true: (Type = Type::Item) AND PurchHeader.Invoice) AND (if_true: (ItemChargePurchLine."Qty. to Invoice" <> 0) OR
                 (ABS(ItemChargePurchLine."Qty. Assigned") < ABS(ItemChargePurchLine."Quantity Invoiced")))] (target source line 2486, static only)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines -> Table 252.TESTFIELD [guards: (if_true: QtyType = QtyType::Invoicing)] (target source line 5307, static only)
- Codeunit 90:3851 -> Codeunit 90.InvoiceRounding -> Table 4.TESTFIELD [guards: (if_false: RoundingLineInserted) AND (if_true: LastLineRetrieved AND PurchSetup."Invoice Rounding")] (target source line 3682, static only)
- Codeunit 90:3851 -> Codeunit 90.InvoiceRounding -> Table 93.TESTFIELD [guards: (if_false: RoundingLineInserted) AND (if_true: LastLineRetrieved AND PurchSetup."Invoice Rounding")] (target source line 3693, static only)
- Codeunit 90:3957 -> Codeunit 90.TestDeleteHeader -> Table 242.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3867, static only)
- Codeunit 90:4648 -> Codeunit 90.CopyAndCheckItemCharge -> Table 39.TESTFIELD [guards: (if_true: QtyLeftToAssign)] (target source line 4477, static only)
- Codeunit 90:4648 -> Codeunit 90.CopyAndCheckItemCharge -> Table 39.TESTFIELD [guards: (if_true: QtyLeftToAssign)] (target source line 4485, static only)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> Table 93.TESTFIELD [guards: unavailable] (target source line 91, static only)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 39.VALIDATE [guards: no_enclosing_branch_identified] (target source line 238, static only)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 39.VALIDATE [guards: no_enclosing_branch_identified] (target source line 242, static only)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 39.VALIDATE [guards: no_enclosing_branch_identified] (target source line 252, static only)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 39.VALIDATE [guards: no_enclosing_branch_identified] (target source line 256, static only)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 37.VALIDATE [guards: no_enclosing_branch_identified] (target source line 273, static only)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 37.VALIDATE [guards: no_enclosing_branch_identified] (target source line 277, static only)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 37.VALIDATE [guards: no_enclosing_branch_identified] (target source line 287, static only)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 37.VALIDATE [guards: no_enclosing_branch_identified] (target source line 291, static only)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 5741.VALIDATE [guards: no_enclosing_branch_identified] (target source line 307, static only)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 5741.VALIDATE [guards: no_enclosing_branch_identified] (target source line 315, static only)
- Codeunit 5760:434 -> Codeunit 5760.PostUpdatePenerimaan -> Table 50032.VALIDATE [guards: no_enclosing_branch_identified] (target source line 826, static only)
- Codeunit 5760:434 -> Codeunit 5760.PostUpdatePenerimaan -> Table 50032.VALIDATE [guards: no_enclosing_branch_identified] (target source line 827, static only)
- Codeunit 5760:765 -> Codeunit 7313 -> Table 5767.VALIDATE [guards: no_enclosing_branch_identified] (target source line 332, static only)
- Codeunit 5760:765 -> Codeunit 7313 -> Table 5767.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 345, static only)
- Codeunit 5760:765 -> Codeunit 7313 -> Table 5766.VALIDATE [guards: no_enclosing_branch_identified] (target source line 390, static only)
- Codeunit 5760:765 -> Codeunit 7313 -> Table 5766.INSERT [guards: no_enclosing_branch_identified] (target source line 397, static only)
- Codeunit 12:135 -> Codeunit 12.InitAmounts -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 211, static only)
- Codeunit 12:185 -> Codeunit 12.PostGLAcc -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 753, static only)
- Codeunit 12:187 -> Codeunit 12.PostCust -> Table 18.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 796, static only)
- Codeunit 12:189 -> Codeunit 12.PostVend -> Table 23.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 876, static only)
- Codeunit 12:191 -> Codeunit 12.PostBankAcc -> Table 270.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 946, static only)
- Codeunit 12:191 -> Codeunit 12.PostBankAcc -> Table 270.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 948, static only)
- Codeunit 12:191 -> Codeunit 12.PostBankAcc -> Table 270.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 953, static only)
- Codeunit 12:191 -> Codeunit 12.PostBankAcc -> Table 277.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1041, static only)
- Codeunit 12:195 -> Codeunit 12.PostICPartner -> Table 413.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1135, static only)
- Codeunit 12:195 -> Codeunit 12.PostICPartner -> Table 413.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1138, static only)
- Codeunit 12:748 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1351, static only)
- Codeunit 12:748 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1352, static only)
- Codeunit 12:1065 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1351, static only)
- Codeunit 12:1065 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1352, static only)
- Codeunit 12:1088 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: "Original General Journal Line")] (target source line 1351, static only)
- Codeunit 12:1088 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: "Original General Journal Line")] (target source line 1352, static only)
- Codeunit 12:1091 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_false: "Original General Journal Line")] (target source line 1351, static only)
- Codeunit 12:1091 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_false: "Original General Journal Line")] (target source line 1352, static only)
- Codeunit 12:1208 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4372, static only)
- Codeunit 12:1208 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4373, static only)
- Codeunit 12:1208 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4374, static only)
- Codeunit 12:1227 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4372, static only)
- Codeunit 12:1227 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4373, static only)
- Codeunit 12:1227 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4374, static only)
- Codeunit 12:1381 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: UseAmtAddCurr)] (target source line 1351, static only)
- Codeunit 12:1381 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: UseAmtAddCurr)] (target source line 1352, static only)
- Codeunit 12:1383 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_false: UseAmtAddCurr)] (target source line 1351, static only)
- Codeunit 12:1383 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_false: UseAmtAddCurr)] (target source line 1352, static only)
- Codeunit 12:1394 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1351, static only)
- Codeunit 12:1394 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1352, static only)
- Codeunit 12:1424 -> Codeunit 12.HandleAddCurrResidualGLEntry -> Table 15.TESTFIELD [guards: (if_true: CalcAddCurrResiduals)] (target source line 4346, static only)
- Codeunit 12:1424 -> Codeunit 12.HandleAddCurrResidualGLEntry -> Table 15.TESTFIELD [guards: (if_true: CalcAddCurrResiduals)] (target source line 4347, static only)
- Codeunit 12:1432 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: UseAmountAddCurr)] (target source line 1351, static only)
- Codeunit 12:1432 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: UseAmountAddCurr)] (target source line 1352, static only)
- Codeunit 12:1434 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_false: UseAmountAddCurr)] (target source line 1351, static only)
- Codeunit 12:1434 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_false: UseAmountAddCurr)] (target source line 1352, static only)
- Codeunit 12:1444 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1351, static only)
- Codeunit 12:1444 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1352, static only)
- Codeunit 12:1454 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1351, static only)
- Codeunit 12:1454 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1352, static only)
- Codeunit 12:1462 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1351, static only)
- Codeunit 12:1462 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1352, static only)
- Codeunit 12:1474 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1351, static only)
- Codeunit 12:1474 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1352, static only)
- Codeunit 12:1487 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1351, static only)
- Codeunit 12:1487 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1352, static only)
- Codeunit 12:2356 -> Codeunit 12.PrepareTempCustLedgEntry -> Table 21.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 2528, static only)
- Codeunit 12:2738 -> Codeunit 12.PostDtldCustVATAdjustment -> Table 325.TESTFIELD [guards: (case_arm: "Entry Type" = "Entry Type"::"Payment Discount (VAT Adjustment)",
          "Entry Type"::"Payment Tolerance (VAT Adjustment)",
          "Entry Type"::"Payment Discount Tolerance (VAT Adjustment)") AND (if_true: Unapply)] (target source line 3329, static only)
- Codeunit 12:2874 -> Codeunit 12.PrepareTempVendLedgEntry -> Table 25.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3039, static only)
- Codeunit 12:3246 -> Codeunit 12.PostDtldVendVATAdjustment -> Table 325.TESTFIELD [guards: (case_arm: "Entry Type" = "Entry Type"::"Payment Discount (VAT Adjustment)",
          "Entry Type"::"Payment Tolerance (VAT Adjustment)",
          "Entry Type"::"Payment Discount Tolerance (VAT Adjustment)") AND (if_true: Unapply)] (target source line 3364, static only)
- Codeunit 12:3246 -> Codeunit 12.PostDtldVendVATAdjustment -> Table 325.TESTFIELD [guards: (case_arm: "Entry Type" = "Entry Type"::"Payment Discount (VAT Adjustment)",
          "Entry Type"::"Payment Tolerance (VAT Adjustment)",
          "Entry Type"::"Payment Discount Tolerance (VAT Adjustment)") AND (if_true: Unapply)] (target source line 3371, static only)
- Codeunit 12:3682 -> Codeunit 12.PostUnapply -> Table 254.TESTFIELD [guards: (if_true: DtldCustLedgEntry."Transaction No." <> 0)] (target source line 4001, static only)
- Codeunit 12:3829 -> Codeunit 12.PostUnapply -> Table 254.TESTFIELD [guards: (if_true: DtldVendLedgEntry."Transaction No." <> 0)] (target source line 4001, static only)
- Codeunit 12:3934 -> Codeunit 12.CalcAddCurrForUnapplication -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4041, static only)
- Codeunit 12:3956 -> Codeunit 12.CalcAddCurrForUnapplication -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4041, static only)
- Codeunit 12:3996 -> Codeunit 12.CalcAddCurrForUnapplication -> Table 4.TESTFIELD [guards: (if_true: VATEntry.FINDSET) AND (if_true: VATEntry."Unrealized VAT Entry No." <> 0) AND (if_false: VATPostingSetup."VAT Calculation Type" IN
                 [VATPostingSetup."VAT Calculation Type"::"Normal VAT",
                  VATPostingSetup."VAT Calculation Type"::"Full VAT"]) AND (if_true: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT")] (target source line 4041, static only)
- Codeunit 12:3999 -> Codeunit 12.CalcAddCurrForUnapplication -> Table 4.TESTFIELD [guards: (if_true: VATEntry.FINDSET) AND (if_true: VATEntry."Unrealized VAT Entry No." <> 0) AND (if_false: VATPostingSetup."VAT Calculation Type" IN
                 [VATPostingSetup."VAT Calculation Type"::"Normal VAT",
                  VATPostingSetup."VAT Calculation Type"::"Full VAT"]) AND (if_true: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT")] (target source line 4041, static only)
- Codeunit 12:4688 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: NOT PostDtldAdjustment(
           GenJnlLine,GLEntry,AdjAmount,
           TotalAmountLCY,TotalAmountAddCurr,GLAccNo,
           GetAdjAmountOffset(TotalAmountLCY,TotalAmountAddCurr)))] (target source line 1351, static only)
- Codeunit 12:4688 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: NOT PostDtldAdjustment(
           GenJnlLine,GLEntry,AdjAmount,
           TotalAmountLCY,TotalAmountAddCurr,GLAccNo,
           GetAdjAmountOffset(TotalAmountLCY,TotalAmountAddCurr)))] (target source line 1352, static only)
- Codeunit 12:4700 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: (GenJnlLine."Bal. Account No." <> '') AND
         ((AdjAmount[ArrayIndex] <> 0) OR (AdjAmount[ArrayIndex + 1] <> 0)) AND
         ((TotalAmountLCY + AdjAmount[ArrayIndex] <> 0) OR (TotalAmountAddCurr + AdjAmount[ArrayIndex + 1] <> 0)))] (target source line 1351, static only)
- Codeunit 12:4700 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: (GenJnlLine."Bal. Account No." <> '') AND
         ((AdjAmount[ArrayIndex] <> 0) OR (AdjAmount[ArrayIndex + 1] <> 0)) AND
         ((TotalAmountLCY + AdjAmount[ArrayIndex] <> 0) OR (TotalAmountAddCurr + AdjAmount[ArrayIndex + 1] <> 0)))] (target source line 1352, static only)
- Codeunit 12:4860 -> Codeunit 12.CalcAddCurrForUnapplication -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4041, static only)
- Codeunit 22:136 -> Codeunit 22.SetupSplitJnlLine -> Table 27.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3393, static only)
- Codeunit 22:136 -> Codeunit 22.SetupSplitJnlLine -> Table 27.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3405, static only)
- Codeunit 22:136 -> Codeunit 22.SetupSplitJnlLine -> Table 6502.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3406, static only)
- Codeunit 22:349 -> Codeunit 22.CheckItemTrackingOfComp -> Table 83.TESTFIELD [guards: (if_true: FINDSET) AND (if_true: LastLoop) AND (if_true: TempHandlingSpecification.FINDSET)] (target source line 4561, static only)
- Codeunit 22:349 -> Codeunit 22.CheckItemTrackingOfComp -> Table 83.TESTFIELD [guards: (if_true: FINDSET) AND (if_true: LastLoop) AND (if_true: TempHandlingSpecification.FINDSET)] (target source line 4563, static only)
- Codeunit 22:362 -> Codeunit 22.CheckItemTrackingOfComp -> Table 83.TESTFIELD [guards: (if_true: FINDSET) AND (if_false: LastLoop) AND (if_false: TempHandlingSpecification.FINDFIRST)] (target source line 4561, static only)
- Codeunit 22:362 -> Codeunit 22.CheckItemTrackingOfComp -> Table 83.TESTFIELD [guards: (if_true: FINDSET) AND (if_false: LastLoop) AND (if_false: TempHandlingSpecification.FINDFIRST)] (target source line 4563, static only)
- Codeunit 22:482 -> Codeunit 22.ApplyCapNeed -> Table 5410.MODIFYALL [guards: (if_false: "Item Shpt. Entry No." <> 0) AND (if_true: ProdOrderRtngLine.FINDFIRST)] (target source line 699, static only)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1474, static only)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1475, static only)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1485, static only)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1520, static only)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1521, static only)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1522, static only)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1537, static only)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1538, static only)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1540, static only)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1541, static only)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1544, static only)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1545, static only)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1549, static only)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1551, static only)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1564, static only)
- Codeunit 22:1089 -> Codeunit 22.PostFlushedConsump -> Table 27.TESTFIELD [guards: (if_true: FINDSET)] (target source line 1122, static only)
- Codeunit 22:1169 -> Codeunit 22.SetupSplitJnlLine -> Table 27.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3393, static only)
- Codeunit 22:1169 -> Codeunit 22.SetupSplitJnlLine -> Table 27.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3405, static only)
- Codeunit 22:1169 -> Codeunit 22.SetupSplitJnlLine -> Table 6502.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3406, static only)
- Codeunit 22:1312 -> Codeunit 22.UpdateValuedByAverageCost -> Table 5802.MODIFYALL [guards: (if_true: Item."Costing Method" = Item."Costing Method"::Average) AND (if_true: Application.Fixed)] (target source line 4396, static only)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1474, static only)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1475, static only)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1485, static only)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1520, static only)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1521, static only)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1522, static only)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1537, static only)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1538, static only)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1540, static only)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1541, static only)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1544, static only)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1545, static only)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1549, static only)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1551, static only)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1564, static only)
- Codeunit 22:1384 -> Codeunit 22.GetValuationDate -> Table 5802.MODIFYALL [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 2966, static only)
- Codeunit 22:1391 -> Codeunit 22.UpdateValuedByAverageCost -> Table 5802.MODIFYALL [guards: (if_true: ApplyWith <> 0) AND (if_true: ItemApplnEntry.Fixed AND (ItemApplnEntry.CostReceiver <> 0)) AND (if_true: Item.GET(ItemLedgEntry."Item No.")) AND (if_true: Item."Costing Method" = Item."Costing Method"::Average)] (target source line 4396, static only)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1474, static only)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1475, static only)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1485, static only)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1520, static only)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1521, static only)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1522, static only)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1537, static only)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1538, static only)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1540, static only)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1541, static only)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1544, static only)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1545, static only)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1549, static only)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1551, static only)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1564, static only)
- Codeunit 22:1401 -> Codeunit 22.GetValuationDate -> Table 5802.MODIFYALL [guards: (if_false: ApplyWith <> 0)] (target source line 2966, static only)
- Codeunit 22:1560 -> Codeunit 22.MoveApplication -> Table 32.TESTFIELD [guards: (if_true: StartApplication) AND (if_true: ItemLedgEntry."Applies-to Entry" <> 0) AND (if_true: FirstApplication) AND (if_true: NOT (OldItemLedgEntry.Open AND
                       (ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") >=
                        ABS(ItemLedgEntry."Remaining Quantity" - ItemLedgEntry."Reserved Quantity")))) AND (if_true: (ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") <=
                     ABS(ItemLedgEntry."Remaining Quantity" - ItemLedgEntry."Reserved Quantity")))] (target source line 4287, static only)
- Codeunit 22:1717 -> Codeunit 22.GetValuationDate -> Table 5802.MODIFYALL [guards: no_enclosing_branch_identified] (target source line 2966, static only)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1474, static only)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1475, static only)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1485, static only)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1520, static only)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1521, static only)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1522, static only)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1537, static only)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1538, static only)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1540, static only)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1541, static only)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1544, static only)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1545, static only)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1549, static only)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1551, static only)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1564, static only)
- Codeunit 22:2771 -> Codeunit 22.UpdateValuationDate -> Table 5802.MODIFYALL [guards: no_enclosing_branch_identified] (target source line 3044, static only)
- Codeunit 22:2991 -> Codeunit 22.UpdateValuationDate -> Table 5802.MODIFYALL [guards: (if_true: DirCostValueEntry."Valuation Date" < FromValuationDate)] (target source line 3044, static only)
- Codeunit 22:3019 -> Codeunit 22.UpdateValuationDate -> Table 5802.MODIFYALL [guards: (if_true: DirCostValueEntry."Valuation Date" < FromValuationDate)] (target source line 3044, static only)
- Codeunit 22:3026 -> Codeunit 22.UpdateValuationDate -> Table 5802.MODIFYALL [guards: (if_false: DirCostValueEntry."Valuation Date" < FromValuationDate) AND (if_true: FromValuationDate < DirCostValueEntry."Valuation Date")] (target source line 3044, static only)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6504.TESTFIELD [guards: (if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (target source line 3947, static only)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6504.TESTFIELD [guards: (if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (target source line 3951, static only)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6504.TESTFIELD [guards: (if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (target source line 3957, static only)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6504.TESTFIELD [guards: (if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (target source line 3962, static only)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6505.TESTFIELD [guards: (if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (target source line 3969, static only)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6505.TESTFIELD [guards: (if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (target source line 3973, static only)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6505.TESTFIELD [guards: (if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (target source line 3979, static only)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6505.TESTFIELD [guards: (if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (target source line 3984, static only)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1474, static only)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1475, static only)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1485, static only)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1520, static only)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1521, static only)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1522, static only)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1537, static only)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1538, static only)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1540, static only)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1541, static only)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1544, static only)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1545, static only)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1549, static only)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1551, static only)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1564, static only)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> Table 93.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 91, static only)

## Callsite path conditions (static branch containment only)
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
- Codeunit 90:2441 -> Codeunit 7301 [(if_true: PostWhseJnlLine)] (static containment, satisfiability unknown)
- Codeunit 90:2442 -> Codeunit 90.RevertWarehouseEntry [(if_true: PostWhseJnlLine)] (static containment, satisfiability unknown)
- Codeunit 90:2443 -> Codeunit 7301 [(if_true: PostWhseJnlLine) AND (if_true: RevertWarehouseEntry(TempWhseJnlLine2,"Job No.",PostJobConsumptionBeforePurch))] (static containment, satisfiability unknown)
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
- Codeunit 5760:122 -> Codeunit 5760.CreatePutAwayDoc [(if_true: PutAwayRequired AND NOT Location."Use Put-away Worksheet")] (static containment, satisfiability unknown)
- Codeunit 5760:575 -> Codeunit 5760.InsertTempWhseJnlLine [(if_true: Location."Bin Mandatory")] (static containment, satisfiability unknown)
- Codeunit 5760:589 -> Codeunit 7301 [(if_true: Location."Bin Mandatory") AND (if_true: TempWhseJnlLine2.FIND('-'))] (static containment, satisfiability unknown)
- Codeunit 5760:657 -> Codeunit 5760.GetItemUnitOfMeasure2 [(if_true: Location."Directed Put-away and Pick")] (static containment, satisfiability unknown)
- Codeunit 12:154 -> Codeunit 12.StartPosting [(if_true: NextEntryNo = 0)] (static containment, satisfiability unknown)
- Codeunit 12:156 -> Codeunit 12.ContinuePosting [(if_false: NextEntryNo = 0)] (static containment, satisfiability unknown)
- Codeunit 12:166 -> Codeunit 12.ExchangeAccounts [(if_true: "Account No." <> '') AND (if_true: ("Bal. Account No." <> '') AND
             (NOT "System-Created Entry") AND
             ("Account Type" IN
              ["Account Type"::Customer,
               "Account Type"::Vendor,
               "Account Type"::"Fixed Asset"]))] (static containment, satisfiability unknown)
- Codeunit 12:167 -> Codeunit 12.PostGenJnlLine [(if_true: "Account No." <> '')] (static containment, satisfiability unknown)
- Codeunit 12:171 -> Codeunit 12.ExchangeAccounts [(if_true: "Bal. Account No." <> '')] (static containment, satisfiability unknown)
- Codeunit 12:172 -> Codeunit 12.PostGenJnlLine [(if_true: "Bal. Account No." <> '')] (static containment, satisfiability unknown)
- Codeunit 12:265 -> Codeunit 12.CalcLCYToAddCurr [(case_arm: "VAT Posting" = "VAT Posting"::"Automatic VAT Entry") AND (case_arm: "VAT Calculation Type" = "VAT Calculation Type"::"Normal VAT") AND (if_true: "VAT Difference" <> 0) AND (if_false: "Source Currency Code" = AddCurrencyCode)] (static containment, satisfiability unknown)
- Codeunit 12:278 -> Codeunit 12.CalcLCYToAddCurr [(case_arm: "VAT Posting" = "VAT Posting"::"Automatic VAT Entry") AND (case_arm: "VAT Calculation Type" = "VAT Calculation Type"::"Normal VAT") AND (if_false: "VAT Difference" <> 0) AND (if_false: "Source Currency Code" = AddCurrencyCode)] (static containment, satisfiability unknown)
- Codeunit 12:289 -> Codeunit 12.CalcLCYToAddCurr [(case_arm: "VAT Posting" = "VAT Posting"::"Automatic VAT Entry") AND (case_arm: "VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") AND (case_arm: "Gen. Posting Type" = "Gen. Posting Type"::Purchase) AND (if_true: "VAT Difference" <> 0) AND (if_false: "Source Currency Code" = AddCurrencyCode)] (static containment, satisfiability unknown)
- Codeunit 12:301 -> Codeunit 12.CalcLCYToAddCurr [(case_arm: "VAT Posting" = "VAT Posting"::"Automatic VAT Entry") AND (case_arm: "VAT Calculation Type" = "VAT Calculation Type"::"Reverse Charge VAT") AND (case_arm: "Gen. Posting Type" = "Gen. Posting Type"::Purchase) AND (if_false: "VAT Difference" <> 0) AND (if_false: "Source Currency Code" = AddCurrencyCode)] (static containment, satisfiability unknown)
- Codeunit 12:329 -> Codeunit 12.CalcLCYToAddCurr [(case_arm: "VAT Posting" = "VAT Posting"::"Automatic VAT Entry") AND (case_arm: "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") AND (if_false: "Source Currency Code" = AddCurrencyCode)] (static containment, satisfiability unknown)
- Codeunit 12:354 -> Codeunit 12.CalcLCYToAddCurr [(case_arm: "VAT Posting" = "VAT Posting"::"Automatic VAT Entry") AND (case_arm: "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") AND (if_false: "Source Currency Code" = AddCurrencyCode)] (static containment, satisfiability unknown)
- Codeunit 12:365 -> Codeunit 12.CalcLCYToAddCurr [(case_arm: "VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND (if_true: "Gen. Posting Type" <> "Gen. Posting Type"::Settlement) AND (if_false: "Source Currency Code" = AddCurrencyCode)] (static containment, satisfiability unknown)
- Codeunit 12:434 -> Codeunit 12.InsertVAT [(if_true: ("VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND
                 ("Gen. Posting Type" = "Gen. Posting Type"::Settlement))] (static containment, satisfiability unknown)
- Codeunit 12:438 -> Codeunit 12.Fn_CalcAddCurrFactor [(if_true: ("VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND
                 ("Gen. Posting Type" = "Gen. Posting Type"::Settlement))] (static containment, satisfiability unknown)
- Codeunit 12:446 -> Codeunit 12.CalcLCYToAddCurr [(if_false: ("VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND
                 ("Gen. Posting Type" = "Gen. Posting Type"::Settlement))] (static containment, satisfiability unknown)
- Codeunit 12:454 -> Codeunit 12.InsertVAT [(if_false: ("VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND
                 ("Gen. Posting Type" = "Gen. Posting Type"::Settlement))] (static containment, satisfiability unknown)
- Codeunit 12:459 -> Codeunit 12.InsertVAT [(if_false: ("VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND
                 ("Gen. Posting Type" = "Gen. Posting Type"::Settlement)) AND (if_true: TaxDetailFound)] (static containment, satisfiability unknown)
- Codeunit 12:463 -> Codeunit 12.Fn_CalcAddCurrFactor [(if_false: ("VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND
                 ("Gen. Posting Type" = "Gen. Posting Type"::Settlement)) AND (if_true: TaxDetailFound)] (static containment, satisfiability unknown)
- Codeunit 12:469 -> Codeunit 12.CalcLCYToAddCurr [(if_false: ("VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND
                 ("Gen. Posting Type" = "Gen. Posting Type"::Settlement))] (static containment, satisfiability unknown)
- Codeunit 12:470 -> Codeunit 12.CalcLCYToAddCurr [(if_false: ("VAT Posting" = "VAT Posting"::"Manual VAT Entry") AND
                 ("Gen. Posting Type" = "Gen. Posting Type"::Settlement))] (static containment, satisfiability unknown)
- Codeunit 12:480 -> Codeunit 12.InsertVAT [(if_true: TaxDetailFound)] (static containment, satisfiability unknown)
- Codeunit 12:484 -> Codeunit 12.Fn_CalcAddCurrFactor [(if_true: TaxDetailFound)] (static containment, satisfiability unknown)
- Codeunit 12:556 -> Codeunit 12.ExchangeAmtLCYToFCY2 [(if_true: AddCurrencyCode <> '') AND (if_true: AddCurrencyCode <> SrcCurrCode)] (static containment, satisfiability unknown)
- Codeunit 12:557 -> Codeunit 12.ExchangeAmtLCYToFCY2 [(if_true: AddCurrencyCode <> '') AND (if_true: AddCurrencyCode <> SrcCurrCode)] (static containment, satisfiability unknown)
- Codeunit 12:558 -> Codeunit 12.ExchangeAmtLCYToFCY2 [(if_true: AddCurrencyCode <> '') AND (if_true: AddCurrencyCode <> SrcCurrCode)] (static containment, satisfiability unknown)
- Codeunit 12:559 -> Codeunit 12.ExchangeAmtLCYToFCY2 [(if_true: AddCurrencyCode <> '') AND (if_true: AddCurrencyCode <> SrcCurrCode)] (static containment, satisfiability unknown)
- Codeunit 12:665 -> Codeunit 12.CreateGLEntry [(if_true: (GLEntryVATAmount <> 0) OR
           ((SrcCurrGLEntryVATAmt <> 0) AND (SrcCurrCode = AddCurrencyCode))) AND (case_arm: "Gen. Posting Type" = "Gen. Posting Type"::Purchase) AND (case_arm: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Normal VAT",
                VATPostingSetup."VAT Calculation Type"::"Full VAT")] (static containment, satisfiability unknown)
- Codeunit 12:669 -> Codeunit 12.CreateGLEntry [(if_true: (GLEntryVATAmount <> 0) OR
           ((SrcCurrGLEntryVATAmt <> 0) AND (SrcCurrCode = AddCurrencyCode))) AND (case_arm: "Gen. Posting Type" = "Gen. Posting Type"::Purchase) AND (case_arm: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT")] (static containment, satisfiability unknown)
- Codeunit 12:671 -> Codeunit 12.CreateGLEntry [(if_true: (GLEntryVATAmount <> 0) OR
           ((SrcCurrGLEntryVATAmt <> 0) AND (SrcCurrCode = AddCurrencyCode))) AND (case_arm: "Gen. Posting Type" = "Gen. Posting Type"::Purchase) AND (case_arm: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT")] (static containment, satisfiability unknown)
- Codeunit 12:676 -> Codeunit 12.InitGLEntryVAT [(if_true: (GLEntryVATAmount <> 0) OR
           ((SrcCurrGLEntryVATAmt <> 0) AND (SrcCurrCode = AddCurrencyCode))) AND (case_arm: "Gen. Posting Type" = "Gen. Posting Type"::Purchase) AND (case_arm: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Sales Tax") AND (if_true: "Use Tax")] (static containment, satisfiability unknown)
- Codeunit 12:678 -> Codeunit 12.InitGLEntryVAT [(if_true: (GLEntryVATAmount <> 0) OR
           ((SrcCurrGLEntryVATAmt <> 0) AND (SrcCurrCode = AddCurrencyCode))) AND (case_arm: "Gen. Posting Type" = "Gen. Posting Type"::Purchase) AND (case_arm: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Sales Tax") AND (if_true: "Use Tax")] (static containment, satisfiability unknown)
- Codeunit 12:681 -> Codeunit 12.InitGLEntryVAT [(if_true: (GLEntryVATAmount <> 0) OR
           ((SrcCurrGLEntryVATAmt <> 0) AND (SrcCurrCode = AddCurrencyCode))) AND (case_arm: "Gen. Posting Type" = "Gen. Posting Type"::Purchase) AND (case_arm: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Sales Tax") AND (if_false: "Use Tax")] (static containment, satisfiability unknown)
- Codeunit 12:688 -> Codeunit 12.CreateGLEntry [(if_true: (GLEntryVATAmount <> 0) OR
           ((SrcCurrGLEntryVATAmt <> 0) AND (SrcCurrCode = AddCurrencyCode))) AND (case_arm: "Gen. Posting Type" = "Gen. Posting Type"::Sale) AND (case_arm: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Normal VAT",
                VATPostingSetup."VAT Calculation Type"::"Full VAT")] (static containment, satisfiability unknown)
- Codeunit 12:693 -> Codeunit 12.InitGLEntryVAT [(if_true: (GLEntryVATAmount <> 0) OR
           ((SrcCurrGLEntryVATAmt <> 0) AND (SrcCurrCode = AddCurrencyCode))) AND (case_arm: "Gen. Posting Type" = "Gen. Posting Type"::Sale) AND (case_arm: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Sales Tax")] (static containment, satisfiability unknown)
- Codeunit 12:731 -> Codeunit 12.InsertGLEntry [(if_true: TempGLEntryVAT.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 12:808 -> Codeunit 12.CalcPmtTolerancePossible [(if_true: NOT Cust."Block Payment Tolerance")] (static containment, satisfiability unknown)
- Codeunit 12:832 -> Codeunit 12.IsNotPayment [ambiguous branch association]
- Codeunit 12:834 -> Codeunit 12.CheckSalesExtDocNo [ambiguous branch association]
- Codeunit 12:888 -> Codeunit 12.CalcPmtTolerancePossible [(if_true: NOT Vend."Block Payment Tolerance")] (static containment, satisfiability unknown)
- Codeunit 12:912 -> Codeunit 12.IsNotPayment [ambiguous branch association]
- Codeunit 12:914 -> Codeunit 12.CheckPurchExtDocNo [ambiguous branch association]
- Codeunit 12:1028 -> Codeunit 12.InitCheckLedgEntry [(if_true: (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check") AND "Check Printed") OR
           (("Check No." <> '') AND ("Bank Payment Type" = "Bank Payment Type"::"Manual Check"))) AND (case_arm: "Bank Payment Type" = "Bank Payment Type"::"Manual Check")] (static containment, satisfiability unknown)
- Codeunit 12:1088 -> Codeunit 12.InitGLEntry [(if_true: "Original General Journal Line")] (static containment, satisfiability unknown)
- Codeunit 12:1090 -> Codeunit 12.CheckNonAddCurrCodeOccurred [(if_false: "Original General Journal Line")] (static containment, satisfiability unknown)
- Codeunit 12:1091 -> Codeunit 12.InitGLEntry [(if_false: "Original General Journal Line")] (static containment, satisfiability unknown)
- Codeunit 12:1272 -> Codeunit 12.CustUnrealizedVAT [(if_true: CheckUnrealizedCust)] (static containment, satisfiability unknown)
- Codeunit 12:1276 -> Codeunit 12.VendUnrealizedVAT [(if_true: CheckUnrealizedVend)] (static containment, satisfiability unknown)
- Codeunit 12:1284 -> Codeunit 12.PostUnrealizedVAT [(if_true: CheckCurrentBalance AND (CurrentBalance = 0) OR NOT CheckCurrentBalance)] (static containment, satisfiability unknown)
- Codeunit 12:1362 -> Codeunit 12.CheckGLAccDimError [(if_true: GLAccNo <> '') AND (if_true: (NOT
            ((GLAccNo = GenJnlLine."Account No.") AND
             (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L Account")) OR
            ((GLAccNo = GenJnlLine."Bal. Account No.") AND
             (GenJnlLine."Bal. Account Type" = GenJnlLine."Bal. Account Type"::"G/L Account")))] (static containment, satisfiability unknown)
- Codeunit 12:1381 -> Codeunit 12.InitGLEntry [(if_true: UseAmtAddCurr)] (static containment, satisfiability unknown)
- Codeunit 12:1383 -> Codeunit 12.InitGLEntry [(if_false: UseAmtAddCurr)] (static containment, satisfiability unknown)
- Codeunit 12:1424 -> Codeunit 12.HandleAddCurrResidualGLEntry [(if_true: CalcAddCurrResiduals)] (static containment, satisfiability unknown)
- Codeunit 12:1432 -> Codeunit 12.InitGLEntry [(if_true: UseAmountAddCurr)] (static containment, satisfiability unknown)
- Codeunit 12:1434 -> Codeunit 12.InitGLEntry [(if_false: UseAmountAddCurr)] (static containment, satisfiability unknown)
- Codeunit 12:1593 -> Codeunit 12.CalcLCYToAddCurr [(if_false: NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode)] (static containment, satisfiability unknown)
- Codeunit 12:1596 -> Codeunit 12.CalcPmtDiscIfAdjVAT [(if_true: NOT GLSetup."Pmt. Disc. Excl. VAT" AND GLSetup."Adjust for Payment Disc." AND (PmtTolLCY <> 0))] (static containment, satisfiability unknown)
- Codeunit 12:1634 -> Codeunit 12.CalcLCYToAddCurr [(if_true: (PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,TRUE,TRUE) AND
          ((OldCVLedgEntryBuf2."Amount to Apply" = 0) OR PaymentExceedsLiability) OR
          (PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrec) AND (if_false: (NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) AND (AddCurrencyCode <> ''))] (static containment, satisfiability unknown)
- Codeunit 12:1639 -> Codeunit 12.CalcPmtDiscIfAdjVAT [(if_true: (PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,TRUE,TRUE) AND
          ((OldCVLedgEntryBuf2."Amount to Apply" = 0) OR PaymentExceedsLiability) OR
          (PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrec) AND (if_true: NOT GLSetup."Pmt. Disc. Excl. VAT" AND GLSetup."Adjust for Payment Disc." AND
           (PmtDiscLCY <> 0))] (static containment, satisfiability unknown)
- Codeunit 12:1674 -> Codeunit 12.CalcLCYToAddCurr [(if_false: (AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code"))] (static containment, satisfiability unknown)
- Codeunit 12:1705 -> Codeunit 12.InsertSummarizedVAT [(if_true: VATEntry2.FINDSET) AND (if_true: VATPostingSetup."Adjust for Payment Discount") AND (if_true: LastConnectionNo <> VATEntry2."Sales Tax Connection No.") AND (if_true: LastConnectionNo <> 0)] (static containment, satisfiability unknown)
- Codeunit 12:1708 -> Codeunit 12.CalcPmtDiscVATBases [(if_true: VATEntry2.FINDSET) AND (if_true: VATPostingSetup."Adjust for Payment Discount") AND (if_true: LastConnectionNo <> VATEntry2."Sales Tax Connection No.")] (static containment, satisfiability unknown)
- Codeunit 12:1715 -> Codeunit 12.CalcLCYToAddCurr [(if_true: VATEntry2.FINDSET) AND (if_true: VATPostingSetup."Adjust for Payment Discount") AND (if_true: LastConnectionNo <> VATEntry2."Sales Tax Connection No.")] (static containment, satisfiability unknown)
- Codeunit 12:1743 -> Codeunit 12.CalcPmtDiscVATAmounts [(if_true: VATEntry2.FINDSET) AND (if_true: VATPostingSetup."Adjust for Payment Discount")] (static containment, satisfiability unknown)
- Codeunit 12:1757 -> Codeunit 12.InsertPmtDiscVATForVATEntry [(if_true: VATEntry2.FINDSET) AND (if_true: VATPostingSetup."Adjust for Payment Discount") AND (if_true: VATEntry2.Type <> 0)] (static containment, satisfiability unknown)
- Codeunit 12:1763 -> Codeunit 12.InsertPmtDiscVATForGLEntry [(if_true: VATEntry2.FINDSET) AND (if_true: VATPostingSetup."Adjust for Payment Discount")] (static containment, satisfiability unknown)
- Codeunit 12:1773 -> Codeunit 12.InsertSummarizedVAT [(if_true: VATEntry2.FINDSET) AND (if_true: LastConnectionNo <> 0)] (static containment, satisfiability unknown)
- Codeunit 12:1798 -> Codeunit 12.CalcLCYToAddCurr [(if_false: NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode)] (static containment, satisfiability unknown)
- Codeunit 12:1801 -> Codeunit 12.CalcPmtDiscIfAdjVAT [(if_true: NOT GLSetup."Pmt. Disc. Excl. VAT" AND GLSetup."Adjust for Payment Disc." AND (PmtDiscTolLCY <> 0))] (static containment, satisfiability unknown)
- Codeunit 12:1872 -> Codeunit 12.CalcLCYToAddCurr [(case_arm: VATEntry2."VAT Calculation Type" = VATEntry2."VAT Calculation Type"::"Normal VAT",
        VATEntry2."VAT Calculation Type"::"Full VAT") AND (if_true: (VATEntry2.Amount + VATEntry2."Unrealized Amount" <> 0) OR
             (VATEntry2."Additional-Currency Amount" + VATEntry2."Add.-Currency Unrealized Amt." <> 0)) AND (if_false: (VATBaseAddCurr = 0) AND
               (VATEntry2."VAT Calculation Type" <> VATEntry2."VAT Calculation Type"::"Full VAT"))] (static containment, satisfiability unknown)
- Codeunit 12:1883 -> Codeunit 12.CalcLCYToAddCurr [(case_arm: VATEntry2."VAT Calculation Type" = VATEntry2."VAT Calculation Type"::"Reverse Charge VAT")] (static containment, satisfiability unknown)
- Codeunit 12:1889 -> Codeunit 12.CalcLCYToAddCurr [(case_arm: VATEntry2."VAT Calculation Type" = VATEntry2."VAT Calculation Type"::"Sales Tax") AND (if_true: (VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax")] (static containment, satisfiability unknown)
- Codeunit 12:1907 -> Codeunit 12.CalcLCYToAddCurr [(case_arm: VATEntry2."VAT Calculation Type" = VATEntry2."VAT Calculation Type"::"Sales Tax") AND (if_false: (VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax") AND (if_true: (VATEntry2.Amount + VATEntry2."Unrealized Amount" <> 0) OR
               (VATEntry2."Additional-Currency Amount" + VATEntry2."Add.-Currency Unrealized Amt." <> 0)) AND (if_false: VATBaseAddCurr = 0)] (static containment, satisfiability unknown)
- Codeunit 12:2006 -> Codeunit 12.InitGLEntryVAT [(case_arm: VATEntry2.Type = VATEntry2.Type::Purchase) AND (case_arm: VATEntry2."VAT Calculation Type" = VATEntry2."VAT Calculation Type"::"Normal VAT",
            VATEntry2."VAT Calculation Type"::"Full VAT")] (static containment, satisfiability unknown)
- Codeunit 12:2014 -> Codeunit 12.InitGLEntryVAT [(case_arm: VATEntry2.Type = VATEntry2.Type::Purchase) AND (case_arm: VATEntry2."VAT Calculation Type" = VATEntry2."VAT Calculation Type"::"Reverse Charge VAT")] (static containment, satisfiability unknown)
- Codeunit 12:2016 -> Codeunit 12.InitGLEntryVAT [(case_arm: VATEntry2.Type = VATEntry2.Type::Purchase) AND (case_arm: VATEntry2."VAT Calculation Type" = VATEntry2."VAT Calculation Type"::"Reverse Charge VAT")] (static containment, satisfiability unknown)
- Codeunit 12:2021 -> Codeunit 12.InitGLEntryVAT [(case_arm: VATEntry2.Type = VATEntry2.Type::Purchase) AND (case_arm: VATEntry2."VAT Calculation Type" = VATEntry2."VAT Calculation Type"::"Sales Tax") AND (if_true: VATEntry2."Use Tax")] (static containment, satisfiability unknown)
- Codeunit 12:2023 -> Codeunit 12.InitGLEntryVAT [(case_arm: VATEntry2.Type = VATEntry2.Type::Purchase) AND (case_arm: VATEntry2."VAT Calculation Type" = VATEntry2."VAT Calculation Type"::"Sales Tax") AND (if_true: VATEntry2."Use Tax")] (static containment, satisfiability unknown)
- Codeunit 12:2026 -> Codeunit 12.InitGLEntryVAT [(case_arm: VATEntry2.Type = VATEntry2.Type::Purchase) AND (case_arm: VATEntry2."VAT Calculation Type" = VATEntry2."VAT Calculation Type"::"Sales Tax") AND (if_false: VATEntry2."Use Tax")] (static containment, satisfiability unknown)
- Codeunit 12:2038 -> Codeunit 12.InitGLEntryVAT [(case_arm: VATEntry2.Type = VATEntry2.Type::Sale) AND (case_arm: VATEntry2."VAT Calculation Type" = VATEntry2."VAT Calculation Type"::"Normal VAT",
            VATEntry2."VAT Calculation Type"::"Full VAT")] (static containment, satisfiability unknown)
- Codeunit 12:2049 -> Codeunit 12.InitGLEntryVAT [(case_arm: VATEntry2.Type = VATEntry2.Type::Sale) AND (case_arm: VATEntry2."VAT Calculation Type" = VATEntry2."VAT Calculation Type"::"Sales Tax")] (static containment, satisfiability unknown)
- Codeunit 12:2102 -> Codeunit 12.ABSMin [(if_false: OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') AND (if_true: OldCVLedgEntryBuf2."Amount to Apply" <> 0)] (static containment, satisfiability unknown)
- Codeunit 12:2110 -> Codeunit 12.GetAppliedAmountFromBuffers [(if_false: OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') AND (if_true: OldCVLedgEntryBuf2."Amount to Apply" <> 0) AND (if_false: (PaymentToleranceMgt.CheckCalcPmtDisc(NewCVLedgEntryBuf,OldCVLedgEntryBuf2,ApplnRoundingPrecision,FALSE,FALSE) AND
              (ABS(OldCVLedgEntryBuf2."Amount to Apply") >=
               ABS(OldCVLedgEntryBuf2."Remaining Amount" - OldCVLedgEntryBuf2."Remaining Pmt. Disc. Possible")) AND
         )] (static containment, satisfiability unknown)
- Codeunit 12:2112 -> Codeunit 12.ABSMin [(if_false: OldCVLedgEntryBuf2.GETFILTER(Positive) <> '') AND (if_false: OldCVLedgEntryBuf2."Amount to Apply" <> 0)] (static containment, satisfiability unknown)
- Codeunit 12:2373 -> Codeunit 12.UpdateCalcInterest [(if_true: NOT OldCVLedgEntryBuf.Open)] (static containment, satisfiability unknown)
- Codeunit 12:2374 -> Codeunit 12.UpdateCalcInterest2 [(if_true: NOT OldCVLedgEntryBuf.Open)] (static containment, satisfiability unknown)
- Codeunit 12:2387 -> Codeunit 12.IsNotPayment [ambiguous branch association]
- Codeunit 12:2390 -> Codeunit 12.CustUnrealizedVAT [ambiguous branch association]
- Codeunit 12:2436 -> Codeunit 12.UpdateCalcInterest [(if_true: NOT NewCVLedgEntryBuf.Open)] (static containment, satisfiability unknown)
- Codeunit 12:2441 -> Codeunit 12.IsNotPayment [(if_true: GLSetup."Unrealized VAT" OR
         (GLSetup."Prepayment Unrealized VAT" AND NewCVLedgEntryBuf.Prepayment))] (static containment, satisfiability unknown)
- Codeunit 12:2472 -> Codeunit 12.StartPosting [(if_true: NextEntryNo = 0)] (static containment, satisfiability unknown)
- Codeunit 12:2474 -> Codeunit 12.ContinuePosting [(if_false: NextEntryNo = 0)] (static containment, satisfiability unknown)
- Codeunit 12:2613 -> Codeunit 12.InsertDtldCustLedgEntry [(if_true: DtldCVLedgEntryBuf.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 12:2616 -> Codeunit 12.UpdateTotalAmounts [(if_true: DtldCVLedgEntryBuf.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 12:2625 -> Codeunit 12.PostDtldCustLedgEntry [(if_true: DtldCVLedgEntryBuf.FINDSET) AND (if_true: ((DtldCVLedgEntryBuf."Amount (LCY)" <> 0) OR
              (DtldCVLedgEntryBuf."VAT Amount (LCY)" <> 0)) OR
             ((AddCurrencyCode <> '') AND (DtldCVLedgEntryBuf."Additional-Currency Amount" <> 0)))] (static containment, satisfiability unknown)
- Codeunit 12:2683 -> Codeunit 12.GetCurrency [(case_arm: "Entry Type" = "Entry Type"::"Unrealized Loss",
          "Entry Type"::"Unrealized Gain",
          "Entry Type"::"Realized Loss",
          "Entry Type"::"Realized Gain")] (static containment, satisfiability unknown)
- Codeunit 12:2684 -> Codeunit 12.CheckNonAddCurrCodeOccurred [(case_arm: "Entry Type" = "Entry Type"::"Unrealized Loss",
          "Entry Type"::"Unrealized Gain",
          "Entry Type"::"Realized Loss",
          "Entry Type"::"Realized Gain")] (static containment, satisfiability unknown)
- Codeunit 12:2738 -> Codeunit 12.PostDtldCustVATAdjustment [(case_arm: "Entry Type" = "Entry Type"::"Payment Discount (VAT Adjustment)",
          "Entry Type"::"Payment Tolerance (VAT Adjustment)",
          "Entry Type"::"Payment Discount Tolerance (VAT Adjustment)") AND (if_true: Unapply)] (static containment, satisfiability unknown)
- Codeunit 12:2783 -> Codeunit 12.InsertSummarizedVAT [(if_true: VATEntry2.FINDSET) AND (if_true: LastConnectionNo <> VATEntry2."Sales Tax Connection No.")] (static containment, satisfiability unknown)
- Codeunit 12:2830 -> Codeunit 12.InitGLEntryVAT [(if_true: VATEntry2.FINDSET) AND (if_true: VATPart > 0)] (static containment, satisfiability unknown)
- Codeunit 12:2832 -> Codeunit 12.InitGLEntryVATCopy [(if_true: VATEntry2.FINDSET) AND (if_true: VATPart > 0)] (static containment, satisfiability unknown)
- Codeunit 12:2835 -> Codeunit 12.PostUnrealVATEntry [(if_true: VATEntry2.FINDSET) AND (if_true: VATPart > 0)] (static containment, satisfiability unknown)
- Codeunit 12:2839 -> Codeunit 12.InsertSummarizedVAT [(if_true: VATEntry2.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 12:2901 -> Codeunit 12.IsNotPayment [ambiguous branch association]
- Codeunit 12:2904 -> Codeunit 12.VendUnrealizedVAT [ambiguous branch association]
- Codeunit 12:2952 -> Codeunit 12.IsNotPayment [(if_true: GLSetup."Unrealized VAT" OR
         (GLSetup."Prepayment Unrealized VAT" AND NewCVLedgEntryBuf.Prepayment))] (static containment, satisfiability unknown)
- Codeunit 12:2983 -> Codeunit 12.StartPosting [(if_true: NextEntryNo = 0)] (static containment, satisfiability unknown)
- Codeunit 12:2985 -> Codeunit 12.ContinuePosting [(if_false: NextEntryNo = 0)] (static containment, satisfiability unknown)
- Codeunit 12:3123 -> Codeunit 12.InsertDtldVendLedgEntry [(if_true: DtldCVLedgEntryBuf.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 12:3126 -> Codeunit 12.UpdateTotalAmounts [(if_true: DtldCVLedgEntryBuf.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 12:3135 -> Codeunit 12.PostDtldVendLedgEntry [(if_true: DtldCVLedgEntryBuf.FINDSET) AND (if_true: ((DtldCVLedgEntryBuf."Amount (LCY)" <> 0) OR
              (DtldCVLedgEntryBuf."VAT Amount (LCY)" <> 0)) OR
             ((AddCurrencyCode <> '') AND (DtldCVLedgEntryBuf."Additional-Currency Amount" <> 0)))] (static containment, satisfiability unknown)
- Codeunit 12:3193 -> Codeunit 12.GetCurrency [(case_arm: "Entry Type" = "Entry Type"::"Unrealized Loss",
          "Entry Type"::"Unrealized Gain",
          "Entry Type"::"Realized Loss",
          "Entry Type"::"Realized Gain")] (static containment, satisfiability unknown)
- Codeunit 12:3194 -> Codeunit 12.CheckNonAddCurrCodeOccurred [(case_arm: "Entry Type" = "Entry Type"::"Unrealized Loss",
          "Entry Type"::"Unrealized Gain",
          "Entry Type"::"Realized Loss",
          "Entry Type"::"Realized Gain")] (static containment, satisfiability unknown)
- Codeunit 12:3246 -> Codeunit 12.PostDtldVendVATAdjustment [(case_arm: "Entry Type" = "Entry Type"::"Payment Discount (VAT Adjustment)",
          "Entry Type"::"Payment Tolerance (VAT Adjustment)",
          "Entry Type"::"Payment Discount Tolerance (VAT Adjustment)") AND (if_true: Unapply)] (static containment, satisfiability unknown)
- Codeunit 12:3268 -> Codeunit 12.CollectAdjustment [(if_true: NOT Unapply)] (static containment, satisfiability unknown)
- Codeunit 12:3276 -> Codeunit 12.CollectAdjustment [(if_true: NOT Unapply)] (static containment, satisfiability unknown)
- Codeunit 12:3294 -> Codeunit 12.CollectAdjustment [(if_true: NOT Unapply)] (static containment, satisfiability unknown)
- Codeunit 12:3300 -> Codeunit 12.CollectAdjustment [(if_true: NOT Unapply)] (static containment, satisfiability unknown)
- Codeunit 12:3330 -> Codeunit 12.CreateGLEntry [(case_arm: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Normal VAT",
          VATPostingSetup."VAT Calculation Type"::"Full VAT")] (static containment, satisfiability unknown)
- Codeunit 12:3339 -> Codeunit 12.CreateGLEntry [(case_arm: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Sales Tax")] (static containment, satisfiability unknown)
- Codeunit 12:3365 -> Codeunit 12.CreateGLEntry [(case_arm: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Normal VAT",
          VATPostingSetup."VAT Calculation Type"::"Full VAT")] (static containment, satisfiability unknown)
- Codeunit 12:3372 -> Codeunit 12.CreateGLEntry [(case_arm: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT")] (static containment, satisfiability unknown)
- Codeunit 12:3374 -> Codeunit 12.CreateGLEntry [(case_arm: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT")] (static containment, satisfiability unknown)
- Codeunit 12:3381 -> Codeunit 12.CreateGLEntry [(case_arm: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Sales Tax") AND (if_true: "Use Tax")] (static containment, satisfiability unknown)
- Codeunit 12:3383 -> Codeunit 12.CreateGLEntry [(case_arm: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Sales Tax") AND (if_true: "Use Tax")] (static containment, satisfiability unknown)
- Codeunit 12:3386 -> Codeunit 12.CreateGLEntry [(case_arm: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Sales Tax") AND (if_false: "Use Tax")] (static containment, satisfiability unknown)
- Codeunit 12:3433 -> Codeunit 12.InsertSummarizedVAT [(if_true: VATEntry2.FINDSET) AND (if_true: LastConnectionNo <> VATEntry2."Sales Tax Connection No.")] (static containment, satisfiability unknown)
- Codeunit 12:3492 -> Codeunit 12.InitGLEntryVAT [(if_true: VATEntry2.FINDSET) AND (if_true: VATPart > 0)] (static containment, satisfiability unknown)
- Codeunit 12:3494 -> Codeunit 12.InitGLEntryVATCopy [(if_true: VATEntry2.FINDSET) AND (if_true: VATPart > 0)] (static containment, satisfiability unknown)
- Codeunit 12:3503 -> Codeunit 12.InitGLEntryVAT [(if_true: VATEntry2.FINDSET) AND (if_true: VATPart > 0) AND (if_true: (VATEntry2."VAT Calculation Type" =
                VATEntry2."VAT Calculation Type"::"Reverse Charge VAT") OR
               ((VATEntry2."VAT Calculation Type" =
                 VATEntry2."VAT Calculation Type"::"Sales Tax") AND
                (VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEn)] (static containment, satisfiability unknown)
- Codeunit 12:3505 -> Codeunit 12.InitGLEntryVATCopy [(if_true: VATEntry2.FINDSET) AND (if_true: VATPart > 0) AND (if_true: (VATEntry2."VAT Calculation Type" =
                VATEntry2."VAT Calculation Type"::"Reverse Charge VAT") OR
               ((VATEntry2."VAT Calculation Type" =
                 VATEntry2."VAT Calculation Type"::"Sales Tax") AND
                (VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEn)] (static containment, satisfiability unknown)
- Codeunit 12:3509 -> Codeunit 12.PostUnrealVATEntry [(if_true: VATEntry2.FINDSET) AND (if_true: VATPart > 0)] (static containment, satisfiability unknown)
- Codeunit 12:3513 -> Codeunit 12.InsertSummarizedVAT [(if_true: VATEntry2.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 12:3581 -> Codeunit 12.CalcPmtTolerance [(if_true: NOT BlockPaymentTolerance)] (static containment, satisfiability unknown)
- Codeunit 12:3590 -> Codeunit 12.CalcPmtDiscTolerance [(if_true: NOT BlockPaymentTolerance)] (static containment, satisfiability unknown)
- Codeunit 12:3644 -> Codeunit 12.StartPosting [(if_true: NextEntryNo = 0)] (static containment, satisfiability unknown)
- Codeunit 12:3646 -> Codeunit 12.ContinuePosting [(if_false: NextEntryNo = 0)] (static containment, satisfiability unknown)
- Codeunit 12:3678 -> Codeunit 12.IsVATAdjustment [(if_true: DtldCustLedgEntry."Transaction No." <> 0)] (static containment, satisfiability unknown)
- Codeunit 12:3682 -> Codeunit 12.PostUnapply [(if_true: DtldCustLedgEntry."Transaction No." <> 0)] (static containment, satisfiability unknown)
- Codeunit 12:3690 -> Codeunit 12.ProcessTempVATEntry [(if_true: DtldCustLedgEntry."Transaction No." <> 0)] (static containment, satisfiability unknown)
- Codeunit 12:3707 -> Codeunit 12.IsVATExcluded [ambiguous branch association]
- Codeunit 12:3747 -> Codeunit 12.CollectAdjustment [(if_true: NOT (DtldCVLedgEntryBuf."Entry Type" IN [
                                                    DtldCVLedgEntryBuf."Entry Type"::"Initial Entry",
                                                    DtldCVLedgEntryBuf."Entry Type"::Application]))] (static containment, satisfiability unknown)
- Codeunit 12:3791 -> Codeunit 12.StartPosting [(if_true: NextEntryNo = 0)] (static containment, satisfiability unknown)
- Codeunit 12:3793 -> Codeunit 12.ContinuePosting [(if_false: NextEntryNo = 0)] (static containment, satisfiability unknown)
- Codeunit 12:3825 -> Codeunit 12.IsVATAdjustment [(if_true: DtldVendLedgEntry."Transaction No." <> 0)] (static containment, satisfiability unknown)
- Codeunit 12:3829 -> Codeunit 12.PostUnapply [(if_true: DtldVendLedgEntry."Transaction No." <> 0)] (static containment, satisfiability unknown)
- Codeunit 12:3837 -> Codeunit 12.ProcessTempVATEntry [(if_true: DtldVendLedgEntry."Transaction No." <> 0)] (static containment, satisfiability unknown)
- Codeunit 12:3853 -> Codeunit 12.IsVATExcluded [ambiguous branch association]
- Codeunit 12:3893 -> Codeunit 12.CollectAdjustment [(if_true: NOT (DtldCVLedgEntryBuf."Entry Type" IN [
                                                    DtldCVLedgEntryBuf."Entry Type"::"Initial Entry",
                                                    DtldCVLedgEntryBuf."Entry Type"::Application]))] (static containment, satisfiability unknown)
- Codeunit 12:3977 -> Codeunit 12.IsNotPayment [(if_true: VATEntry.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 12:3983 -> Codeunit 12.InsertTempVATEntry [(if_true: VATEntry.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 12:3990 -> Codeunit 12.PostUnrealVATByUnapply [(if_true: VATEntry.FINDSET) AND (if_true: VATEntry."Unrealized VAT Entry No." <> 0) AND (if_true: VATPostingSetup."VAT Calculation Type" IN
                 [VATPostingSetup."VAT Calculation Type"::"Normal VAT",
                  VATPostingSetup."VAT Calculation Type"::"Full VAT"])] (static containment, satisfiability unknown)
- Codeunit 12:3993 -> Codeunit 12.PostUnrealVATByUnapply [(if_true: VATEntry.FINDSET) AND (if_true: VATEntry."Unrealized VAT Entry No." <> 0) AND (if_false: VATPostingSetup."VAT Calculation Type" IN
                 [VATPostingSetup."VAT Calculation Type"::"Normal VAT",
                  VATPostingSetup."VAT Calculation Type"::"Full VAT"]) AND (if_true: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT")] (static containment, satisfiability unknown)
- Codeunit 12:3994 -> Codeunit 12.CreateGLEntry [(if_true: VATEntry.FINDSET) AND (if_true: VATEntry."Unrealized VAT Entry No." <> 0) AND (if_false: VATPostingSetup."VAT Calculation Type" IN
                 [VATPostingSetup."VAT Calculation Type"::"Normal VAT",
                  VATPostingSetup."VAT Calculation Type"::"Full VAT"]) AND (if_true: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT")] (static containment, satisfiability unknown)
- Codeunit 12:3996 -> Codeunit 12.CalcAddCurrForUnapplication [(if_true: VATEntry.FINDSET) AND (if_true: VATEntry."Unrealized VAT Entry No." <> 0) AND (if_false: VATPostingSetup."VAT Calculation Type" IN
                 [VATPostingSetup."VAT Calculation Type"::"Normal VAT",
                  VATPostingSetup."VAT Calculation Type"::"Full VAT"]) AND (if_true: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT")] (static containment, satisfiability unknown)
- Codeunit 12:3997 -> Codeunit 12.CreateGLEntry [(if_true: VATEntry.FINDSET) AND (if_true: VATEntry."Unrealized VAT Entry No." <> 0) AND (if_false: VATPostingSetup."VAT Calculation Type" IN
                 [VATPostingSetup."VAT Calculation Type"::"Normal VAT",
                  VATPostingSetup."VAT Calculation Type"::"Full VAT"]) AND (if_true: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT")] (static containment, satisfiability unknown)
- Codeunit 12:3999 -> Codeunit 12.CalcAddCurrForUnapplication [(if_true: VATEntry.FINDSET) AND (if_true: VATEntry."Unrealized VAT Entry No." <> 0) AND (if_false: VATPostingSetup."VAT Calculation Type" IN
                 [VATPostingSetup."VAT Calculation Type"::"Normal VAT",
                  VATPostingSetup."VAT Calculation Type"::"Full VAT"]) AND (if_true: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT")] (static containment, satisfiability unknown)
- Codeunit 12:4003 -> Codeunit 12.PostUnrealVATByUnapply [(if_true: VATEntry.FINDSET) AND (if_true: VATEntry."Unrealized VAT Entry No." <> 0) AND (if_false: VATPostingSetup."VAT Calculation Type" IN
                 [VATPostingSetup."VAT Calculation Type"::"Normal VAT",
                  VATPostingSetup."VAT Calculation Type"::"Full VAT"]) AND (if_false: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT")] (static containment, satisfiability unknown)
- Codeunit 12:4014 -> Codeunit 12.IsNotPayment [(if_true: VATEntry.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 12:4025 -> Codeunit 12.PostPmtDiscountVATByUnapply [(if_true: VATEntry.FINDSET) AND (if_true: VATPostingSetup."Adjust for Payment Discount" AND NOT IsNotPayment(VATEntry."Document Type") AND
               (VATPostingSetup."VAT Calculation Type" =
                VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT") AND
               (VATEntry."Unrealized VAT Entry No." = 0))] (static containment, satisfiability unknown)
- Codeunit 12:4303 -> Codeunit 12.ExchangeAmtLCYToFCY2 [(if_true: (AddCurrencyCode <> '') AND
         (GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None))] (static containment, satisfiability unknown)
- Codeunit 12:4348 -> Codeunit 12.InsertGLEntry [(if_true: (GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None) AND
         (TotalAmount = 0) AND (TotalAddCurrAmount <> 0) AND
         CheckNonAddCurrCodeOccurred(GenJnlLine."Source Currency Code"))] (static containment, satisfiability unknown)
- Codeunit 12:4350 -> Codeunit 12.CheckGLAccDimError [(if_true: (GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None) AND
         (TotalAmount = 0) AND (TotalAddCurrAmount <> 0) AND
         CheckNonAddCurrCodeOccurred(GenJnlLine."Source Currency Code"))] (static containment, satisfiability unknown)
- Codeunit 12:4688 -> Codeunit 12.InitGLEntry [(if_true: NOT PostDtldAdjustment(
           GenJnlLine,GLEntry,AdjAmount,
           TotalAmountLCY,TotalAmountAddCurr,GLAccNo,
           GetAdjAmountOffset(TotalAmountLCY,TotalAmountAddCurr)))] (static containment, satisfiability unknown)
- Codeunit 12:4697 -> Codeunit 12.CreateGLEntryBalAcc [(if_true: (GenJnlLine."Bal. Account No." <> '') AND
         ((AdjAmount[ArrayIndex] <> 0) OR (AdjAmount[ArrayIndex + 1] <> 0)) AND
         ((TotalAmountLCY + AdjAmount[ArrayIndex] <> 0) OR (TotalAmountAddCurr + AdjAmount[ArrayIndex + 1] <> 0)))] (static containment, satisfiability unknown)
- Codeunit 12:4700 -> Codeunit 12.InitGLEntry [(if_true: (GenJnlLine."Bal. Account No." <> '') AND
         ((AdjAmount[ArrayIndex] <> 0) OR (AdjAmount[ArrayIndex + 1] <> 0)) AND
         ((TotalAmountLCY + AdjAmount[ArrayIndex] <> 0) OR (TotalAmountAddCurr + AdjAmount[ArrayIndex + 1] <> 0)))] (static containment, satisfiability unknown)
- Codeunit 12:4834 -> Codeunit 12.CreateGLEntryForTotalAmounts [(if_true: NOT GLEntryInserted AND LedgEntryInserted)] (static containment, satisfiability unknown)
- Codeunit 12:4871 -> Codeunit 12.ABSMax [(if_true: ((NewCVLedgEntryBuf."Document Type" = NewCVLedgEntryBuf."Document Type"::Payment) AND
          (OldCVLedgEntryBuf."Document Type" = OldCVLedgEntryBuf."Document Type"::"Credit Memo")) OR
         ((NewCVLedgEntryBuf."Document Type" = NewCVLedgEntryBuf."Document Type"::Refund) AND
          (OldCVLed)] (static containment, satisfiability unknown)
- Codeunit 12:4885 -> Codeunit 12.CalcLCYToAddCurr [(if_false: Numerator <> 0) AND (if_true: GLSetup."Additional Reporting Currency" <> '')] (static containment, satisfiability unknown)
- Codeunit 22:138 -> Codeunit 22.IsNotInternalWhseMovement [(if_true: NOT PostItemJnlLine)] (static containment, satisfiability unknown)
- Codeunit 22:183 -> Codeunit 22.InsertOwnership [(if_true: NOT ("Value Entry Type" = "Value Entry Type"::Revaluation))] (static containment, satisfiability unknown)
- Codeunit 22:185 -> Codeunit 22.InsertOwnership [(if_true: NOT ("Value Entry Type" = "Value Entry Type"::Revaluation))] (static containment, satisfiability unknown)
- Codeunit 22:190 -> Codeunit 22.InsertOwnership [(if_true: NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) AND (if_true: NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) AND (if_true: "Document Type" = "Document Type"::"Transfer Receipt")] (static containment, satisfiability unknown)
- Codeunit 22:192 -> Codeunit 22.InsertOwnership [(if_true: NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) AND (if_true: NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) AND (if_false: "Document Type" = "Document Type"::"Transfer Receipt")] (static containment, satisfiability unknown)
- Codeunit 22:335 -> Codeunit 22.ReservationExists [ambiguous branch association]
- Codeunit 22:349 -> Codeunit 22.CheckItemTrackingOfComp [(if_true: FINDSET) AND (if_true: LastLoop) AND (if_true: TempHandlingSpecification.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 22:362 -> Codeunit 22.CheckItemTrackingOfComp [(if_true: FINDSET) AND (if_false: LastLoop) AND (if_false: TempHandlingSpecification.FINDFIRST)] (static containment, satisfiability unknown)
- Codeunit 22:394 -> Codeunit 22.InsertConsumpEntry [(if_true: QtyToPost <> 0) AND (if_true: ProdOrderCompModified)] (static containment, satisfiability unknown)
- Codeunit 22:396 -> Codeunit 22.InsertConsumpEntry [(if_true: QtyToPost <> 0) AND (if_false: ProdOrderCompModified)] (static containment, satisfiability unknown)
- Codeunit 22:413 -> Codeunit 22.InsertConsumpEntry [(if_true: RemQtyToPost <> 0)] (static containment, satisfiability unknown)
- Codeunit 22:482 -> Codeunit 22.ApplyCapNeed [(if_false: "Item Shpt. Entry No." <> 0) AND (if_true: ProdOrderRtngLine.FINDFIRST)] (static containment, satisfiability unknown)
- Codeunit 22:493 -> Codeunit 22.NextOperationExist [(if_false: "Item Shpt. Entry No." <> 0) AND (if_true: "Operation No." <> '')] (static containment, satisfiability unknown)
- Codeunit 22:499 -> Codeunit 22.InsertCapLedgEntry [(if_false: "Item Shpt. Entry No." <> 0) AND (if_true: Subcontracting)] (static containment, satisfiability unknown)
- Codeunit 22:501 -> Codeunit 22.InsertCapLedgEntry [(if_false: "Item Shpt. Entry No." <> 0) AND (if_false: Subcontracting)] (static containment, satisfiability unknown)
- Codeunit 22:503 -> Codeunit 22.FlushOperation [(if_false: "Item Shpt. Entry No." <> 0)] (static containment, satisfiability unknown)
- Codeunit 22:536 -> Codeunit 22.GetLocation [(if_true: LastOperation AND ("Output Quantity" <> 0))] (static containment, satisfiability unknown)
- Codeunit 22:550 -> Codeunit 22.UpdateProdOrderLine [(if_true: LastOperation AND ("Output Quantity" <> 0))] (static containment, satisfiability unknown)
- Codeunit 22:552 -> Codeunit 7301 [(if_true: LastOperation AND ("Output Quantity" <> 0)) AND (if_true: Location."Bin Mandatory" AND (NOT CalledFromInvtPutawayPick))] (static containment, satisfiability unknown)
- Codeunit 22:587 -> Codeunit 22.TransReserveFromJobPlanningLine [(if_true: "Job Contract Entry No." <> 0)] (static containment, satisfiability unknown)
- Codeunit 22:615 -> Codeunit 22.CorrectOutputValuationDate [(if_false: (Quantity <> 0) AND
           ("Item Charge No." = '') AND
           NOT ("Value Entry Type" IN ["Value Entry Type"::Revaluation,"Value Entry Type"::Rounding]) AND
           NOT Adjustment) AND (if_true: ("Invoiced Quantity" <> 0) OR Adjustment OR
             IsInterimRevaluation)] (static containment, satisfiability unknown)
- Codeunit 22:616 -> Codeunit 22.InitValueEntry [(if_false: (Quantity <> 0) AND
           ("Item Charge No." = '') AND
           NOT ("Value Entry Type" IN ["Value Entry Type"::Revaluation,"Value Entry Type"::Rounding]) AND
           NOT Adjustment) AND (if_true: ("Invoiced Quantity" <> 0) OR Adjustment OR
             IsInterimRevaluation)] (static containment, satisfiability unknown)
- Codeunit 22:643 -> Codeunit 22.GetLocation [(if_true: "Value Entry Type" <> "Value Entry Type"::Revaluation)] (static containment, satisfiability unknown)
- Codeunit 22:654 -> Codeunit 7301 [(if_true: PostWhseJnlLine)] (static containment, satisfiability unknown)
- Codeunit 22:961 -> Codeunit 22.InsertTransferEntry [(if_true: ("Entry Type" = "Entry Type"::Transfer) AND AverageTransfer)] (static containment, satisfiability unknown)
- Codeunit 22:964 -> Codeunit 22.InsertAsmItemEntryRelation [(if_true: "Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"])] (static containment, satisfiability unknown)
- Codeunit 22:967 -> Codeunit 22.InsertItemLedgEntry [(if_true: (NOT "Phys. Inventory") OR (Quantity <> 0))] (static containment, satisfiability unknown)
- Codeunit 22:969 -> Codeunit 22.InsertApplEntry [(if_true: (NOT "Phys. Inventory") OR (Quantity <> 0)) AND (if_true: GlobalItemLedgEntry.Positive)] (static containment, satisfiability unknown)
- Codeunit 22:992 -> Codeunit 22.ValuateAppliedAvgEntry [(if_true: (GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer)) AND (if_true: Item."Costing Method" = Item."Costing Method"::Average)] (static containment, satisfiability unknown)
- Codeunit 22:1008 -> Codeunit 22.InsertOHValueEntry [(if_true: ("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR
           ("Item Charge No." <> '')) AND (if_true: ("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment)) AND (if_true: ((GlobalValueEntry."Valued Quantity" > 0) OR
                (("Applies-to Entry" <> 0) AND ("Entry Type" IN ["Entry Type"::Purchase,"Entry Type"::"Assembly Output"]))) AND
               (OverheadAmount <> 0))] (static containment, satisfiability unknown)
- Codeunit 22:1013 -> Codeunit 22.InsertVarValueEntry [(if_true: ("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR
           ("Item Charge No." <> '')) AND (if_true: ("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment)) AND (if_true: (Item."Costing Method" = Item."Costing Method"::Standard) AND
               ("Entry Type" = "Entry Type"::Purchase) AND
               (GlobalValueEntry."Entry Type" <> GlobalValueEntry."Entry Type"::Revaluation))] (static containment, satisfiability unknown)
- Codeunit 22:1019 -> Codeunit 22.IsBalanceExpectedCostFromRev [(if_false: ("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR
           ("Item Charge No." <> ''))] (static containment, satisfiability unknown)
- Codeunit 22:1020 -> Codeunit 22.InsertBalanceExpCostRevEntry [(if_false: ("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR
           ("Item Charge No." <> '')) AND (if_true: IsBalanceExpectedCostFromRev(ItemJnlLine))] (static containment, satisfiability unknown)
- Codeunit 22:1026 -> Codeunit 22.InsertOHValueEntry [(if_false: ("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR
           ("Item Charge No." <> '')) AND (if_true: ((GlobalValueEntry."Valued Quantity" > 0) OR
              (("Applies-to Entry" <> 0) AND ("Entry Type" IN ["Entry Type"::Purchase,"Entry Type"::"Assembly Output"]))) AND
             (OverheadAmount <> 0))] (static containment, satisfiability unknown)
- Codeunit 22:1034 -> Codeunit 22.InsertVarValueEntry [(if_false: ("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR
           ("Item Charge No." <> '')) AND (if_true: ((GlobalValueEntry."Valued Quantity" > 0) OR ("Applies-to Entry" <> 0)) AND
             ("Entry Type" = "Entry Type"::Purchase) AND
             (Item."Costing Method" = Item."Costing Method"::Standard) AND
             (ROUND(VarianceAmount,GLSetup."Amount Rounding Precision") <> 0) OR
           )] (static containment, satisfiability unknown)
- Codeunit 22:1039 -> Codeunit 22.UpdateItemApplnEntry [(if_true: (GlobalValueEntry."Valued Quantity" < 0) AND
           (GlobalItemLedgEntry.Quantity = GlobalItemLedgEntry."Invoiced Quantity"))] (static containment, satisfiability unknown)
- Codeunit 22:1089 -> Codeunit 22.PostFlushedConsump [(if_true: FINDSET)] (static containment, satisfiability unknown)
- Codeunit 22:1303 -> Codeunit 22.ZeroApplication [(if_false: NOT Application.CostApplication) AND (if_true: Application.Quantity > 0)] (static containment, satisfiability unknown)
- Codeunit 22:1304 -> Codeunit 22.InsertApplEntry [(if_false: NOT Application.CostApplication) AND (if_true: Application.Quantity > 0) AND (if_true: NOT ZeroApplication(Application."Item Ledger Entry No."))] (static containment, satisfiability unknown)
- Codeunit 22:1312 -> Codeunit 22.UpdateValuedByAverageCost [(if_true: Item."Costing Method" = Item."Costing Method"::Average) AND (if_true: Application.Fixed)] (static containment, satisfiability unknown)
- Codeunit 22:1317 -> Codeunit 22.TouchEntry [(if_true: Application."Outbound Item Entry No." <> 0)] (static containment, satisfiability unknown)
- Codeunit 22:1324 -> Codeunit 22.Max [(if_false: Valuationdate = 0D)] (static containment, satisfiability unknown)
- Codeunit 22:1371 -> Codeunit 22.CostApply [(if_true: ApplyWith <> 0) AND (if_true: CostApplication)] (static containment, satisfiability unknown)
- Codeunit 22:1373 -> Codeunit 22.CreateItemJNLLinefromEntry [(if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (static containment, satisfiability unknown)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry [(if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (static containment, satisfiability unknown)
- Codeunit 22:1381 -> Codeunit 22.TouchItemEntryCost [(if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (static containment, satisfiability unknown)
- Codeunit 22:1383 -> Codeunit 22.EnsureValueEntryLoaded [(if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (static containment, satisfiability unknown)
- Codeunit 22:1384 -> Codeunit 22.GetValuationDate [(if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (static containment, satisfiability unknown)
- Codeunit 22:1385 -> Codeunit 22.UpdateLinkedValuationDate [(if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (static containment, satisfiability unknown)
- Codeunit 22:1391 -> Codeunit 22.UpdateValuedByAverageCost [(if_true: ApplyWith <> 0) AND (if_true: ItemApplnEntry.Fixed AND (ItemApplnEntry.CostReceiver <> 0)) AND (if_true: Item.GET(ItemLedgEntry."Item No.")) AND (if_true: Item."Costing Method" = Item."Costing Method"::Average)] (static containment, satisfiability unknown)
- Codeunit 22:1394 -> Codeunit 22.CreateItemJNLLinefromEntry [(if_false: ApplyWith <> 0)] (static containment, satisfiability unknown)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry [(if_false: ApplyWith <> 0)] (static containment, satisfiability unknown)
- Codeunit 22:1398 -> Codeunit 22.TouchItemEntryCost [(if_false: ApplyWith <> 0)] (static containment, satisfiability unknown)
- Codeunit 22:1400 -> Codeunit 22.EnsureValueEntryLoaded [(if_false: ApplyWith <> 0)] (static containment, satisfiability unknown)
- Codeunit 22:1401 -> Codeunit 22.GetValuationDate [(if_false: ApplyWith <> 0)] (static containment, satisfiability unknown)
- Codeunit 22:1402 -> Codeunit 22.UpdateLinkedValuationDate [(if_false: ApplyWith <> 0)] (static containment, satisfiability unknown)
- Codeunit 22:1420 -> Codeunit 22.CreateItemJNLLinefromEntry [(if_true: NOT ItemApplnEntry.CheckIsCyclicalLoop(ApplyWithItemLedgEntry,GlobalItemLedgEntry))] (static containment, satisfiability unknown)
- Codeunit 22:1421 -> Codeunit 22.InsertApplEntry [(if_true: NOT ItemApplnEntry.CheckIsCyclicalLoop(ApplyWithItemLedgEntry,GlobalItemLedgEntry))] (static containment, satisfiability unknown)
- Codeunit 22:1425 -> Codeunit 22.UpdateOutboundItemLedgEntry [(if_true: NOT ItemApplnEntry.CheckIsCyclicalLoop(ApplyWithItemLedgEntry,GlobalItemLedgEntry))] (static containment, satisfiability unknown)
- Codeunit 22:1427 -> Codeunit 22.EnsureValueEntryLoaded [(if_true: NOT ItemApplnEntry.CheckIsCyclicalLoop(ApplyWithItemLedgEntry,GlobalItemLedgEntry))] (static containment, satisfiability unknown)
- Codeunit 22:1429 -> Codeunit 22.GetAppliedFromValues [(if_true: NOT ItemApplnEntry.CheckIsCyclicalLoop(ApplyWithItemLedgEntry,GlobalItemLedgEntry))] (static containment, satisfiability unknown)
- Codeunit 22:1430 -> Codeunit 22.SetValuationDateAllValueEntrie [(if_true: NOT ItemApplnEntry.CheckIsCyclicalLoop(ApplyWithItemLedgEntry,GlobalItemLedgEntry))] (static containment, satisfiability unknown)
- Codeunit 22:1431 -> Codeunit 22.UpdateLinkedValuationDate [(if_true: NOT ItemApplnEntry.CheckIsCyclicalLoop(ApplyWithItemLedgEntry,GlobalItemLedgEntry))] (static containment, satisfiability unknown)
- Codeunit 22:1432 -> Codeunit 22.TouchItemEntryCost [(if_true: NOT ItemApplnEntry.CheckIsCyclicalLoop(ApplyWithItemLedgEntry,GlobalItemLedgEntry))] (static containment, satisfiability unknown)
- Codeunit 22:1560 -> Codeunit 22.MoveApplication [(if_true: StartApplication) AND (if_true: ItemLedgEntry."Applies-to Entry" <> 0) AND (if_true: FirstApplication) AND (if_true: NOT (OldItemLedgEntry.Open AND
                       (ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") >=
                        ABS(ItemLedgEntry."Remaining Quantity" - ItemLedgEntry."Reserved Quantity")))) AND (if_true: (ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") <=
                     ABS(ItemLedgEntry."Remaining Quantity" - ItemLedgEntry."Reserved Quantity")))] (static containment, satisfiability unknown)
- Codeunit 22:1568 -> Codeunit 22.CheckApplication [(if_true: StartApplication) AND (if_true: ItemLedgEntry."Applies-to Entry" <> 0) AND (if_true: FirstApplication)] (static containment, satisfiability unknown)
- Codeunit 22:1571 -> Codeunit 22.ReservationPreventsApplication [(if_true: StartApplication) AND (if_true: ItemLedgEntry."Applies-to Entry" <> 0) AND (if_true: FirstApplication) AND (if_true: ABS(OldItemLedgEntry."Remaining Quantity") <= ABS(OldItemLedgEntry."Reserved Quantity"))] (static containment, satisfiability unknown)
- Codeunit 22:1576 -> Codeunit 22.AllowProdApplication [(if_true: StartApplication) AND (if_true: ItemLedgEntry."Applies-to Entry" <> 0) AND (if_true: FirstApplication) AND (if_true: (OldItemLedgEntry."Order Type" = OldItemLedgEntry."Order Type"::Production) AND
                 (OldItemLedgEntry."Order No." <> ''))] (static containment, satisfiability unknown)
- Codeunit 22:1647 -> Codeunit 22.AllowProdApplication [(if_true: StartApplication) AND (if_true: (OldItemLedgEntry."Order Type" = OldItemLedgEntry."Order Type"::Production) AND
             (OldItemLedgEntry."Order No." <> ''))] (static containment, satisfiability unknown)
- Codeunit 22:1685 -> Codeunit 22.InsertApplEntry [(if_true: ItemLedgEntry.Positive) AND (if_true: ItemLedgEntry."Posting Date" >= OldItemLedgEntry."Posting Date")] (static containment, satisfiability unknown)
- Codeunit 22:1689 -> Codeunit 22.InsertApplEntry [(if_true: ItemLedgEntry.Positive) AND (if_false: ItemLedgEntry."Posting Date" >= OldItemLedgEntry."Posting Date")] (static containment, satisfiability unknown)
- Codeunit 22:1705 -> Codeunit 22.InsertApplEntry [(if_false: ItemLedgEntry.Positive)] (static containment, satisfiability unknown)
- Codeunit 22:1728 -> Codeunit 22.InsertTransferEntry [(if_true: (ItemLedgEntry."Entry Type" = ItemLedgEntry."Entry Type"::Transfer) AND
             (AppliedQty < 0) AND
             NOT CausedByTransfer) AND (if_false: AverageTransfer)] (static containment, satisfiability unknown)
- Codeunit 22:1792 -> Codeunit 22.InsertApplEntry [(if_true: AverageTransfer)] (static containment, satisfiability unknown)
- Codeunit 22:1797 -> Codeunit 22.InsertApplEntry [(if_false: AverageTransfer)] (static containment, satisfiability unknown)
- Codeunit 22:1895 -> Codeunit 22.CopyCommentLines [(if_true: "Posted Transfer Receipt No." <> '')] (static containment, satisfiability unknown)
- Codeunit 22:2111 -> Codeunit 22.SetValueEntry [(if_true: "Expected Cost")] (static containment, satisfiability unknown)
- Codeunit 22:2115 -> Codeunit 22.SetValueEntry [(if_true: "Expected Cost")] (static containment, satisfiability unknown)
- Codeunit 22:2178 -> Codeunit 22.GetOutputComplInvcdDate [(if_true: NOT ItemApplnEntryExists)] (static containment, satisfiability unknown)
- Codeunit 22:2269 -> Codeunit 22.GetLastDirectCostValEntry [(if_true: ((Quantity = 0) AND ("Invoiced Quantity" <> 0)) OR
           ("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR
           ("Item Charge No." <> '') OR Adjustment)] (static containment, satisfiability unknown)
- Codeunit 22:2285 -> Codeunit 22.GetAppliedFromValues [(case_arm: TRUE = (ItemLedgEntry.Quantity > 0) AND ("Applies-from Entry" <> 0))] (static containment, satisfiability unknown)
- Codeunit 22:2364 -> Codeunit 22.RetrieveCostPerUnitACY [(if_true: "Value Entry Type" <> "Value Entry Type"::Rounding) AND (if_false: ("Entry Type" = "Entry Type"::Output) AND
             ("Value Entry Type" <> "Value Entry Type"::Revaluation)) AND (if_true: GLSetup."Additional Reporting Currency" <> '')] (static containment, satisfiability unknown)
- Codeunit 22:2374 -> Codeunit 22.CalcPosShares [(if_true: "Value Entry Type" <> "Value Entry Type"::Rounding) AND (if_false: ("Entry Type" = "Entry Type"::Output) AND
             ("Value Entry Type" <> "Value Entry Type"::Revaluation)) AND (if_true: (ValueEntry."Valued Quantity" > 0) AND
               (ValueEntry."Item Ledger Entry Type" IN [ValueEntry."Item Ledger Entry Type"::Purchase,
                                                        ValueEntry."Item Ledger Entry Type"::"Assembly Output"]) AND
               (ValueEntry."Entry Type" =)] (static containment, satisfiability unknown)
- Codeunit 22:2383 -> Codeunit 22.CalcCostPerUnit [(if_true: "Value Entry Type" <> "Value Entry Type"::Rounding) AND (if_false: ("Entry Type" = "Entry Type"::Output) AND
             ("Value Entry Type" <> "Value Entry Type"::Revaluation)) AND (if_true: (ValueEntry."Valued Quantity" > 0) AND
               (ValueEntry."Item Ledger Entry Type" IN [ValueEntry."Item Ledger Entry Type"::Purchase,
                                                        ValueEntry."Item Ledger Entry Type"::"Assembly Output"]) AND
               (ValueEntry."Entry Type" =) AND (if_true: (OverheadAmount <> 0) OR
                 (ROUND(VarianceAmount,GLSetup."Amount Rounding Precision") <> 0) OR
                 CalcUnitCost OR ValueEntry."Expected Cost")] (static containment, satisfiability unknown)
- Codeunit 22:2387 -> Codeunit 22.CalcCostPerUnit [(if_true: "Value Entry Type" <> "Value Entry Type"::Rounding) AND (if_false: ("Entry Type" = "Entry Type"::Output) AND
             ("Value Entry Type" <> "Value Entry Type"::Revaluation)) AND (if_true: (ValueEntry."Valued Quantity" > 0) AND
               (ValueEntry."Item Ledger Entry Type" IN [ValueEntry."Item Ledger Entry Type"::Purchase,
                                                        ValueEntry."Item Ledger Entry Type"::"Assembly Output"]) AND
               (ValueEntry."Entry Type" =) AND (if_true: (OverheadAmount <> 0) OR
                 (ROUND(VarianceAmount,GLSetup."Amount Rounding Precision") <> 0) OR
                 CalcUnitCost OR ValueEntry."Expected Cost") AND (if_true: GLSetup."Additional Reporting Currency" <> '')] (static containment, satisfiability unknown)
- Codeunit 22:2391 -> Codeunit 22.CalcOutboundCostAmt [(if_true: "Value Entry Type" <> "Value Entry Type"::Rounding) AND (if_false: ("Entry Type" = "Entry Type"::Output) AND
             ("Value Entry Type" <> "Value Entry Type"::Revaluation)) AND (if_false: (ValueEntry."Valued Quantity" > 0) AND
               (ValueEntry."Item Ledger Entry Type" IN [ValueEntry."Item Ledger Entry Type"::Purchase,
                                                        ValueEntry."Item Ledger Entry Type"::"Assembly Output"]) AND
               (ValueEntry."Entry Type" =) AND (if_true: NOT Adjustment)] (static containment, satisfiability unknown)
- Codeunit 22:2401 -> Codeunit 22.CalcPurchCorrShares [(if_true: "Value Entry Type" <> "Value Entry Type"::Rounding) AND (if_false: ("Entry Type" = "Entry Type"::Output) AND
             ("Value Entry Type" <> "Value Entry Type"::Revaluation)) AND (if_true: ("Invoiced Quantity" < 0) AND ("Applies-to Entry" <> 0) AND
               ("Entry Type" = "Entry Type"::Purchase) AND ("Item Charge No." = '') AND
               (ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost"))] (static containment, satisfiability unknown)
- Codeunit 22:2530 -> Codeunit 22.GetLastDirectCostValEntry [(if_true: (GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND
             (GlobalValueEntry."Item Charge No." <> '') AND
             (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Variance))] (static containment, satisfiability unknown)
- Codeunit 22:2532 -> Codeunit 22.MoveValEntryDimToValEntryDim [(if_true: (GlobalValueEntry."Entry Type" = GlobalValueEntry."Entry Type"::"Direct Cost") AND
             (GlobalValueEntry."Item Charge No." <> '') AND
             (ValueEntry."Entry Type" = ValueEntry."Entry Type"::Variance))] (static containment, satisfiability unknown)
- Codeunit 22:2550 -> Codeunit 22.IsFirstValueEntry [(if_false: ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding)] (static containment, satisfiability unknown)
- Codeunit 22:2556 -> Codeunit 22.CalcCostPerUnit [(if_false: ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) AND (if_true: ValueEntry."Cost per Unit" = 0)] (static containment, satisfiability unknown)
- Codeunit 22:2558 -> Codeunit 22.CalcCostPerUnit [(if_false: ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) AND (if_true: ValueEntry."Cost per Unit" = 0)] (static containment, satisfiability unknown)
- Codeunit 22:2567 -> Codeunit 22.CalcCostPerUnit [(if_false: ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) AND (if_false: ValueEntry."Cost per Unit" = 0) AND (if_true: "Source Currency Code" = GLSetup."Additional Reporting Currency") AND (if_true: ValueEntry."Expected Cost")] (static containment, satisfiability unknown)
- Codeunit 22:2571 -> Codeunit 22.CalcCostPerUnit [(if_false: ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) AND (if_false: ValueEntry."Cost per Unit" = 0) AND (if_true: "Source Currency Code" = GLSetup."Additional Reporting Currency") AND (if_false: ValueEntry."Expected Cost") AND (if_true: ValueEntry."Entry Type" = ValueEntry."Entry Type"::Revaluation)] (static containment, satisfiability unknown)
- Codeunit 22:2575 -> Codeunit 22.CalcCostPerUnit [(if_false: ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding) AND (if_false: ValueEntry."Cost per Unit" = 0) AND (if_true: "Source Currency Code" = GLSetup."Additional Reporting Currency") AND (if_false: ValueEntry."Expected Cost") AND (if_false: ValueEntry."Entry Type" = ValueEntry."Entry Type"::Revaluation)] (static containment, satisfiability unknown)
- Codeunit 22:2577 -> Codeunit 22.UpdateItemLedgEntry [(if_false: ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding)] (static containment, satisfiability unknown)
- Codeunit 22:2593 -> Codeunit 22.CalcExpectedCost [(if_true: ((ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND
            (ValueEntry."Item Charge No." = '')) AND
           (((Quantity = 0) AND ("Invoiced Quantity" <> 0)) OR
            (Adjustment AND NOT ValueEntry."Expected Cost")))] (static containment, satisfiability unknown)
- Codeunit 22:2606 -> Codeunit 22.PostInventoryToGL [(if_true: ValueEntry.Inventoriable)] (static containment, satisfiability unknown)
- Codeunit 22:2726 -> Codeunit 22.VerifyInvoicedQty [(if_true: (ValueEntry."Entry Type" = ValueEntry."Entry Type"::"Direct Cost") AND
             (ItemJnlLine."Item Charge No." = '') AND
             (ItemJnlLine.Quantity = 0) AND (ValueEntry."Invoiced Quantity" <> 0)) AND (if_true: ValueEntry."Invoiced Quantity" <> 0)] (static containment, satisfiability unknown)
- Codeunit 22:2744 -> Codeunit 22.UpdateOutboundItemLedgEntry [(if_true: ItemJnlLine."Applies-from Entry" <> 0)] (static containment, satisfiability unknown)
- Codeunit 22:2807 -> Codeunit 22.ValuateAppliedAvgEntry [(if_true: AverageTransfer)] (static containment, satisfiability unknown)
- Codeunit 22:2816 -> Codeunit 22.CalcAdjustedCost [(if_false: AverageTransfer)] (static containment, satisfiability unknown)
- Codeunit 22:2952 -> Codeunit 22.SetValuationDateAllValueEntrie [(if_true: Positive) AND (if_true: (ValueEntry."Posting Date" < OldValueEntry."Valuation Date") OR
             (ItemJnlLine."Applies-to Entry" <> 0))] (static containment, satisfiability unknown)
- Codeunit 22:2958 -> Codeunit 22.SetValuationDateAllValueEntrie [(if_true: Positive) AND (if_false: (ValueEntry."Posting Date" < OldValueEntry."Valuation Date") OR
             (ItemJnlLine."Applies-to Entry" <> 0))] (static containment, satisfiability unknown)
- Codeunit 22:2965 -> Codeunit 22.UpdateAvgCostAdjmtEntryPoint [ambiguous branch association]
- Codeunit 22:2967 -> Codeunit 22.UpdateLinkedValuationDate [ambiguous branch association]
- Codeunit 22:2989 -> Codeunit 22.GetLastDirectCostValEntry [(if_true: FINDSET)] (static containment, satisfiability unknown)
- Codeunit 22:2991 -> Codeunit 22.UpdateValuationDate [(if_true: DirCostValueEntry."Valuation Date" < FromValuationDate)] (static containment, satisfiability unknown)
- Codeunit 22:3017 -> Codeunit 22.GetLastDirectCostValEntry [(if_true: FIND('-'))] (static containment, satisfiability unknown)
- Codeunit 22:3019 -> Codeunit 22.UpdateValuationDate [(if_true: DirCostValueEntry."Valuation Date" < FromValuationDate)] (static containment, satisfiability unknown)
- Codeunit 22:3024 -> Codeunit 22.GetMaxAppliedValuationdate [(if_false: DirCostValueEntry."Valuation Date" < FromValuationDate)] (static containment, satisfiability unknown)
- Codeunit 22:3026 -> Codeunit 22.UpdateValuationDate [(if_false: DirCostValueEntry."Valuation Date" < FromValuationDate) AND (if_true: FromValuationDate < DirCostValueEntry."Valuation Date")] (static containment, satisfiability unknown)
- Codeunit 22:3324 -> Codeunit 22.CalcExpCostToBalance [(if_true: NOT CalledFromAdjustment)] (static containment, satisfiability unknown)
- Codeunit 22:3326 -> Codeunit 22.CalcExpCostToBalance [(if_true: NOT CalledFromAdjustment)] (static containment, satisfiability unknown)
- Codeunit 22:3461 -> Codeunit 22.CheckExpirationDate [(if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (static containment, satisfiability unknown)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo [(if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (static containment, satisfiability unknown)
- Codeunit 22:3469 -> Codeunit 22.SetupTempSplitItemJnlLine [(if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (static containment, satisfiability unknown)
- Codeunit 22:3521 -> Codeunit 22.InsertTempTrkgSpecification [(if_true: (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) AND (if_true: TempTrackingSpecification.FINDFIRST)] (static containment, satisfiability unknown)
- Codeunit 22:3756 -> Codeunit 22.InsertCorrValueEntry [(if_true: OldItemLedgEntry."Invoiced Quantity" = 0)] (static containment, satisfiability unknown)
- Codeunit 22:3759 -> Codeunit 22.InsertCorrValueEntry [(if_true: OldItemLedgEntry."Invoiced Quantity" = 0)] (static containment, satisfiability unknown)
- Codeunit 22:3762 -> Codeunit 22.InsertCorrValueEntry [(if_true: OldItemLedgEntry."Invoiced Quantity" = 0)] (static containment, satisfiability unknown)
- Codeunit 22:3766 -> Codeunit 22.InsertCorrValueEntry [(if_false: OldItemLedgEntry."Invoiced Quantity" = 0)] (static containment, satisfiability unknown)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry [(if_true: NOT ItemJnlLine.IsATOCorrection)] (static containment, satisfiability unknown)
- Codeunit 22:3779 -> Codeunit 22.AutoTrack [(if_true: NOT ItemJnlLine.IsATOCorrection)] (static containment, satisfiability unknown)
- Codeunit 22:3786 -> Codeunit 22.UpdateOrigAppliedFromEntry [(if_true: NewItemLedgEntry.Positive)] (static containment, satisfiability unknown)
- Codeunit 22:3787 -> Codeunit 22.InsertApplEntry [(if_true: NewItemLedgEntry.Positive)] (static containment, satisfiability unknown)
- Codeunit 22:3885 -> Codeunit 22.PostInventoryToGL [(if_true: NewValueEntry.Inventoriable)] (static containment, satisfiability unknown)
- Codeunit 22:4075 -> Codeunit 22.AllowAdjmtOnPosting [(if_true: "Allow Online Adjustment") AND (if_true: "Costing Method" = "Costing Method"::Average)] (static containment, satisfiability unknown)
- Codeunit 22:4077 -> Codeunit 22.AllowAdjmtOnPosting [(if_true: "Allow Online Adjustment") AND (if_false: "Costing Method" = "Costing Method"::Average)] (static containment, satisfiability unknown)
- Codeunit 22:4112 -> Codeunit 22.AllowAdjmtOnPosting [(if_true: "Allow Online Adjustment")] (static containment, satisfiability unknown)
- Codeunit 22:4176 -> Codeunit 22.CalcRevExpCostToBalance [(if_true: FINDSET)] (static containment, satisfiability unknown)
- Codeunit 22:4189 -> Codeunit 22.CalcCostPerUnit [(if_true: (RevExpCostToBalance <> 0) OR (RevExpCostToBalanceACY <> 0))] (static containment, satisfiability unknown)
- Codeunit 22:4190 -> Codeunit 22.CalcCostPerUnit [(if_true: (RevExpCostToBalance <> 0) OR (RevExpCostToBalanceACY <> 0))] (static containment, satisfiability unknown)
- Codeunit 22:4203 -> Codeunit 22.InsertValueEntry [(if_true: (RevExpCostToBalance <> 0) OR (RevExpCostToBalanceACY <> 0))] (static containment, satisfiability unknown)
- Codeunit 22:4261 -> Codeunit 22.IsPostToGL [ambiguous branch association]
- Codeunit 22:4301 -> Codeunit 22.UnApply [(if_true: (OldItemLedgEntry."Remaining Quantity" < ABS(Quantity)) AND
           (OldItemLedgEntry."Remaining Quantity" < OldItemLedgEntry.Quantity)) AND (if_true: Application.FINDSET)] (static containment, satisfiability unknown)
- Codeunit 22:4375 -> Codeunit 22.ReApply [(if_true: TouchedItemLedgerEntries.FIND('-')) AND (if_true: TouchedItemLedgEntry."Remaining Quantity" <> 0)] (static containment, satisfiability unknown)
- Codeunit 22:4439 -> Codeunit 22.EnsureValueEntryLoaded [(if_true: NOT IsAdjustment)] (static containment, satisfiability unknown)
- Codeunit 22:4477 -> Codeunit 22.GetMaxValuationDate [(if_true: FINDSET)] (static containment, satisfiability unknown)
- Codeunit 22:4478 -> Codeunit 22.Max [(if_true: FINDSET)] (static containment, satisfiability unknown)
- Codeunit 22:4631 -> Codeunit 22.UpdateLinkedValuationDate [(if_true: ValueEntry."Valuation Date" < ValuationDate) AND (if_true: ItemLedgerEntryNo <> TempValueEntry."Item Ledger Entry No.")] (static containment, satisfiability unknown)
- Codeunit 22:4880 -> Codeunit 22.CheckRemainingQty [(if_true: ("Entry Type" <> "Entry Type"::Transfer)) AND (if_true: "Entry Type" IN
              ["Entry Type"::Sale
              ,"Entry Type"::"Negative Adjmt."
              ,"Entry Type"::Consumption])] (static containment, satisfiability unknown)
- Codeunit 22:4893 -> Codeunit 22.CheckRemainingQty [(if_false: ("Entry Type" <> "Entry Type"::Transfer)) AND (if_true: "Document Type" = "Document Type"::"Transfer Shipment")] (static containment, satisfiability unknown)
- Codeunit 70:150 -> Codeunit 70.VendInvDiscRecExists [ambiguous branch association]

## Cross-object dispatch to target record inventory (not proven execution)
- Codeunit 90:425 -> Codeunit 70.calculateinvoicediscount -> Table 93.TESTFIELD (target line 91, inventory only)
- Codeunit 5760:765 -> Codeunit 7313.createnewwhseactivity -> Table 5767.VALIDATE (target line 332, inventory only)
- Codeunit 5760:765 -> Codeunit 7313.createnewwhseactivity -> Table 5767.TESTFIELD (target line 345, inventory only)
- Codeunit 5760:765 -> Codeunit 7313.insertwhseactivheader -> Table 5766.VALIDATE (target line 390, inventory only)
- Codeunit 5760:765 -> Codeunit 7313.insertwhseactivheader -> Table 5766.INSERT (target line 397, inventory only)

## Local callsite to callee record effects (static evidence only)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines -> Table 252.TESTFIELD (callee line 5307, not executed-path proof)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5322, not executed-path proof)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5324, not executed-path proof)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5336, not executed-path proof)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5339, not executed-path proof)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5340, not executed-path proof)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5344, not executed-path proof)
- Codeunit 90:186 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5345, not executed-path proof)
- Codeunit 90:263 -> Codeunit 90.CopyAndCheckItemCharge -> Table 39.TESTFIELD (callee line 4477, not executed-path proof)
- Codeunit 90:263 -> Codeunit 90.CopyAndCheckItemCharge -> Table 39.TESTFIELD (callee line 4485, not executed-path proof)
- Codeunit 90:283 -> Codeunit 90.CheckWarehouse -> Table 14.TESTFIELD (callee line 4737, not executed-path proof)
- Codeunit 90:300 -> Codeunit 90.CheckWarehouse -> Table 14.TESTFIELD (callee line 4737, not executed-path proof)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> Table 38.TESTFIELD (callee line 5715, not executed-path proof)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> Table 38.TESTFIELD (callee line 5716, not executed-path proof)
- Codeunit 90:1081 -> Codeunit 90.InsertICGenJnlLine -> Table 39.TESTFIELD (callee line 5717, not executed-path proof)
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
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> Table 252.TESTFIELD (callee line 3187, not executed-path proof)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> Table 252.TESTFIELD (callee line 3190, not executed-path proof)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> Table 252.TESTFIELD (callee line 3261, not executed-path proof)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> Table 252.TESTFIELD (callee line 3264, not executed-path proof)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> Table 252.TESTFIELD (callee line 3336, not executed-path proof)
- Codeunit 90:1170 -> Codeunit 90.FillInvPostingBuffer -> Table 252.TESTFIELD (callee line 3344, not executed-path proof)
- Codeunit 90:2464 -> Codeunit 90.PostItemChargePerOrder -> Table 39.TESTFIELD (callee line 2486, not executed-path proof)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines -> Table 252.TESTFIELD (callee line 5307, not executed-path proof)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5322, not executed-path proof)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5324, not executed-path proof)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5336, not executed-path proof)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5339, not executed-path proof)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5340, not executed-path proof)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5344, not executed-path proof)
- Codeunit 90:3765 -> Codeunit 90.CreatePrepmtLines -> None.VALIDATE (callee line 5345, not executed-path proof)
- Codeunit 90:3851 -> Codeunit 90.InvoiceRounding -> Table 4.TESTFIELD (callee line 3682, not executed-path proof)
- Codeunit 90:3851 -> Codeunit 90.InvoiceRounding -> Table 93.TESTFIELD (callee line 3693, not executed-path proof)
- Codeunit 90:3957 -> Codeunit 90.TestDeleteHeader -> Table 242.TESTFIELD (callee line 3867, not executed-path proof)
- Codeunit 90:4648 -> Codeunit 90.CopyAndCheckItemCharge -> Table 39.TESTFIELD (callee line 4477, not executed-path proof)
- Codeunit 90:4648 -> Codeunit 90.CopyAndCheckItemCharge -> Table 39.TESTFIELD (callee line 4485, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.TESTFIELD (callee line 48, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 60, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> Table 93.TESTFIELD (callee line 91, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 102, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 108, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 120, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 122, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 126, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 128, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 130, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 136, not executed-path proof)
- Codeunit 70:20 -> Codeunit 70.CalculateInvoiceDiscount -> None.DELETE (callee line 146, not executed-path proof)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 39.VALIDATE (callee line 238, not executed-path proof)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 39.VALIDATE (callee line 242, not executed-path proof)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 39.VALIDATE (callee line 252, not executed-path proof)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 39.VALIDATE (callee line 256, not executed-path proof)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 37.VALIDATE (callee line 273, not executed-path proof)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 37.VALIDATE (callee line 277, not executed-path proof)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 37.VALIDATE (callee line 287, not executed-path proof)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 37.VALIDATE (callee line 291, not executed-path proof)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 5741.VALIDATE (callee line 307, not executed-path proof)
- Codeunit 5760:106 -> Codeunit 5760.InitSourceDocumentLines -> Table 5741.VALIDATE (callee line 315, not executed-path proof)
- Codeunit 5760:434 -> Codeunit 5760.PostUpdatePenerimaan -> Table 50032.VALIDATE (callee line 826, not executed-path proof)
- Codeunit 5760:434 -> Codeunit 5760.PostUpdatePenerimaan -> Table 50032.VALIDATE (callee line 827, not executed-path proof)
- Codeunit 12:135 -> Codeunit 12.InitAmounts -> Table 4.TESTFIELD (callee line 211, not executed-path proof)
- Codeunit 12:185 -> Codeunit 12.PostGLAcc -> Table 15.TESTFIELD (callee line 753, not executed-path proof)
- Codeunit 12:187 -> Codeunit 12.PostCust -> Table 18.TESTFIELD (callee line 796, not executed-path proof)
- Codeunit 12:189 -> Codeunit 12.PostVend -> Table 23.TESTFIELD (callee line 876, not executed-path proof)
- Codeunit 12:191 -> Codeunit 12.PostBankAcc -> Table 270.TESTFIELD (callee line 946, not executed-path proof)
- Codeunit 12:191 -> Codeunit 12.PostBankAcc -> Table 270.TESTFIELD (callee line 948, not executed-path proof)
- Codeunit 12:191 -> Codeunit 12.PostBankAcc -> Table 270.TESTFIELD (callee line 953, not executed-path proof)
- Codeunit 12:191 -> Codeunit 12.PostBankAcc -> Table 277.TESTFIELD (callee line 1041, not executed-path proof)
- Codeunit 12:195 -> Codeunit 12.PostICPartner -> Table 413.TESTFIELD (callee line 1135, not executed-path proof)
- Codeunit 12:195 -> Codeunit 12.PostICPartner -> Table 413.TESTFIELD (callee line 1138, not executed-path proof)
- Codeunit 12:748 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1351, not executed-path proof)
- Codeunit 12:748 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1352, not executed-path proof)
- Codeunit 12:773 -> Codeunit 12.InitVAT -> None.TESTFIELD (callee line 314, not executed-path proof)
- Codeunit 12:773 -> Codeunit 12.InitVAT -> None.TESTFIELD (callee line 319, not executed-path proof)
- Codeunit 12:834 -> Codeunit 12.CheckSalesExtDocNo -> None.TESTFIELD (callee line 4579, not executed-path proof)
- Codeunit 12:914 -> Codeunit 12.CheckPurchExtDocNo -> None.TESTFIELD (callee line 4591, not executed-path proof)
- Codeunit 12:1065 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1351, not executed-path proof)
- Codeunit 12:1065 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1352, not executed-path proof)
- Codeunit 12:1069 -> Codeunit 12.InitVAT -> None.TESTFIELD (callee line 314, not executed-path proof)
- Codeunit 12:1069 -> Codeunit 12.InitVAT -> None.TESTFIELD (callee line 319, not executed-path proof)
- Codeunit 12:1088 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1351, not executed-path proof)
- Codeunit 12:1088 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1352, not executed-path proof)
- Codeunit 12:1091 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1351, not executed-path proof)
- Codeunit 12:1091 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1352, not executed-path proof)
- Codeunit 12:1208 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD (callee line 4372, not executed-path proof)
- Codeunit 12:1208 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD (callee line 4373, not executed-path proof)
- Codeunit 12:1208 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD (callee line 4374, not executed-path proof)
- Codeunit 12:1227 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD (callee line 4372, not executed-path proof)
- Codeunit 12:1227 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD (callee line 4373, not executed-path proof)
- Codeunit 12:1227 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD (callee line 4374, not executed-path proof)
- Codeunit 12:1381 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1351, not executed-path proof)
- Codeunit 12:1381 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1352, not executed-path proof)
- Codeunit 12:1383 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1351, not executed-path proof)
- Codeunit 12:1383 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1352, not executed-path proof)
- Codeunit 12:1394 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1351, not executed-path proof)
- Codeunit 12:1394 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1352, not executed-path proof)
- Codeunit 12:1424 -> Codeunit 12.HandleAddCurrResidualGLEntry -> Table 15.TESTFIELD (callee line 4346, not executed-path proof)
- Codeunit 12:1424 -> Codeunit 12.HandleAddCurrResidualGLEntry -> Table 15.TESTFIELD (callee line 4347, not executed-path proof)
- Codeunit 12:1432 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1351, not executed-path proof)
- Codeunit 12:1432 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1352, not executed-path proof)
- Codeunit 12:1434 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1351, not executed-path proof)
- Codeunit 12:1434 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1352, not executed-path proof)
- Codeunit 12:1444 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1351, not executed-path proof)
- Codeunit 12:1444 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1352, not executed-path proof)
- Codeunit 12:1454 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1351, not executed-path proof)
- Codeunit 12:1454 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1352, not executed-path proof)
- Codeunit 12:1462 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1351, not executed-path proof)
- Codeunit 12:1462 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1352, not executed-path proof)
- Codeunit 12:1474 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1351, not executed-path proof)
- Codeunit 12:1474 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1352, not executed-path proof)
- Codeunit 12:1487 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1351, not executed-path proof)
- Codeunit 12:1487 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1352, not executed-path proof)
- Codeunit 12:2356 -> Codeunit 12.PrepareTempCustLedgEntry -> Table 21.TESTFIELD (callee line 2528, not executed-path proof)
- Codeunit 12:2738 -> Codeunit 12.PostDtldCustVATAdjustment -> Table 325.TESTFIELD (callee line 3329, not executed-path proof)
- Codeunit 12:2874 -> Codeunit 12.PrepareTempVendLedgEntry -> Table 25.TESTFIELD (callee line 3039, not executed-path proof)
- Codeunit 12:3246 -> Codeunit 12.PostDtldVendVATAdjustment -> Table 325.TESTFIELD (callee line 3364, not executed-path proof)
- Codeunit 12:3246 -> Codeunit 12.PostDtldVendVATAdjustment -> Table 325.TESTFIELD (callee line 3371, not executed-path proof)
- Codeunit 12:3682 -> Codeunit 12.PostUnapply -> Table 254.TESTFIELD (callee line 4001, not executed-path proof)
- Codeunit 12:3829 -> Codeunit 12.PostUnapply -> Table 254.TESTFIELD (callee line 4001, not executed-path proof)
- Codeunit 12:3934 -> Codeunit 12.CalcAddCurrForUnapplication -> Table 4.TESTFIELD (callee line 4041, not executed-path proof)
- Codeunit 12:3956 -> Codeunit 12.CalcAddCurrForUnapplication -> Table 4.TESTFIELD (callee line 4041, not executed-path proof)
- Codeunit 12:3996 -> Codeunit 12.CalcAddCurrForUnapplication -> Table 4.TESTFIELD (callee line 4041, not executed-path proof)
- Codeunit 12:3999 -> Codeunit 12.CalcAddCurrForUnapplication -> Table 4.TESTFIELD (callee line 4041, not executed-path proof)
- Codeunit 12:4688 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1351, not executed-path proof)
- Codeunit 12:4688 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1352, not executed-path proof)
- Codeunit 12:4700 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1351, not executed-path proof)
- Codeunit 12:4700 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD (callee line 1352, not executed-path proof)
- Codeunit 12:4860 -> Codeunit 12.CalcAddCurrForUnapplication -> Table 4.TESTFIELD (callee line 4041, not executed-path proof)
- Codeunit 22:136 -> Codeunit 22.SetupSplitJnlLine -> Table 27.TESTFIELD (callee line 3393, not executed-path proof)
- Codeunit 22:136 -> Codeunit 22.SetupSplitJnlLine -> Table 27.TESTFIELD (callee line 3405, not executed-path proof)
- Codeunit 22:136 -> Codeunit 22.SetupSplitJnlLine -> Table 6502.TESTFIELD (callee line 3406, not executed-path proof)
- Codeunit 22:136 -> Codeunit 22.SetupSplitJnlLine -> None.TESTFIELD (callee line 3428, not executed-path proof)
- Codeunit 22:136 -> Codeunit 22.SetupSplitJnlLine -> None.TESTFIELD (callee line 3429, not executed-path proof)
- Codeunit 22:136 -> Codeunit 22.SetupSplitJnlLine -> None.TESTFIELD (callee line 3430, not executed-path proof)
- Codeunit 22:136 -> Codeunit 22.SetupSplitJnlLine -> None.TESTFIELD (callee line 3431, not executed-path proof)
- Codeunit 22:136 -> Codeunit 22.SetupSplitJnlLine -> None.TESTFIELD (callee line 3459, not executed-path proof)
- Codeunit 22:140 -> Codeunit 22.SplitJnlLine -> None.TESTFIELD (callee line 3505, not executed-path proof)
- Codeunit 22:140 -> Codeunit 22.SplitJnlLine -> None.TESTFIELD (callee line 3506, not executed-path proof)
- Codeunit 22:349 -> Codeunit 22.CheckItemTrackingOfComp -> Table 83.TESTFIELD (callee line 4561, not executed-path proof)
- Codeunit 22:349 -> Codeunit 22.CheckItemTrackingOfComp -> Table 83.TESTFIELD (callee line 4563, not executed-path proof)
- Codeunit 22:362 -> Codeunit 22.CheckItemTrackingOfComp -> Table 83.TESTFIELD (callee line 4561, not executed-path proof)
- Codeunit 22:362 -> Codeunit 22.CheckItemTrackingOfComp -> Table 83.TESTFIELD (callee line 4563, not executed-path proof)
- Codeunit 22:482 -> Codeunit 22.ApplyCapNeed -> Table 5410.MODIFYALL (callee line 699, not executed-path proof)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD (callee line 1474, not executed-path proof)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD (callee line 1475, not executed-path proof)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD (callee line 1485, not executed-path proof)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1520, not executed-path proof)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1521, not executed-path proof)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1522, not executed-path proof)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1537, not executed-path proof)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1538, not executed-path proof)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1540, not executed-path proof)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1541, not executed-path proof)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1544, not executed-path proof)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1545, not executed-path proof)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1549, not executed-path proof)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1551, not executed-path proof)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1564, not executed-path proof)
- Codeunit 22:1089 -> Codeunit 22.PostFlushedConsump -> Table 27.TESTFIELD (callee line 1122, not executed-path proof)
- Codeunit 22:1169 -> Codeunit 22.SetupSplitJnlLine -> Table 27.TESTFIELD (callee line 3393, not executed-path proof)
- Codeunit 22:1169 -> Codeunit 22.SetupSplitJnlLine -> Table 27.TESTFIELD (callee line 3405, not executed-path proof)
- Codeunit 22:1169 -> Codeunit 22.SetupSplitJnlLine -> Table 6502.TESTFIELD (callee line 3406, not executed-path proof)
- Codeunit 22:1169 -> Codeunit 22.SetupSplitJnlLine -> None.TESTFIELD (callee line 3428, not executed-path proof)
- Codeunit 22:1169 -> Codeunit 22.SetupSplitJnlLine -> None.TESTFIELD (callee line 3429, not executed-path proof)
- Codeunit 22:1169 -> Codeunit 22.SetupSplitJnlLine -> None.TESTFIELD (callee line 3430, not executed-path proof)
- Codeunit 22:1169 -> Codeunit 22.SetupSplitJnlLine -> None.TESTFIELD (callee line 3431, not executed-path proof)
- Codeunit 22:1169 -> Codeunit 22.SetupSplitJnlLine -> None.TESTFIELD (callee line 3459, not executed-path proof)
- Codeunit 22:1170 -> Codeunit 22.SplitJnlLine -> None.TESTFIELD (callee line 3505, not executed-path proof)
- Codeunit 22:1170 -> Codeunit 22.SplitJnlLine -> None.TESTFIELD (callee line 3506, not executed-path proof)
- Codeunit 22:1312 -> Codeunit 22.UpdateValuedByAverageCost -> Table 5802.MODIFYALL (callee line 4396, not executed-path proof)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD (callee line 1474, not executed-path proof)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD (callee line 1475, not executed-path proof)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD (callee line 1485, not executed-path proof)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1520, not executed-path proof)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1521, not executed-path proof)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1522, not executed-path proof)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1537, not executed-path proof)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1538, not executed-path proof)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1540, not executed-path proof)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1541, not executed-path proof)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1544, not executed-path proof)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1545, not executed-path proof)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1549, not executed-path proof)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1551, not executed-path proof)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1564, not executed-path proof)
- Codeunit 22:1384 -> Codeunit 22.GetValuationDate -> Table 5802.MODIFYALL (callee line 2966, not executed-path proof)
- Codeunit 22:1391 -> Codeunit 22.UpdateValuedByAverageCost -> Table 5802.MODIFYALL (callee line 4396, not executed-path proof)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD (callee line 1474, not executed-path proof)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD (callee line 1475, not executed-path proof)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD (callee line 1485, not executed-path proof)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1520, not executed-path proof)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1521, not executed-path proof)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1522, not executed-path proof)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1537, not executed-path proof)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1538, not executed-path proof)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1540, not executed-path proof)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1541, not executed-path proof)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1544, not executed-path proof)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1545, not executed-path proof)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1549, not executed-path proof)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1551, not executed-path proof)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1564, not executed-path proof)
- Codeunit 22:1401 -> Codeunit 22.GetValuationDate -> Table 5802.MODIFYALL (callee line 2966, not executed-path proof)
- Codeunit 22:1560 -> Codeunit 22.MoveApplication -> Table 32.TESTFIELD (callee line 4287, not executed-path proof)
- Codeunit 22:1717 -> Codeunit 22.GetValuationDate -> Table 5802.MODIFYALL (callee line 2966, not executed-path proof)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD (callee line 1474, not executed-path proof)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD (callee line 1475, not executed-path proof)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD (callee line 1485, not executed-path proof)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1520, not executed-path proof)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1521, not executed-path proof)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1522, not executed-path proof)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1537, not executed-path proof)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1538, not executed-path proof)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1540, not executed-path proof)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1541, not executed-path proof)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1544, not executed-path proof)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1545, not executed-path proof)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1549, not executed-path proof)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1551, not executed-path proof)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1564, not executed-path proof)
- Codeunit 22:2771 -> Codeunit 22.UpdateValuationDate -> Table 5802.MODIFYALL (callee line 3044, not executed-path proof)
- Codeunit 22:2991 -> Codeunit 22.UpdateValuationDate -> Table 5802.MODIFYALL (callee line 3044, not executed-path proof)
- Codeunit 22:3019 -> Codeunit 22.UpdateValuationDate -> Table 5802.MODIFYALL (callee line 3044, not executed-path proof)
- Codeunit 22:3026 -> Codeunit 22.UpdateValuationDate -> Table 5802.MODIFYALL (callee line 3044, not executed-path proof)
- Codeunit 22:3461 -> Codeunit 22.CheckExpirationDate -> None.TESTFIELD (callee line 3625, not executed-path proof)
- Codeunit 22:3461 -> Codeunit 22.CheckExpirationDate -> None.TESTFIELD (callee line 3639, not executed-path proof)
- Codeunit 22:3461 -> Codeunit 22.CheckExpirationDate -> None.TESTFIELD (callee line 3667, not executed-path proof)
- Codeunit 22:3461 -> Codeunit 22.CheckExpirationDate -> None.TESTFIELD (callee line 3678, not executed-path proof)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6504.TESTFIELD (callee line 3947, not executed-path proof)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6504.TESTFIELD (callee line 3951, not executed-path proof)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6504.TESTFIELD (callee line 3957, not executed-path proof)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6504.TESTFIELD (callee line 3962, not executed-path proof)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6505.TESTFIELD (callee line 3969, not executed-path proof)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6505.TESTFIELD (callee line 3973, not executed-path proof)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6505.TESTFIELD (callee line 3979, not executed-path proof)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6505.TESTFIELD (callee line 3984, not executed-path proof)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD (callee line 1474, not executed-path proof)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD (callee line 1475, not executed-path proof)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD (callee line 1485, not executed-path proof)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1520, not executed-path proof)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1521, not executed-path proof)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1522, not executed-path proof)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1537, not executed-path proof)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1538, not executed-path proof)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1540, not executed-path proof)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1541, not executed-path proof)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1544, not executed-path proof)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1545, not executed-path proof)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1549, not executed-path proof)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1551, not executed-path proof)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD (callee line 1564, not executed-path proof)
- Codeunit 22:4301 -> Codeunit 22.UnApply -> None.TESTFIELD (callee line 1274, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.TESTFIELD (callee line 48, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 60, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> Table 93.TESTFIELD (callee line 91, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 102, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 108, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 120, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 122, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 126, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 128, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 130, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.VALIDATE (callee line 136, not executed-path proof)
- Codeunit 70:188 -> Codeunit 70.CalculateInvoiceDiscount -> None.DELETE (callee line 146, not executed-path proof)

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
- codeunit/Codeunit5760.txt:86 WhseRcptHeader.TESTFIELD => Table 7316 (typed_record)
- codeunit/Codeunit5760.txt:89 WhseRcptHeader.TESTFIELD => Table 7316 (typed_record)
- codeunit/Codeunit5760.txt:167 PurchHeader.VALIDATE => Table 38 (typed_record)
- codeunit/Codeunit5760.txt:186 SalesHeader.VALIDATE => Table 36 (typed_record)
- codeunit/Codeunit5760.txt:203 TransHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit5760.txt:238 PurchLine.VALIDATE => Table 39 (typed_record)
- codeunit/Codeunit5760.txt:242 PurchLine.VALIDATE => Table 39 (typed_record)
- codeunit/Codeunit5760.txt:252 PurchLine.VALIDATE => Table 39 (typed_record)
- codeunit/Codeunit5760.txt:256 PurchLine.VALIDATE => Table 39 (typed_record)
- codeunit/Codeunit5760.txt:273 SalesLine.VALIDATE => Table 37 (typed_record)
- codeunit/Codeunit5760.txt:277 SalesLine.VALIDATE => Table 37 (typed_record)
- codeunit/Codeunit5760.txt:287 SalesLine.VALIDATE => Table 37 (typed_record)
- codeunit/Codeunit5760.txt:291 SalesLine.VALIDATE => Table 37 (typed_record)
- codeunit/Codeunit5760.txt:307 TransLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit5760.txt:315 TransLine.VALIDATE => Table 5741 (typed_record)
- codeunit/Codeunit5760.txt:440 WhseRcptLine2.VALIDATE => Table 7317 (typed_record)
- codeunit/Codeunit5760.txt:441 WhseRcptLine2.VALIDATE => Table 7317 (typed_record)
- codeunit/Codeunit5760.txt:826 PenerimaanBrgLine.VALIDATE => Table 50032 (typed_record)
- codeunit/Codeunit5760.txt:827 PenerimaanBrgLine.VALIDATE => Table 50032 (typed_record)
- codeunit/Codeunit12.txt:211 Currency.TESTFIELD => Table 4 (typed_record)
- codeunit/Codeunit12.txt:314 VATPostingSetup.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit12.txt:319 VATPostingSetup.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit12.txt:753 GLAcc.TESTFIELD => Table 15 (typed_record)
- codeunit/Codeunit12.txt:796 Cust.TESTFIELD => Table 18 (typed_record)
- codeunit/Codeunit12.txt:876 Vend.TESTFIELD => Table 23 (typed_record)
- codeunit/Codeunit12.txt:946 BankAcc.TESTFIELD => Table 270 (typed_record)
- codeunit/Codeunit12.txt:948 BankAcc.TESTFIELD => Table 270 (typed_record)
- codeunit/Codeunit12.txt:953 BankAcc.TESTFIELD => Table 270 (typed_record)
- codeunit/Codeunit12.txt:1041 BankAccPostingGr.TESTFIELD => Table 277 (typed_record)
- codeunit/Codeunit12.txt:1135 ICPartner.TESTFIELD => Table 413 (typed_record)
- codeunit/Codeunit12.txt:1138 ICPartner.TESTFIELD => Table 413 (typed_record)
- codeunit/Codeunit12.txt:1351 GLAcc.TESTFIELD => Table 15 (typed_record)
- codeunit/Codeunit12.txt:1352 GLAcc.TESTFIELD => Table 15 (typed_record)
- codeunit/Codeunit12.txt:2480 Cust.TESTFIELD => Table 18 (typed_record)
- codeunit/Codeunit12.txt:2528 OldCustLedgEntry.TESTFIELD => Table 21 (typed_record)
- codeunit/Codeunit12.txt:2991 Vend.TESTFIELD => Table 23 (typed_record)
- codeunit/Codeunit12.txt:3008 VendLedgEntry.MODIFY => Table 25 (typed_record)
- codeunit/Codeunit12.txt:3039 OldVendLedgEntry.TESTFIELD => Table 25 (typed_record)
- codeunit/Codeunit12.txt:3329 VATPostingSetup.TESTFIELD => Table 325 (typed_record)
- codeunit/Codeunit12.txt:3364 VATPostingSetup.TESTFIELD => Table 325 (typed_record)
- codeunit/Codeunit12.txt:3371 VATPostingSetup.TESTFIELD => Table 325 (typed_record)
- codeunit/Codeunit12.txt:3659 DtldCustLedgEntry.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit12.txt:3677 DtldCustLedgEntry2.TESTFIELD => Table 379 (typed_record)
- codeunit/Codeunit12.txt:3699 DtldCustLedgEntry2.TESTFIELD => Table 379 (typed_record)
- codeunit/Codeunit12.txt:3806 DtldVendLedgEntry.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit12.txt:3824 DtldVendLedgEntry2.TESTFIELD => Table 380 (typed_record)
- codeunit/Codeunit12.txt:3845 DtldVendLedgEntry2.TESTFIELD => Table 380 (typed_record)
- codeunit/Codeunit12.txt:4001 VATEntry.TESTFIELD => Table 254 (typed_record)
- codeunit/Codeunit12.txt:4041 AddCurrency.TESTFIELD => Table 4 (typed_record)
- codeunit/Codeunit12.txt:4346 GLAcc.TESTFIELD => Table 15 (typed_record)
- codeunit/Codeunit12.txt:4347 GLAcc.TESTFIELD => Table 15 (typed_record)
- codeunit/Codeunit12.txt:4372 AddCurrency.TESTFIELD => Table 4 (typed_record)
- codeunit/Codeunit12.txt:4373 AddCurrency.TESTFIELD => Table 4 (typed_record)
- codeunit/Codeunit12.txt:4374 AddCurrency.TESTFIELD => Table 4 (typed_record)
- codeunit/Codeunit12.txt:4579 GenJnlLine.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit12.txt:4591 GenJnlLine.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit22.txt:313 ItemJnlLine.TESTFIELD => Table 83 (typed_record)
- codeunit/Codeunit22.txt:454 Item.TESTFIELD => Table 27 (typed_record)
- codeunit/Codeunit22.txt:461 ProdOrder.TESTFIELD => Table 5405 (typed_record)
- codeunit/Codeunit22.txt:477 MachCenter.TESTFIELD => Table 99000758 (typed_record)
- codeunit/Codeunit22.txt:480 WorkCenter.TESTFIELD => Table 99000754 (typed_record)
- codeunit/Codeunit22.txt:520 MfgItem.TESTFIELD => Table 27 (typed_record)
- codeunit/Codeunit22.txt:568 Item.TESTFIELD => Table 27 (typed_record)
- codeunit/Codeunit22.txt:573 Item.TESTFIELD => Table 27 (typed_record)
- codeunit/Codeunit22.txt:699 ProdOrderCapNeed.MODIFYALL => Table 5410 (typed_record)
- codeunit/Codeunit22.txt:1122 CompItem.TESTFIELD => Table 27 (typed_record)
- codeunit/Codeunit22.txt:1274 Application.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit22.txt:1474 ItemJnlLine.TESTFIELD => Table 83 (typed_record)
- codeunit/Codeunit22.txt:1475 ItemJnlLine.TESTFIELD => Table 83 (typed_record)
- codeunit/Codeunit22.txt:1485 ItemJnlLine.TESTFIELD => Table 83 (typed_record)
- codeunit/Codeunit22.txt:1520 OldItemLedgEntry.TESTFIELD => Table 32 (typed_record)
- codeunit/Codeunit22.txt:1521 OldItemLedgEntry.TESTFIELD => Table 32 (typed_record)
- codeunit/Codeunit22.txt:1522 OldItemLedgEntry.TESTFIELD => Table 32 (typed_record)
- codeunit/Codeunit22.txt:1537 OldItemLedgEntry.TESTFIELD => Table 32 (typed_record)
- codeunit/Codeunit22.txt:1538 OldItemLedgEntry.TESTFIELD => Table 32 (typed_record)
- codeunit/Codeunit22.txt:1540 OldItemLedgEntry.TESTFIELD => Table 32 (typed_record)
- codeunit/Codeunit22.txt:1541 OldItemLedgEntry.TESTFIELD => Table 32 (typed_record)
- codeunit/Codeunit22.txt:1544 OldItemLedgEntry.TESTFIELD => Table 32 (typed_record)
- codeunit/Codeunit22.txt:1545 OldItemLedgEntry.TESTFIELD => Table 32 (typed_record)
- codeunit/Codeunit22.txt:1549 OldItemLedgEntry.TESTFIELD => Table 32 (typed_record)
- codeunit/Codeunit22.txt:1551 OldItemLedgEntry.TESTFIELD => Table 32 (typed_record)
- codeunit/Codeunit22.txt:1564 OldItemLedgEntry.TESTFIELD => Table 32 (typed_record)
- codeunit/Codeunit22.txt:2966 OldValueEntry.MODIFYALL => Table 5802 (typed_record)
- codeunit/Codeunit22.txt:3044 ToValueEntry2.MODIFYALL => Table 5802 (typed_record)
- codeunit/Codeunit22.txt:3393 Item.TESTFIELD => Table 27 (typed_record)
- codeunit/Codeunit22.txt:3405 Item.TESTFIELD => Table 27 (typed_record)
- codeunit/Codeunit22.txt:3406 ItemTrackingCode.TESTFIELD => Table 6502 (typed_record)
- codeunit/Codeunit22.txt:3428 ItemJnlLine2.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit22.txt:3429 ItemJnlLine2.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit22.txt:3430 ItemJnlLine2.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit22.txt:3431 ItemJnlLine2.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit22.txt:3459 TempTrackingSpecification.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit22.txt:3505 ItemJnlLine2.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit22.txt:3506 ItemJnlLine2.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit22.txt:3625 TempTrackingSpecification.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit22.txt:3639 TempTrackingSpecification.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit22.txt:3667 TempTrackingSpecification.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit22.txt:3678 TempTrackingSpecification.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit22.txt:3687 Currency.TESTFIELD => Table 4 (typed_record)
- codeunit/Codeunit22.txt:3688 Currency.TESTFIELD => Table 4 (typed_record)
- codeunit/Codeunit22.txt:3732 Item.TESTFIELD => Table 27 (typed_record)
- codeunit/Codeunit22.txt:3933 ItemJnlLine.TESTFIELD => Table 83 (typed_record)
- codeunit/Codeunit22.txt:3935 ItemJnlLine.TESTFIELD => Table 83 (typed_record)
- codeunit/Codeunit22.txt:3947 SerialNoInfo.TESTFIELD => Table 6504 (typed_record)
- codeunit/Codeunit22.txt:3951 SerialNoInfo.TESTFIELD => Table 6504 (typed_record)
- codeunit/Codeunit22.txt:3957 SerialNoInfo.TESTFIELD => Table 6504 (typed_record)
- codeunit/Codeunit22.txt:3962 SerialNoInfo.TESTFIELD => Table 6504 (typed_record)
- codeunit/Codeunit22.txt:3969 LotNoInfo.TESTFIELD => Table 6505 (typed_record)
- codeunit/Codeunit22.txt:3973 LotNoInfo.TESTFIELD => Table 6505 (typed_record)
- codeunit/Codeunit22.txt:3979 LotNoInfo.TESTFIELD => Table 6505 (typed_record)
- codeunit/Codeunit22.txt:3984 LotNoInfo.TESTFIELD => Table 6505 (typed_record)
- codeunit/Codeunit22.txt:4287 OldItemLedgEntry.TESTFIELD => Table 32 (typed_record)
- codeunit/Codeunit22.txt:4396 ValueEntry.MODIFYALL => Table 5802 (typed_record)
- codeunit/Codeunit22.txt:4561 ItemJnlLine.TESTFIELD => Table 83 (typed_record)
- codeunit/Codeunit22.txt:4563 ItemJnlLine.TESTFIELD => Table 83 (typed_record)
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
- codeunit/Codeunit7313.txt:332 WhseActivLine.VALIDATE => Table 5767 (typed_record)
- codeunit/Codeunit7313.txt:345 WhseActivLine.TESTFIELD => Table 5767 (typed_record)
- codeunit/Codeunit7313.txt:390 WhseActivHeader.VALIDATE => Table 5766 (typed_record)
- codeunit/Codeunit7313.txt:397 WhseActivHeader.INSERT => Table 5766 (typed_record)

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
- codeunit/Codeunit5760.txt:66 [if_true @64] FIND('-') => TESTFIELD("Unit of Measure Code");
- codeunit/Codeunit5760.txt:70 [if_true @69] WhseRqst."Document Status" <> WhseRqst."Document Status"::Released => ERROR(Text000,"Source Document","Source No.");
- codeunit/Codeunit5760.txt:74 [if_true @73] Rec_Loc.Ownership => TESTFIELD(Owner);
- codeunit/Codeunit5760.txt:89 [if_true @88] WhseRcptHeader."Receiving No." = '' => WhseRcptHeader.TESTFIELD("Receiving No. Series");
- codeunit/Codeunit5760.txt:238 [if_true @237] ModifyLine => PurchLine.VALIDATE("Qty. to Receive","Qty. to Receive")
- codeunit/Codeunit5760.txt:242 [if_true @241] ModifyLine => PurchLine.VALIDATE("Return Qty. to Ship",-"Qty. to Receive");
- codeunit/Codeunit5760.txt:252 [if_true @251] ModifyLine => PurchLine.VALIDATE("Qty. to Receive",0);
- codeunit/Codeunit5760.txt:256 [if_true @255] ModifyLine => PurchLine.VALIDATE("Return Qty. to Ship",0);
- codeunit/Codeunit5760.txt:273 [if_true @272] ModifyLine => SalesLine.VALIDATE("Qty. to Ship",-"Qty. to Receive");
- codeunit/Codeunit5760.txt:277 [if_true @276] ModifyLine => SalesLine.VALIDATE("Return Qty. to Receive","Qty. to Receive");
- codeunit/Codeunit5760.txt:287 [if_true @286] ModifyLine => SalesLine.VALIDATE("Qty. to Ship",0);
- codeunit/Codeunit5760.txt:291 [if_true @290] ModifyLine => SalesLine.VALIDATE("Return Qty. to Receive",0);
- codeunit/Codeunit5760.txt:307 [if_true @306] ModifyLine => TransLine.VALIDATE("Qty. to Receive","Qty. to Receive");
- codeunit/Codeunit5760.txt:315 [if_true @314] ModifyLine => TransLine.VALIDATE("Qty. to Receive",0);
- codeunit/Codeunit5760.txt:440 [if_false @437] "Qty. Outstanding" = "Qty. to Receive" => WhseRcptLine2.VALIDATE("Qty. Received","Qty. Received" + "Qty. to Receive");
- codeunit/Codeunit5760.txt:441 [if_false @437] "Qty. Outstanding" = "Qty. to Receive" => WhseRcptLine2.VALIDATE("Qty. Outstanding","Qty. Outstanding" - "Qty. to Receive");
- codeunit/Codeunit5760.txt:444 [if_false @437] "Qty. Outstanding" = "Qty. to Receive" => WhseRcptLine2.Status := WhseRcptLine2.GetLineStatus;
- codeunit/Codeunit5760.txt:541 [if_true @538] NOT Location."Require Put-away" => Status := Status::"Completely Put Away";
- codeunit/Codeunit5760.txt:717 [if_true @716] SNRequired => TESTFIELD("Qty. per Unit of Measure",1);
- codeunit/Codeunit5760.txt:826 [if_true @824] PenerimaanBrgLine.FIND('-') => PenerimaanBrgLine.VALIDATE(PenerimaanBrgLine."Qty. Applied", PenerimaanBrgLine."Qty. Applied" + PenerimaanBrgApply."Qty. to Apply");
- codeunit/Codeunit5760.txt:827 [if_true @824] PenerimaanBrgLine.FIND('-') => PenerimaanBrgLine.VALIDATE(PenerimaanBrgLine."Qty. On Apply", PenerimaanBrgLine."Qty. On Apply" - PenerimaanBrgApply."Qty. to Apply");
- codeunit/Codeunit12.txt:314 [case_arm @311] "Gen. Posting Type" = "Gen. Posting Type"::Sale => VATPostingSetup.TESTFIELD("Sales VAT Account");
- codeunit/Codeunit12.txt:315 [case_arm @311] "Gen. Posting Type" = "Gen. Posting Type"::Sale => TESTFIELD("Account No.",VATPostingSetup."Sales VAT Account");
- codeunit/Codeunit12.txt:319 [case_arm @311] "Gen. Posting Type" = "Gen. Posting Type"::Purchase => VATPostingSetup.TESTFIELD("Purchase VAT Account");
- codeunit/Codeunit12.txt:320 [case_arm @311] "Gen. Posting Type" = "Gen. Posting Type"::Purchase => TESTFIELD("Account No.",VATPostingSetup."Purchase VAT Account");
- codeunit/Codeunit12.txt:753 [if_true @752] "Posting Date" = NORMALDATE("Posting Date") => GLAcc.TESTFIELD("Direct Posting",TRUE);
- codeunit/Codeunit12.txt:756 [if_true @755] DELCHR(Description,'=',' ') = '' => ERROR(
- codeunit/Codeunit12.txt:796 [if_true @795] "Posting Group" = '' => Cust.TESTFIELD("Customer Posting Group");
- codeunit/Codeunit12.txt:824 [if_true @823] "Currency Code" <> '' => TESTFIELD("Currency Factor");
- codeunit/Codeunit12.txt:876 [if_true @875] "Posting Group" = '' => Vend.TESTFIELD("Vendor Posting Group");
- codeunit/Codeunit12.txt:904 [if_true @903] "Currency Code" <> '' => TESTFIELD("Currency Factor");
- codeunit/Codeunit12.txt:948 [if_true @947] "Currency Code" = '' => BankAcc.TESTFIELD("Currency Code",'')
- codeunit/Codeunit12.txt:951 [if_true @950] BankAcc."Currency Code" <> '' => TESTFIELD("Currency Code",BankAcc."Currency Code");
- codeunit/Codeunit12.txt:983 [if_true @982] BankAcc."Currency Code" <> "Currency Code" => ERROR(BankPaymentTypeMustNotBeFilledErr);
- codeunit/Codeunit12.txt:987 [case_arm @984] "Bank Payment Type" = "Bank Payment Type"::"Computer Check" => TESTFIELD("Check Printed",TRUE);
- codeunit/Codeunit12.txt:1007 [if_true @1006] "Document No." = '' => ERROR(DocNoMustBeEnteredErr,"Bank Payment Type");
- codeunit/Codeunit12.txt:1026 [if_true @1025] CheckLedgEntry.FINDFIRST => ERROR(CheckAlreadyExistsErr,"Document No.");
- codeunit/Codeunit12.txt:1135 [if_true @1134] ("Document Type" = "Document Type"::"Credit Memo") XOR (Amount > 0) => ICPartner.TESTFIELD("Receivables Account");
- codeunit/Codeunit12.txt:1138 [if_false @1134] ("Document Type" = "Document Type"::"Credit Memo") XOR (Amount > 0) => ICPartner.TESTFIELD("Payables Account");
- codeunit/Codeunit12.txt:1351 [if_true @1349] GLAccNo <> '' => GLAcc.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit12.txt:1352 [if_true @1349] GLAccNo <> '' => GLAcc.TESTFIELD("Account Type",GLAcc."Account Type"::Posting);
- codeunit/Codeunit12.txt:2480 [if_true @2479] "Posting Group" = '' => Cust.TESTFIELD("Customer Posting Group");
- codeunit/Codeunit12.txt:2528 [if_true @2518] GenJnlLine."Applies-to Doc. No." <> '' => OldCustLedgEntry.TESTFIELD(Positive,NOT NewCVLedgEntryBuf.Positive);
- codeunit/Codeunit12.txt:2691 [case_arm @2673] "Entry Type" = "Entry Type"::"Payment Discount (VAT Excl.)" => TESTFIELD("Gen. Prod. Posting Group");
- codeunit/Codeunit12.txt:2715 [case_arm @2673] "Entry Type" = "Entry Type"::"Payment Tolerance (VAT Excl.)" => TESTFIELD("Gen. Prod. Posting Group");
- codeunit/Codeunit12.txt:2991 [if_true @2990] "Posting Group" = '' => Vend.TESTFIELD("Vendor Posting Group");
- codeunit/Codeunit12.txt:3039 [if_true @3030] GenJnlLine."Applies-to Doc. No." <> '' => OldVendLedgEntry.TESTFIELD(Positive,NOT NewCVLedgEntryBuf.Positive);
- codeunit/Codeunit12.txt:3329 [case_arm @3324] VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Normal VAT",
      => VATPostingSetup.TESTFIELD("VAT Calculation Type",VATEntry."VAT Calculation Type");
- codeunit/Codeunit12.txt:3337 [case_arm @3324] VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Sales Tax" => TESTFIELD("Tax Jurisdiction Code");
- codeunit/Codeunit12.txt:3364 [case_arm @3359] VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Normal VAT",
      => VATPostingSetup.TESTFIELD("VAT Calculation Type",VATEntry."VAT Calculation Type");
- codeunit/Codeunit12.txt:3371 [case_arm @3359] VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT => VATPostingSetup.TESTFIELD("VAT Calculation Type",VATEntry."VAT Calculation Type");
- codeunit/Codeunit12.txt:3677 [if_true @3673] DtldCustLedgEntry."Transaction No." <> 0 => DtldCustLedgEntry2.TESTFIELD(Unapplied,FALSE);
- codeunit/Codeunit12.txt:3824 [if_true @3820] DtldVendLedgEntry."Transaction No." <> 0 => DtldVendLedgEntry2.TESTFIELD(Unapplied,FALSE);
- codeunit/Codeunit12.txt:4001 [if_false @3992] VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT => VATEntry.TESTFIELD("Tax Jurisdiction Code");
- codeunit/Codeunit12.txt:4335 [if_true @4319] (GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None) AND
     => GLEntry.Quantity := 0;
- codeunit/Codeunit12.txt:4346 [if_true @4319] (GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None) AND
     => GLAcc.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit12.txt:4347 [if_true @4319] (GenJnlLine."Additional-Currency Posting" = GenJnlLine."Additional-Currency Posting"::None) AND
     => GLAcc.TESTFIELD("Account Type",GLAcc."Account Type"::Posting);
- codeunit/Codeunit12.txt:4485 [case_else @4479] "Document Type" => ERROR(IncorrectDocTypeErr,"Document Type");
- codeunit/Codeunit12.txt:4506 [case_else @4500] "Document Type" => ERROR(IncorrectDocTypeErr,"Document Type");
- codeunit/Codeunit12.txt:4579 [if_true @4572] GenJnlLine."Document Type" IN
         [GenJnlLine."Document Type"::Invoice,
          GenJnlLine."D => GenJnlLine.TESTFIELD("External Document No.");
- codeunit/Codeunit12.txt:4598 [if_true @4597] NOT OldVendLedgEntry.ISEMPTY => ERROR(
- codeunit/Codeunit12.txt:4615 [if_true @4614] NOT DimMgt.CheckDimValuePosting(TableID,AccNo,GenJnlLine."Dimension Set ID") => ERROR(DimMgt.GetDimValuePostingErr);
- codeunit/Codeunit12.txt:4636 [if_true @4635] GenJnlLine."Line No." <> 0 => ERROR(
- codeunit/Codeunit22.txt:225 [case_arm @223] "Entry Type" = "Entry Type"::"Assembly Consumption","Entry Type"::"Assembly Output" => TESTFIELD("Order Type","Order Type"::Assembly);
- codeunit/Codeunit22.txt:227 [case_arm @223] "Entry Type" = "Entry Type"::Consumption,"Entry Type"::Output => TESTFIELD("Order Type","Order Type"::Production);
- codeunit/Codeunit22.txt:229 [if_true @218] ("Entry Type" IN
            ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembly => TESTFIELD("Order No.");
- codeunit/Codeunit22.txt:231 [if_true @230] IsAssemblyOutputLine => TESTFIELD("Order Line No.",0)
- codeunit/Codeunit22.txt:233 [if_false @230] IsAssemblyOutputLine => TESTFIELD("Order Line No.");
- codeunit/Codeunit22.txt:337 [if_true @336] SNRequired AND (ItemJnlLine."Serial No." = '') => ERROR(SerialNoRequiredErr,ItemJnlLine."Item No.");
- codeunit/Codeunit22.txt:339 [if_true @338] LotRequired AND (ItemJnlLine."Lot No." = '') => ERROR(LotNoRequiredErr,ItemJnlLine."Item No.");
- codeunit/Codeunit22.txt:353 [if_true @352] RemQtyToPostThisLine * RemQtyToPost < 0 => ERROR(Text001); // Assertion: Test signing
- codeunit/Codeunit22.txt:454 [if_true @453] NOT CalledFromAdjustment => Item.TESTFIELD("Inventory Value Zero",FALSE);
- codeunit/Codeunit22.txt:459 [if_false @456] "Item Shpt. Entry No." <> 0 => TESTFIELD("Order Type","Order Type"::Production);
- codeunit/Codeunit22.txt:461 [if_false @456] "Item Shpt. Entry No." <> 0 => ProdOrder.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit22.txt:472 [if_true @471] ProdOrderRtngLine.FINDFIRST => TESTFIELD("Operation No.");
- codeunit/Codeunit22.txt:473 [if_true @471] ProdOrderRtngLine.FINDFIRST => TESTFIELD("No.");
- codeunit/Codeunit22.txt:477 [if_true @475] Type = Type::"Machine Center" => MachCenter.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit22.txt:480 [if_true @471] ProdOrderRtngLine.FINDFIRST => WorkCenter.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit22.txt:514 [if_true @513] ("Output Quantity" < 0) AND NOT Adjustment => TESTFIELD("Applies-to Entry");
- codeunit/Codeunit22.txt:516 [if_true @513] ("Output Quantity" < 0) AND NOT Adjustment => TESTFIELD("Lot No.",ItemLedgerEntry."Lot No.");
- codeunit/Codeunit22.txt:517 [if_true @513] ("Output Quantity" < 0) AND NOT Adjustment => TESTFIELD("Serial No.",ItemLedgerEntry."Serial No.");
- codeunit/Codeunit22.txt:520 [if_true @511] LastOperation AND ("Output Quantity" <> 0) => MfgItem.TESTFIELD("Gen. Prod. Posting Group");
- codeunit/Codeunit22.txt:568 [if_true @567] NOT CalledFromAdjustment => Item.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit22.txt:573 [if_true @572] ("Inventory Posting Group" = '') AND (Item.Type = Item.Type::Inventory) => Item.TESTFIELD("Inventory Posting Group");
- codeunit/Codeunit22.txt:699 [if_true @698] Finished => ProdOrderCapNeed.MODIFYALL("Allocated Time",0)
- codeunit/Codeunit22.txt:868 [if_true @867] Type = Type::Resource => TESTFIELD("Inventory Posting Group",'')
- codeunit/Codeunit22.txt:870 [if_false @867] Type = Type::Resource => TESTFIELD("Inventory Posting Group");
- codeunit/Codeunit22.txt:1174 [if_true @1173] LotRequired AND ("Lot No." = '') => ERROR(LotNoRequiredErr,"Item No.");
- codeunit/Codeunit22.txt:1263 [if_true @1262] ItemLedgEntry1.Correction => ERROR(Text025);
- codeunit/Codeunit22.txt:1266 [if_true @1265] ItemLedgEntry2.Correction => ERROR(Text025);
- codeunit/Codeunit22.txt:1269 [if_true @1268] ItemLedgEntry1."Drop Shipment" AND ItemLedgEntry2."Drop Shipment" => ERROR(Text024);
- codeunit/Codeunit22.txt:1272 [if_true @1271] ItemLedgEntry2."Entry Type" = ItemLedgEntry2."Entry Type"::Transfer => ERROR(Text023);
- codeunit/Codeunit22.txt:1474 [if_true @1473] ItemJnlLine."Assemble to Order" => ItemJnlLine.TESTFIELD("Reserved Qty. (Base)");
- codeunit/Codeunit22.txt:1475 [if_true @1473] ItemJnlLine."Assemble to Order" => ItemJnlLine.TESTFIELD("Applies-to Entry");
- codeunit/Codeunit22.txt:1485 [if_true @1484] Item."Costing Method" = Item."Costing Method"::Specific => ItemJnlLine.TESTFIELD("Serial No.");
- codeunit/Codeunit22.txt:1514 [if_true @1513] ItemLedgEntry.Quantity < 0 => ERROR(Text003,ReservEntry."Item No.");
- codeunit/Codeunit22.txt:1518 [if_true @1517] OldItemLedgEntry."Remaining Quantity" < ReservEntry2."Quantity (Base)" => ERROR(Text003,ReservEntry2."Item No.");
- codeunit/Codeunit22.txt:1520 [if_true @1510] UseReservationApplication => OldItemLedgEntry.TESTFIELD("Item No.",ItemJnlLine."Item No.");
- codeunit/Codeunit22.txt:1521 [if_true @1510] UseReservationApplication => OldItemLedgEntry.TESTFIELD("Variant Code",ItemJnlLine."Variant Code");
- codeunit/Codeunit22.txt:1522 [if_true @1510] UseReservationApplication => OldItemLedgEntry.TESTFIELD("Location Code",ItemJnlLine."Location Code");
- codeunit/Codeunit22.txt:1537 [if_true @1534] FirstApplication => OldItemLedgEntry.TESTFIELD("Item No.",ItemLedgEntry."Item No.");
- codeunit/Codeunit22.txt:1538 [if_true @1534] FirstApplication => OldItemLedgEntry.TESTFIELD("Variant Code",ItemLedgEntry."Variant Code");
- codeunit/Codeunit22.txt:1540 [if_true @1534] FirstApplication => OldItemLedgEntry.TESTFIELD(Positive,NOT ItemLedgEntry.Positive);
- codeunit/Codeunit22.txt:1541 [if_true @1534] FirstApplication => OldItemLedgEntry.TESTFIELD("Location Code",ItemLedgEntry."Location Code");
- codeunit/Codeunit22.txt:1544 [if_true @1542] Location.GET(ItemLedgEntry."Location Code") => OldItemLedgEntry.TESTFIELD("Order Type",OldItemLedgEntry."Order Type"::Transfer);
- codeunit/Codeunit22.txt:1545 [if_true @1542] Location.GET(ItemLedgEntry."Location Code") => OldItemLedgEntry.TESTFIELD("Order No.",ItemLedgEntry."Order No.");
- codeunit/Codeunit22.txt:1549 [if_true @1548] ItemTrackingCode."SN Specific Tracking" OR ItemLedgEntry."Drop Shipment" => OldItemLedgEntry.TESTFIELD("Serial No.",ItemLedgEntry."Serial No.");
- codeunit/Codeunit22.txt:1551 [if_true @1550] ItemTrackingCode."Lot Specific Tracking" OR ItemLedgEntry."Drop Shipment" => OldItemLedgEntry.TESTFIELD("Lot No.",ItemLedgEntry."Lot No.");
- codeunit/Codeunit22.txt:1564 [if_false @1557] (ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") <=
               => OldItemLedgEntry.TESTFIELD(Open,TRUE);
- codeunit/Codeunit22.txt:1577 [if_true @1576] NOT AllowProdApplication(OldItemLedgEntry,ItemLedgEntry) => ERROR(
- codeunit/Codeunit22.txt:1906 [if_true @1899] "Entry Type" IN
           ["Entry Type"::Sale,
            "Entry Type"::"Negative Adjmt.",
        => ItemLedgEntry.Quantity := -Quantity;
- codeunit/Codeunit22.txt:1909 [if_false @1899] "Entry Type" IN
           ["Entry Type"::Sale,
            "Entry Type"::"Negative Adjmt.",
        => ItemLedgEntry.Quantity := Quantity;
- codeunit/Codeunit22.txt:1928 [if_true @1925] (ItemLedgEntry.Quantity < 0) AND
               (ItemTrackingCode."SN Specific Tracking" OR ItemTrac => ERROR(Text018,"Serial No.","Lot No.","Item No.","Variant Code");
- codeunit/Codeunit22.txt:1934 [if_true @1933] ItemTrackingMgt.FindInInventory("Item No.","Variant Code","New Serial No.") => ERROR(Text014,"New Serial No.");
- codeunit/Codeunit22.txt:1937 [if_true @1936] ItemTrackingMgt.FindInInventory("Item No.","Variant Code","Serial No.") => ERROR(Text014,"Serial No.");
- codeunit/Codeunit22.txt:1941 [if_true @1940] NOT (ItemLedgEntry.Quantity IN [-1,0,1]) => ERROR(Text033);
- codeunit/Codeunit22.txt:1948 [if_true @1945] (Item.Reserve = Item.Reserve::Always) AND
               (ItemLedgEntry.Quantity < 0) => ERROR(Text012,ItemLedgEntry."Item No.");
- codeunit/Codeunit22.txt:2160 [if_true @2158] OldItemApplnEntry.FINDFIRST => ItemApplnEntry.Quantity := ItemApplnEntry.Quantity + Quantity;
- codeunit/Codeunit22.txt:2176 [if_true @2168] NOT ItemApplnEntryExists => ItemApplnEntry.Quantity := Quantity;
- codeunit/Codeunit22.txt:2215 [if_true @2214] NOT ISEMPTY => MODIFYALL("Output Completely Invd. Date",PostingDate);
- codeunit/Codeunit22.txt:2725 [if_true @2724] ABS("Invoiced Quantity") > ABS(Quantity) => ERROR(Text030,"Entry No.");
- codeunit/Codeunit22.txt:2966 [if_false @2947] Positive => OldValueEntry.MODIFYALL("Valuation Date",ValueEntry."Valuation Date");
- codeunit/Codeunit22.txt:3044 [if_true @3043] ToValueEntry2."Valuation Date" < FromValuationDate => ToValueEntry2.MODIFYALL("Valuation Date",FromValuationDate);
- codeunit/Codeunit22.txt:3393 [if_true @3392] NOT CalledFromAdjustment => Item.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit22.txt:3405 [if_true @3404] Item."Costing Method" = Item."Costing Method"::Specific => Item.TESTFIELD("Item Tracking Code");
- codeunit/Codeunit22.txt:3406 [if_true @3404] Item."Costing Method" = Item."Costing Method"::Specific => ItemTrackingCode.TESTFIELD("SN Specific Tracking",TRUE);
- codeunit/Codeunit22.txt:3424 [if_true @3423] NOT TempTrackingSpecification.ISEMPTY => ERROR(Text021,ItemJnlLine2.FIELDCAPTION("Operation No."),ItemJnlLine2."Operation No.");
- codeunit/Codeunit22.txt:3427 [if_true @3426] TempTrackingSpecification.ISEMPTY => ERROR(Text100);
- codeunit/Codeunit22.txt:3428 [if_false @3422] DisableItemTracking => ItemJnlLine2.TESTFIELD("Serial No.",'');
- codeunit/Codeunit22.txt:3429 [if_false @3422] DisableItemTracking => ItemJnlLine2.TESTFIELD("Lot No.",'');
- codeunit/Codeunit22.txt:3430 [if_false @3422] DisableItemTracking => ItemJnlLine2.TESTFIELD("New Serial No.",'');
- codeunit/Codeunit22.txt:3431 [if_false @3422] DisableItemTracking => ItemJnlLine2.TESTFIELD("New Lot No.",'');
- codeunit/Codeunit22.txt:3459 [if_false @3422] DisableItemTracking => TempTrackingSpecification.TESTFIELD("Warranty Date");
- codeunit/Codeunit22.txt:3505 [if_true @3502] TempTrackingSpecification.FINDFIRST => ItemJnlLine2.TESTFIELD("Serial No.",TempTrackingSpecification."Serial No.");
- codeunit/Codeunit22.txt:3506 [if_true @3502] TempTrackingSpecification.FINDFIRST => ItemJnlLine2.TESTFIELD("Lot No.",TempTrackingSpecification."Lot No.");
- codeunit/Codeunit22.txt:3525 [if_true @3524] NOT ItemJnlLine2.Correction => ERROR(Text011);
- codeunit/Codeunit22.txt:3625 [if_true @3624] NOT TempTrackingSpecification.Correction => TempTrackingSpecification.TESTFIELD("Expiration Date");
- codeunit/Codeunit22.txt:3639 [if_true @3638] EntriesExist => TempTrackingSpecification.TESTFIELD("Expiration Date",ExistingExpirationDate);
- codeunit/Codeunit22.txt:3667 [if_true @3664] (SumOfEntries > 0) AND
               ((SumOfEntries <> SumLot) OR (TempTrackingSpecification."New L => TempTrackingSpecification.TESTFIELD("New Expiration Date",ExistingExpirationDate);
- codeunit/Codeunit22.txt:3678 [if_true @3677] ItemTrackingCode."Man. Expir. Date Entry Reqd." => TempTrackingSpecification.TESTFIELD("New Expiration Date");
- codeunit/Codeunit22.txt:3687 [if_true @3685] GLSetup."Additional Reporting Currency" <> '' => Currency.TESTFIELD("Unit-Amount Rounding Precision");
- codeunit/Codeunit22.txt:3688 [if_true @3685] GLSetup."Additional Reporting Currency" <> '' => Currency.TESTFIELD("Amount Rounding Precision");
- codeunit/Codeunit22.txt:3732 [if_true @3731] Item.GET(OldItemLedgEntry."Item No.") => Item.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit22.txt:3928 [if_true @3927] SNRequired AND (ItemJnlLine."Serial No." = '') => ERROR(SerialNoRequiredErr,ItemJnlLine."Item No.");
- codeunit/Codeunit22.txt:3930 [if_true @3929] LotRequired AND (ItemJnlLine."Lot No." = '') => ERROR(LotNoRequiredErr,ItemJnlLine."Item No.");
- codeunit/Codeunit22.txt:3933 [if_true @3932] SNRequired => ItemJnlLine.TESTFIELD("New Serial No.");
- codeunit/Codeunit22.txt:3935 [if_true @3934] LotRequired => ItemJnlLine.TESTFIELD("New Lot No.");
- codeunit/Codeunit22.txt:3947 [if_true @3944] SNInfoRequired => SerialNoInfo.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit22.txt:3951 [if_true @3948] TrackingSpecification."New Serial No." <> '' => SerialNoInfo.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit22.txt:3957 [if_true @3954] SerialNoInfo.GET(
             ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecifica => SerialNoInfo.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit22.txt:3962 [if_true @3959] SerialNoInfo.GET(
               ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecifi => SerialNoInfo.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit22.txt:3969 [if_true @3966] LotInfoRequired => LotNoInfo.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit22.txt:3973 [if_true @3970] TrackingSpecification."New Lot No." <> '' => LotNoInfo.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit22.txt:3979 [if_true @3976] LotNoInfo.GET(
             ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecificatio => LotNoInfo.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit22.txt:3984 [if_true @3981] LotNoInfo.GET(
               ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code",TrackingSpecificat => LotNoInfo.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit22.txt:4313 [if_true @4312] NOT Enough AND FixedApplication => ERROR(Text027);
- codeunit/Codeunit22.txt:4339 [if_true @4338] NOT AllowProdApplication(OldItemLedgerEntry,GlobalItemLedgEntry) => ERROR(
- codeunit/Codeunit22.txt:4347 [if_true @4346] ItemApplnEntry.CheckIsCyclicalLoop(GlobalItemLedgerEntry,OldItemLedgerEntry) => ERROR(
- codeunit/Codeunit22.txt:4561 [if_true @4560] SNRequired => ItemJnlLine.TESTFIELD("Serial No.",TempHandlingSpecification."Serial No.");
- codeunit/Codeunit22.txt:4563 [if_true @4562] LotRequired => ItemJnlLine.TESTFIELD("Lot No.",TempHandlingSpecification."Lot No.");
- codeunit/Codeunit22.txt:4696 [if_true @4695] ItemLedgerEntry."Item Tracking" = ItemLedgerEntry."Item Tracking"::None => ERROR(Text032,ItemLedgerEntry."Item No.",SalesShipmentHeader."Order No.");
- codeunit/Codeunit22.txt:4697 [if_true @4693] ItemLedgerEntry."Invoiced Quantity" > ABS(TotalInvoicedQty) => ERROR(
- codeunit/Codeunit22.txt:4882 [if_true @4881] Dec_RemainingQty < "Quantity (Base)" => ERROR(Text50000, Dec_RemainingQty, "Quantity (Base)")
- codeunit/Codeunit22.txt:4885 [if_false @4881] Dec_RemainingQty < "Quantity (Base)" => Ownership.Quantity := -"Quantity (Base)";
- codeunit/Codeunit22.txt:4887 [if_false @4874] "Entry Type" IN
              ["Entry Type"::Sale
              ,"Entry Type"::"Negative Adjmt."
    => Ownership.Quantity := "Quantity (Base)";
- codeunit/Codeunit22.txt:4895 [if_true @4894] Dec_RemainingQty < "Quantity (Base)" => ERROR(Text50000, Dec_RemainingQty, "Quantity (Base)")
- codeunit/Codeunit22.txt:4898 [if_false @4894] Dec_RemainingQty < "Quantity (Base)" => Ownership.Quantity := -"Quantity (Base)";
- codeunit/Codeunit22.txt:4900 [if_false @4891] "Document Type" = "Document Type"::"Transfer Shipment" => Ownership.Quantity := "Quantity (Base)";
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
- codeunit/Codeunit7313.txt:345 [if_true @344] "Serial No." <> '' => WhseActivLine.TESTFIELD("Qty. per Unit of Measure",1);
- codeunit/Codeunit7313.txt:782 [if_true @781] Location."Directed Put-away and Pick" => Quantity := "Qty. Cross-Docked (Base)" / PutAwayItemUOM."Qty. per Unit of Measure"
- codeunit/Codeunit7313.txt:784 [if_false @781] Location."Directed Put-away and Pick" => Quantity := "Qty. Cross-Docked";
- codeunit/Codeunit7313.txt:805 [if_true @804] Location."Directed Put-away and Pick" => Quantity := ("Qty. (Base)" - "Qty. Cross-Docked (Base)") / PutAwayItemUOM."Qty. per Unit of Measure"
- codeunit/Codeunit7313.txt:807 [if_false @804] Location."Directed Put-away and Pick" => Quantity := Quantity - "Qty. Cross-Docked";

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

### Codeunit 5760 / Code
Source: codeunit/Codeunit5760.txt
- L64 [conditional_branch] IF FIND('-') THEN
- L66 [validation] TESTFIELD("Unit of Measure Code");
- L69 [conditional_branch] IF WhseRqst."Document Status" <> WhseRqst."Document Status"::Released THEN
- L70 [validation] ERROR(Text000,"Source Document","Source No.");
- L73 [conditional_branch] IF Rec_Loc.Ownership THEN
- L74 [validation] TESTFIELD(Owner);
- L77 [conditional_branch] ELSE
- L78 [validation] ERROR(Text001);
- L86 [validation] WhseRcptHeader.TESTFIELD("Posting Date");
- L88 [conditional_branch] IF WhseRcptHeader."Receiving No." = '' THEN BEGIN
- L89 [validation] WhseRcptHeader.TESTFIELD("Receiving No. Series");
- L96 [transaction_boundary] COMMIT;
- L108 [transaction_boundary] COMMIT;
- L113 [conditional_branch] IF FINDLAST THEN;
- L121 [conditional_branch] IF PutAwayRequired AND NOT Location."Use Put-away Worksheet" THEN

### Codeunit 5760 / GetSourceDocument
Source: codeunit/Codeunit5760.txt
- L132 [conditional_branch] CASE "Source Type" OF

### Codeunit 5760 / MakePreliminaryChecks
Source: codeunit/Codeunit5760.txt
- L147 [conditional_branch] IF GenJnlCheckLine.DateNotAllowed("Posting Date") THEN

### Codeunit 5760 / InitSourceDocumentHeader
Source: codeunit/Codeunit5760.txt
- L159 [conditional_branch] CASE "Source Type" OF
- L167 [record_update] PurchHeader.VALIDATE("Posting Date",WhseRcptHeader."Posting Date");
- L172 [conditional_branch] IF WhseRcptHeader."Vendor Shipment No." <> '' THEN BEGIN
- L176 [conditional_branch] IF ModifyHeader THEN
- L186 [record_update] SalesHeader.VALIDATE("Posting Date",WhseRcptHeader."Posting Date");
- L190 [conditional_branch] IF WhseRcptHeader."Vendor Shipment No." <> '' THEN BEGIN
- L194 [conditional_branch] IF ModifyHeader THEN
- L203 [record_update] TransHeader.VALIDATE("Posting Date",WhseRcptHeader."Posting Date");
- L206 [conditional_branch] IF WhseRcptHeader."Vendor Shipment No." <> '' THEN BEGIN
- L210 [conditional_branch] IF ModifyHeader THEN

### Codeunit 5760 / InitSourceDocumentLines
Source: codeunit/Codeunit5760.txt
- L226 [conditional_branch] CASE "Source Type" OF
- L231 [conditional_branch] IF PurchLine.FIND('-') THEN
- L234 [conditional_branch] IF FINDFIRST THEN BEGIN
- L235 [conditional_branch] IF "Source Document" = "Source Document"::"Purchase Order" THEN BEGIN
- L237 [conditional_branch] IF ModifyLine THEN
- L238 [record_update] PurchLine.VALIDATE("Qty. to Receive","Qty. to Receive")
- L239 [conditional_branch] END ELSE BEGIN
- L241 [conditional_branch] IF ModifyLine THEN
- L242 [record_update] PurchLine.VALIDATE("Return Qty. to Ship",-"Qty. to Receive");
- L244 [conditional_branch] IF PurchLine."Bin Code" <> "Bin Code" THEN BEGIN
- L248 [conditional_branch] END ELSE
- L249 [conditional_branch] IF "Source Document" = "Source Document"::"Purchase Order" THEN BEGIN
- L251 [conditional_branch] IF ModifyLine THEN
- L252 [record_update] PurchLine.VALIDATE("Qty. to Receive",0);
- L253 [conditional_branch] END ELSE BEGIN
- L255 [conditional_branch] IF ModifyLine THEN
- L256 [record_update] PurchLine.VALIDATE("Return Qty. to Ship",0);
- L258 [conditional_branch] IF ModifyLine THEN
- L266 [conditional_branch] IF SalesLine.FIND('-') THEN
- L269 [conditional_branch] IF FINDFIRST THEN BEGIN
- L270 [conditional_branch] IF "Source Document" = "Source Document"::"Sales Order" THEN BEGIN
- L272 [conditional_branch] IF ModifyLine THEN
- L273 [record_update] SalesLine.VALIDATE("Qty. to Ship",-"Qty. to Receive");
- L274 [conditional_branch] END ELSE BEGIN
- L276 [conditional_branch] IF ModifyLine THEN
- L277 [record_update] SalesLine.VALIDATE("Return Qty. to Receive","Qty. to Receive");
- L279 [conditional_branch] IF SalesLine."Bin Code" <> "Bin Code" THEN BEGIN
- L283 [conditional_branch] END ELSE
- L284 [conditional_branch] IF "Source Document" = "Source Document"::"Sales Order" THEN BEGIN
- L286 [conditional_branch] IF ModifyLine THEN
- L287 [record_update] SalesLine.VALIDATE("Qty. to Ship",0);
- L288 [conditional_branch] END ELSE BEGIN
- L290 [conditional_branch] IF ModifyLine THEN
- L291 [record_update] SalesLine.VALIDATE("Return Qty. to Receive",0);
- L293 [conditional_branch] IF ModifyLine THEN
- L301 [conditional_branch] IF TransLine.FIND('-') THEN
- L304 [conditional_branch] IF FINDFIRST THEN BEGIN
- L306 [conditional_branch] IF ModifyLine THEN
- L307 [record_update] TransLine.VALIDATE("Qty. to Receive","Qty. to Receive");
- L308 [conditional_branch] IF TransLine."Transfer-To Bin Code" <> "Bin Code" THEN BEGIN
- L312 [conditional_branch] END ELSE BEGIN
- L314 [conditional_branch] IF ModifyLine THEN
- L315 [record_update] TransLine.VALIDATE("Qty. to Receive",0);
- L317 [conditional_branch] IF ModifyLine THEN

### Codeunit 5760 / PostSourceDocument
Source: codeunit/Codeunit5760.txt
- L337 [conditional_branch] CASE "Source Type" OF
- L340 [conditional_branch] IF "Source Document" = "Source Document"::"Purchase Order" THEN
- L342 [conditional_branch] ELSE
- L355 [conditional_branch] CASE WhseSetup."Receipt Posting Policy" OF
- L358 [conditional_branch] IF PurchPost.RUN(PurchHeader) THEN
- L371 [conditional_branch] IF "Source Document" = "Source Document"::"Sales Order" THEN
- L373 [conditional_branch] ELSE
- L378 [conditional_branch] CASE WhseSetup."Receipt Posting Policy" OF
- L381 [conditional_branch] IF SalesPost.RUN(SalesHeader) THEN
- L394 [conditional_branch] IF HideValidationDialog THEN
- L397 [conditional_branch] CASE WhseSetup."Receipt Posting Policy" OF
- L400 [conditional_branch] IF TransferPostReceipt.RUN(TransHeader) THEN

### Codeunit 5760 / GetResultMessage
Source: codeunit/Codeunit5760.txt
- L420 [conditional_branch] IF CounterPutAways > 0 THEN

### Codeunit 5760 / PostUpdateWhseDocuments
Source: codeunit/Codeunit5760.txt
- L431 [conditional_branch] IF FIND('-') THEN BEGIN
- L437 [conditional_branch] IF "Qty. Outstanding" = "Qty. to Receive" THEN
- L439 [conditional_branch] ELSE BEGIN
- L440 [record_update] WhseRcptLine2.VALIDATE("Qty. Received","Qty. Received" + "Qty. to Receive");
- L441 [record_update] WhseRcptLine2.VALIDATE("Qty. Outstanding","Qty. Outstanding" - "Qty. to Receive");
- L444 [state_transition] WhseRcptLine2.Status := WhseRcptLine2.GetLineStatus;
- L451 [conditional_branch] IF WhseRcptHeader."Create Posted Header" THEN BEGIN
- L458 [conditional_branch] IF WhseRcptLine2.FINDFIRST THEN BEGIN
- L461 [conditional_branch] END ELSE BEGIN
- L467 [conditional_branch] IF Location."Require Put-away" THEN BEGIN
- L473 [conditional_branch] IF WhsePutawayRequest.INSERT THEN;

### Codeunit 5760 / CreatePostedRcptHeader
Source: codeunit/Codeunit5760.txt
- L485 [conditional_branch] IF NOT WhseRcptHeader."Create Posted Header" THEN BEGIN
- L497 [conditional_branch] IF NOT Location."Require Put-away" THEN
- L505 [conditional_branch] IF WhseComment.FIND('-') THEN

### Codeunit 5760 / CreatePostedRcptLine
Source: codeunit/Codeunit5760.txt
- L522 [state_transition] Quantity := WhseRcptLine."Qty. to Receive";
- L524 [conditional_branch] CASE WhseRcptLine."Source Document" OF
- L538 [conditional_branch] IF NOT Location."Require Put-away" THEN BEGIN
- L541 [state_transition] Status := Status::"Completely Put Away";

### Codeunit 5760 / UpdateWhseRcptLineBuf
Source: codeunit/Codeunit5760.txt
- L558 [conditional_branch] IF NOT WhseRcptLineBuf.FIND THEN BEGIN

### Codeunit 5760 / PostWhseJnlLine
Source: codeunit/Codeunit5760.txt
- L574 [conditional_branch] IF Location."Bin Mandatory" THEN BEGIN
- L587 [conditional_branch] IF TempWhseJnlLine2.FIND('-') THEN

### Codeunit 5760 / InsertWhseItemEntryRelation
Source: codeunit/Codeunit5760.txt
- L599 [conditional_branch] IF ItemEntryRelationCreated THEN BEGIN
- L600 [conditional_branch] IF TempWhseItemEntryRelation.FIND('-') THEN BEGIN
- L613 [conditional_branch] IF TempWhseSplitSpecification.FIND('-') THEN

### Codeunit 5760 / InsertTempWhseJnlLine
Source: codeunit/Codeunit5760.txt
- L653 [conditional_branch] IF Location."Directed Put-away and Pick" THEN BEGIN
- L660 [conditional_branch] END ELSE BEGIN
- L678 [conditional_branch] IF WhseRcptLineRec.FIND('-') THEN
- L682 [conditional_branch] CASE "Source Document" OF
- L716 [conditional_branch] IF SNRequired THEN
- L717 [validation] TESTFIELD("Qty. per Unit of Measure",1);

### Codeunit 5760 / CreatePutAwayDoc
Source: codeunit/Codeunit5760.txt
- L738 [conditional_branch] IF NOT PostedWhseRcptLine.FIND('-') THEN
- L741 [conditional_branch] IF PostedWhseRcptLine.FIND('-') THEN
- L747 [conditional_branch] IF WhseSNRequired OR WhseLNRequired THEN
- L759 [conditional_branch] IF TempPostedWhseRcptLine.FIND('-') THEN
- L768 [conditional_branch] IF GetFirstPutAwayDocument(WhseActivHeader) THEN

### Codeunit 5760 / GetLocation
Source: codeunit/Codeunit5760.txt
- L776 [conditional_branch] IF LocationCode <> Location.Code THEN
- L777 [conditional_branch] IF NOT Location.GET(LocationCode) THEN;

### Codeunit 5760 / GetItemUnitOfMeasure2
Source: codeunit/Codeunit5760.txt
- L790 [conditional_branch] IF NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode) THEN

### Codeunit 5760 / SetItemEntryRelation
Source: codeunit/Codeunit5760.txt
- L796 [conditional_branch] IF ItemEntryRelation.FIND('-') THEN BEGIN

### Codeunit 5760 / PostUpdatePenerimaan
Source: codeunit/Codeunit5760.txt
- L819 [conditional_branch] IF PenerimaanBrgApply.FIND('-') THEN
- L824 [conditional_branch] IF PenerimaanBrgLine.FIND('-') THEN
- L826 [record_update] PenerimaanBrgLine.VALIDATE(PenerimaanBrgLine."Qty. Applied", PenerimaanBrgLine."Qty. Applied" + PenerimaanBrgApply."Qty. to Apply");
- L827 [record_update] PenerimaanBrgLine.VALIDATE(PenerimaanBrgLine."Qty. On Apply", PenerimaanBrgLine."Qty. On Apply" - PenerimaanBrgApply."Qty. to Apply");

### Codeunit 12 / Code
Source: codeunit/Codeunit12.txt
- L124 [conditional_branch] IF EmptyLine THEN BEGIN
- L129 [conditional_branch] IF CheckLine THEN BEGIN
- L130 [conditional_branch] IF OverrideDimErr THEN
- L137 [conditional_branch] IF "Bill-to/Pay-to No." = '' THEN
- L138 [conditional_branch] CASE TRUE OF
- L144 [conditional_branch] IF "Document Date" = 0D THEN
- L146 [conditional_branch] IF "Due Date" = 0D THEN
- L153 [conditional_branch] IF NextEntryNo = 0 THEN
- L155 [conditional_branch] ELSE
- L158 [conditional_branch] IF "Account No." <> '' THEN BEGIN
- L170 [conditional_branch] IF "Bal. Account No." <> '' THEN BEGIN

### Codeunit 12 / PostGenJnlLine
Source: codeunit/Codeunit12.txt
- L183 [conditional_branch] CASE "Account Type" OF

### Codeunit 12 / InitAmounts
Source: codeunit/Codeunit12.txt
- L204 [conditional_branch] IF "Currency Code" = '' THEN BEGIN
- L209 [conditional_branch] END ELSE BEGIN
- L211 [validation] Currency.TESTFIELD("Amount Rounding Precision");
- L212 [conditional_branch] IF NOT "System-Created Entry" THEN BEGIN
- L219 [conditional_branch] IF "Additional-Currency Posting" = "Additional-Currency Posting"::None THEN BEGIN
- L220 [conditional_branch] IF Amount <> ROUND(Amount,Currency."Amount Rounding Precision") THEN
- L224 [conditional_branch] IF "Amount (LCY)" <> ROUND("Amount (LCY)") THEN

### Codeunit 12 / InitVAT
Source: codeunit/Codeunit12.txt
- L249 [conditional_branch] IF "Gen. Posting Type" <> 0 THEN BEGIN // None
- L251 [validation] TESTFIELD("VAT Calculation Type",VATPostingSetup."VAT Calculation Type");
- L252 [conditional_branch] CASE "VAT Posting" OF
- L256 [conditional_branch] CASE "VAT Calculation Type" OF
- L258 [conditional_branch] IF "VAT Difference" <> 0 THEN BEGIN
- L262 [conditional_branch] IF "Source Currency Code" = AddCurrencyCode THEN
- L264 [conditional_branch] ELSE
- L266 [conditional_branch] END ELSE BEGIN
- L272 [conditional_branch] IF "Source Currency Code" = AddCurrencyCode THEN
- L277 [conditional_branch] ELSE
- L282 [conditional_branch] CASE "Gen. Posting Type" OF
- L284 [conditional_branch] IF "VAT Difference" <> 0 THEN BEGIN
- L286 [conditional_branch] IF "Source Currency Code" = AddCurrencyCode THEN
- L288 [conditional_branch] ELSE
- L290 [conditional_branch] END ELSE BEGIN
- L295 [conditional_branch] IF "Source Currency Code" = AddCurrencyCode THEN
- L300 [conditional_branch] ELSE
- L311 [conditional_branch] CASE "Gen. Posting Type" OF
- L314 [validation] VATPostingSetup.TESTFIELD("Sales VAT Account");
- L315 [validation] TESTFIELD("Account No.",VATPostingSetup."Sales VAT Account");
- L319 [validation] VATPostingSetup.TESTFIELD("Purchase VAT Account");
- L320 [validation] TESTFIELD("Account No.",VATPostingSetup."Purchase VAT Account");
- L326 [conditional_branch] IF "Source Currency Code" = AddCurrencyCode THEN
- L328 [conditional_branch] ELSE
- L342 [conditional_branch] END ELSE BEGIN
- L351 [conditional_branch] IF "Source Currency Code" = AddCurrencyCode THEN
- L353 [conditional_branch] ELSE
- L359 [conditional_branch] IF "Gen. Posting Type" <> "Gen. Posting Type"::Settlement THEN BEGIN
- L362 [conditional_branch] IF "Source Currency Code" = AddCurrencyCode THEN
- L364 [conditional_branch] ELSE

### Codeunit 12 / PostVAT
Source: codeunit/Codeunit12.txt
- L391 [conditional_branch] CASE "VAT Calculation Type" OF
- L396 [conditional_branch, ledger_reference] IF "VAT Posting" = "VAT Posting"::"Automatic VAT Entry" THEN
- L398 [conditional_branch] IF "Gen. Posting Type" = "Gen. Posting Type"::Settlement THEN
- L418 [conditional_branch] CASE "VAT Posting" OF
- L440 [conditional_branch] ELSE BEGIN
- L451 [conditional_branch] IF TaxDetailFound THEN
- L472 [conditional_branch] IF TaxDetailFound THEN

### Codeunit 12 / InsertVAT
Source: codeunit/Codeunit12.txt
- L516 [conditional_branch] IF VATEntry.Type = VATEntry.Type::Sale THEN BEGIN
- L517 [conditional_branch] IF lRec_SalesPostedInvoice.GET(VATEntry."Document No.") THEN BEGIN
- L520 [conditional_branch] END ELSE BEGIN
- L521 [conditional_branch] IF lRec_SalesPostedCrMemo.GET(VATEntry."Document No.") THEN BEGIN
- L529 [conditional_branch] IF "VAT Difference" = 0 THEN
- L531 [conditional_branch] ELSE
- L532 [conditional_branch] IF "Currency Code" = '' THEN
- L534 [conditional_branch] ELSE
- L541 [conditional_branch] IF "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax" THEN BEGIN
- L542 [conditional_branch] IF TaxDetail."Tax Jurisdiction Code" <> '' THEN
- L544 [conditional_branch] IF "Gen. Posting Type" <> "Gen. Posting Type"::Settlement THEN BEGIN
- L552 [conditional_branch] IF AddCurrencyCode <> '' THEN
- L553 [conditional_branch] IF AddCurrencyCode <> SrcCurrCode THEN BEGIN
- L570 [conditional_branch] END ELSE
- L589 [conditional_branch] IF "Gen. Posting Type" <> 0 THEN BEGIN
- L590 [conditional_branch] CASE "VAT Posting" OF
- L600 [conditional_branch] IF "Gen. Posting Type" = "Gen. Posting Type"::Settlement THEN BEGIN
- L604 [conditional_branch] END ELSE BEGIN
- L613 [conditional_branch] IF UnrealizedVAT THEN BEGIN
- L620 [conditional_branch] END ELSE BEGIN
- L629 [conditional_branch] IF AddCurrencyCode = '' THEN BEGIN
- L634 [conditional_branch] END ELSE
- L635 [conditional_branch] IF UnrealizedVAT THEN BEGIN
- L640 [conditional_branch] END ELSE BEGIN
- L660 [conditional_branch] CASE "Gen. Posting Type" OF
- L662 [conditional_branch] CASE VATPostingSetup."VAT Calculation Type" OF
- L675 [conditional_branch] IF "Use Tax" THEN BEGIN
- L680 [conditional_branch] END ELSE
- L685 [conditional_branch] CASE VATPostingSetup."VAT Calculation Type" OF

### Codeunit 12 / SummarizeVAT
Source: codeunit/Codeunit12.txt
- L705 [conditional_branch] IF SummarizeGLEntries THEN
- L706 [conditional_branch] IF TempGLEntryVAT.FINDSET THEN
- L718 [conditional_branch] IF NOT InsertedTempVAT OR NOT SummarizeGLEntries THEN BEGIN

### Codeunit 12 / InsertSummarizedVAT
Source: codeunit/Codeunit12.txt
- L729 [conditional_branch] IF TempGLEntryVAT.FINDSET THEN BEGIN

### Codeunit 12 / PostGLAcc
Source: codeunit/Codeunit12.txt
- L751 [conditional_branch] IF NOT "System-Created Entry" THEN
- L752 [conditional_branch] IF "Posting Date" = NORMALDATE("Posting Date") THEN
- L753 [validation] GLAcc.TESTFIELD("Direct Posting",TRUE);
- L754 [conditional_branch] IF GLAcc."Omit Default Descr. in Jnl." THEN
- L755 [conditional_branch] IF DELCHR(Description,'=',' ') = '' THEN
- L756 [validation] ERROR(

### Codeunit 12 / PostCust
Source: codeunit/Codeunit12.txt
- L795 [conditional_branch] IF "Posting Group" = '' THEN BEGIN
- L796 [validation] Cust.TESTFIELD("Customer Posting Group");
- L807 [conditional_branch] IF NOT Cust."Block Payment Tolerance" THEN
- L823 [conditional_branch] IF "Currency Code" <> '' THEN BEGIN
- L824 [validation] TESTFIELD("Currency Factor");
- L826 [conditional_branch] END ELSE
- L831 [conditional_branch] IF "Recurring Method" = 0 THEN
- L832 [conditional_branch] IF IsNotPayment("Document Type") THEN BEGIN
- L853 [conditional_branch] IF DtldLedgEntryInserted THEN
- L854 [conditional_branch] IF IsTempGLEntryBufEmpty THEN

### Codeunit 12 / PostVend
Source: codeunit/Codeunit12.txt
- L875 [conditional_branch] IF "Posting Group" = '' THEN BEGIN
- L876 [validation] Vend.TESTFIELD("Vendor Posting Group");
- L887 [conditional_branch] IF NOT Vend."Block Payment Tolerance" THEN
- L903 [conditional_branch] IF "Currency Code" <> '' THEN BEGIN
- L904 [validation] TESTFIELD("Currency Factor");
- L906 [conditional_branch] END ELSE
- L911 [conditional_branch] IF "Recurring Method" = 0 THEN
- L912 [conditional_branch] IF IsNotPayment("Document Type") THEN BEGIN
- L930 [conditional_branch] IF DtldLedgEntryInserted THEN
- L931 [conditional_branch] IF IsTempGLEntryBufEmpty THEN

### Codeunit 12 / PostBankAcc
Source: codeunit/Codeunit12.txt
- L946 [validation] BankAcc.TESTFIELD(Blocked,FALSE);
- L947 [conditional_branch] IF "Currency Code" = '' THEN
- L948 [validation] BankAcc.TESTFIELD("Currency Code",'')
- L949 [conditional_branch] ELSE
- L950 [conditional_branch] IF BankAcc."Currency Code" <> '' THEN
- L951 [validation] TESTFIELD("Currency Code",BankAcc."Currency Code");
- L953 [validation] BankAcc.TESTFIELD("Bank Acc. Posting Group");
- L962 [conditional_branch] IF BankAcc."Currency Code" <> '' THEN
- L964 [conditional_branch] ELSE
- L982 [conditional_branch] IF BankAcc."Currency Code" <> "Currency Code" THEN
- L983 [validation] ERROR(BankPaymentTypeMustNotBeFilledErr);
- L984 [conditional_branch] CASE "Bank Payment Type" OF
- L987 [validation] TESTFIELD("Check Printed",TRUE);
- L996 [conditional_branch] IF CheckLedgEntry.FINDSET THEN
- L1006 [conditional_branch] IF "Document No." = '' THEN
- L1007 [validation] ERROR(DocNoMustBeEnteredErr,"Bank Payment Type");
- L1009 [conditional_branch] IF NextCheckEntryNo = 0 THEN BEGIN
- L1011 [conditional_branch] IF CheckLedgEntry.FINDLAST THEN
- L1013 [conditional_branch] ELSE
- L1025 [conditional_branch] IF CheckLedgEntry.FINDFIRST THEN
- L1026 [validation] ERROR(CheckAlreadyExistsErr,"Document No.");
- L1031 [conditional_branch] IF BankAcc."Currency Code" <> '' THEN
- L1033 [conditional_branch] ELSE
- L1041 [validation] BankAccPostingGr.TESTFIELD("G/L Bank Account No.");

### Codeunit 12 / PostFixedAsset
Source: codeunit/Codeunit12.txt
- L1079 [conditional_branch] IF FAJnlPostLine.FindFirstGLAcc(TempFAGLPostBuf) THEN
- L1087 [conditional_branch] IF "Original General Journal Line" THEN
- L1089 [conditional_branch] ELSE BEGIN
- L1100 [conditional_branch] IF "Net Disposal" THEN
- L1102 [conditional_branch] ELSE
- L1104 [conditional_branch] IF "Automatic Entry" AND NOT "Net Disposal" THEN
- L1106 [conditional_branch] IF NetDisposalNo > 1 THEN
- L1108 [conditional_branch] IF "FA Posting Group" <> '' THEN BEGIN

### Codeunit 12 / PostICPartner
Source: codeunit/Codeunit12.txt
- L1132 [conditional_branch] IF "Account No." <> ICPartner.Code THEN
- L1134 [conditional_branch] IF ("Document Type" = "Document Type"::"Credit Memo") XOR (Amount > 0) THEN BEGIN
- L1135 [validation] ICPartner.TESTFIELD("Receivables Account");
- L1137 [conditional_branch] END ELSE BEGIN
- L1138 [validation] ICPartner.TESTFIELD("Payables Account");

### Codeunit 12 / PostJob
Source: codeunit/Codeunit12.txt
- L1152 [conditional_branch] IF JobLine THEN BEGIN

### Codeunit 12 / StartPosting
Source: codeunit/Codeunit12.txt
- L1165 [conditional_branch] IF GlobalGLEntry.FINDLAST THEN BEGIN
- L1168 [conditional_branch] END ELSE BEGIN
- L1184 [conditional_branch] IF NOT GenJnlTemplate.GET("Journal Template Name") THEN
- L1188 [conditional_branch] IF VATEntry.FINDLAST THEN
- L1190 [conditional_branch] ELSE
- L1196 [conditional_branch] IF GLReg.FINDLAST THEN
- L1198 [conditional_branch] ELSE

### Codeunit 12 / FinishPosting
Source: codeunit/Codeunit12.txt
- L1239 [conditional_branch] IF TempGLEntryBuf.FINDSET THEN BEGIN
- L1242 [conditional_branch] IF AddCurrencyCode = '' THEN BEGIN
- L1252 [conditional_branch] IF GLReg."To Entry No." = 0 THEN BEGIN
- L1255 [conditional_branch] END ELSE BEGIN
- L1264 [conditional_branch] IF CostAccSetup.GET THEN
- L1265 [conditional_branch] IF CostAccSetup."Auto Transfer from G/L" THEN

### Codeunit 12 / PostUnrealizedVAT
Source: codeunit/Codeunit12.txt
- L1271 [conditional_branch] IF CheckUnrealizedCust THEN BEGIN
- L1275 [conditional_branch] IF CheckUnrealizedVend THEN BEGIN

### Codeunit 12 / CheckPostUnrealizedVAT
Source: codeunit/Codeunit12.txt
- L1283 [conditional_branch] IF CheckCurrentBalance AND (CurrentBalance = 0) OR NOT CheckCurrentBalance THEN

### Codeunit 12 / ExchangeAccounts
Source: codeunit/Codeunit12.txt
- L1337 [conditional_branch] IF ("Currency Code" <> '') AND NOT "System-Created Entry" THEN BEGIN

### Codeunit 12 / InitGLEntry
Source: codeunit/Codeunit12.txt
- L1349 [conditional_branch] IF GLAccNo <> '' THEN BEGIN
- L1351 [validation] GLAcc.TESTFIELD(Blocked,FALSE);
- L1352 [validation] GLAcc.TESTFIELD("Account Type",GLAcc."Account Type"::Posting);

### Codeunit 12 / InitGLEntryVAT
Source: codeunit/Codeunit12.txt
- L1380 [conditional_branch] IF UseAmtAddCurr THEN
- L1382 [conditional_branch] ELSE BEGIN

### Codeunit 12 / InsertGLEntry
Source: codeunit/Codeunit12.txt
- L1404 [validation] TESTFIELD("G/L Account No.");
- L1406 [conditional_branch] IF Amount <> ROUND(Amount) THEN
- L1423 [conditional_branch] IF CalcAddCurrResiduals THEN

### Codeunit 12 / CreateGLEntry
Source: codeunit/Codeunit12.txt
- L1431 [conditional_branch] IF UseAmountAddCurr THEN
- L1433 [conditional_branch] ELSE BEGIN

### Codeunit 12 / UpdateCheckAmounts
Source: codeunit/Codeunit12.txt
- L1495 [conditional_branch] IF PostingDate = NORMALDATE(PostingDate) THEN BEGIN
- L1500 [conditional_branch] END ELSE BEGIN
- L1507 [conditional_branch] IF AddCurrencyCode <> '' THEN
- L1508 [conditional_branch] IF PostingDate = NORMALDATE(PostingDate) THEN BEGIN
- L1513 [conditional_branch] END ELSE BEGIN
- L1521 [conditional_branch] ELSE BEGIN

### Codeunit 12 / CalcPmtDiscPossible
Source: codeunit/Codeunit12.txt
- L1530 [conditional_branch] IF "Amount (LCY)" <> 0 THEN BEGIN
- L1534 [conditional_branch] IF GLSetup."Pmt. Disc. Excl. VAT" THEN BEGIN
- L1535 [conditional_branch] IF "Sales/Purch. (LCY)" = 0 THEN
- L1538 [conditional_branch] ELSE
- L1540 [conditional_branch] END ELSE

### Codeunit 12 / CalcPmtTolerancePossible
Source: codeunit/Codeunit12.txt
- L1553 [conditional_branch] IF "Document Type" IN ["Document Type"::Invoice,"Document Type"::"Credit Memo"] THEN BEGIN
- L1554 [conditional_branch] IF PmtDiscountDate <> 0D THEN
- L1557 [conditional_branch] ELSE
- L1560 [conditional_branch] CASE "Account Type" OF

### Codeunit 12 / CalcPmtTolerance
Source: codeunit/Codeunit12.txt
- L1577 [conditional_branch] IF OldCVLedgEntryBuf2."Accepted Payment Tolerance" = 0 THEN
- L1590 [conditional_branch] IF NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode THEN
- L1592 [conditional_branch] ELSE
- L1595 [conditional_branch] IF NOT GLSetup."Pmt. Disc. Excl. VAT" AND GLSetup."Adjust for Payment Disc." AND (PmtTolLCY <> 0) THEN

### Codeunit 12 / CalcPmtDisc
Source: codeunit/Codeunit12.txt
- L1631 [conditional_branch] IF (NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode) AND (AddCurrencyCode <> '') THEN
- L1633 [conditional_branch] ELSE

### Codeunit 12 / CalcPmtDiscIfAdjVAT
Source: codeunit/Codeunit12.txt
- L1668 [conditional_branch] IF OldCVLedgEntryBuf."Original Amt. (LCY)" = 0 THEN
- L1671 [conditional_branch] IF (AddCurrencyCode = '') OR (AddCurrencyCode = OldCVLedgEntryBuf."Currency Code") THEN
- L1673 [conditional_branch] ELSE
- L1678 [conditional_branch] IF OriginalAmountAddCurr <> 0 THEN
- L1680 [conditional_branch] ELSE
- L1685 [conditional_branch] IF OldCVLedgEntryBuf."Transaction No." = NextTransactionNo THEN
- L1687 [conditional_branch] IF VATEntry2.FINDSET THEN BEGIN
- L1699 [conditional_branch] IF VATPostingSetup."Adjust for Payment Discount" THEN BEGIN
- L1700 [conditional_branch] IF LastConnectionNo <> VATEntry2."Sales Tax Connection No." THEN BEGIN
- L1701 [conditional_branch] IF LastConnectionNo <> 0 THEN BEGIN
- L1725 [conditional_branch] CASE EntryType OF
- L1749 [conditional_branch] IF (PmtDiscAddCurr2 <> 0) AND (PmtDiscLCY2 = 0) THEN BEGIN
- L1756 [conditional_branch] IF VATEntry2.Type <> 0 THEN
- L1769 [conditional_branch] IF LastConnectionNo <> 0 THEN BEGIN

### Codeunit 12 / CalcPmtDiscTolerance
Source: codeunit/Codeunit12.txt
- L1784 [conditional_branch] IF NOT OldCVLedgEntryBuf2."Accepted Pmt. Disc. Tolerance" THEN
- L1795 [conditional_branch] IF NewCVLedgEntryBuf."Currency Code" = AddCurrencyCode THEN
- L1797 [conditional_branch] ELSE
- L1800 [conditional_branch] IF NOT GLSetup."Pmt. Disc. Excl. VAT" AND GLSetup."Adjust for Payment Disc." AND (PmtDiscTolLCY <> 0) THEN

### Codeunit 12 / CalcPmtDiscVATBases
Source: codeunit/Codeunit12.txt
- L1814 [conditional_branch] CASE VATEntry2."VAT Calculation Type" OF
- L1833 [conditional_branch] IF VATEntry.Base < 0 THEN
- L1835 [conditional_branch] ELSE

### Codeunit 12 / CalcPmtDiscVATAmounts
Source: codeunit/Codeunit12.txt
- L1850 [conditional_branch] CASE VATEntry2."VAT Calculation Type" OF
- L1860 [conditional_branch] ELSE BEGIN
- L1871 [conditional_branch] ELSE BEGIN
- L1875 [conditional_branch] END ELSE BEGIN
- L1886 [conditional_branch] IF (VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax" THEN BEGIN
- L1890 [conditional_branch] END ELSE
- L1894 [conditional_branch] IF VATBase = 0 THEN
- L1896 [conditional_branch] ELSE BEGIN
- L1904 [conditional_branch] IF VATBaseAddCurr = 0 THEN
- L1906 [conditional_branch] ELSE BEGIN
- L1910 [conditional_branch] END ELSE BEGIN

### Codeunit 12 / InsertPmtDiscVATForVATEntry
Source: codeunit/Codeunit12.txt
- L1923 [conditional_branch] IF TempVATEntry.FINDLAST THEN
- L1925 [conditional_branch] ELSE
- L1951 [conditional_branch] IF VATEntry2."Tax on Tax" THEN BEGIN
- L1959 [conditional_branch] END ELSE BEGIN
- L1964 [conditional_branch] IF AddCurrencyCode = '' THEN BEGIN

### Codeunit 12 / InsertPmtDiscVATForGLEntry
Source: codeunit/Codeunit12.txt
- L1977 [conditional_branch] CASE EntryType OF
- L2000 [conditional_branch] CASE VATEntry2.Type OF
- L2002 [conditional_branch] CASE VATEntry2."VAT Calculation Type" OF
- L2020 [conditional_branch] IF VATEntry2."Use Tax" THEN BEGIN
- L2025 [conditional_branch] END ELSE BEGIN
- L2034 [conditional_branch] CASE VATEntry2."VAT Calculation Type" OF

### Codeunit 12 / CalcCurrencyApplnRounding
Source: codeunit/Codeunit12.txt
- L2074 [conditional_branch] IF (ApplnRounding = 0) OR (ABS(ApplnRounding) > ApplnRoundingPrecision) THEN

### Codeunit 12 / FindAmtForAppln
Source: codeunit/Codeunit12.txt
- L2084 [conditional_branch] IF OldCVLedgEntryBuf2.GETFILTER(Positive) <> '' THEN BEGIN
- L2085 [conditional_branch] IF OldCVLedgEntryBuf2."Amount to Apply" <> 0 THEN BEGIN
- L2091 [conditional_branch] ELSE
- L2093 [conditional_branch] END ELSE
- L2095 [conditional_branch] END ELSE BEGIN
- L2096 [conditional_branch] IF OldCVLedgEntryBuf2."Amount to Apply" <> 0 THEN
- L2109 [conditional_branch] END ELSE
- L2111 [conditional_branch] ELSE
- L2121 [conditional_branch] IF NewCVLedgEntryBuf."Currency Code" = OldCVLedgEntryBuf2."Currency Code" THEN BEGIN
- L2124 [conditional_branch] END ELSE BEGIN
- L2126 [conditional_branch] IF AppliedAmount = -OldCVLedgEntryBuf2."Remaining Amount" THEN
- L2128 [conditional_branch] ELSE
- L2134 [conditional_branch] IF NewCVLedgEntryBuf."Currency Code" <> '' THEN
- L2137 [conditional_branch] ELSE

### Codeunit 12 / CalcCurrencyUnrealizedGainLoss
Source: codeunit/Codeunit12.txt
- L2149 [conditional_branch] IF (CVLedgEntryBuf."Currency Code" = '') OR (RemainingAmountBeforeAppln = 0) THEN
- L2153 [conditional_branch] IF GenJnlLine."Account Type" = GenJnlLine."Account Type"::Customer THEN
- L2158 [conditional_branch] ELSE
- L2164 [conditional_branch] IF UnRealizedGainLossLCY <> 0 THEN
- L2165 [conditional_branch] IF UnRealizedGainLossLCY < 0 THEN
- L2169 [conditional_branch] ELSE

### Codeunit 12 / CalcCurrencyRealizedGainLoss
Source: codeunit/Codeunit12.txt
- L2179 [conditional_branch] IF CVLedgEntryBuf."Currency Code" = '' THEN
- L2185 [conditional_branch] IF RealizedGainLossLCY <> 0 THEN
- L2186 [conditional_branch] IF RealizedGainLossLCY < 0 THEN
- L2190 [conditional_branch] ELSE

### Codeunit 12 / CalcApplication
Source: codeunit/Codeunit12.txt
- L2198 [conditional_branch] IF AppliedAmount = 0 THEN
- L2208 [conditional_branch] IF NOT OldCVLedgEntryBuf.Open THEN BEGIN
- L2215 [conditional_branch] END ELSE
- L2225 [conditional_branch] IF NOT NewCVLedgEntryBuf.Open AND NOT AllApplied THEN BEGIN

### Codeunit 12 / CalcAmtLCYAdjustment
Source: codeunit/Codeunit12.txt
- L2239 [conditional_branch] IF CVLedgEntryBuf."Currency Code" = '' THEN
- L2245 [conditional_branch] IF AdjustedAmountLCY <> CVLedgEntryBuf."Remaining Amt. (LCY)" THEN BEGIN

### Codeunit 12 / InitBankAccLedgEntry
Source: codeunit/Codeunit12.txt
- L2259 [conditional_branch] IF GenJnlLine."Transaction Information" <> '' THEN                                  // BNY 20.09.22

### Codeunit 12 / InitCustLedgEntry
Source: codeunit/Codeunit12.txt
- L2276 [conditional_branch] IF GenJnlLine."Transaction Information" <> '' THEN                               // BNY 20.09.22

### Codeunit 12 / InsertDtldCustLedgEntry
Source: codeunit/Codeunit12.txt
- L2306 [record_insert] INSERT(TRUE);

### Codeunit 12 / InsertDtldVendLedgEntry
Source: codeunit/Codeunit12.txt
- L2321 [record_insert] INSERT(TRUE);

### Codeunit 12 / ApplyCustLedgEntry
Source: codeunit/Codeunit12.txt
- L2339 [conditional_branch] IF NewCVLedgEntryBuf."Amount to Apply" = 0 THEN
- L2356 [conditional_branch] IF NOT PrepareTempCustLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldCustLedgEntry,Cust,ApplyingDate) THEN
- L2372 [conditional_branch] IF NOT OldCVLedgEntryBuf.Open THEN BEGIN
- L2387 [conditional_branch] IF IsNotPayment(TempOldCustLedgEntry."Document Type") THEN BEGIN
- L2401 [conditional_branch] IF GenJnlLine."Applies-to Doc. No." <> '' THEN
- L2403 [conditional_branch] ELSE
- L2404 [conditional_branch] IF TempOldCustLedgEntry.GETFILTER(Positive) <> '' THEN
- L2405 [conditional_branch] IF TempOldCustLedgEntry.NEXT = 1 THEN
- L2407 [conditional_branch] ELSE BEGIN
- L2413 [conditional_branch] ELSE
- L2414 [conditional_branch] IF NewCVLedgEntryBuf.Open THEN
- L2416 [conditional_branch] ELSE
- L2435 [conditional_branch] IF NOT NewCVLedgEntryBuf.Open THEN

### Codeunit 12 / CustPostApplyCustLedgEntry
Source: codeunit/Codeunit12.txt
- L2471 [conditional_branch] IF NextEntryNo = 0 THEN
- L2473 [conditional_branch] ELSE
- L2479 [conditional_branch] IF "Posting Group" = '' THEN BEGIN
- L2480 [validation] Cust.TESTFIELD("Customer Posting Group");
- L2503 [conditional_branch] IF DtldLedgEntryInserted THEN
- L2504 [conditional_branch] IF IsTempGLEntryBufEmpty THEN

### Codeunit 12 / PrepareTempCustLedgEntry
Source: codeunit/Codeunit12.txt
- L2518 [conditional_branch] IF GenJnlLine."Applies-to Doc. No." <> '' THEN BEGIN
- L2528 [validation] OldCustLedgEntry.TESTFIELD(Positive,NOT NewCVLedgEntryBuf.Positive);
- L2529 [conditional_branch] IF OldCustLedgEntry."Posting Date" > ApplyingDate THEN
- L2535 [conditional_branch] END ELSE BEGIN
- L2544 [conditional_branch] IF NOT (Cust."Application Method" = Cust."Application Method"::"Apply to Oldest") THEN
- L2547 [conditional_branch] IF Cust."Application Method" = Cust."Application Method"::"Apply to Oldest" THEN
- L2552 [conditional_branch] IF SalesSetup."Appln. between Currencies" = SalesSetup."Appln. between Currencies"::None THEN
- L2554 [conditional_branch] IF OldCustLedgEntry.FINDSET(FALSE,FALSE) THEN
- L2559 [conditional_branch] IF (OldCustLedgEntry."Posting Date" > ApplyingDate) AND (OldCustLedgEntry."Applies-to ID" <> '') THEN
- L2568 [conditional_branch] IF TempOldCustLedgEntry.FIND('-') THEN BEGIN
- L2576 [conditional_branch] IF PaymentToleranceMgt.CheckCalcPmtDiscCVCust(NewCVLedgEntryBuf,TempOldCustLedgEntry,0,FALSE,FALSE) THEN
- L2581 [conditional_branch] END ELSE

### Codeunit 12 / PostDtldCustLedgEntries
Source: codeunit/Codeunit12.txt
- L2598 [conditional_branch] IF GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Customer THEN
- L2601 [conditional_branch] IF DtldCustLedgEntry.FINDLAST THEN
- L2603 [conditional_branch] ELSE
- L2607 [conditional_branch] IF DtldCVLedgEntryBuf.FINDSET THEN BEGIN
- L2608 [conditional_branch] IF LedgEntryInserted THEN BEGIN

### Codeunit 12 / GetDtldCustLedgEntryAccNo
Source: codeunit/Codeunit12.txt
- L2666 [conditional_branch] IF Unapply THEN BEGIN
- L2669 [conditional_branch] END ELSE BEGIN
- L2673 [conditional_branch] CASE "Entry Type" OF
- L2691 [validation] TESTFIELD("Gen. Prod. Posting Group");
- L2700 [conditional_branch] CASE GLSetup."Pmt. Disc. Tolerance Posting" OF
- L2707 [conditional_branch] CASE GLSetup."Payment Tolerance Posting" OF
- L2715 [validation] TESTFIELD("Gen. Prod. Posting Group");
- L2717 [conditional_branch] CASE GLSetup."Payment Tolerance Posting" OF
- L2727 [conditional_branch] CASE GLSetup."Pmt. Disc. Tolerance Posting" OF
- L2737 [conditional_branch] IF Unapply THEN
- L2739 [conditional_branch] ELSE

### Codeunit 12 / CustUnrealizedVAT
Source: codeunit/Codeunit12.txt
- L2766 [conditional_branch] IF VATEntry2.FINDSET THEN
- L2778 [conditional_branch] IF VATEntry2.FINDSET THEN BEGIN
- L2782 [conditional_branch] IF LastConnectionNo <> VATEntry2."Sales Tax Connection No." THEN BEGIN
- L2795 [conditional_branch] IF VATPart > 0 THEN BEGIN
- L2796 [conditional_branch] CASE VATEntry2."VAT Calculation Type" OF
- L2812 [conditional_branch] IF VATPart = 1 THEN BEGIN
- L2817 [conditional_branch] END ELSE BEGIN

### Codeunit 12 / ApplyVendLedgEntry
Source: codeunit/Codeunit12.txt
- L2857 [conditional_branch] IF NewCVLedgEntryBuf."Amount to Apply" = 0 THEN
- L2874 [conditional_branch] IF NOT PrepareTempVendLedgEntry(GenJnlLine,NewCVLedgEntryBuf,TempOldVendLedgEntry,Vend,ApplyingDate) THEN
- L2901 [conditional_branch] IF IsNotPayment(TempOldVendLedgEntry."Document Type") THEN BEGIN
- L2915 [conditional_branch] IF GenJnlLine."Applies-to Doc. No." <> '' THEN
- L2917 [conditional_branch] ELSE
- L2918 [conditional_branch] IF TempOldVendLedgEntry.GETFILTER(Positive) <> '' THEN
- L2919 [conditional_branch] IF TempOldVendLedgEntry.NEXT = 1 THEN
- L2921 [conditional_branch] ELSE BEGIN
- L2927 [conditional_branch] ELSE
- L2928 [conditional_branch] IF NewCVLedgEntryBuf.Open THEN
- L2930 [conditional_branch] ELSE

### Codeunit 12 / VendPostApplyVendLedgEntry
Source: codeunit/Codeunit12.txt
- L2982 [conditional_branch] IF NextEntryNo = 0 THEN
- L2984 [conditional_branch] ELSE
- L2990 [conditional_branch] IF "Posting Group" = '' THEN BEGIN
- L2991 [validation] Vend.TESTFIELD("Vendor Posting Group");
- L3008 [record_update] VendLedgEntry.MODIFY(TRUE);
- L3015 [conditional_branch] IF DtldLedgEntryInserted THEN
- L3016 [conditional_branch] IF IsTempGLEntryBufEmpty THEN

### Codeunit 12 / PrepareTempVendLedgEntry
Source: codeunit/Codeunit12.txt
- L3030 [conditional_branch] IF GenJnlLine."Applies-to Doc. No." <> '' THEN BEGIN
- L3039 [validation] OldVendLedgEntry.TESTFIELD(Positive,NOT NewCVLedgEntryBuf.Positive);
- L3040 [conditional_branch] IF OldVendLedgEntry."Posting Date" > ApplyingDate THEN
- L3046 [conditional_branch] END ELSE BEGIN
- L3055 [conditional_branch] IF NOT (Vend."Application Method" = Vend."Application Method"::"Apply to Oldest") THEN
- L3058 [conditional_branch] IF Vend."Application Method" = Vend."Application Method"::"Apply to Oldest" THEN
- L3063 [conditional_branch] IF PurchSetup."Appln. between Currencies" = PurchSetup."Appln. between Currencies"::None THEN
- L3065 [conditional_branch] IF OldVendLedgEntry.FINDSET(FALSE,FALSE) THEN
- L3070 [conditional_branch] IF (OldVendLedgEntry."Posting Date" > ApplyingDate) AND (OldVendLedgEntry."Applies-to ID" <> '') THEN
- L3079 [conditional_branch] IF TempOldVendLedgEntry.FIND('-') THEN BEGIN
- L3087 [conditional_branch] IF PaymentToleranceMgt.CheckCalcPmtDiscCVVend(NewCVLedgEntryBuf,TempOldVendLedgEntry,0,FALSE,FALSE) THEN
- L3092 [conditional_branch] END ELSE

### Codeunit 12 / PostDtldVendLedgEntries
Source: codeunit/Codeunit12.txt
- L3108 [conditional_branch] IF GenJnlLine."Account Type" <> GenJnlLine."Account Type"::Vendor THEN
- L3111 [conditional_branch] IF DtldVendLedgEntry.FINDLAST THEN
- L3113 [conditional_branch] ELSE
- L3117 [conditional_branch] IF DtldCVLedgEntryBuf.FINDSET THEN BEGIN
- L3118 [conditional_branch] IF LedgEntryInserted THEN BEGIN

### Codeunit 12 / GetDtldVendLedgEntryAccNo
Source: codeunit/Codeunit12.txt
- L3176 [conditional_branch] IF Unapply THEN BEGIN
- L3179 [conditional_branch] END ELSE BEGIN
- L3183 [conditional_branch] CASE "Entry Type" OF
- L3209 [conditional_branch] CASE GLSetup."Pmt. Disc. Tolerance Posting" OF
- L3216 [conditional_branch] CASE GLSetup."Payment Tolerance Posting" OF
- L3225 [conditional_branch] CASE GLSetup."Payment Tolerance Posting" OF
- L3235 [conditional_branch] CASE GLSetup."Pmt. Disc. Tolerance Posting" OF
- L3245 [conditional_branch] IF Unapply THEN
- L3247 [conditional_branch] ELSE

### Codeunit 12 / PostDtldCVLedgEntry
Source: codeunit/Codeunit12.txt
- L3256 [conditional_branch] CASE "Entry Type" OF
- L3267 [conditional_branch] IF NOT Unapply THEN
- L3275 [conditional_branch] IF NOT Unapply THEN
- L3282 [conditional_branch] IF NOT Unapply THEN
- L3286 [conditional_branch] ELSE
- L3291 [conditional_branch] IF "Amount (LCY)" <> 0 THEN BEGIN
- L3293 [conditional_branch] IF NOT Unapply THEN
- L3297 [conditional_branch] IF "Amount (LCY)" <> 0 THEN BEGIN
- L3299 [conditional_branch] IF NOT Unapply THEN
- L3306 [conditional_branch] ELSE

### Codeunit 12 / PostDtldCustVATAdjustment
Source: codeunit/Codeunit12.txt
- L3324 [conditional_branch] CASE VATPostingSetup."VAT Calculation Type" OF
- L3329 [validation] VATPostingSetup.TESTFIELD("VAT Calculation Type",VATEntry."VAT Calculation Type");
- L3337 [validation] TESTFIELD("Tax Jurisdiction Code");

### Codeunit 12 / PostDtldVendVATAdjustment
Source: codeunit/Codeunit12.txt
- L3359 [conditional_branch] CASE VATPostingSetup."VAT Calculation Type" OF
- L3364 [validation] VATPostingSetup.TESTFIELD("VAT Calculation Type",VATEntry."VAT Calculation Type");
- L3371 [validation] VATPostingSetup.TESTFIELD("VAT Calculation Type",VATEntry."VAT Calculation Type");
- L3380 [conditional_branch] IF "Use Tax" THEN BEGIN
- L3385 [conditional_branch] END ELSE

### Codeunit 12 / VendUnrealizedVAT
Source: codeunit/Codeunit12.txt
- L3416 [conditional_branch] IF VATEntry2.FINDSET THEN
- L3428 [conditional_branch] IF VATEntry2.FINDSET THEN BEGIN
- L3432 [conditional_branch] IF LastConnectionNo <> VATEntry2."Sales Tax Connection No." THEN BEGIN
- L3445 [conditional_branch] IF VATPart > 0 THEN BEGIN
- L3446 [conditional_branch] CASE VATEntry2."VAT Calculation Type" OF
- L3461 [conditional_branch] IF (VATEntry2.Type = VATEntry2.Type::Purchase) AND VATEntry2."Use Tax" THEN BEGIN
- L3467 [conditional_branch] END ELSE BEGIN
- L3474 [conditional_branch] IF VATPart = 1 THEN BEGIN
- L3479 [conditional_branch] END ELSE BEGIN

### Codeunit 12 / PostApply
Source: codeunit/Codeunit12.txt
- L3580 [conditional_branch] IF NOT BlockPaymentTolerance THEN
- L3589 [conditional_branch] IF NOT BlockPaymentTolerance THEN

### Codeunit 12 / UnapplyCustLedgEntry
Source: codeunit/Codeunit12.txt
- L3640 [conditional_branch] IF GenJnlLine."Document Date" = 0D THEN
- L3643 [conditional_branch] IF NextEntryNo = 0 THEN
- L3645 [conditional_branch] ELSE
- L3659 [validation] DtldCustLedgEntry.TESTFIELD("Entry Type",DtldCustLedgEntry."Entry Type"::Application);
- L3664 [conditional_branch] IF DtldCustLedgEntry."Transaction No." = 0 THEN BEGIN
- L3667 [conditional_branch] END ELSE BEGIN
- L3673 [conditional_branch] IF DtldCustLedgEntry."Transaction No." <> 0 THEN BEGIN
- L3677 [validation] DtldCustLedgEntry2.TESTFIELD(Unapplied,FALSE);
- L3678 [conditional_branch] IF IsVATAdjustment(DtldCustLedgEntry2."Entry Type") THEN
- L3699 [validation] DtldCustLedgEntry2.TESTFIELD(Unapplied,FALSE);
- L3707 [conditional_branch] IF (DtldCustLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldCustLedgEntry2."Entry Type") THEN BEGIN
- L3711 [conditional_branch] IF NOT TempVATEntry2.FINDFIRST THEN BEGIN
- L3713 [conditional_branch] IF TempVATEntry2.FINDLAST THEN
- L3715 [conditional_branch] ELSE
- L3726 [conditional_branch] IF VATEntry.FINDSET THEN
- L3728 [conditional_branch, ledger_reference] IF VATEntry."Unrealized VAT Entry No." = 0 THEN BEGIN
- L3762 [conditional_branch] IF IsTempGLEntryBufEmpty THEN

### Codeunit 12 / UnapplyVendLedgEntry
Source: codeunit/Codeunit12.txt
- L3787 [conditional_branch] IF GenJnlLine."Document Date" = 0D THEN
- L3790 [conditional_branch] IF NextEntryNo = 0 THEN
- L3792 [conditional_branch] ELSE
- L3806 [validation] DtldVendLedgEntry.TESTFIELD("Entry Type",DtldVendLedgEntry."Entry Type"::Application);
- L3811 [conditional_branch] IF DtldVendLedgEntry."Transaction No." = 0 THEN BEGIN
- L3814 [conditional_branch] END ELSE BEGIN
- L3820 [conditional_branch] IF DtldVendLedgEntry."Transaction No." <> 0 THEN BEGIN
- L3824 [validation] DtldVendLedgEntry2.TESTFIELD(Unapplied,FALSE);
- L3825 [conditional_branch] IF IsVATAdjustment(DtldVendLedgEntry2."Entry Type") THEN
- L3845 [validation] DtldVendLedgEntry2.TESTFIELD(Unapplied,FALSE);
- L3853 [conditional_branch] IF (DtldVendLedgEntry2."Transaction No." <> 0) AND IsVATExcluded(DtldVendLedgEntry2."Entry Type") THEN BEGIN
- L3857 [conditional_branch] IF NOT TempVATEntry2.FINDFIRST THEN BEGIN
- L3859 [conditional_branch] IF TempVATEntry2.FINDLAST THEN
- L3861 [conditional_branch] ELSE
- L3872 [conditional_branch] IF VATEntry.FINDSET THEN
- L3874 [conditional_branch, ledger_reference] IF VATEntry."Unrealized VAT Entry No." = 0 THEN BEGIN
- L3908 [conditional_branch] IF IsTempGLEntryBufEmpty THEN

### Codeunit 12 / PostUnrealVATByUnapply
Source: codeunit/Codeunit12.txt
- L3921 [conditional_branch] CASE VATEntry.Type OF

### Codeunit 12 / PostUnapply
Source: codeunit/Codeunit12.txt
- L3975 [conditional_branch] IF VATEntry.FINDSET THEN BEGIN
- L3982 [conditional_branch, ledger_reference] IF UnapplyVATEntries OR (VATEntry."Unrealized VAT Entry No." <> 0) THEN BEGIN
- L3984 [conditional_branch, ledger_reference] IF VATEntry."Unrealized VAT Entry No." <> 0 THEN BEGIN
- L3991 [conditional_branch] ELSE
- L3992 [conditional_branch] IF VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT" THEN BEGIN
- L4000 [conditional_branch] END ELSE BEGIN
- L4001 [validation] VATEntry.TESTFIELD("Tax Jurisdiction Code");
- L4008 [conditional_branch, ledger_reference] IF VATEntry2."Unrealized VAT Entry No." = 0 THEN
- L4019 [conditional_branch] CASE VATEntryType OF

### Codeunit 12 / CalcAddCurrForUnapplication
Source: codeunit/Codeunit12.txt
- L4037 [conditional_branch] IF AddCurrencyCode = '' THEN
- L4041 [validation] AddCurrency.TESTFIELD("Amount Rounding Precision");

### Codeunit 12 / CalcVATAmountFromVATEntry
Source: codeunit/Codeunit12.txt
- L4053 [conditional_branch] IF (AmountLCY = Base) OR (Base = 0) THEN BEGIN
- L4056 [conditional_branch] END ELSE BEGIN

### Codeunit 12 / ProcessTempVATEntry
Source: codeunit/Codeunit12.txt
- L4166 [conditional_branch] IF TempVATEntry.FINDSET THEN
- L4168 [conditional_branch] CASE TRUE OF
- L4177 [conditional_branch] ELSE
- L4180 [conditional_branch] IF i > 0 THEN BEGIN
- L4182 [conditional_branch] IF i > 1 THEN BEGIN
- L4183 [conditional_branch] IF EntryNoBegin[i - 1] < TempVATEntry."Entry No." THEN
- L4185 [conditional_branch] ELSE
- L4187 [conditional_branch] END ELSE
- L4192 [conditional_branch] CASE DtldCVLedgEntryBuf."Entry Type" OF
- L4205 [conditional_branch] END ELSE BEGIN
- L4209 [conditional_branch] IF EntryNoBegin[3] > 0 THEN

### Codeunit 12 / UpdateCustLedgEntry
Source: codeunit/Codeunit12.txt
- L4221 [conditional_branch] IF DtldCustLedgEntry."Entry Type" <> DtldCustLedgEntry."Entry Type"::Application THEN
- L4228 [conditional_branch] IF NOT CustLedgEntry.Open THEN BEGIN

### Codeunit 12 / UpdateVendLedgEntry
Source: codeunit/Codeunit12.txt
- L4247 [conditional_branch] IF DtldVendLedgEntry."Entry Type" <> DtldVendLedgEntry."Entry Type"::Application THEN
- L4254 [conditional_branch] IF NOT VendLedgEntry.Open THEN BEGIN

### Codeunit 12 / UpdateCalcInterest
Source: codeunit/Codeunit12.txt
- L4274 [conditional_branch] IF CustLedgEntry.GET("Closed by Entry No.") THEN BEGIN
- L4280 [conditional_branch] IF CustLedgEntry.FINDSET THEN

### Codeunit 12 / UpdateCalcInterest2
Source: codeunit/Codeunit12.txt
- L4291 [conditional_branch] IF "Due Date" < CVLedgEntryBuf2."Document Date" THEN

### Codeunit 12 / GLCalcAddCurrency
Source: codeunit/Codeunit12.txt
- L4300 [conditional_branch] IF (GenJnlLine."Source Currency Code" = AddCurrencyCode) AND UseAddCurrAmount THEN

### Codeunit 12 / HandleAddCurrResidualGLEntry
Source: codeunit/Codeunit12.txt
- L4313 [conditional_branch] IF AddCurrencyCode = '' THEN
- L4335 [state_transition] GLEntry.Quantity := 0;
- L4338 [conditional_branch] IF TotalAddCurrAmount < 0 THEN
- L4340 [conditional_branch] ELSE
- L4346 [validation] GLAcc.TESTFIELD(Blocked,FALSE);
- L4347 [validation] GLAcc.TESTFIELD("Account Type",GLAcc."Account Type"::Posting);

### Codeunit 12 / CalcLCYToAddCurr
Source: codeunit/Codeunit12.txt
- L4358 [conditional_branch] IF AddCurrencyCode = '' THEN

### Codeunit 12 / GetCurrencyExchRate
Source: codeunit/Codeunit12.txt
- L4368 [conditional_branch] IF AddCurrencyCode = '' THEN
- L4372 [validation] AddCurrency.TESTFIELD("Amount Rounding Precision");
- L4373 [validation] AddCurrency.TESTFIELD("Residual Gains Account");
- L4374 [validation] AddCurrency.TESTFIELD("Residual Losses Account");
- L4377 [conditional_branch] IF GenJnlLine."Reversing Entry" THEN

### Codeunit 12 / ExchangeAmtLCYToFCY2
Source: codeunit/Codeunit12.txt
- L4398 [conditional_branch] IF UseCurrFactorOnly THEN

### Codeunit 12 / TotalVATAmountOnJnlLines
Source: codeunit/Codeunit12.txt
- L4425 [conditional_branch] IF FINDSET THEN

### Codeunit 12 / InsertVATEntriesFromTemp
Source: codeunit/Codeunit12.txt
- L4449 [conditional_branch] CASE DtldCVLedgEntryBuf."Entry Type" OF
- L4457 [conditional_branch] IF TempVATEntry.FINDSET THEN
- L4463 [conditional_branch, ledger_reference] IF VATEntry."Unrealized VAT Entry No." = 0 THEN

### Codeunit 12 / CaptureOrRefundCreditCardPmnt
Source: codeunit/Codeunit12.txt
- L4477 [conditional_branch] IF "Credit Card No." <> '' THEN BEGIN
- L4479 [conditional_branch] CASE "Document Type" OF
- L4484 [conditional_branch] ELSE
- L4485 [validation] ERROR(IncorrectDocTypeErr,"Document Type");

### Codeunit 12 / UpdateDOPaymentTransactEntry
Source: codeunit/Codeunit12.txt
- L4496 [conditional_branch] IF CustLedgEntryNo = 0 THEN
- L4499 [conditional_branch] IF CrCardTransactionEntryNo <> 0 THEN BEGIN
- L4500 [conditional_branch] CASE "Document Type" OF
- L4505 [conditional_branch] ELSE
- L4506 [validation] ERROR(IncorrectDocTypeErr,"Document Type");

### Codeunit 12 / ABSMin
Source: codeunit/Codeunit12.txt
- L4515 [conditional_branch] IF ABS(Decimal1) < ABS(Decimal2) THEN

### Codeunit 12 / ABSMax
Source: codeunit/Codeunit12.txt
- L4522 [conditional_branch] IF ABS(Decimal1) > ABS(Decimal2) THEN

### Codeunit 12 / GetApplnRoundPrecision
Source: codeunit/Codeunit12.txt
- L4532 [conditional_branch] IF NewCVLedgEntryBuf."Currency Code" <> '' THEN
- L4534 [conditional_branch] ELSE
- L4538 [conditional_branch] IF CurrencyCode = '' THEN
- L4542 [conditional_branch] IF ApplnCurrency.GET(CurrencyCode) AND (ApplnCurrency."Appln. Rounding Precision" <> 0) THEN

### Codeunit 12 / GetGLSetup
Source: codeunit/Codeunit12.txt
- L4550 [conditional_branch] IF GLSetupRead THEN

### Codeunit 12 / CheckSalesExtDocNo
Source: codeunit/Codeunit12.txt
- L4569 [conditional_branch] IF NOT SalesSetup."Ext. Doc. No. Mandatory" THEN
- L4579 [validation] GenJnlLine.TESTFIELD("External Document No.");

### Codeunit 12 / CheckPurchExtDocNo
Source: codeunit/Codeunit12.txt
- L4588 [conditional_branch] IF NOT (PurchSetup."Ext. Doc. No. Mandatory" OR (GenJnlLine."External Document No." <> '')) THEN
- L4591 [validation] GenJnlLine.TESTFIELD("External Document No.");
- L4597 [conditional_branch] IF NOT OldVendLedgEntry.ISEMPTY THEN
- L4598 [validation] ERROR(

### Codeunit 12 / CheckDimValueForDisposal
Source: codeunit/Codeunit12.txt
- L4614 [conditional_branch] IF NOT DimMgt.CheckDimValuePosting(TableID,AccNo,GenJnlLine."Dimension Set ID") THEN
- L4615 [validation] ERROR(DimMgt.GetDimValuePostingErr);

### Codeunit 12 / CheckGLAccDimError
Source: codeunit/Codeunit12.txt
- L4632 [conditional_branch] IF DimMgt.CheckDimValuePosting(TableID,AccNo,GenJnlLine."Dimension Set ID") THEN
- L4635 [conditional_branch] IF GenJnlLine."Line No." <> 0 THEN
- L4636 [validation] ERROR(
- L4642 [validation] ERROR(DimMgt.GetDimValuePostingErr);

### Codeunit 12 / CalculateCurrentBalance
Source: codeunit/Codeunit12.txt
- L4647 [conditional_branch] IF (AccountNo <> '') AND (BalAccountNo <> '') THEN
- L4650 [conditional_branch] IF AccountNo = BalAccountNo THEN
- L4653 [conditional_branch] IF NOT InclVATAmount THEN
- L4656 [conditional_branch] IF BalAccountNo <> '' THEN
- L4658 [conditional_branch] ELSE

### Codeunit 12 / GetCurrency
Source: codeunit/Codeunit12.txt
- L4664 [conditional_branch] IF Currency.Code <> CurrencyCode THEN BEGIN
- L4665 [conditional_branch] IF CurrencyCode = '' THEN
- L4667 [conditional_branch] ELSE

### Codeunit 12 / GetAdjAmountOffset
Source: codeunit/Codeunit12.txt
- L4713 [conditional_branch] IF (Amount > 0) OR (Amount = 0) AND (AmountACY > 0) THEN

### Codeunit 12 / UpdateGLEntryNo
Source: codeunit/Codeunit12.txt
- L4771 [conditional_branch] IF SavedEntryNo <> 0 THEN BEGIN

### Codeunit 12 / UpdateTotalAmounts
Source: codeunit/Codeunit12.txt
- L4782 [conditional_branch] IF FINDFIRST THEN BEGIN
- L4786 [conditional_branch] END ELSE BEGIN

### Codeunit 12 / CreateGLEntriesForTotalAmountsUnapply
Source: codeunit/Codeunit12.txt
- L4802 [conditional_branch] IF FINDSET THEN

### Codeunit 12 / CreateGLEntriesForTotalAmounts
Source: codeunit/Codeunit12.txt
- L4823 [conditional_branch] IF FINDSET THEN
- L4825 [conditional_branch] IF (Amount <> 0) OR ("Amount (ACY)" <> 0) AND (AddCurrencyCode <> '') THEN BEGIN
- L4833 [conditional_branch] IF NOT GLEntryInserted AND LedgEntryInserted THEN

### Codeunit 12 / SetAddCurrForUnapplication
Source: codeunit/Codeunit12.txt
- L4859 [conditional_branch] ELSE

### Codeunit 12 / Fn_CalcAddCurrFactor
Source: codeunit/Codeunit12.txt
- L4878 [conditional_branch] IF Denominator = 0 THEN
- L4881 [conditional_branch] IF Numerator <> 0 THEN
- L4883 [conditional_branch] ELSE
- L4884 [conditional_branch] IF GLSetup."Additional Reporting Currency" <> '' THEN
- L4886 [conditional_branch] ELSE

### Codeunit 12 / TransferCommentLine
Source: codeunit/Codeunit12.txt
- L4904 [conditional_branch] IF lRec_GenJnlLine_Comment.FINDSET THEN

### Codeunit 22 / RunWithCheck
Source: codeunit/Codeunit22.txt
- L137 [conditional_branch] IF NOT PostItemJnlLine THEN
- L141 [conditional_branch] IF PostItemJnlLine THEN

### Codeunit 22 / Code
Source: codeunit/Codeunit22.txt
- L151 [conditional_branch] IF EmptyLine AND NOT Correction AND NOT Adjustment THEN
- L152 [conditional_branch] IF NOT IsValueEntryForDeletedItem THEN
- L160 [conditional_branch] IF "Document Date" = 0D THEN
- L163 [conditional_branch] IF ItemLedgEntryNo = 0 THEN BEGIN
- L165 [conditional_branch] IF GlobalItemLedgEntry.FINDLAST THEN
- L171 [conditional_branch] IF "Document Type" = "Document Type"::"Transfer Receipt" THEN
- L173 [conditional_branch] ELSE
- L179 [conditional_branch, ledger_reference] IF NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)  THEN //ari add 26 feb 16
- L182 [conditional_branch] {IF "Document Type" = "Document Type"::"Transfer Receipt" THEN
- L184 [conditional_branch] ELSE
- L187 [conditional_branch] IF NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL']) THEN   //17 maret 17 -ari
- L189 [conditional_branch] IF "Document Type" = "Document Type"::"Transfer Receipt" THEN
- L191 [conditional_branch] ELSE
- L199 [conditional_branch] IF ValueEntryNo = 0 THEN BEGIN
- L201 [conditional_branch] IF GlobalValueEntry.FINDLAST THEN
- L205 [conditional_branch] IF NOT CalledFromAdjustment THEN
- L215 [conditional_branch] IF Correction THEN
- L223 [conditional_branch] CASE "Entry Type" OF
- L225 [validation] TESTFIELD("Order Type","Order Type"::Assembly);
- L227 [validation] TESTFIELD("Order Type","Order Type"::Production);
- L229 [validation] TESTFIELD("Order No.");
- L230 [conditional_branch] IF IsAssemblyOutputLine THEN
- L231 [validation] TESTFIELD("Order Line No.",0)
- L232 [conditional_branch] ELSE
- L233 [validation] TESTFIELD("Order Line No.");
- L241 [conditional_branch] IF "Qty. per Unit of Measure" = 0 THEN
- L243 [conditional_branch] IF "Qty. per Cap. Unit of Measure" = 0 THEN
- L246 [state_transition] Quantity := "Quantity (Base)";
- L259 [conditional_branch] ELSE
- L276 [conditional_branch] CASE TRUE OF
- L293 [conditional_branch] IF Subcontracting THEN
- L295 [conditional_branch] ELSE

### Codeunit 22 / PostConsumption
Source: codeunit/Codeunit22.txt
- L313 [validation] ItemJnlLine.TESTFIELD("Order Type",ItemJnlLine."Order Type"::Production);
- L319 [conditional_branch] IF ItemJnlLine."Prod. Order Comp. Line No." <> 0 THEN
- L325 [conditional_branch] IF FINDSET THEN BEGIN
- L326 [conditional_branch] IF ((ItemJnlLine."Serial No." <> '') OR (ItemJnlLine."Lot No." <> '')) AND NOT BlockRetrieveIT THEN
- L330 [conditional_branch] IF UseItemTrackingApplication THEN BEGIN
- L334 [conditional_branch] END ELSE
- L335 [conditional_branch] IF ReservationExists(ItemJnlLine) THEN BEGIN
- L336 [conditional_branch] IF SNRequired AND (ItemJnlLine."Serial No." = '') THEN
- L337 [validation] ERROR(SerialNoRequiredErr,ItemJnlLine."Item No.");
- L338 [conditional_branch] IF LotRequired AND (ItemJnlLine."Lot No." = '') THEN
- L339 [validation] ERROR(LotNoRequiredErr,ItemJnlLine."Item No.");
- L343 [conditional_branch] IF UseItemTrackingApplication THEN BEGIN
- L345 [conditional_branch] IF LastLoop THEN BEGIN
- L347 [conditional_branch] IF TempHandlingSpecification.FINDSET THEN
- L352 [conditional_branch] IF RemQtyToPostThisLine * RemQtyToPost < 0 THEN
- L353 [validation] ERROR(Text001); // Assertion: Test signing
- L354 [conditional_branch] END ELSE BEGIN
- L355 [conditional_branch] IF TempHandlingSpecification.FINDFIRST THEN BEGIN
- L358 [conditional_branch] END ELSE BEGIN
- L366 [conditional_branch] IF RemQtyToPostThisLine > RemQtyToPost THEN
- L368 [conditional_branch] END ELSE BEGIN
- L377 [conditional_branch] IF (NewRemainingQty * "Expected Qty. (Base)") < 0 THEN BEGIN
- L380 [conditional_branch] END ELSE BEGIN
- L381 [conditional_branch] IF ("Remaining Qty. (Base)" * "Expected Qty. (Base)") >= 0 THEN
- L383 [conditional_branch] ELSE
- L390 [conditional_branch] IF QtyToPost <> 0 THEN BEGIN
- L393 [conditional_branch] IF ProdOrderCompModified THEN
- L395 [conditional_branch] ELSE
- L399 [conditional_branch] IF UseItemTrackingApplication THEN BEGIN
- L400 [conditional_branch] IF NEXT = 0 THEN BEGIN
- L406 [conditional_branch] END ELSE
- L412 [conditional_branch] IF RemQtyToPost <> 0 THEN

### Codeunit 22 / PostOutput
Source: codeunit/Codeunit22.txt
- L436 [conditional_branch] IF "Stop Time" <> 0 THEN BEGIN
- L438 [conditional_branch] IF OnlyStopTime THEN
- L442 [conditional_branch] IF OutputValuePosting THEN BEGIN
- L447 [conditional_branch] IF Subcontracting THEN
- L449 [conditional_branch] ELSE
- L452 [conditional_branch] IF Item.GET("Item No.") THEN
- L453 [conditional_branch] IF NOT CalledFromAdjustment THEN
- L454 [validation] Item.TESTFIELD("Inventory Value Zero",FALSE);
- L456 [conditional_branch] IF "Item Shpt. Entry No." <> 0 THEN
- L458 [conditional_branch] ELSE BEGIN
- L459 [validation] TESTFIELD("Order Type","Order Type"::Production);
- L461 [validation] ProdOrder.TESTFIELD(Blocked,FALSE);
- L471 [conditional_branch] IF ProdOrderRtngLine.FINDFIRST THEN BEGIN
- L472 [validation] TESTFIELD("Operation No.");
- L473 [validation] TESTFIELD("No.");
- L475 [conditional_branch] IF Type = Type::"Machine Center" THEN BEGIN
- L477 [validation] MachCenter.TESTFIELD(Blocked,FALSE);
- L480 [validation] WorkCenter.TESTFIELD(Blocked,FALSE);
- L485 [conditional_branch] IF "Operation No." <> '' THEN BEGIN
- L489 [conditional_branch] IF Finished THEN
- L491 [conditional_branch] ELSE
- L495 [conditional_branch] END ELSE
- L498 [conditional_branch] IF Subcontracting THEN
- L500 [conditional_branch] ELSE
- L511 [conditional_branch] IF LastOperation AND ("Output Quantity" <> 0) THEN BEGIN
- L513 [conditional_branch] IF ("Output Quantity" < 0) AND NOT Adjustment THEN BEGIN
- L514 [validation] TESTFIELD("Applies-to Entry");
- L516 [validation] TESTFIELD("Lot No.",ItemLedgerEntry."Lot No.");
- L517 [validation] TESTFIELD("Serial No.",ItemLedgerEntry."Serial No.");
- L520 [validation] MfgItem.TESTFIELD("Gen. Prod. Posting Group");
- L521 [conditional_branch] IF MfgSKU.GET(ProdOrderLine."Location Code",ProdOrderLine."Item No.",ProdOrderLine."Variant Code") THEN
- L523 [conditional_branch] ELSE
- L529 [conditional_branch] IF "Output Quantity (Base)" * ProdOrderLine."Remaining Qty. (Base)" <= 0 THEN
- L531 [conditional_branch] ELSE
- L532 [conditional_branch] IF NOT CalledFromInvtPutawayPick THEN
- L537 [conditional_branch] IF Location."Bin Mandatory" AND (NOT CalledFromInvtPutawayPick) THEN BEGIN
- L543 [conditional_branch] IF Subcontracting THEN BEGIN
- L551 [conditional_branch] IF Location."Bin Mandatory" AND (NOT CalledFromInvtPutawayPick) THEN

### Codeunit 22 / PostItem
Source: codeunit/Codeunit22.txt
- L561 [conditional_branch] IF "Item Shpt. Entry No." <> 0 THEN BEGIN
- L566 [conditional_branch] IF Item.GET("Item No.") THEN BEGIN
- L567 [conditional_branch] IF NOT CalledFromAdjustment THEN
- L568 [validation] Item.TESTFIELD(Blocked,FALSE);
- L572 [conditional_branch] IF ("Inventory Posting Group" = '') AND (Item.Type = Item.Type::Inventory) THEN BEGIN
- L573 [validation] Item.TESTFIELD("Inventory Posting Group");
- L583 [conditional_branch] END ELSE
- L586 [conditional_branch] IF "Job Contract Entry No." <> 0 THEN
- L589 [conditional_branch] IF Item."Costing Method" = Item."Costing Method"::Standard THEN BEGIN
- L607 [conditional_branch] ELSE BEGIN
- L611 [conditional_branch, ledger_reference] IF "Value Entry Type" = "Value Entry Type"::"Direct Cost" THEN
- L613 [conditional_branch] ELSE
- L619 [conditional_branch] IF (Quantity <> 0) OR ("Invoiced Quantity" <> 0) THEN

### Codeunit 22 / InsertConsumpEntry
Source: codeunit/Codeunit22.txt
- L631 [state_transition] Quantity := QtyBase;
- L636 [conditional_branch] IF ModifyProdOrderComp THEN BEGIN
- L637 [conditional_branch] IF NOT CalledFromInvtPutawayPick THEN
- L642 [conditional_branch, ledger_reference] IF "Value Entry Type" <> "Value Entry Type"::Revaluation THEN BEGIN
- L644 [conditional_branch] IF Location."Bin Mandatory" AND (NOT CalledFromInvtPutawayPick) THEN BEGIN
- L653 [conditional_branch] IF PostWhseJnlLine THEN

### Codeunit 22 / CalcCapQty
Source: codeunit/Codeunit22.txt
- L662 [conditional_branch] IF "Unit Cost Calculation" = "Unit Cost Calculation"::Time THEN BEGIN
- L663 [conditional_branch] IF MfgSetup."Cost Incl. Setup" THEN
- L665 [conditional_branch] ELSE
- L667 [conditional_branch] END ELSE

### Codeunit 22 / ApplyCapNeed
Source: codeunit/Codeunit22.txt
- L698 [conditional_branch] IF Finished THEN
- L699 [record_update] ProdOrderCapNeed.MODIFYALL("Allocated Time",0)
- L700 [conditional_branch] ELSE BEGIN
- L701 [conditional_branch] IF PostedSetupTime <> 0 THEN BEGIN
- L703 [conditional_branch] IF ProdOrderCapNeed.FINDSET THEN
- L705 [conditional_branch] IF ProdOrderCapNeed."Allocated Time" > PostedSetupTime THEN
- L707 [conditional_branch] ELSE
- L716 [conditional_branch] IF PostedRunTime <> 0 THEN BEGIN
- L718 [conditional_branch] IF ProdOrderCapNeed.FINDSET THEN
- L720 [conditional_branch] IF ProdOrderCapNeed."Allocated Time" > PostedRunTime THEN
- L722 [conditional_branch] ELSE

### Codeunit 22 / UpdateProdOrderLine
Source: codeunit/Codeunit22.txt
- L739 [conditional_branch] IF ItemJnlLine."Output Quantity (Base)" > "Remaining Qty. (Base)" THEN
- L743 [conditional_branch] IF "Finished Qty. (Base)" < 0 THEN
- L746 [conditional_branch] IF "Remaining Qty. (Base)" < 0 THEN
- L751 [conditional_branch] IF ReTrack THEN BEGIN

### Codeunit 22 / InsertCapLedgEntry
Source: codeunit/Codeunit22.txt
- L762 [conditional_branch] IF CapLedgEntryNo = 0 THEN BEGIN
- L764 [conditional_branch] IF CapLedgEntry.FINDLAST THEN
- L781 [state_transition] CapLedgEntry.Quantity := Qty;
- L789 [conditional_branch] IF "Unit Cost Calculation" = "Unit Cost Calculation"::Time THEN BEGIN

### Codeunit 22 / InsertCapValueEntry
Source: codeunit/Codeunit22.txt
- L837 [conditional_branch] IF (InvdQty = 0) AND (AdjdCost = 0) THEN
- L867 [conditional_branch] IF Type = Type::Resource THEN
- L868 [validation] TESTFIELD("Inventory Posting Group",'')
- L869 [conditional_branch] ELSE
- L870 [validation] TESTFIELD("Inventory Posting Group");
- L879 [conditional_branch] IF ValueEntry."Expected Cost" OR ("Invoice No." = '') THEN
- L881 [conditional_branch] ELSE BEGIN
- L903 [conditional_branch] IF InvtPost.BufferInvtPosting(ValueEntry) THEN
- L912 [conditional_branch] IF Item."Item Tracking Code" <> '' THEN BEGIN
- L921 [conditional_branch] IF Subcontracting THEN
- L923 [conditional_branch] ELSE

### Codeunit 22 / ItemQtyPosting
Source: codeunit/Codeunit22.txt
- L933 [conditional_branch] IF Quantity <> "Invoiced Quantity" THEN
- L934 [validation] TESTFIELD("Invoiced Quantity",0);
- L935 [validation] TESTFIELD("Item Shpt. Entry No.",0);
- L940 [conditional_branch] IF Item.Type = Item.Type::Inventory THEN BEGIN
- L943 [conditional_branch] END ELSE BEGIN
- L948 [conditional_branch] IF GlobalItemLedgEntry."Entry Type" = GlobalItemLedgEntry."Entry Type"::Transfer THEN
- L951 [conditional_branch] IF GlobalItemLedgEntry.Quantity > 0 THEN
- L952 [conditional_branch] IF GlobalItemLedgEntry."Entry Type" <> GlobalItemLedgEntry."Entry Type"::Transfer THEN
- L960 [conditional_branch] IF ("Entry Type" = "Entry Type"::Transfer) AND AverageTransfer THEN
- L963 [conditional_branch] IF "Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"] THEN
- L966 [conditional_branch] IF (NOT "Phys. Inventory") OR (Quantity <> 0) THEN BEGIN
- L968 [conditional_branch] IF GlobalItemLedgEntry.Positive THEN

### Codeunit 22 / ItemValuePosting
Source: codeunit/Codeunit22.txt
- L984 [conditional_branch] IF (Quantity = 0) AND ("Invoiced Quantity" <> 0) THEN BEGIN
- L989 [conditional_branch] END ELSE BEGIN
- L990 [conditional_branch] IF (GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer) THEN
- L991 [conditional_branch] IF Item."Costing Method" = Item."Costing Method"::Average THEN
- L1001 [conditional_branch, ledger_reference] IF ("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment) THEN BEGIN
- L1002 [conditional_branch] IF GlobalItemLedgEntry.Positive THEN
- L1018 [conditional_branch] END ELSE BEGIN
- L1019 [conditional_branch] IF IsBalanceExpectedCostFromRev(ItemJnlLine) THEN

### Codeunit 22 / FlushOperation
Source: codeunit/Codeunit22.txt
- L1054 [conditional_branch] IF ItemJnlLine."Operation No." = '' THEN
- L1061 [conditional_branch] IF TempSplitItemJnlLine.FINDSET THEN
- L1078 [conditional_branch] IF ProdOrderRtngLine."Routing Link Code" <> '' THEN
- L1086 [conditional_branch] IF FINDSET THEN BEGIN
- L1101 [conditional_branch] IF OldTempSplitItemJnlLine.FINDSET THEN

### Codeunit 22 / PostFlushedConsump
Source: codeunit/Codeunit22.txt
- L1122 [validation] CompItem.TESTFIELD("Rounding Precision");
- L1129 [conditional_branch] ELSE
- L1133 [conditional_branch] IF QtyToPost = 0 THEN
- L1140 [record_update] VALIDATE("Posting Date",PostingDate);
- L1145 [record_update] VALIDATE("Order Line No.",ProdOrderLine."Line No.");
- L1146 [record_update] VALIDATE("Item No.",ProdOrderComp."Item No.");
- L1147 [record_update] VALIDATE("Prod. Order Comp. Line No.",ProdOrderComp."Line No.");
- L1148 [record_update] VALIDATE("Unit of Measure Code",ProdOrderComp."Unit of Measure Code");
- L1150 [record_update] VALIDATE(Quantity,QtyToPost);
- L1151 [record_update] VALIDATE("Unit Cost",ProdOrderComp."Unit Cost");
- L1162 [conditional_branch] IF TempTrackingSpecification.FINDSET THEN
- L1171 [conditional_branch] IF SNRequired AND ("Serial No." = '') THEN
- L1172 [validation] ERROR(SerialNoRequiredErr,"Item No.");
- L1173 [conditional_branch] IF LotRequired AND ("Lot No." = '') THEN
- L1174 [validation] ERROR(LotNoRequiredErr,"Item No.");
- L1176 [conditional_branch] IF NOT DimsAreTaken THEN BEGIN
- L1182 [state_transition] Quantity := "Quantity (Base)";
- L1197 [conditional_branch] IF OldTempTrackingSpecification.FINDSET THEN

### Codeunit 22 / UpdateUnitCost
Source: codeunit/Codeunit22.txt
- L1211 [conditional_branch] IF ("Valued Quantity" > 0) AND NOT ("Expected Cost" OR ItemJnlLine.Adjustment) THEN BEGIN
- L1213 [conditional_branch] IF NOT Item.FIND THEN
- L1231 [conditional_branch] IF "Drop Shipment" THEN BEGIN
- L1232 [conditional_branch] IF LastDirectCost <> 0 THEN BEGIN
- L1238 [conditional_branch] END ELSE BEGIN

### Codeunit 22 / UnApply
Source: codeunit/Codeunit22.txt
- L1254 [conditional_branch] IF NOT InventoryPeriod.IsValidDate(Application."Posting Date") THEN
- L1261 [conditional_branch, ledger_reference] IF Application."Item Ledger Entry No." = Application."Inbound Item Entry No." THEN
- L1262 [conditional_branch] IF ItemLedgEntry1.Correction THEN
- L1263 [validation] ERROR(Text025);
- L1264 [conditional_branch, ledger_reference] IF Application."Item Ledger Entry No." = Application."Outbound Item Entry No." THEN
- L1265 [conditional_branch] IF ItemLedgEntry2.Correction THEN
- L1266 [validation] ERROR(Text025);
- L1268 [conditional_branch] IF ItemLedgEntry1."Drop Shipment" AND ItemLedgEntry2."Drop Shipment" THEN
- L1269 [validation] ERROR(Text024);
- L1271 [conditional_branch] IF ItemLedgEntry2."Entry Type" = ItemLedgEntry2."Entry Type"::Transfer THEN
- L1272 [validation] ERROR(Text023);
- L1274 [validation] Application.TESTFIELD("Transferred-from Entry No.",0);
- L1280 [conditional_branch] IF ItemLedgEntry1."Applies-to Entry" = ItemLedgEntry2."Entry No." THEN
- L1283 [conditional_branch] IF ItemLedgEntry2."Applies-to Entry" = ItemLedgEntry1."Entry No." THEN
- L1287 [conditional_branch] IF NOT Application.CostApplication THEN BEGIN
- L1295 [conditional_branch] END ELSE BEGIN
- L1297 [conditional_branch] IF ABS(ItemLedgEntry2."Shipped Qty. Not Returned") > ABS(ItemLedgEntry2.Quantity) THEN
- L1302 [conditional_branch] IF Application.Quantity > 0 THEN
- L1303 [conditional_branch, ledger_reference] IF NOT ZeroApplication(Application."Item Ledger Entry No.") THEN
- L1310 [conditional_branch] IF Item."Costing Method" = Item."Costing Method"::Average THEN
- L1311 [conditional_branch] IF Application.Fixed THEN
- L1316 [conditional_branch] IF Application."Outbound Item Entry No." <> 0 THEN
- L1321 [conditional_branch] IF Valuationdate = 0D THEN
- L1323 [conditional_branch] ELSE

### Codeunit 22 / ReApply
Source: codeunit/Codeunit22.txt
- L1342 [conditional_branch] IF NOT InventoryPeriod.IsValidDate(ItemLedgEntry."Posting Date") THEN
- L1352 [conditional_branch] IF ApplyWith <> 0 THEN BEGIN
- L1354 [conditional_branch] IF ItemLedgEntry2.Quantity > 0 THEN BEGIN
- L1368 [conditional_branch] IF (ItemLedgEntry."Remaining Quantity" <> 0) AND (ItemLedgEntry2."Remaining Quantity" <> 0) THEN
- L1370 [conditional_branch] IF CostApplication THEN
- L1372 [conditional_branch] ELSE BEGIN
- L1374 [conditional_branch] IF ApplyWith = ItemLedgEntry2."Entry No." THEN
- L1376 [conditional_branch] ELSE
- L1388 [conditional_branch] IF ItemApplnEntry.Fixed AND (ItemApplnEntry.CostReceiver <> 0) THEN
- L1389 [conditional_branch] IF Item.GET(ItemLedgEntry."Item No.") THEN
- L1390 [conditional_branch] IF Item."Costing Method" = Item."Costing Method"::Average THEN
- L1392 [conditional_branch] END ELSE BEGIN  // ApplyWith is 0

### Codeunit 22 / CostApply
Source: codeunit/Codeunit22.txt
- L1411 [conditional_branch] IF ItemLedgEntry.Quantity > 0 THEN BEGIN
- L1415 [conditional_branch] ELSE BEGIN
- L1419 [conditional_branch] IF NOT ItemApplnEntry.CheckIsCyclicalLoop(ApplyWithItemLedgEntry,GlobalItemLedgEntry) THEN BEGIN

### Codeunit 22 / ZeroApplication
Source: codeunit/Codeunit22.txt
- L1441 [ledger_reference] Application.SETRANGE("Item Ledger Entry No.",EntryNo);

### Codeunit 22 / ApplyItemLedgEntry
Source: codeunit/Codeunit22.txt
- L1473 [conditional_branch] IF ItemJnlLine."Assemble to Order" THEN BEGIN
- L1474 [validation] ItemJnlLine.TESTFIELD("Reserved Qty. (Base)");
- L1475 [validation] ItemJnlLine.TESTFIELD("Applies-to Entry");
- L1476 [conditional_branch] END ELSE
- L1477 [conditional_branch] IF ItemJnlLine."Reserved Qty. (Base)" <> 0 THEN BEGIN
- L1478 [conditional_branch] IF ItemLedgEntry."Applies-to Entry" <> 0 THEN
- L1483 [conditional_branch] IF NOT CausedByTransfer AND NOT PostponeReservationHandling THEN BEGIN
- L1484 [conditional_branch] IF Item."Costing Method" = Item."Costing Method"::Specific THEN
- L1485 [validation] ItemJnlLine.TESTFIELD("Serial No.");
- L1487 [conditional_branch] IF FirstReservation THEN BEGIN
- L1499 [conditional_branch] IF NOT UseReservationApplication THEN BEGIN // No reservations exist
- L1503 [conditional_branch] IF ReservEntry.FINDSET THEN
- L1510 [conditional_branch] IF UseReservationApplication THEN BEGIN
- L1512 [conditional_branch, ledger_reference] IF ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry" THEN
- L1513 [conditional_branch] IF ItemLedgEntry.Quantity < 0 THEN
- L1514 [validation] ERROR(Text003,ReservEntry."Item No.");
- L1516 [conditional_branch] IF ItemLedgEntry.Quantity < 0 THEN
- L1517 [conditional_branch] IF OldItemLedgEntry."Remaining Quantity" < ReservEntry2."Quantity (Base)" THEN
- L1518 [validation] ERROR(Text003,ReservEntry2."Item No.");
- L1520 [validation] OldItemLedgEntry.TESTFIELD("Item No.",ItemJnlLine."Item No.");
- L1521 [validation] OldItemLedgEntry.TESTFIELD("Variant Code",ItemJnlLine."Variant Code");
- L1522 [validation] OldItemLedgEntry.TESTFIELD("Location Code",ItemJnlLine."Location Code");
- L1528 [conditional_branch] END ELSE
- L1531 [conditional_branch] IF StartApplication THEN BEGIN
- L1533 [conditional_branch] IF ItemLedgEntry."Applies-to Entry" <> 0 THEN BEGIN
- L1534 [conditional_branch] IF FirstApplication THEN BEGIN
- L1537 [validation] OldItemLedgEntry.TESTFIELD("Item No.",ItemLedgEntry."Item No.");
- L1538 [validation] OldItemLedgEntry.TESTFIELD("Variant Code",ItemLedgEntry."Variant Code");
- L1540 [validation] OldItemLedgEntry.TESTFIELD(Positive,NOT ItemLedgEntry.Positive);
- L1541 [validation] OldItemLedgEntry.TESTFIELD("Location Code",ItemLedgEntry."Location Code");
- L1542 [conditional_branch] IF Location.GET(ItemLedgEntry."Location Code") THEN
- L1543 [conditional_branch] IF Location."Use As In-Transit" THEN BEGIN
- L1544 [validation] OldItemLedgEntry.TESTFIELD("Order Type",OldItemLedgEntry."Order Type"::Transfer);
- L1545 [validation] OldItemLedgEntry.TESTFIELD("Order No.",ItemLedgEntry."Order No.");
- L1548 [conditional_branch] IF ItemTrackingCode."SN Specific Tracking" OR ItemLedgEntry."Drop Shipment" THEN
- L1549 [validation] OldItemLedgEntry.TESTFIELD("Serial No.",ItemLedgEntry."Serial No.");
- L1550 [conditional_branch] IF ItemTrackingCode."Lot Specific Tracking" OR ItemLedgEntry."Drop Shipment" THEN
- L1551 [validation] OldItemLedgEntry.TESTFIELD("Lot No.",ItemLedgEntry."Lot No.");
- L1560 [conditional_branch] IF NOT MoveApplication(ItemLedgEntry,OldItemLedgEntry) THEN
- L1563 [conditional_branch] ELSE
- L1564 [validation] OldItemLedgEntry.TESTFIELD(Open,TRUE);
- L1570 [conditional_branch] IF ABS(OldItemLedgEntry."Remaining Quantity") <= ABS(OldItemLedgEntry."Reserved Quantity") THEN
- L1576 [conditional_branch] IF NOT AllowProdApplication(OldItemLedgEntry,ItemLedgEntry) THEN
- L1577 [validation] ERROR(
- L1583 [conditional_branch] END ELSE
- L1585 [conditional_branch] END ELSE BEGIN
- L1586 [conditional_branch] IF FirstApplication THEN BEGIN
- L1596 [conditional_branch] IF ItemLedgEntry."Job Purchase" THEN BEGIN
- L1603 [conditional_branch] IF ItemTrackingCode."SN Specific Tracking" THEN
- L1605 [conditional_branch] IF ItemTrackingCode."Lot Specific Tracking" THEN
- L1608 [conditional_branch] IF Location.GET(ItemLedgEntry."Location Code") THEN
- L1609 [conditional_branch] IF Location."Use As In-Transit" THEN BEGIN
- L1614 [conditional_branch] IF Item."Costing Method" = Item."Costing Method"::LIFO THEN
- L1616 [conditional_branch] ELSE
- L1618 [conditional_branch] IF NOT ItemLedgEntry2.FIND(EntryFindMethod) THEN
- L1620 [conditional_branch] END ELSE
- L1621 [conditional_branch] CASE EntryFindMethod OF
- L1623 [conditional_branch] IF ItemLedgEntry2.NEXT = 0 THEN
- L1626 [conditional_branch] IF ItemLedgEntry2.NEXT(-1) = 0 THEN
- L1638 [conditional_branch] ELSE
- L1641 [conditional_branch] IF ItemLedgEntry."Entry Type" = ItemLedgEntry."Entry Type"::Transfer THEN
- L1642 [conditional_branch] IF (OldItemLedgEntry."Entry No." > ItemLedgEntry."Entry No.") AND NOT ItemLedgEntry.Positive THEN
- L1647 [conditional_branch] IF NOT AllowProdApplication(OldItemLedgEntry,ItemLedgEntry) THEN
- L1649 [conditional_branch] IF ItemJnlLine."Applies-from Entry" <> 0 THEN BEGIN
- L1651 [conditional_branch] IF ItemApplnEntry.CheckIsCyclicalLoop(AppliesFromItemLedgEntry,OldItemLedgEntry) THEN
- L1656 [conditional_branch] IF AppliedQty <> 0 THEN
- L1657 [conditional_branch] IF ItemLedgEntry.Positive THEN BEGIN
- L1658 [conditional_branch] IF ItemApplnEntry.CheckIsCyclicalLoop(ItemLedgEntry,OldItemLedgEntry) THEN
- L1660 [conditional_branch] END ELSE
- L1661 [conditional_branch] IF ItemApplnEntry.CheckIsCyclicalLoop(OldItemLedgEntry,ItemLedgEntry) THEN
- L1664 [conditional_branch] IF AppliedQty <> 0 THEN BEGIN
- L1670 [ledger_reference] OldValueEntry.SETRANGE("Item Ledger Entry No.",OldItemLedgEntry."Entry No.");
- L1671 [conditional_branch] IF OldValueEntry.FIND('-') THEN
- L1673 [conditional_branch] IF OldValueEntry."Valued By Average Cost" THEN BEGIN
- L1683 [conditional_branch] IF ItemLedgEntry.Positive THEN BEGIN
- L1684 [conditional_branch] IF ItemLedgEntry."Posting Date" >= OldItemLedgEntry."Posting Date" THEN
- L1688 [conditional_branch] ELSE
- L1693 [conditional_branch] IF ItemApplnEntry."Cost Application" THEN
- L1695 [conditional_branch] END ELSE BEGIN
- L1699 [conditional_branch] IF ItemLedgEntry."Posting Date" > OldItemLedgEntry."Expiration Date" THEN
- L1709 [conditional_branch] IF ItemApplnEntry."Cost Application" THEN
- L1723 [conditional_branch] IF ItemLedgEntry."Completely Invoiced" THEN
- L1725 [conditional_branch] IF AverageTransfer THEN
- L1727 [conditional_branch] ELSE
- L1735 [conditional_branch] IF ItemLedgEntry."Remaining Quantity" + ItemLedgEntry."Reserved Quantity" = 0 THEN

### Codeunit 22 / EnsureValueEntryLoaded
Source: codeunit/Codeunit22.txt
- L1744 [ledger_reference] ValueEntry.SETRANGE("Item Ledger Entry No.",ItemLedgEntry."Entry No.");
- L1745 [conditional_branch] IF ValueEntry.FIND('-') THEN;

### Codeunit 22 / InsertTransferEntry
Source: codeunit/Codeunit22.txt
- L1767 [state_transition] NewItemLedgEntry.Quantity := -AppliedQty;
- L1783 [conditional_branch] IF Item."Item Tracking Code" <> '' THEN BEGIN
- L1791 [conditional_branch] IF AverageTransfer THEN BEGIN
- L1796 [conditional_branch] END ELSE BEGIN
- L1803 [conditional_branch] IF NewItemLedgEntry.Quantity > 0 THEN

### Codeunit 22 / InitItemLedgEntry
Source: codeunit/Codeunit22.txt
- L1843 [conditional_branch] IF ItemJnlLineOrigin."Applies-to Entry" <> 0 THEN BEGIN
- L1845 [conditional_branch] IF ("Lot No." <> '') AND ("Lot No." = Rec_ILE."Lot No.") THEN
- L1853 [conditional_branch] IF ("Entry Type" = "Entry Type"::Transfer) AND ("New Location Code" <> '') THEN BEGIN
- L1854 [conditional_branch] IF NewLocation.Code <> "New Location Code" THEN
- L1864 [conditional_branch] IF ItemLedgEntry.Description = Item.Description THEN
- L1893 [conditional_branch] IF "Posted Transfer Receipt No." <> '' THEN BEGIN
- L1906 [state_transition] ItemLedgEntry.Quantity := -Quantity;
- L1908 [conditional_branch] END ELSE BEGIN
- L1909 [state_transition] ItemLedgEntry.Quantity := Quantity;
- L1912 [conditional_branch] IF (ItemLedgEntry.Quantity < 0) AND ("Entry Type" <> "Entry Type"::Transfer) THEN

### Codeunit 22 / InsertItemLedgEntry
Source: codeunit/Codeunit22.txt
- L1920 [conditional_branch] IF ItemLedgEntry.Open THEN BEGIN
- L1928 [validation] ERROR(Text018,"Serial No.","Lot No.","Item No.","Variant Code");
- L1930 [conditional_branch] IF ItemTrackingCode."SN Specific Tracking" THEN BEGIN
- L1931 [conditional_branch] IF ItemLedgEntry.Quantity > 0 THEN
- L1932 [conditional_branch] IF "Entry Type" = "Entry Type"::Transfer THEN BEGIN
- L1933 [conditional_branch] IF ItemTrackingMgt.FindInInventory("Item No.","Variant Code","New Serial No.") THEN
- L1934 [validation] ERROR(Text014,"New Serial No.");
- L1935 [conditional_branch] END ELSE BEGIN
- L1936 [conditional_branch] IF ItemTrackingMgt.FindInInventory("Item No.","Variant Code","Serial No.") THEN
- L1937 [validation] ERROR(Text014,"Serial No.");
- L1940 [conditional_branch] IF NOT (ItemLedgEntry.Quantity IN [-1,0,1]) THEN
- L1941 [validation] ERROR(Text033);
- L1944 [conditional_branch] IF ("Document Type" <> "Document Type"::"Purchase Return Shipment") AND ("Job No." = '') THEN BEGIN
- L1948 [validation] ERROR(Text012,ItemLedgEntry."Item No.");
- L1952 [conditional_branch] IF TransferItem THEN BEGIN
- L1956 [conditional_branch] END ELSE BEGIN
- L1972 [conditional_branch] IF "Entry Type" = "Entry Type"::Consumption THEN
- L1975 [conditional_branch] IF "Job No." <> '' THEN BEGIN

### Codeunit 22 / InsertItemReg
Source: codeunit/Codeunit22.txt
- L1991 [conditional_branch] IF ItemReg."No." = 0 THEN BEGIN
- L1993 [conditional_branch] IF ItemReg.FINDLAST THEN
- L1995 [conditional_branch] ELSE
- L2011 [conditional_branch] END ELSE BEGIN
- L2016 [conditional_branch] IF ItemLedgEntryNo > ItemReg."To Entry No." THEN
- L2023 [conditional_branch] IF PhysInvtEntryNo > ItemReg."To Phys. Inventory Entry No." THEN
- L2030 [conditional_branch, ledger_reference] IF ValueEntryNo > ItemReg."To Value Entry No." THEN
- L2036 [conditional_branch] IF CapLedgEntryNo > ItemReg."To Capacity Entry No." THEN

### Codeunit 22 / InsertPhysInventoryEntry
Source: codeunit/Codeunit22.txt
- L2049 [conditional_branch] IF PhysInvtEntryNo = 0 THEN BEGIN
- L2051 [conditional_branch] IF PhysInvtLedgEntry.FINDLAST THEN
- L2079 [conditional_branch] IF PhysInvtLedgEntry.Description = Item.Description THEN
- L2084 [state_transition] PhysInvtLedgEntry.Quantity := Quantity;

### Codeunit 22 / PostInventoryToGL
Source: codeunit/Codeunit22.txt
- L2104 [conditional_branch] IF CalledFromAdjustment AND NOT PostToGL THEN
- L2107 [conditional_branch] IF InvtPost.BufferInvtPosting(ValueEntry) THEN
- L2110 [conditional_branch] IF "Expected Cost" THEN BEGIN
- L2113 [conditional_branch] IF InvtPost.BufferInvtPosting(ValueEntry) THEN

### Codeunit 22 / InsertApplEntry
Source: codeunit/Codeunit22.txt
- L2134 [conditional_branch] IF Item.Type = Item.Type::Service THEN
- L2137 [conditional_branch] IF ItemApplnEntryNo = 0 THEN BEGIN
- L2140 [conditional_branch] IF ItemApplnEntry.FINDLAST THEN BEGIN
- L2145 [conditional_branch] IF ItemApplHistoryEntry.FINDLAST THEN
- L2146 [conditional_branch] IF ItemApplHistoryEntry."Entry No." > ItemApplnEntryNo THEN
- L2149 [conditional_branch] ELSE
- L2153 [conditional_branch] IF Quantity < 0 THEN BEGIN
- L2156 [ledger_reference] OldItemApplnEntry.SETRANGE("Item Ledger Entry No.",ItemLedgEntryNo);
- L2158 [conditional_branch] IF OldItemApplnEntry.FINDFIRST THEN BEGIN
- L2160 [state_transition] ItemApplnEntry.Quantity := ItemApplnEntry.Quantity + Quantity;
- L2168 [conditional_branch] IF NOT ItemApplnEntryExists THEN BEGIN
- L2176 [state_transition] ItemApplnEntry.Quantity := Quantity;
- L2180 [conditional_branch] IF AverageTransfer THEN BEGIN
- L2181 [conditional_branch] IF (Quantity > 0) OR (ItemJnlLine."Document Type" = ItemJnlLine."Document Type"::"Transfer Receipt") THEN
- L2183 [conditional_branch] END ELSE
- L2184 [conditional_branch] CASE TRUE OF
- L2194 [conditional_branch] ELSE

### Codeunit 22 / UpdateItemApplnEntry
Source: codeunit/Codeunit22.txt
- L2212 [ledger_reference] SETRANGE("Item Ledger Entry No.",ItemLedgEntryNo);
- L2214 [conditional_branch] IF NOT ISEMPTY THEN
- L2215 [record_update] MODIFYALL("Output Completely Invd. Date",PostingDate);

### Codeunit 22 / GetOutputComplInvcdDate
Source: codeunit/Codeunit22.txt
- L2224 [conditional_branch] IF Quantity > 0 THEN
- L2226 [conditional_branch] IF OutbndItemLedgEntry.GET("Outbound Item Entry No.") THEN
- L2227 [conditional_branch] IF OutbndItemLedgEntry."Completely Invoiced" THEN

### Codeunit 22 / InitValueEntry
Source: codeunit/Codeunit22.txt
- L2243 [conditional_branch, ledger_reference] IF "Value Entry Type" = "Value Entry Type"::Variance THEN
- L2254 [conditional_branch] IF "Partial Revaluation" THEN
- L2270 [conditional_branch] IF ValueEntry.Inventoriable AND ("Item Charge No." = '') THEN
- L2274 [conditional_branch] CASE TRUE OF
- L2280 [conditional_branch] IF "Posting Date" < DirCostValueEntry."Valuation Date" THEN
- L2282 [conditional_branch] ELSE
- L2286 [conditional_branch] ELSE
- L2290 [conditional_branch] IF Description = Item.Description THEN
- L2292 [conditional_branch] ELSE
- L2297 [conditional_branch, ledger_reference] IF ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND ("Item Charge No." = '') THEN
- L2299 [conditional_branch] ELSE
- L2316 [conditional_branch] IF "Job No." <> '' THEN BEGIN
- L2320 [conditional_branch] IF "Invoiced Quantity" <> 0 THEN BEGIN
- L2330 [conditional_branch] END ELSE BEGIN
- L2336 [conditional_branch] IF ValueEntry."Expected Cost" OR ("Invoice No." = '') THEN
- L2338 [conditional_branch] ELSE BEGIN
- L2349 [conditional_branch] IF Adjustment THEN BEGIN
- L2355 [conditional_branch, ledger_reference] IF "Value Entry Type" <> "Value Entry Type"::Rounding THEN BEGIN
- L2361 [conditional_branch] END ELSE BEGIN
- L2363 [conditional_branch] IF GLSetup."Additional Reporting Currency" <> '' THEN
- L2372 [conditional_branch] IF Item."Costing Method" = Item."Costing Method"::Standard THEN
- L2385 [conditional_branch] IF GLSetup."Additional Reporting Currency" <> '' THEN
- L2389 [conditional_branch] END ELSE
- L2390 [conditional_branch] IF NOT Adjustment THEN
- L2392 [conditional_branch] ELSE BEGIN
- L2403 [conditional_branch] END ELSE BEGIN
- L2408 [conditional_branch] IF (ValueEntry."Entry Type" <> ValueEntry."Entry Type"::Revaluation) AND NOT Adjustment THEN
- L2419 [conditional_branch, ledger_reference] IF ValueEntry."Item Ledger Entry Type" = ValueEntry."Item Ledger Entry Type"::Transfer THEN
- L2421 [conditional_branch] ELSE
- L2424 [conditional_branch, ledger_reference] IF "Value Entry Type" <> "Value Entry Type"::Rounding THEN BEGIN
- L2429 [conditional_branch] IF NOT Adjustment THEN
- L2442 [conditional_branch] CASE TRUE OF
- L2457 [conditional_branch, ledger_reference] IF NOT Adjustment AND ("Value Entry Type" = "Value Entry Type"::"Direct Cost") THEN
- L2458 [conditional_branch] CASE "Entry Type" OF
- L2469 [conditional_branch] IF NOT Adjustment THEN
- L2470 [conditional_branch] CASE "Entry Type" OF
- L2480 [conditional_branch] IF "Entry Type" = "Entry Type"::Sale THEN BEGIN
- L2482 [conditional_branch] IF Item.Type = Item.Type::Service THEN BEGIN
- L2485 [conditional_branch] END ELSE BEGIN
- L2489 [conditional_branch] END ELSE BEGIN
- L2490 [conditional_branch] IF "Entry Type" = "Entry Type"::Purchase THEN

### Codeunit 22 / CalcOutboundCostAmt
Source: codeunit/Codeunit22.txt
- L2503 [conditional_branch] IF ItemJnlLine."Item Charge No." <> '' THEN BEGIN
- L2505 [conditional_branch] IF GLSetup."Additional Reporting Currency" <> '' THEN
- L2507 [conditional_branch] END ELSE BEGIN

### Codeunit 22 / InsertValueEntry
Source: codeunit/Codeunit22.txt
- L2521 [conditional_branch] IF TransferItem THEN BEGIN
- L2525 [conditional_branch] END ELSE BEGIN
- L2533 [conditional_branch] END ELSE BEGIN
- L2541 [conditional_branch] IF ValueEntry."Entry Type" = ValueEntry."Entry Type"::Rounding THEN BEGIN
- L2549 [conditional_branch] END ELSE BEGIN
- L2550 [conditional_branch, ledger_reference] IF IsFirstValueEntry(ValueEntry."Item Ledger Entry No.") THEN
- L2552 [conditional_branch] ELSE
- L2554 [conditional_branch] IF ValueEntry."Cost per Unit" = 0 THEN BEGIN
- L2559 [conditional_branch] END ELSE BEGIN
- L2564 [conditional_branch] IF "Source Currency Code" = GLSetup."Additional Reporting Currency" THEN
- L2565 [conditional_branch] IF ValueEntry."Expected Cost" THEN
- L2568 [conditional_branch] ELSE
- L2569 [conditional_branch] IF ValueEntry."Entry Type" = ValueEntry."Entry Type"::Revaluation THEN
- L2573 [conditional_branch] ELSE
- L2577 [conditional_branch] IF UpdateItemLedgEntry(ValueEntry,ItemLedgEntry) THEN
- L2586 [conditional_branch] IF ValueEntry."Invoiced Quantity" = 0 THEN BEGIN
- L2587 [conditional_branch] IF InvdValueEntry.GET(ValueEntry."Applies-to Entry") THEN
- L2589 [conditional_branch] ELSE
- L2591 [conditional_branch] END ELSE
- L2605 [conditional_branch] IF ValueEntry.Inventoriable THEN
- L2616 [conditional_branch] IF Item."Item Tracking Code" <> '' THEN BEGIN

### Codeunit 22 / InsertOHValueEntry
Source: codeunit/Codeunit22.txt
- L2626 [conditional_branch] IF Item."Inventory Value Zero" THEN
- L2649 [conditional_branch] IF GLSetup."Additional Reporting Currency" <> '' THEN

### Codeunit 22 / InsertVarValueEntry
Source: codeunit/Codeunit22.txt
- L2658 [conditional_branch] IF (NOT ValueEntry.Inventoriable) OR Item."Inventory Value Zero" THEN
- L2660 [conditional_branch] IF (VarianceAmount = 0) AND (VarianceAmountACY = 0) THEN
- L2682 [conditional_branch] IF GLSetup."Additional Reporting Currency" <> '' THEN BEGIN
- L2687 [conditional_branch] ELSE

### Codeunit 22 / UpdateItemLedgEntry
Source: codeunit/Codeunit22.txt
- L2708 [conditional_branch] IF ValueEntry.Inventoriable AND (NOT ItemJnlLine.Adjustment OR ("Entry Type" = "Entry Type"::"Assembly Output")) THEN
- L2722 [conditional_branch] IF ValueEntry."Invoiced Quantity" <> 0 THEN BEGIN
- L2724 [conditional_branch] IF ABS("Invoiced Quantity") > ABS(Quantity) THEN
- L2725 [validation] ERROR(Text030,"Entry No.");
- L2738 [conditional_branch] IF "Last Invoice Date" < ValueEntry."Posting Date" THEN BEGIN
- L2743 [conditional_branch] IF ItemJnlLine."Applies-from Entry" <> 0 THEN
- L2747 [conditional_branch] IF (ValueEntry."Source Code" = SourceCodeSetup."Adjust Cost") AND NOT "Applied Entry to Adjust" THEN

### Codeunit 22 / UpdateOutboundItemLedgEntry
Source: codeunit/Codeunit22.txt
- L2781 [conditional_branch] IF Quantity > 0 THEN
- L2783 [conditional_branch] IF GlobalItemLedgEntry.Quantity < 0 THEN
- L2787 [conditional_branch] IF "Shipped Qty. Not Returned" > 0 THEN

### Codeunit 22 / InitTransValueEntry
Source: codeunit/Codeunit22.txt
- L2806 [conditional_branch] IF AverageTransfer THEN BEGIN
- L2815 [conditional_branch] END ELSE BEGIN
- L2825 [conditional_branch] IF GLSetup."Additional Reporting Currency" <> '' THEN

### Codeunit 22 / ValuateAppliedAvgEntry
Source: codeunit/Codeunit22.txt
- L2847 [conditional_branch] IF (ItemJnlLine.Quantity = 0) AND (ItemJnlLine."Invoiced Quantity" <> 0) THEN BEGIN
- L2850 [conditional_branch] END ELSE
- L2853 [conditional_branch] IF Item."Inventory Value Zero" THEN BEGIN
- L2856 [conditional_branch] END ELSE BEGIN
- L2857 [conditional_branch, ledger_reference] IF "Item Ledger Entry Type" = "Item Ledger Entry Type"::Transfer THEN BEGIN
- L2858 [conditional_branch] IF SKUExists AND (InvtSetup."Average Cost Calc. Type" <> InvtSetup."Average Cost Calc. Type"::Item) THEN
- L2860 [conditional_branch] ELSE
- L2862 [conditional_branch] END ELSE
- L2865 [conditional_branch] IF GLSetup."Additional Reporting Currency" <> '' THEN BEGIN
- L2870 [conditional_branch] ELSE
- L2880 [conditional_branch] IF "Expected Cost" THEN BEGIN
- L2883 [conditional_branch] END ELSE BEGIN

### Codeunit 22 / CalcAdjustedCost
Source: codeunit/Codeunit22.txt
- L2900 [ledger_reference] SETRANGE("Item Ledger Entry No.",PosItemLedgEntry."Entry No.");
- L2903 [conditional_branch] IF "Partial Revaluation" THEN BEGIN
- L2908 [conditional_branch] END ELSE BEGIN

### Codeunit 22 / GetMaxValuationDate
Source: codeunit/Codeunit22.txt
- L2926 [ledger_reference] ValueEntry.SETRANGE("Item Ledger Entry No.",ItemLedgerEntry."Entry No.");
- L2928 [conditional_branch] IF NOT ValueEntry.FINDLAST THEN BEGIN

### Codeunit 22 / GetValuationDate
Source: codeunit/Codeunit22.txt
- L2941 [ledger_reference] OldValueEntry.SETRANGE("Item Ledger Entry No.","Entry No.");
- L2943 [conditional_branch] IF NOT OldValueEntry.FINDLAST THEN BEGIN
- L2947 [conditional_branch] IF Positive THEN BEGIN
- L2956 [conditional_branch] END ELSE BEGIN
- L2963 [conditional_branch] END ELSE
- L2964 [conditional_branch] IF OldValueEntry."Valuation Date" < ValueEntry."Valuation Date" THEN BEGIN
- L2966 [record_update] OldValueEntry.MODIFYALL("Valuation Date",ValueEntry."Valuation Date");

### Codeunit 22 / UpdateLinkedValuationDate
Source: codeunit/Codeunit22.txt
- L2977 [conditional_branch] IF FromInbound THEN BEGIN
- L2981 [conditional_branch] END ELSE BEGIN
- L2985 [ledger_reference] SETFILTER("Item Ledger Entry No.",'<>%1',FromItemledgEntryNo);
- L2986 [conditional_branch] IF FINDSET THEN
- L2988 [conditional_branch] IF FromInbound OR ("Inbound Item Entry No." <> 0) THEN BEGIN
- L2990 [conditional_branch] IF DirCostValueEntry."Valuation Date" < FromValuationDate THEN BEGIN

### Codeunit 22 / UpdateLinkedValuationUnapply
Source: codeunit/Codeunit22.txt
- L3005 [conditional_branch] IF FromInbound THEN BEGIN
- L3009 [conditional_branch] END ELSE BEGIN
- L3013 [ledger_reference] SETFILTER("Item Ledger Entry No.",'<>%1',FromItemLedgEntryNo);
- L3014 [conditional_branch] IF FIND('-') THEN
- L3016 [conditional_branch] IF FromInbound OR ("Inbound Item Entry No." <> 0) THEN BEGIN
- L3018 [conditional_branch] IF DirCostValueEntry."Valuation Date" < FromValuationDate THEN BEGIN
- L3022 [conditional_branch] ELSE BEGIN
- L3025 [conditional_branch] IF FromValuationDate < DirCostValueEntry."Valuation Date" THEN BEGIN

### Codeunit 22 / UpdateValuationDate
Source: codeunit/Codeunit22.txt
- L3040 [ledger_reference] ToValueEntry2.SETRANGE("Item Ledger Entry No.",FromItemLedgEntryNo);
- L3042 [conditional_branch] IF FromInbound THEN BEGIN
- L3043 [conditional_branch] IF ToValueEntry2."Valuation Date" < FromValuationDate THEN
- L3044 [record_update] ToValueEntry2.MODIFYALL("Valuation Date",FromValuationDate);
- L3045 [conditional_branch] END ELSE
- L3047 [conditional_branch] IF ToValueEntry2."Entry Type" = ToValueEntry2."Entry Type"::Revaluation THEN BEGIN
- L3048 [conditional_branch] IF ToValueEntry2."Valuation Date" < FromValuationDate THEN BEGIN
- L3052 [conditional_branch] END ELSE BEGIN

### Codeunit 22 / CreateItemJNLLinefromEntry
Source: codeunit/Codeunit22.txt
- L3064 [state_transition] Quantity := Signed(NewQuantity);

### Codeunit 22 / GetAppliedFromValues
Source: codeunit/Codeunit22.txt
- L3077 [ledger_reference] SETRANGE("Item Ledger Entry No.",ItemJnlLine."Applies-from Entry");
- L3079 [conditional_branch] IF NOT FINDLAST THEN BEGIN
- L3084 [conditional_branch] IF "Valuation Date" > ValueEntry."Posting Date" THEN
- L3086 [conditional_branch] ELSE

### Codeunit 22 / RetrieveCostPerUnit
Source: codeunit/Codeunit22.txt
- L3117 [conditional_branch] IF SKUExists THEN

### Codeunit 22 / RetrieveCostPerUnitACY
Source: codeunit/Codeunit22.txt
- L3136 [conditional_branch, ledger_reference] IF ("Value Entry Type" = "Value Entry Type"::Revaluation) AND ItemLedgerEntry.GET("Applies-to Entry") THEN
- L3138 [conditional_branch] ELSE

### Codeunit 22 / CalcCostPerUnit
Source: codeunit/Codeunit22.txt
- L3154 [conditional_branch] IF IsACY THEN
- L3156 [conditional_branch] ELSE
- L3159 [conditional_branch] IF Quantity <> 0 THEN

### Codeunit 22 / CalcPosShares
Source: codeunit/Codeunit22.txt
- L3169 [conditional_branch] IF Expected THEN BEGIN
- L3175 [conditional_branch] END ELSE BEGIN
- L3182 [conditional_branch] IF CalcPurchVar THEN
- L3184 [conditional_branch] ELSE BEGIN
- L3190 [conditional_branch] IF GLSetup."Additional Reporting Currency" <> '' THEN BEGIN

### Codeunit 22 / CalcPurchCorrShares
Source: codeunit/Codeunit22.txt
- L3215 [ledger_reference] OldValueEntry.SETRANGE("Item Ledger Entry No.","Applies-to Entry");
- L3217 [conditional_branch] IF OldValueEntry.FINDSET THEN
- L3219 [conditional_branch] IF NOT OldValueEntry."Partial Revaluation" THEN BEGIN
- L3224 [conditional_branch] IF (CostAmt <> 0) OR (CostAmtACY <> 0) THEN BEGIN
- L3232 [conditional_branch] IF Item."Costing Method" = Item."Costing Method"::Standard THEN BEGIN
- L3235 [conditional_branch] END ELSE BEGIN
- L3239 [conditional_branch] END ELSE
- L3240 [conditional_branch] IF Item."Costing Method" = Item."Costing Method"::Standard THEN BEGIN

### Codeunit 22 / GetLastDirectCostValEntry
Source: codeunit/Codeunit22.txt
- L3251 [conditional_branch, ledger_reference] IF ItemLedgEntryNo = DirCostValueEntry."Item Ledger Entry No." THEN
- L3255 [ledger_reference] DirCostValueEntry.SETRANGE("Item Ledger Entry No.",ItemLedgEntryNo);
- L3260 [conditional_branch] IF NOT Found THEN

### Codeunit 22 / IsFirstValueEntry
Source: codeunit/Codeunit22.txt
- L3269 [ledger_reference] ValueEntry.SETRANGE("Item Ledger Entry No.",ItemLedgEntryNo);

### Codeunit 22 / CalcExpectedCost
Source: codeunit/Codeunit22.txt
- L3284 [ledger_reference] SETRANGE("Item Ledger Entry No.",ItemLedgEntryNo);
- L3286 [conditional_branch] IF FINDSET AND "Expected Cost" THEN
- L3287 [conditional_branch] IF CalcReminder THEN BEGIN
- L3293 [conditional_branch] IF NOT CalledFromAdjustment THEN BEGIN
- L3297 [conditional_branch] END ELSE
- L3303 [conditional_branch] IF NOT CalledFromAdjustment THEN BEGIN
- L3307 [conditional_branch] END ELSE BEGIN
- L3309 [conditional_branch] IF "Expected Cost" AND NOT Adjustment THEN BEGIN
- L3312 [conditional_branch] IF NOT CalledFromAdjustment THEN BEGIN
- L3322 [conditional_branch] IF NOT CalledFromAdjustment THEN BEGIN

### Codeunit 22 / AutoTrack
Source: codeunit/Codeunit22.txt
- L3348 [conditional_branch] IF Item."Order Tracking Policy" = Item."Order Tracking Policy"::None THEN BEGIN

### Codeunit 22 / SetupSplitJnlLine
Source: codeunit/Codeunit22.txt
- L3391 [conditional_branch] IF Item.GET(ItemJnlLine2."Item No.") THEN BEGIN
- L3392 [conditional_branch] IF NOT CalledFromAdjustment THEN
- L3393 [validation] Item.TESTFIELD(Blocked,FALSE);
- L3394 [conditional_branch] END ELSE
- L3404 [conditional_branch] IF Item."Costing Method" = Item."Costing Method"::Specific THEN BEGIN
- L3405 [validation] Item.TESTFIELD("Item Tracking Code");
- L3406 [validation] ItemTrackingCode.TESTFIELD("SN Specific Tracking",TRUE);
- L3415 [conditional_branch] ELSE
- L3422 [conditional_branch] IF DisableItemTracking THEN BEGIN
- L3423 [conditional_branch] IF NOT TempTrackingSpecification.ISEMPTY THEN
- L3424 [validation] ERROR(Text021,ItemJnlLine2.FIELDCAPTION("Operation No."),ItemJnlLine2."Operation No.");
- L3425 [conditional_branch] END ELSE BEGIN
- L3426 [conditional_branch] IF TempTrackingSpecification.ISEMPTY THEN
- L3427 [validation] ERROR(Text100);
- L3428 [validation] ItemJnlLine2.TESTFIELD("Serial No.",'');
- L3429 [validation] ItemJnlLine2.TESTFIELD("Lot No.",'');
- L3430 [validation] ItemJnlLine2.TESTFIELD("New Serial No.",'');
- L3431 [validation] ItemJnlLine2.TESTFIELD("New Lot No.",'');
- L3433 [conditional_branch] IF FORMAT(ItemTrackingCode."Warranty Date Formula") <> '' THEN
- L3435 [conditional_branch] IF FORMAT(Item."Expiration Calculation") <> '' THEN
- L3438 [conditional_branch] IF SignFactor * ItemJnlLine2.Quantity < 0 THEN // Demand
- L3439 [conditional_branch] IF ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking" THEN
- L3447 [conditional_branch] IF Invoice THEN
- L3458 [conditional_branch] IF ItemTrackingCode."Man. Warranty Date Entry Reqd." THEN
- L3459 [validation] TempTrackingSpecification.TESTFIELD("Warranty Date");
- L3464 [conditional_branch] IF TempTrackingSpecification."Warranty Date" = 0D THEN
- L3473 [conditional_branch] END ELSE BEGIN

### Codeunit 22 / SplitJnlLine
Source: codeunit/Codeunit22.txt
- L3497 [conditional_branch] ELSE
- L3502 [conditional_branch] IF TempTrackingSpecification.FINDFIRST THEN BEGIN
- L3505 [validation] ItemJnlLine2.TESTFIELD("Serial No.",TempTrackingSpecification."Serial No.");
- L3506 [validation] ItemJnlLine2.TESTFIELD("Lot No.",TempTrackingSpecification."Lot No.");
- L3519 [conditional_branch] IF PostItemJnlLine THEN
- L3522 [conditional_branch] END ELSE
- L3523 [conditional_branch] IF (ItemJnlLine2."Item Charge No." = '') AND (ItemJnlLine2."Job No." = '') THEN
- L3524 [conditional_branch] IF NOT ItemJnlLine2.Correction THEN // Undo quantity posting.
- L3525 [validation] ERROR(Text011);
- L3528 [conditional_branch] IF TempSplitItemJnlLine.FINDFIRST THEN BEGIN
- L3535 [conditional_branch] IF ItemJnlLine."Phys. Inventory" THEN

### Codeunit 22 / CollectTrackingSpecification
Source: codeunit/Codeunit22.txt
- L3546 [conditional_branch] IF TempTrackingSpecification.FINDSET THEN
- L3551 [conditional_branch] ELSE

### Codeunit 22 / CollectValueEntryRelation
Source: codeunit/Codeunit22.txt
- L3564 [conditional_branch] IF TempValueEntryRelation.FINDSET THEN
- L3570 [conditional_branch] ELSE

### Codeunit 22 / CollectItemEntryRelation
Source: codeunit/Codeunit22.txt
- L3583 [conditional_branch] IF TempItemEntryRelation.FINDSET THEN
- L3588 [conditional_branch] ELSE

### Codeunit 22 / CheckExpirationDate
Source: codeunit/Codeunit22.txt
- L3612 [conditional_branch] IF NOT (EntriesExist OR ExpirationDateChecked) THEN BEGIN
- L3616 [conditional_branch] IF ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer THEN
- L3617 [conditional_branch] IF TempTrackingSpecification."Expiration Date" = 0D THEN
- L3621 [conditional_branch] IF SignFactor * ItemJnlLine2.Quantity > 0 THEN BEGIN        // Only expiration dates on supply.
- L3622 [conditional_branch] IF NOT (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) THEN
- L3623 [conditional_branch] IF ItemTrackingCode."Man. Expir. Date Entry Reqd." THEN
- L3624 [conditional_branch] IF NOT TempTrackingSpecification.Correction THEN
- L3625 [validation] TempTrackingSpecification.TESTFIELD("Expiration Date");
- L3627 [conditional_branch] IF CalcExpirationDate <> 0D THEN
- L3628 [conditional_branch] IF ExistingExpirationDate <> 0D THEN
- L3631 [conditional_branch] IF ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer THEN
- L3632 [conditional_branch] IF TempTrackingSpecification."New Expiration Date" = 0D THEN
- L3635 [conditional_branch] IF TempTrackingSpecification."Expiration Date" = 0D THEN
- L3638 [conditional_branch] IF EntriesExist THEN
- L3639 [validation] TempTrackingSpecification.TESTFIELD("Expiration Date",ExistingExpirationDate);
- L3640 [conditional_branch] END ELSE BEGIN  // Demand
- L3641 [conditional_branch] IF ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer THEN BEGIN
- L3653 [conditional_branch] IF TempTrackingSpecification."New Expiration Date" = 0D THEN
- L3660 [conditional_branch] IF TempTrackingSpecification."New Serial No." <> '' THEN
- L3662 [conditional_branch] ELSE
- L3667 [validation] TempTrackingSpecification.TESTFIELD("New Expiration Date",ExistingExpirationDate);
- L3677 [conditional_branch] IF ItemTrackingCode."Man. Expir. Date Entry Reqd." THEN
- L3678 [validation] TempTrackingSpecification.TESTFIELD("New Expiration Date");

### Codeunit 22 / GetGLSetup
Source: codeunit/Codeunit22.txt
- L3683 [conditional_branch] IF NOT GLSetupRead THEN BEGIN
- L3685 [conditional_branch] IF GLSetup."Additional Reporting Currency" <> '' THEN BEGIN
- L3687 [validation] Currency.TESTFIELD("Unit-Amount Rounding Precision");
- L3688 [validation] Currency.TESTFIELD("Amount Rounding Precision");

### Codeunit 22 / GetMfgSetup
Source: codeunit/Codeunit22.txt
- L3696 [conditional_branch] IF NOT MfgSetupRead THEN

### Codeunit 22 / GetInvtSetup
Source: codeunit/Codeunit22.txt
- L3703 [conditional_branch] IF NOT InvtSetupRead THEN BEGIN

### Codeunit 22 / UndoQuantityPosting
Source: codeunit/Codeunit22.txt
- L3724 [conditional_branch] IF ItemJnlLine."Applies-to Entry" <> 0 THEN BEGIN
- L3726 [conditional_branch] IF NOT OldItemLedgEntry.Positive THEN
- L3728 [conditional_branch] END ELSE
- L3731 [conditional_branch] IF Item.GET(OldItemLedgEntry."Item No.") THEN BEGIN
- L3732 [validation] Item.TESTFIELD(Blocked,FALSE);
- L3743 [ledger_reference] OldValueEntry.SETRANGE("Item Ledger Entry No.",OldItemLedgEntry."Entry No.");
- L3747 [conditional_branch] IF OldValueEntry2.FINDSET THEN
- L3749 [conditional_branch] IF OldValueEntry."Entry No." <> OldValueEntry2."Entry No." THEN BEGIN
- L3755 [conditional_branch] IF OldItemLedgEntry."Invoiced Quantity" = 0 THEN BEGIN
- L3765 [conditional_branch] END ELSE
- L3773 [conditional_branch] IF GlobalItemLedgEntry.Quantity > 0 THEN
- L3777 [conditional_branch] IF NOT ItemJnlLine.IsATOCorrection THEN BEGIN
- L3785 [conditional_branch] IF NewItemLedgEntry.Positive THEN BEGIN

### Codeunit 22 / InitCorrItemLedgEntry
Source: codeunit/Codeunit22.txt
- L3798 [conditional_branch] IF ItemLedgEntryNo = 0 THEN
- L3805 [state_transition] NewItemLedgEntry.Quantity := -OldItemLedgEntry.Quantity;
- L3807 [conditional_branch] IF NewItemLedgEntry.Quantity > 0 THEN
- L3809 [conditional_branch] ELSE
- L3818 [conditional_branch] IF OldItemLedgEntry.Positive THEN
- L3820 [conditional_branch] ELSE
- L3824 [conditional_branch] IF NewItemLedgEntry."Item Tracking" <> NewItemLedgEntry."Item Tracking"::None THEN

### Codeunit 22 / InsertCorrValueEntry
Source: codeunit/Codeunit22.txt
- L3855 [conditional_branch] IF NOT NewValueEntry."Expected Cost" THEN BEGIN
- L3858 [conditional_branch] IF QtyToShip = 0 THEN BEGIN
- L3861 [conditional_branch] END ELSE BEGIN
- L3867 [conditional_branch] END ELSE BEGIN
- L3884 [conditional_branch] IF NewValueEntry.Inventoriable THEN

### Codeunit 22 / UpdateOrigAppliedFromEntry
Source: codeunit/Codeunit22.txt
- L3904 [ledger_reference] ItemApplEntry.SETFILTER("Item Ledger Entry No.",'<>%1',OldItemLedgEntryNo);
- L3905 [conditional_branch] IF ItemApplEntry.FINDSET THEN

### Codeunit 22 / GetLocation
Source: codeunit/Codeunit22.txt
- L3918 [conditional_branch] IF LocationCode = '' THEN
- L3920 [conditional_branch] ELSE
- L3921 [conditional_branch] IF Location.Code <> LocationCode THEN

### Codeunit 22 / CheckItemTracking
Source: codeunit/Codeunit22.txt
- L3927 [conditional_branch] IF SNRequired AND (ItemJnlLine."Serial No." = '') THEN
- L3928 [validation] ERROR(SerialNoRequiredErr,ItemJnlLine."Item No.");
- L3929 [conditional_branch] IF LotRequired AND (ItemJnlLine."Lot No." = '') THEN
- L3930 [validation] ERROR(LotNoRequiredErr,ItemJnlLine."Item No.");
- L3931 [conditional_branch] IF ItemJnlLine."Entry Type" = ItemJnlLine."Entry Type"::Transfer THEN BEGIN
- L3932 [conditional_branch] IF SNRequired THEN
- L3933 [validation] ItemJnlLine.TESTFIELD("New Serial No.");
- L3934 [conditional_branch] IF LotRequired THEN
- L3935 [validation] ItemJnlLine.TESTFIELD("New Lot No.");

### Codeunit 22 / CheckItemTrackingInfo
Source: codeunit/Codeunit22.txt
- L3944 [conditional_branch] IF SNInfoRequired THEN BEGIN
- L3947 [validation] SerialNoInfo.TESTFIELD(Blocked,FALSE);
- L3948 [conditional_branch] IF TrackingSpecification."New Serial No." <> '' THEN BEGIN
- L3951 [validation] SerialNoInfo.TESTFIELD(Blocked,FALSE);
- L3953 [conditional_branch] END ELSE BEGIN
- L3957 [validation] SerialNoInfo.TESTFIELD(Blocked,FALSE);
- L3958 [conditional_branch] IF TrackingSpecification."New Serial No." <> '' THEN BEGIN
- L3962 [validation] SerialNoInfo.TESTFIELD(Blocked,FALSE);
- L3966 [conditional_branch] IF LotInfoRequired THEN BEGIN
- L3969 [validation] LotNoInfo.TESTFIELD(Blocked,FALSE);
- L3970 [conditional_branch] IF TrackingSpecification."New Lot No." <> '' THEN BEGIN
- L3973 [validation] LotNoInfo.TESTFIELD(Blocked,FALSE);
- L3975 [conditional_branch] END ELSE BEGIN
- L3979 [validation] LotNoInfo.TESTFIELD(Blocked,FALSE);
- L3980 [conditional_branch] IF TrackingSpecification."New Lot No." <> '' THEN BEGIN
- L3984 [validation] LotNoInfo.TESTFIELD(Blocked,FALSE);

### Codeunit 22 / InsertTempTrkgSpecification
Source: codeunit/Codeunit22.txt
- L3993 [conditional_branch] IF NOT TempTrackingSpecification.INSERT THEN BEGIN

### Codeunit 22 / SetItemAdjmtProp
Source: codeunit/Codeunit22.txt
- L4058 [conditional_branch, ledger_reference] IF ItemLedgEntryType = ValueEntry."Item Ledger Entry Type"::" " THEN
- L4060 [conditional_branch] IF Adjustment THEN
- L4067 [conditional_branch] IF GET(ItemNo) AND ("Allow Online Adjustment" OR "Cost is Adjusted") AND (Type = Type::Inventory) THEN BEGIN
- L4069 [conditional_branch] IF "Cost is Adjusted" THEN BEGIN
- L4073 [conditional_branch] IF "Allow Online Adjustment" THEN BEGIN
- L4074 [conditional_branch] IF "Costing Method" = "Costing Method"::Average THEN
- L4076 [conditional_branch] ELSE
- L4080 [conditional_branch] IF ModifyItem THEN

### Codeunit 22 / SetOrderAdjmtProp
Source: codeunit/Codeunit22.txt
- L4104 [conditional_branch] IF GET(OrderType,OrderNo,OrderLineNo) THEN BEGIN
- L4105 [conditional_branch] IF "Allow Online Adjustment" OR "Cost is Adjusted" THEN BEGIN
- L4107 [conditional_branch] IF "Cost is Adjusted" THEN BEGIN
- L4111 [conditional_branch] IF "Allow Online Adjustment" THEN BEGIN
- L4115 [conditional_branch] IF ModifyOrderAdjmt THEN
- L4118 [conditional_branch] END ELSE
- L4119 [conditional_branch] CASE OrderType OF
- L4128 [conditional_branch] IF OrderLineNo = 0 THEN BEGIN

### Codeunit 22 / AllowAdjmtOnPosting
Source: codeunit/Codeunit22.txt
- L4142 [conditional_branch] CASE "Automatic Cost Adjustment" OF
- L4155 [conditional_branch] ELSE

### Codeunit 22 / InsertBalanceExpCostRevEntry
Source: codeunit/Codeunit22.txt
- L4167 [conditional_branch] IF GlobalItemLedgEntry.Quantity - (GlobalItemLedgEntry."Invoiced Quantity" - ValueEntry."Invoiced Quantity") = 0 THEN
- L4171 [ledger_reference] SETRANGE("Item Ledger Entry No.",ValueEntry."Item Ledger Entry No.");
- L4174 [conditional_branch] IF FINDSET THEN
- L4177 [conditional_branch] IF (RevExpCostToBalance <> 0) OR (RevExpCostToBalanceACY <> 0) THEN BEGIN

### Codeunit 22 / CalcRevExpCostToBalance
Source: codeunit/Codeunit22.txt
- L4227 [ledger_reference] SETRANGE("Item Ledger Entry No.",ValueEntry."Item Ledger Entry No.");
- L4228 [conditional_branch] IF GlobalItemLedgEntry.Quantity <> GlobalItemLedgEntry."Invoiced Quantity" THEN BEGIN
- L4232 [conditional_branch] IF FINDSET THEN
- L4239 [conditional_branch] END ELSE BEGIN
- L4242 [conditional_branch] IF FINDSET THEN

### Codeunit 22 / InsertPostValueEntryToGL
Source: codeunit/Codeunit22.txt
- L4261 [conditional_branch] IF IsPostToGL(ValueEntry) THEN BEGIN

### Codeunit 22 / MoveApplication
Source: codeunit/Codeunit22.txt
- L4287 [validation] OldItemLedgEntry.TESTFIELD(Positive,TRUE);
- L4298 [conditional_branch] IF Application.FINDSET THEN BEGIN
- L4300 [conditional_branch] IF NOT Application.Fixed THEN BEGIN
- L4307 [conditional_branch] END ELSE
- L4310 [conditional_branch] END ELSE
- L4312 [conditional_branch] IF NOT Enough AND FixedApplication THEN
- L4313 [validation] ERROR(Text027);

### Codeunit 22 / CheckApplFromInProduction
Source: codeunit/Codeunit22.txt
- L4332 [conditional_branch] IF AppliesFRomEntryNo = 0 THEN
- L4336 [conditional_branch] IF ("Order Type" = "Order Type"::Production) AND ("Order No." <> '') THEN BEGIN
- L4338 [conditional_branch] IF NOT AllowProdApplication(OldItemLedgerEntry,GlobalItemLedgEntry) THEN
- L4339 [validation] ERROR(
- L4346 [conditional_branch] IF ItemApplnEntry.CheckIsCyclicalLoop(GlobalItemLedgerEntry,OldItemLedgerEntry) THEN
- L4347 [validation] ERROR(

### Codeunit 22 / RedoApplications
Source: codeunit/Codeunit22.txt
- L4364 [conditional_branch] IF TouchedItemLedgerEntries.FIND('-') THEN BEGIN
- L4374 [conditional_branch] IF TouchedItemLedgEntry."Remaining Quantity" <> 0 THEN BEGIN
- L4379 [conditional_branch] IF AnyTouchedEntries THEN

### Codeunit 22 / UpdateValuedByAverageCost
Source: codeunit/Codeunit22.txt
- L4390 [conditional_branch] IF CostItemLedgEntryNo = 0 THEN
- L4394 [ledger_reference] ValueEntry.SETRANGE("Item Ledger Entry No.",CostItemLedgEntryNo);
- L4396 [record_update] ValueEntry.MODIFYALL("Valued By Average Cost",ValuedByAverage);

### Codeunit 22 / CostAdjust
Source: codeunit/Codeunit22.txt
- L4411 [conditional_branch] IF Opendate <> 0D THEN

### Codeunit 22 / TouchEntry
Source: codeunit/Codeunit22.txt
- L4424 [conditional_branch] IF NOT TouchedItemLedgerEntries.INSERT THEN ;

### Codeunit 22 / TouchItemEntryCost
Source: codeunit/Codeunit22.txt
- L4438 [conditional_branch] IF NOT IsAdjustment THEN BEGIN

### Codeunit 22 / GetMaxAppliedValuationdate
Source: codeunit/Codeunit22.txt
- L4460 [conditional_branch] IF FromInbound THEN BEGIN
- L4465 [conditional_branch] END ELSE BEGIN
- L4470 [conditional_branch] IF FINDSET THEN BEGIN
- L4473 [conditional_branch] IF FromInbound THEN
- L4475 [conditional_branch] ELSE

### Codeunit 22 / Max
Source: codeunit/Codeunit22.txt
- L4487 [conditional_branch] IF Date1 > Date2 THEN

### Codeunit 22 / SetValuationDateAllValueEntrie
Source: codeunit/Codeunit22.txt
- L4499 [ledger_reference] SETRANGE("Item Ledger Entry No.",ItemLedgerEntryNo);
- L4500 [conditional_branch] IF FINDSET THEN

### Codeunit 22 / InsertCountryCode
Source: codeunit/Codeunit22.txt
- L4525 [conditional_branch] IF ItemLedgEntry."Location Code" = '' THEN
- L4527 [conditional_branch] IF NewItemLedgEntry."Location Code" = '' THEN BEGIN
- L4530 [conditional_branch] END ELSE BEGIN
- L4532 [conditional_branch] IF NOT Location."Use As In-Transit" THEN BEGIN
- L4534 [conditional_branch] IF NOT Location."Use As In-Transit" THEN

### Codeunit 22 / ReservationPreventsApplication
Source: codeunit/Codeunit22.txt
- L4548 [conditional_branch] IF ReservationEntries.FINDFIRST THEN;
- L4549 [validation] ERROR(

### Codeunit 22 / CheckItemTrackingOfComp
Source: codeunit/Codeunit22.txt
- L4560 [conditional_branch] IF SNRequired THEN
- L4561 [validation] ItemJnlLine.TESTFIELD("Serial No.",TempHandlingSpecification."Serial No.");
- L4562 [conditional_branch] IF LotRequired THEN
- L4563 [validation] ItemJnlLine.TESTFIELD("Lot No.",TempHandlingSpecification."Lot No.");

### Codeunit 22 / MaxConsumptionValuationDate
Source: codeunit/Codeunit22.txt
- L4575 [ledger_reference] SETRANGE("Item Ledger Entry Type","Item Ledger Entry Type"::Consumption);
- L4577 [conditional_branch] IF FINDSET THEN

### Codeunit 22 / CorrectOutputValuationDate
Source: codeunit/Codeunit22.txt
- L4595 [conditional_branch] IF NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."Entry Type"::Output]) THEN
- L4598 [conditional_branch] IF ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.") THEN
- L4601 [conditional_branch] IF NOT ItemUsedInConsumptionAndOutput(ItemLedgerEntry."Order No.",ItemLedgerEntry."Item No.") THEN
- L4609 [ledger_reference] ValueEntry.SETRANGE("Item Ledger Entry Type",ValueEntry."Item Ledger Entry Type"::Output);
- L4610 [conditional_branch] IF ValueEntry.FINDSET THEN

### Codeunit 22 / UpdateOutputEntryAndChain
Source: codeunit/Codeunit22.txt
- L4625 [conditional_branch] IF TempValueEntry.FIND('-') THEN
- L4628 [conditional_branch] IF ValueEntry."Valuation Date" < ValuationDate THEN BEGIN
- L4629 [conditional_branch, ledger_reference] IF ItemLedgerEntryNo <> TempValueEntry."Item Ledger Entry No." THEN BEGIN
- L4636 [conditional_branch] IF ValueEntry."Entry No." = DirCostValueEntry."Entry No." THEN

### Codeunit 22 / GetSourceNo
Source: codeunit/Codeunit22.txt
- L4644 [conditional_branch] IF ItemJnlLine."Invoice-to Source No." <> '' THEN

### Codeunit 22 / InsertAsmItemEntryRelation
Source: codeunit/Codeunit22.txt
- L4667 [conditional_branch] IF Item."Item Tracking Code" <> '' THEN BEGIN

### Codeunit 22 / VerifyInvoicedQty
Source: codeunit/Codeunit22.txt
- L4682 [conditional_branch] IF NOT (ItemLedgerEntry."Drop Shipment" AND (ItemLedgerEntry."Entry Type" = ItemLedgerEntry."Entry Type"::Purchase)) THEN
- L4687 [ledger_reference] ItemApplnEntry.SETFILTER("Item Ledger Entry No.",'<>%1',ItemLedgerEntry."Entry No.");
- L4688 [conditional_branch] IF ItemApplnEntry.FINDSET THEN BEGIN
- L4693 [conditional_branch] IF ItemLedgerEntry."Invoiced Quantity" > ABS(TotalInvoicedQty) THEN BEGIN
- L4695 [conditional_branch] IF ItemLedgerEntry."Item Tracking" = ItemLedgerEntry."Item Tracking"::None THEN
- L4696 [validation] ERROR(Text032,ItemLedgerEntry."Item No.",SalesShipmentHeader."Order No.");
- L4697 [validation] ERROR(

### Codeunit 22 / TransReserveFromJobPlanningLine
Source: codeunit/Codeunit22.txt
- L4711 [conditional_branch] IF JobPlanningLine."Remaining Qty. (Base)" >= ToItemJnlLine."Quantity (Base)" THEN
- L4713 [conditional_branch] ELSE

### Codeunit 22 / ItemUsedInConsumptionAndOutput
Source: codeunit/Codeunit22.txt
- L4726 [ledger_reference] SETRANGE("Item Ledger Entry Type","Item Ledger Entry Type"::Consumption);
- L4727 [conditional_branch] IF ISEMPTY THEN
- L4730 [ledger_reference] SETRANGE("Item Ledger Entry Type","Item Ledger Entry Type"::Output);

### Codeunit 22 / SetupTempSplitItemJnlLine
Source: codeunit/Codeunit22.txt
- L4741 [state_transition] Quantity := SignFactor * TempTrackingSpecification."Qty. to Handle";
- L4742 [conditional_branch] IF Invoice THEN BEGIN
- L4747 [conditional_branch] IF ItemJnlLine2."Output Quantity" <> 0 THEN BEGIN
- L4752 [conditional_branch] IF ItemJnlLine2."Phys. Inventory" THEN
- L4756 [conditional_branch] IF FloatingFactor < 1 THEN BEGIN
- L4775 [conditional_branch] END ELSE BEGIN // the last record
- L4781 [conditional_branch] IF ROUND("Unit Amount" * Quantity,GLSetup."Amount Rounding Precision") <> Amount THEN
- L4782 [conditional_branch] IF "Unit Amount" = "Unit Cost" THEN BEGIN
- L4786 [conditional_branch] END ELSE
- L4796 [conditional_branch] IF NOT PostItemJnlLine THEN
- L4806 [conditional_branch] IF TempTrackingSpecification.Correction OR "Drop Shipment" OR IsServUndoConsumption THEN
- L4808 [conditional_branch] ELSE

### Codeunit 22 / ReservationExists
Source: codeunit/Codeunit22.txt
- L4822 [conditional_branch] IF ItemJnlLine."Prod. Order Comp. Line No." <> 0 THEN

### Codeunit 22 / InsertOwnership
Source: codeunit/Codeunit22.txt
- L4852 [conditional_branch] IF NOT Location.Ownership THEN EXIT;
- L4856 [conditional_branch] IF NOT ("Source Code" IN ['INVTADJMT','INVTPCOST']) AND ("Quantity (Base)" <> 0) THEN
- L4860 [conditional_branch] IF Ownership.FINDLAST THEN
- L4872 [conditional_branch] IF ("Entry Type" <> "Entry Type"::Transfer) THEN
- L4881 [conditional_branch] IF Dec_RemainingQty < "Quantity (Base)" THEN
- L4882 [validation] ERROR(Text50000, Dec_RemainingQty, "Quantity (Base)")
- L4883 [conditional_branch] ELSE
- L4885 [state_transition] Ownership.Quantity := -"Quantity (Base)";
- L4886 [conditional_branch] END ELSE
- L4887 [state_transition] Ownership.Quantity := "Quantity (Base)";
- L4889 [conditional_branch] ELSE
- L4891 [conditional_branch] IF "Document Type" = "Document Type"::"Transfer Shipment" THEN BEGIN
- L4894 [conditional_branch] IF Dec_RemainingQty < "Quantity (Base)" THEN
- L4895 [validation] ERROR(Text50000, Dec_RemainingQty, "Quantity (Base)")
- L4896 [conditional_branch] ELSE
- L4898 [state_transition] Ownership.Quantity := -"Quantity (Base)";
- L4899 [conditional_branch] END ELSE
- L4900 [state_transition] Ownership.Quantity := "Quantity (Base)";
- L4906 [conditional_branch] IF "Document Type" = "Document Type"::"Transfer Receipt" THEN
- L4908 [conditional_branch] ELSE

### Codeunit 22 / CheckRemainingQty
Source: codeunit/Codeunit22.txt
- L4927 [conditional_branch] IF Rec_OLE.FINDSET THEN BEGIN
- L4930 [conditional_branch] END ELSE

### Codeunit 22 / CopyCommentLines
Source: codeunit/Codeunit22.txt
- L4942 [conditional_branch] IF InvtCommentLine.FIND('-') THEN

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

### Codeunit 7313 / Code
Source: codeunit/Codeunit7313.txt
- L81 [conditional_branch] IF NOT Location."Bin Mandatory" THEN BEGIN
- L87 [conditional_branch] IF Location."Directed Put-away and Pick" THEN BEGIN
- L91 [conditional_branch] IF PutAwayTemplHeader.Code = '' THEN BEGIN
- L98 [conditional_branch] IF NOT PutAwayTemplLine.FIND('-') THEN BEGIN
- L103 [conditional_branch] IF "Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure" THEN
- L106 [conditional_branch] IF RemQtyToPutAwayBase = 0 THEN
- L108 [conditional_branch] END ELSE
- L114 [conditional_branch] IF Location."Directed Put-away and Pick" THEN BEGIN
- L125 [conditional_branch] IF FindBinContent("Location Code","Item No.","Variant Code",WarehouseClassCode) THEN
- L127 [conditional_branch] IF BinContent."Bin Code" <> "Bin Code" THEN BEGIN
- L141 [conditional_branch] IF QtyToPutAwayBase > RemQtyToPutAwayBase THEN
- L149 [conditional_branch] IF QtyToPutAwayBase > RemQtyToPutAwayBase THEN
- L158 [conditional_branch] END ELSE BEGIN
- L160 [conditional_branch] IF FindBin("Location Code",WarehouseClassCode) THEN
- L162 [conditional_branch] IF Bin.Code <> "Bin Code" THEN BEGIN
- L173 [conditional_branch] IF BinContent."Max. Qty." <> 0 THEN BEGIN
- L175 [conditional_branch] IF QtyToPutAwayBase > RemQtyToPutAwayBase THEN
- L180 [conditional_branch] IF BinContent."Max. Qty." <> 0 THEN BEGIN
- L183 [conditional_branch] IF QtyToPutAwayBase > RemQtyToPutAwayBase THEN
- L186 [conditional_branch] END ELSE
- L192 [conditional_branch] END ELSE BEGIN
- L194 [conditional_branch] IF WMSMgt.GetDefaultBin("Item No.","Variant Code","Location Code",Bin.Code) THEN
- L200 [conditional_branch] IF NOT EverythingHandled AND Location."Always Create Put-away Line" THEN BEGIN
- L205 [conditional_branch] IF QtyToPickBase > 0 THEN BEGIN
- L206 [conditional_branch] IF InsertBreakPackageLines THEN BEGIN
- L209 [conditional_branch] END ELSE BEGIN
- L220 [conditional_branch] END ELSE
- L221 [conditional_branch] IF MessageText = '' THEN
- L222 [conditional_branch] IF Location."Directed Put-away and Pick" THEN
- L224 [conditional_branch] ELSE

### Codeunit 7313 / InsertBreakPackageLines
Source: codeunit/Codeunit7313.txt
- L248 [conditional_branch] IF TempWhseActivLine.FIND('-') THEN BEGIN

### Codeunit 7313 / CreateNewWhseActivity
Source: codeunit/Codeunit7313.txt
- L266 [conditional_branch] IF (WhseActivHeader."No." = '') AND InsertHeader THEN
- L279 [conditional_branch] IF WhseActivLine."Source Type" = 0 THEN
- L281 [conditional_branch] ELSE
- L291 [conditional_branch] IF BreakbulkFilter THEN
- L293 [conditional_branch] CASE ActionType OF
- L301 [conditional_branch] IF NOT EmptyZoneBin THEN
- L304 [conditional_branch] ELSE
- L310 [conditional_branch] IF WhseActivLine."Bin Code" <> '' THEN BEGIN
- L328 [conditional_branch] END ELSE BEGIN
- L332 [record_update] WhseActivLine.VALIDATE(Quantity,ROUND(QtyToHandleBase / WhseActivLine."Qty. per Unit of Measure",0.00001));
- L333 [conditional_branch] IF QtyToHandleBase <> 0 THEN BEGIN
- L338 [conditional_branch] IF DoNotFillQtytoHandle THEN BEGIN
- L344 [conditional_branch] IF "Serial No." <> '' THEN
- L345 [validation] WhseActivLine.TESTFIELD("Qty. per Unit of Measure",1);

### Codeunit 7313 / AssignPlaceBinZone
Source: codeunit/Codeunit7313.txt
- L373 [conditional_branch] IF Bin2.FINDFIRST THEN BEGIN
- L376 [conditional_branch] END ELSE BEGIN

### Codeunit 7313 / InsertWhseActivHeader
Source: codeunit/Codeunit7313.txt
- L390 [record_update] WhseActivHeader.VALIDATE("Assigned User ID",AssignedID);
- L397 [record_insert] WhseActivHeader.INSERT(TRUE);
- L398 [transaction_boundary] COMMIT;

### Codeunit 7313 / FindBinContent
Source: codeunit/Codeunit7313.txt
- L410 [conditional_branch] IF PutAwayTemplLine."Find Fixed Bin" THEN
- L412 [conditional_branch] ELSE
- L417 [conditional_branch] IF PutAwayTemplLine."Find Same Item" THEN BEGIN
- L423 [conditional_branch] IF PutAwayTemplLine."Find Unit of Measure Match" THEN
- L425 [conditional_branch] IF FIND('+') THEN

### Codeunit 7313 / FindBin
Source: codeunit/Codeunit7313.txt
- L445 [conditional_branch] IF PutAwayTemplLine."Find Empty Bin" THEN
- L447 [conditional_branch] IF FIND('+') THEN BEGIN
- L448 [conditional_branch] IF NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin") THEN
- L451 [conditional_branch] IF PutAwayTemplLine."Find Empty Bin" THEN BEGIN
- L456 [conditional_branch] IF WhseActivLine.ISEMPTY THEN
- L457 [conditional_branch] IF NOT PutAwayTemplLine."Find Floating Bin" OR IsFloatingBin THEN
- L459 [conditional_branch] END ELSE
- L460 [conditional_branch] IF IsFloatingBin THEN

### Codeunit 7313 / CalcQtyToPutAway
Source: codeunit/Codeunit7313.txt
- L472 [conditional_branch] IF Location."Bin Mandatory" THEN BEGIN
- L474 [conditional_branch] IF NOT EmptyZoneBin AND Location."Directed Put-away and Pick" THEN
- L476 [conditional_branch] IF QtyToPutAwayBase >= RemQtyToPutAwayBase THEN BEGIN
- L479 [conditional_branch] END ELSE
- L481 [conditional_branch] END ELSE
- L485 [conditional_branch] IF QtyToPutAwayBase > 0 THEN BEGIN
- L487 [conditional_branch] IF NewBinContent AND Location."Directed Put-away and Pick" THEN

### Codeunit 7313 / CalcAvailCubageAndWeight
Source: codeunit/Codeunit7313.txt
- L501 [conditional_branch] IF ("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0) THEN BEGIN
- L503 [conditional_branch] IF ("Maximum Cubage" <> 0) AND (PutAwayItemUOM.Cubage <> 0) THEN BEGIN
- L505 [conditional_branch] IF AvailPerCubageBase < 0 THEN
- L507 [conditional_branch] IF AvailPerCubageBase < QtyToPutAwayBase THEN
- L510 [conditional_branch] IF ("Maximum Weight" <> 0) AND (PutAwayItemUOM.Weight <> 0) THEN BEGIN
- L512 [conditional_branch] IF AvailPerWeightBase < 0 THEN
- L514 [conditional_branch] IF AvailPerWeightBase < QtyToPutAwayBase THEN

### Codeunit 7313 / GetSpecEquipmentCode
Source: codeunit/Codeunit7313.txt
- L553 [conditional_branch] CASE Location."Special Equipment" OF
- L557 [conditional_branch] IF Bin."Special Equipment Code" <> '' THEN
- L560 [conditional_branch] IF SKU."Special Equipment Code" <> '' THEN
- L567 [conditional_branch] IF SKU."Special Equipment Code" <> '' THEN
- L570 [conditional_branch] IF Item."Special Equipment Code" <> '' THEN

### Codeunit 7313 / GetLocation
Source: codeunit/Codeunit7313.txt
- L581 [conditional_branch] IF LocationCode <> Location.Code THEN

### Codeunit 7313 / GetItemAndSKU
Source: codeunit/Codeunit7313.txt
- L595 [conditional_branch] IF Item."No." <> ItemNo THEN BEGIN
- L603 [conditional_branch] IF NOT SKU.GET(Location.Code,Item."No.",PostedWhseRcptLine."Variant Code") THEN

### Codeunit 7313 / GetWarehouseClassCode
Source: codeunit/Codeunit7313.txt
- L613 [conditional_branch] IF ProductGroup.GET(Item."Item Category Code",Item."Product Group Code") THEN
- L615 [conditional_branch] ELSE

### Codeunit 7313 / GetPutAwayUOM
Source: codeunit/Codeunit7313.txt
- L622 [conditional_branch] IF NOT Location."Directed Put-away and Pick" THEN BEGIN
- L637 [conditional_branch] IF NOT PutAwayItemUOM.GET(Item."No.",SKU."Put-away Unit of Measure Code") THEN
- L638 [conditional_branch] IF NOT PutAwayItemUOM.GET(Item."No.",Item."Put-away Unit of Measure Code") THEN
- L640 [conditional_branch] END ELSE
- L644 [conditional_branch] IF NOT PutAwayItemUOM.GET(Item."No.",Item."Put-away Unit of Measure Code") THEN

### Codeunit 7313 / GetPutAwayTemplate
Source: codeunit/Codeunit7313.txt
- L650 [conditional_branch] IF SKU."Put-away Template Code" <> '' THEN BEGIN
- L651 [conditional_branch] IF SKU."Put-away Template Code" <> PutAwayTemplHeader.Code THEN
- L652 [conditional_branch] IF NOT PutAwayTemplHeader.GET(SKU."Put-away Template Code") THEN
- L656 [conditional_branch] IF NOT PutAwayTemplHeader.GET(Item."Put-away Template Code") THEN
- L660 [conditional_branch] END ELSE
- L664 [conditional_branch] IF NOT PutAwayTemplHeader.GET(Item."Put-away Template Code") THEN
- L668 [conditional_branch] END ELSE

### Codeunit 7313 / GetFirstPutAwayDocument
Source: codeunit/Codeunit7313.txt
- L704 [conditional_branch] IF Found THEN BEGIN

### Codeunit 7313 / GetNextPutAwayDocument
Source: codeunit/Codeunit7313.txt
- L719 [conditional_branch] IF Found THEN BEGIN

### Codeunit 7313 / GetQtyHandledBase
Source: codeunit/Codeunit7313.txt
- L752 [conditional_branch] IF TempWhseItemTrkgLine.FIND('-') THEN

### Codeunit 7313 / MakeCrossDockPutAway
Source: codeunit/Codeunit7313.txt
- L769 [conditional_branch] IF NOT CrossDock THEN
- L772 [conditional_branch] IF NOT UseCrossDock THEN
- L774 [conditional_branch] IF "Qty. Cross-Docked" <> 0 THEN BEGIN
- L775 [conditional_branch] IF NOT Location."Bin Mandatory" THEN
- L777 [conditional_branch] ELSE
- L781 [conditional_branch] IF Location."Directed Put-away and Pick" THEN
- L782 [state_transition] Quantity := "Qty. Cross-Docked (Base)" / PutAwayItemUOM."Qty. per Unit of Measure"
- L783 [conditional_branch] ELSE
- L784 [state_transition] Quantity := "Qty. Cross-Docked";
- L790 [conditional_branch] IF Location."Directed Put-away and Pick" THEN
- L792 [conditional_branch] ELSE
- L794 [conditional_branch] IF CrossDockBinContent.GET("Location Code","Cross-Dock Bin Code","Item No.","Variant Code",UOMCode) THEN
- L796 [conditional_branch] ELSE
- L798 [conditional_branch] IF NOT Location."Bin Mandatory" THEN
- L804 [conditional_branch] IF Location."Directed Put-away and Pick" THEN
- L805 [state_transition] Quantity := ("Qty. (Base)" - "Qty. Cross-Docked (Base)") / PutAwayItemUOM."Qty. per Unit of Measure"
- L806 [conditional_branch] ELSE
- L807 [state_transition] Quantity := Quantity - "Qty. Cross-Docked";

### Codeunit 7313 / IsFloatingBin
Source: codeunit/Codeunit7313.txt
- L823 [conditional_branch] IF Bin.Dedicated = TRUE THEN
- L830 [conditional_branch] IF FINDSET THEN
- L832 [conditional_branch] IF Fixed OR Default THEN

## Semantic evidence summary (static observations, not execution order)
### Conditional Branch (2117)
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
### Ledger Reference (56)
- codeunit/Codeunit90.txt:2797 ItemApplnEntry.SETFILTER("Item Ledger Entry No.",'<>%1',TransRcptLine."Item Rcpt. Entry No.");
- codeunit/Codeunit12.txt:396 IF "VAT Posting" = "VAT Posting"::"Automatic VAT Entry" THEN
- codeunit/Codeunit12.txt:3728 IF VATEntry."Unrealized VAT Entry No." = 0 THEN BEGIN
- codeunit/Codeunit12.txt:3874 IF VATEntry."Unrealized VAT Entry No." = 0 THEN BEGIN
- codeunit/Codeunit12.txt:3982 IF UnapplyVATEntries OR (VATEntry."Unrealized VAT Entry No." <> 0) THEN BEGIN
- codeunit/Codeunit12.txt:3984 IF VATEntry."Unrealized VAT Entry No." <> 0 THEN BEGIN
- codeunit/Codeunit12.txt:4008 IF VATEntry2."Unrealized VAT Entry No." = 0 THEN
- codeunit/Codeunit12.txt:4463 IF VATEntry."Unrealized VAT Entry No." = 0 THEN
- codeunit/Codeunit22.txt:179 IF NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)  THEN //ari add 26 feb 16
- codeunit/Codeunit22.txt:611 IF "Value Entry Type" = "Value Entry Type"::"Direct Cost" THEN
- codeunit/Codeunit22.txt:642 IF "Value Entry Type" <> "Value Entry Type"::Revaluation THEN BEGIN
- codeunit/Codeunit22.txt:1001 IF ("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment) THEN BEGIN
- codeunit/Codeunit22.txt:1261 IF Application."Item Ledger Entry No." = Application."Inbound Item Entry No." THEN
- codeunit/Codeunit22.txt:1264 IF Application."Item Ledger Entry No." = Application."Outbound Item Entry No." THEN
- codeunit/Codeunit22.txt:1303 IF NOT ZeroApplication(Application."Item Ledger Entry No.") THEN
- codeunit/Codeunit22.txt:1441 Application.SETRANGE("Item Ledger Entry No.",EntryNo);
- codeunit/Codeunit22.txt:1512 IF ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry" THEN
- codeunit/Codeunit22.txt:1670 OldValueEntry.SETRANGE("Item Ledger Entry No.",OldItemLedgEntry."Entry No.");
- codeunit/Codeunit22.txt:1744 ValueEntry.SETRANGE("Item Ledger Entry No.",ItemLedgEntry."Entry No.");
- codeunit/Codeunit22.txt:2030 IF ValueEntryNo > ItemReg."To Value Entry No." THEN
- codeunit/Codeunit22.txt:2156 OldItemApplnEntry.SETRANGE("Item Ledger Entry No.",ItemLedgEntryNo);
- codeunit/Codeunit22.txt:2212 SETRANGE("Item Ledger Entry No.",ItemLedgEntryNo);
- codeunit/Codeunit22.txt:2243 IF "Value Entry Type" = "Value Entry Type"::Variance THEN
- codeunit/Codeunit22.txt:2297 IF ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND ("Item Charge No." = '') THEN
- codeunit/Codeunit22.txt:2355 IF "Value Entry Type" <> "Value Entry Type"::Rounding THEN BEGIN
- Further observations appear in source-level reconstruction above.
### Record Delete (2)
- codeunit/Codeunit90.txt:6292 DELETEALL(TRUE);
- codeunit/Codeunit70.txt:146 PurchLine2.DELETE(TRUE);
### Record Insert (5)
- codeunit/Codeunit90.txt:709 PurchCrMemoHeader.INSERT(TRUE);
- codeunit/Codeunit90.txt:3988 PurchCrMemoHeader.INSERT(TRUE);
- codeunit/Codeunit12.txt:2306 INSERT(TRUE);
- codeunit/Codeunit12.txt:2321 INSERT(TRUE);
- codeunit/Codeunit7313.txt:397 WhseActivHeader.INSERT(TRUE);
### Record Update (68)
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
### State Transition (44)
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
- codeunit/Codeunit5760.txt:444 WhseRcptLine2.Status := WhseRcptLine2.GetLineStatus;
- codeunit/Codeunit5760.txt:522 Quantity := WhseRcptLine."Qty. to Receive";
- codeunit/Codeunit5760.txt:541 Status := Status::"Completely Put Away";
- codeunit/Codeunit12.txt:4335 GLEntry.Quantity := 0;
- codeunit/Codeunit22.txt:246 Quantity := "Quantity (Base)";
- codeunit/Codeunit22.txt:631 Quantity := QtyBase;
- codeunit/Codeunit22.txt:781 CapLedgEntry.Quantity := Qty;
- codeunit/Codeunit22.txt:1182 Quantity := "Quantity (Base)";
- codeunit/Codeunit22.txt:1767 NewItemLedgEntry.Quantity := -AppliedQty;
- Further observations appear in source-level reconstruction above.
### Transaction Boundary (8)
- codeunit/Codeunit90.txt:411 COMMIT;
- codeunit/Codeunit90.txt:430 COMMIT;
- codeunit/Codeunit90.txt:445 COMMIT;
- codeunit/Codeunit90.txt:450 ArchiveUnpostedOrder; // has a COMMIT;
- codeunit/Codeunit90.txt:5907 COMMIT;
- codeunit/Codeunit5760.txt:96 COMMIT;
- codeunit/Codeunit5760.txt:108 COMMIT;
- codeunit/Codeunit7313.txt:398 COMMIT;
### Validation (331)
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
- Codeunit 12:29 → Codeunit 12.RunWithCheck (local)
- Codeunit 22:28 → Codeunit 22.RunWithCheck (local)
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
- Codeunit 5760:589 → Codeunit 7301 (typed_variable)
- Codeunit 5760:652 → Codeunit 5760.GetLocation (local)
- Codeunit 5760:657 → Codeunit 5760.GetItemUnitOfMeasure2 (local)
- Codeunit 5760:765 → Codeunit 7313 (typed_variable)
- Codeunit 5760:768 → Codeunit 5760.GetFirstPutAwayDocument (local)
- Codeunit 5760:771 → Codeunit 5760.GetNextPutAwayDocument (local)
- Codeunit 12:106 → Codeunit 12.Code (local)
- Codeunit 12:116 → Codeunit 12.Code (local)
- Codeunit 12:125 → Codeunit 12.InitLastDocDate (local)
- Codeunit 12:135 → Codeunit 12.InitAmounts (local)
- Codeunit 12:151 → Codeunit 12.CaptureOrRefundCreditCardPmnt (local)
- Codeunit 12:154 → Codeunit 12.StartPosting (local)
- Codeunit 12:156 → Codeunit 12.ContinuePosting (local)
- Codeunit 12:166 → Codeunit 12.ExchangeAccounts (local)
- Codeunit 12:167 → Codeunit 12.PostGenJnlLine (local)
- Codeunit 12:171 → Codeunit 12.ExchangeAccounts (local)
- Codeunit 12:172 → Codeunit 12.PostGenJnlLine (local)
- Codeunit 12:175 → Codeunit 12.CheckPostUnrealizedVAT (local)
- Codeunit 12:185 → Codeunit 12.PostGLAcc (local)
- Codeunit 12:187 → Codeunit 12.PostCust (local)
- Codeunit 12:189 → Codeunit 12.PostVend (local)
- Codeunit 12:191 → Codeunit 12.PostBankAcc (local)
- Codeunit 12:193 → Codeunit 12.PostFixedAsset (local)
- Codeunit 12:195 → Codeunit 12.PostICPartner (local)
- Codeunit 12:265 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:278 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:289 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:301 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:329 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:354 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:365 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:370 → Codeunit 12.GLCalcAddCurrency (local)
- Codeunit 12:402 → Codeunit 12.InsertVAT (local)
- Codeunit 12:407 → Codeunit 12.InsertVAT (local)
- Codeunit 12:411 → Codeunit 12.Fn_CalcAddCurrFactor (local)
- Codeunit 12:429 → Codeunit 12.InsertVAT (local)
- Codeunit 12:434 → Codeunit 12.InsertVAT (local)
- Codeunit 12:438 → Codeunit 12.Fn_CalcAddCurrFactor (local)
- Codeunit 12:446 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:454 → Codeunit 12.InsertVAT (local)
- Codeunit 12:459 → Codeunit 12.InsertVAT (local)
- Codeunit 12:463 → Codeunit 12.Fn_CalcAddCurrFactor (local)
- Codeunit 12:469 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:470 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:475 → Codeunit 12.InsertVAT (local)
- Codeunit 12:480 → Codeunit 12.InsertVAT (local)
- Codeunit 12:484 → Codeunit 12.Fn_CalcAddCurrFactor (local)
- Codeunit 12:486 → Codeunit 12.InsertSummarizedVAT (local)
- Codeunit 12:556 → Codeunit 12.ExchangeAmtLCYToFCY2 (local)
- Codeunit 12:557 → Codeunit 12.ExchangeAmtLCYToFCY2 (local)
- Codeunit 12:558 → Codeunit 12.ExchangeAmtLCYToFCY2 (local)
- Codeunit 12:559 → Codeunit 12.ExchangeAmtLCYToFCY2 (local)
- Codeunit 12:582 → Codeunit 12.IsNotPayment (local)
- Codeunit 12:665 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:669 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:671 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:676 → Codeunit 12.InitGLEntryVAT (local)
- Codeunit 12:678 → Codeunit 12.InitGLEntryVAT (local)
- Codeunit 12:681 → Codeunit 12.InitGLEntryVAT (local)
- Codeunit 12:688 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:693 → Codeunit 12.InitGLEntryVAT (local)
- Codeunit 12:731 → Codeunit 12.InsertGLEntry (local)
- Codeunit 12:748 → Codeunit 12.InitGLEntry (local)
- Codeunit 12:773 → Codeunit 12.InitVAT (local)
- Codeunit 12:774 → Codeunit 12.InsertGLEntry (local)
- Codeunit 12:775 → Codeunit 12.PostJob (local)
- Codeunit 12:776 → Codeunit 12.PostVAT (local)
- Codeunit 12:805 → Codeunit 12.InitCustLedgEntry (local)
- Codeunit 12:808 → Codeunit 12.CalcPmtTolerancePossible (local)
- Codeunit 12:821 → Codeunit 12.CalcPmtDiscPossible (local)
- Codeunit 12:832 → Codeunit 12.IsNotPayment (local)
- Codeunit 12:834 → Codeunit 12.CheckSalesExtDocNo (local)
- Codeunit 12:838 → Codeunit 12.ApplyCustLedgEntry (local)
- Codeunit 12:848 → Codeunit 12.PostDtldCustLedgEntries (local)
- Codeunit 12:857 → Codeunit 12.UpdateDOPaymentTransactEntry (local)
- Codeunit 12:885 → Codeunit 12.InitVendLedgEntry (local)
- Codeunit 12:888 → Codeunit 12.CalcPmtTolerancePossible (local)
- Codeunit 12:901 → Codeunit 12.CalcPmtDiscPossible (local)
- Codeunit 12:912 → Codeunit 12.IsNotPayment (local)
- Codeunit 12:914 → Codeunit 12.CheckPurchExtDocNo (local)
- Codeunit 12:918 → Codeunit 12.ApplyVendLedgEntry (local)
- Codeunit 12:928 → Codeunit 12.PostDtldVendLedgEntries (local)
- Codeunit 12:958 → Codeunit 12.InitBankAccLedgEntry (local)
- Codeunit 12:1028 → Codeunit 12.InitCheckLedgEntry (local)
- Codeunit 12:1042 → Codeunit 12.CreateGLEntryBalAcc (local)
- Codeunit 12:1065 → Codeunit 12.InitGLEntry (local)
- Codeunit 12:1069 → Codeunit 12.InitVAT (local)
- Codeunit 12:1086 → Codeunit 12.CheckDimValueForDisposal (local)
- Codeunit 12:1088 → Codeunit 12.InitGLEntry (local)
- Codeunit 12:1090 → Codeunit 12.CheckNonAddCurrCodeOccurred (local)
- Codeunit 12:1091 → Codeunit 12.InitGLEntry (local)
- Codeunit 12:1113 → Codeunit 12.InsertGLEntry (local)
- Codeunit 12:1120 → Codeunit 12.PostVAT (local)
- Codeunit 12:1122 → Codeunit 12.GetGLReg (local)
- Codeunit 12:1142 → Codeunit 12.CreateGLEntryBalAcc (local)
- Codeunit 12:1173 → Codeunit 12.InitLastDocDate (local)
- Codeunit 12:1208 → Codeunit 12.GetCurrencyExchRate (local)
- Codeunit 12:1210 → Codeunit 12.CalculateCurrentBalance (local)
- Codeunit 12:1221 → Codeunit 12.CheckPostUnrealizedVAT (local)
- Codeunit 12:1223 → Codeunit 12.InitLastDocDate (local)
- Codeunit 12:1227 → Codeunit 12.GetCurrencyExchRate (local)
- Codeunit 12:1229 → Codeunit 12.CalculateCurrentBalance (local)
- Codeunit 12:1272 → Codeunit 12.CustUnrealizedVAT (local)
- Codeunit 12:1276 → Codeunit 12.VendUnrealizedVAT (local)
- Codeunit 12:1284 → Codeunit 12.PostUnrealizedVAT (local)
- Codeunit 12:1362 → Codeunit 12.CheckGLAccDimError (local)
- Codeunit 12:1373 → Codeunit 12.GLCalcAddCurrency (local)
- Codeunit 12:1381 → Codeunit 12.InitGLEntry (local)
- Codeunit 12:1383 → Codeunit 12.InitGLEntry (local)
- Codeunit 12:1387 → Codeunit 12.SummarizeVAT (local)
- Codeunit 12:1394 → Codeunit 12.InitGLEntry (local)
- Codeunit 12:1398 → Codeunit 12.SummarizeVAT (local)
- Codeunit 12:1411 → Codeunit 12.UpdateCheckAmounts (local)
- Codeunit 12:1420 → Codeunit 12.TransferCommentLine (local)
- Codeunit 12:1424 → Codeunit 12.HandleAddCurrResidualGLEntry (local)
- Codeunit 12:1432 → Codeunit 12.InitGLEntry (local)
- Codeunit 12:1434 → Codeunit 12.InitGLEntry (local)
- Codeunit 12:1437 → Codeunit 12.InsertGLEntry (local)
- Codeunit 12:1444 → Codeunit 12.InitGLEntry (local)
- Codeunit 12:1447 → Codeunit 12.InsertGLEntry (local)
- Codeunit 12:1454 → Codeunit 12.InitGLEntry (local)
- Codeunit 12:1455 → Codeunit 12.InsertGLEntry (local)
- Codeunit 12:1462 → Codeunit 12.InitGLEntry (local)
- Codeunit 12:1466 → Codeunit 12.InsertGLEntry (local)
- Codeunit 12:1467 → Codeunit 12.InsertVATEntriesFromTemp (local)
- Codeunit 12:1474 → Codeunit 12.InitGLEntry (local)
- Codeunit 12:1478 → Codeunit 12.InsertGLEntry (local)
- Codeunit 12:1479 → Codeunit 12.CollectAdjustment (local)
- Codeunit 12:1480 → Codeunit 12.InsertVATEntriesFromTemp (local)
- Codeunit 12:1487 → Codeunit 12.InitGLEntry (local)
- Codeunit 12:1490 → Codeunit 12.InsertGLEntry (local)
- Codeunit 12:1537 → Codeunit 12.TotalVATAmountOnJnlLines (local)
- Codeunit 12:1593 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:1596 → Codeunit 12.CalcPmtDiscIfAdjVAT (local)
- Codeunit 12:1634 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:1639 → Codeunit 12.CalcPmtDiscIfAdjVAT (local)
- Codeunit 12:1674 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:1705 → Codeunit 12.InsertSummarizedVAT (local)
- Codeunit 12:1708 → Codeunit 12.CalcPmtDiscVATBases (local)
- Codeunit 12:1715 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:1743 → Codeunit 12.CalcPmtDiscVATAmounts (local)
- Codeunit 12:1757 → Codeunit 12.InsertPmtDiscVATForVATEntry (local)
- Codeunit 12:1763 → Codeunit 12.InsertPmtDiscVATForGLEntry (local)
- Codeunit 12:1773 → Codeunit 12.InsertSummarizedVAT (local)
- Codeunit 12:1798 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:1801 → Codeunit 12.CalcPmtDiscIfAdjVAT (local)
- Codeunit 12:1872 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:1883 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:1889 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:1907 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 12:2006 → Codeunit 12.InitGLEntryVAT (local)
- Codeunit 12:2014 → Codeunit 12.InitGLEntryVAT (local)
- Codeunit 12:2016 → Codeunit 12.InitGLEntryVAT (local)
- Codeunit 12:2021 → Codeunit 12.InitGLEntryVAT (local)
- Codeunit 12:2023 → Codeunit 12.InitGLEntryVAT (local)
- Codeunit 12:2026 → Codeunit 12.InitGLEntryVAT (local)
- Codeunit 12:2038 → Codeunit 12.InitGLEntryVAT (local)
- Codeunit 12:2049 → Codeunit 12.InitGLEntryVAT (local)
- Codeunit 12:2102 → Codeunit 12.ABSMin (local)
- Codeunit 12:2110 → Codeunit 12.GetAppliedAmountFromBuffers (local)
- Codeunit 12:2112 → Codeunit 12.ABSMin (local)
- Codeunit 12:2356 → Codeunit 12.PrepareTempCustLedgEntry (local)
- Codeunit 12:2368 → Codeunit 12.PostApply (local)
- Codeunit 12:2373 → Codeunit 12.UpdateCalcInterest (local)
- Codeunit 12:2374 → Codeunit 12.UpdateCalcInterest2 (local)
- Codeunit 12:2387 → Codeunit 12.IsNotPayment (local)
- Codeunit 12:2390 → Codeunit 12.CustUnrealizedVAT (local)
- Codeunit 12:2427 → Codeunit 12.CalcCurrencyUnrealizedGainLoss (local)
- Codeunit 12:2430 → Codeunit 12.CalcAmtLCYAdjustment (local)
- Codeunit 12:2436 → Codeunit 12.UpdateCalcInterest (local)
- Codeunit 12:2441 → Codeunit 12.IsNotPayment (local)
- Codeunit 12:2472 → Codeunit 12.StartPosting (local)
- Codeunit 12:2474 → Codeunit 12.ContinuePosting (local)
- Codeunit 12:2494 → Codeunit 12.ApplyCustLedgEntry (local)
- Codeunit 12:2499 → Codeunit 12.PostDtldCustLedgEntries (local)
- Codeunit 12:2501 → Codeunit 12.CheckPostUnrealizedVAT (local)
- Codeunit 12:2613 → Codeunit 12.InsertDtldCustLedgEntry (local)
- Codeunit 12:2616 → Codeunit 12.UpdateTotalAmounts (local)
- Codeunit 12:2625 → Codeunit 12.PostDtldCustLedgEntry (local)
- Codeunit 12:2629 → Codeunit 12.CreateGLEntriesForTotalAmounts (local)
- Codeunit 12:2640 → Codeunit 12.GetDtldCustLedgEntryAccNo (local)
- Codeunit 12:2641 → Codeunit 12.PostDtldCVLedgEntry (local)
- Codeunit 12:2654 → Codeunit 12.GetDtldCustLedgEntryAccNo (local)
- Codeunit 12:2655 → Codeunit 12.PostDtldCVLedgEntry (local)
- Codeunit 12:2683 → Codeunit 12.GetCurrency (local)
- Codeunit 12:2684 → Codeunit 12.CheckNonAddCurrCodeOccurred (local)
- Codeunit 12:2738 → Codeunit 12.PostDtldCustVATAdjustment (local)
- Codeunit 12:2783 → Codeunit 12.InsertSummarizedVAT (local)
- Codeunit 12:2830 → Codeunit 12.InitGLEntryVAT (local)
- Codeunit 12:2832 → Codeunit 12.InitGLEntryVATCopy (local)
- Codeunit 12:2835 → Codeunit 12.PostUnrealVATEntry (local)
- Codeunit 12:2839 → Codeunit 12.InsertSummarizedVAT (local)
- Codeunit 12:2874 → Codeunit 12.PrepareTempVendLedgEntry (local)
- Codeunit 12:2886 → Codeunit 12.PostApply (local)
- Codeunit 12:2901 → Codeunit 12.IsNotPayment (local)
- Codeunit 12:2904 → Codeunit 12.VendUnrealizedVAT (local)
- Codeunit 12:2941 → Codeunit 12.CalcCurrencyUnrealizedGainLoss (local)
- Codeunit 12:2944 → Codeunit 12.CalcAmtLCYAdjustment (local)
- Codeunit 12:2952 → Codeunit 12.IsNotPayment (local)
- Codeunit 12:2983 → Codeunit 12.StartPosting (local)
- Codeunit 12:2985 → Codeunit 12.ContinuePosting (local)
- Codeunit 12:3005 → Codeunit 12.ApplyVendLedgEntry (local)
- Codeunit 12:3011 → Codeunit 12.PostDtldVendLedgEntries (local)
- Codeunit 12:3013 → Codeunit 12.CheckPostUnrealizedVAT (local)
- Codeunit 12:3123 → Codeunit 12.InsertDtldVendLedgEntry (local)
- Codeunit 12:3126 → Codeunit 12.UpdateTotalAmounts (local)
- Codeunit 12:3135 → Codeunit 12.PostDtldVendLedgEntry (local)
- Codeunit 12:3139 → Codeunit 12.CreateGLEntriesForTotalAmounts (local)
- Codeunit 12:3150 → Codeunit 12.GetDtldVendLedgEntryAccNo (local)
- Codeunit 12:3151 → Codeunit 12.PostDtldCVLedgEntry (local)
- Codeunit 12:3164 → Codeunit 12.GetDtldVendLedgEntryAccNo (local)
- Codeunit 12:3165 → Codeunit 12.PostDtldCVLedgEntry (local)
- Codeunit 12:3193 → Codeunit 12.GetCurrency (local)
- Codeunit 12:3194 → Codeunit 12.CheckNonAddCurrCodeOccurred (local)
- Codeunit 12:3246 → Codeunit 12.PostDtldVendVATAdjustment (local)
- Codeunit 12:3266 → Codeunit 12.CreateGLEntryGainLoss (local)
- Codeunit 12:3268 → Codeunit 12.CollectAdjustment (local)
- Codeunit 12:3274 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:3276 → Codeunit 12.CollectAdjustment (local)
- Codeunit 12:3283 → Codeunit 12.CreateGLEntryVATCollectAdj (local)
- Codeunit 12:3287 → Codeunit 12.CreateGLEntryVAT (local)
- Codeunit 12:3292 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:3294 → Codeunit 12.CollectAdjustment (local)
- Codeunit 12:3298 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:3300 → Codeunit 12.CollectAdjustment (local)
- Codeunit 12:3330 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:3339 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:3365 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:3372 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:3374 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:3381 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:3383 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:3386 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:3433 → Codeunit 12.InsertSummarizedVAT (local)
- Codeunit 12:3492 → Codeunit 12.InitGLEntryVAT (local)
- Codeunit 12:3494 → Codeunit 12.InitGLEntryVATCopy (local)
- Codeunit 12:3503 → Codeunit 12.InitGLEntryVAT (local)
- Codeunit 12:3505 → Codeunit 12.InitGLEntryVATCopy (local)
- Codeunit 12:3509 → Codeunit 12.PostUnrealVATEntry (local)
- Codeunit 12:3513 → Codeunit 12.InsertSummarizedVAT (local)
- Codeunit 12:3575 → Codeunit 12.GetApplnRoundPrecision (local)
- Codeunit 12:3581 → Codeunit 12.CalcPmtTolerance (local)
- Codeunit 12:3585 → Codeunit 12.CalcPmtDisc (local)
- Codeunit 12:3590 → Codeunit 12.CalcPmtDiscTolerance (local)
- Codeunit 12:3594 → Codeunit 12.CalcCurrencyApplnRounding (local)
- Codeunit 12:3598 → Codeunit 12.FindAmtForAppln (local)
- Codeunit 12:3602 → Codeunit 12.CalcCurrencyUnrealizedGainLoss (local)
- Codeunit 12:3605 → Codeunit 12.CalcCurrencyRealizedGainLoss (local)
- Codeunit 12:3608 → Codeunit 12.CalcCurrencyRealizedGainLoss (local)
- Codeunit 12:3611 → Codeunit 12.CalcApplication (local)
- Codeunit 12:3618 → Codeunit 12.CalcAmtLCYAdjustment (local)
- Codeunit 12:3644 → Codeunit 12.StartPosting (local)
- Codeunit 12:3646 → Codeunit 12.ContinuePosting (local)
- Codeunit 12:3648 → Codeunit 12.ReadGLSetup (local)
- Codeunit 12:3678 → Codeunit 12.IsVATAdjustment (local)
- Codeunit 12:3682 → Codeunit 12.PostUnapply (local)
- Codeunit 12:3690 → Codeunit 12.ProcessTempVATEntry (local)
- Codeunit 12:3701 → Codeunit 12.InsertDtldCustLedgEntryUnapply (local)
- Codeunit 12:3704 → Codeunit 12.SetAddCurrForUnapplication (local)
- Codeunit 12:3707 → Codeunit 12.IsVATExcluded (local)
- Codeunit 12:3737 → Codeunit 12.CalcVATAmountFromVATEntry (local)
- Codeunit 12:3739 → Codeunit 12.UpdateTotalAmounts (local)
- Codeunit 12:3747 → Codeunit 12.CollectAdjustment (local)
- Codeunit 12:3750 → Codeunit 12.PostDtldCustLedgEntryUnapply (local)
- Codeunit 12:3757 → Codeunit 12.UpdateCustLedgEntry (local)
- Codeunit 12:3760 → Codeunit 12.CreateGLEntriesForTotalAmountsUnapply (local)
- Codeunit 12:3764 → Codeunit 12.CheckPostUnrealizedVAT (local)
- Codeunit 12:3791 → Codeunit 12.StartPosting (local)
- Codeunit 12:3793 → Codeunit 12.ContinuePosting (local)
- Codeunit 12:3795 → Codeunit 12.ReadGLSetup (local)
- Codeunit 12:3825 → Codeunit 12.IsVATAdjustment (local)
- Codeunit 12:3829 → Codeunit 12.PostUnapply (local)
- Codeunit 12:3837 → Codeunit 12.ProcessTempVATEntry (local)
- Codeunit 12:3847 → Codeunit 12.InsertDtldVendLedgEntryUnapply (local)
- Codeunit 12:3850 → Codeunit 12.SetAddCurrForUnapplication (local)
- Codeunit 12:3853 → Codeunit 12.IsVATExcluded (local)
- Codeunit 12:3883 → Codeunit 12.CalcVATAmountFromVATEntry (local)
- Codeunit 12:3885 → Codeunit 12.UpdateTotalAmounts (local)
- Codeunit 12:3893 → Codeunit 12.CollectAdjustment (local)
- Codeunit 12:3896 → Codeunit 12.PostDtldVendLedgEntryUnapply (local)
- Codeunit 12:3903 → Codeunit 12.UpdateVendLedgEntry (local)
- Codeunit 12:3906 → Codeunit 12.CreateGLEntriesForTotalAmountsUnapply (local)
- Codeunit 12:3910 → Codeunit 12.CheckPostUnrealizedVAT (local)
- Codeunit 12:3934 → Codeunit 12.CalcAddCurrForUnapplication (local)
- Codeunit 12:3935 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:3937 → Codeunit 12.CreateGLEntryFromVATEntry (local)
- Codeunit 12:3956 → Codeunit 12.CalcAddCurrForUnapplication (local)
- Codeunit 12:3957 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:3958 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:3977 → Codeunit 12.IsNotPayment (local)
- Codeunit 12:3983 → Codeunit 12.InsertTempVATEntry (local)
- Codeunit 12:3990 → Codeunit 12.PostUnrealVATByUnapply (local)
- Codeunit 12:3993 → Codeunit 12.PostUnrealVATByUnapply (local)
- Codeunit 12:3994 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:3996 → Codeunit 12.CalcAddCurrForUnapplication (local)
- Codeunit 12:3997 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:3999 → Codeunit 12.CalcAddCurrForUnapplication (local)
- Codeunit 12:4003 → Codeunit 12.PostUnrealVATByUnapply (local)
- Codeunit 12:4014 → Codeunit 12.IsNotPayment (local)
- Codeunit 12:4025 → Codeunit 12.PostPmtDiscountVATByUnapply (local)
- Codeunit 12:4276 → Codeunit 12.UpdateCalcInterest2 (local)
- Codeunit 12:4283 → Codeunit 12.UpdateCalcInterest2 (local)
- Codeunit 12:4303 → Codeunit 12.ExchangeAmtLCYToFCY2 (local)
- Codeunit 12:4321 → Codeunit 12.CheckNonAddCurrCodeOccurred (local)
- Codeunit 12:4348 → Codeunit 12.InsertGLEntry (local)
- Codeunit 12:4350 → Codeunit 12.CheckGLAccDimError (local)
- Codeunit 12:4361 → Codeunit 12.ExchangeAmtLCYToFCY2 (local)
- Codeunit 12:4676 → Codeunit 12.GetAdjAmountOffset (local)
- Codeunit 12:4683 → Codeunit 12.PostDtldAdjustment (local)
- Codeunit 12:4686 → Codeunit 12.GetAdjAmountOffset (local)
- Codeunit 12:4688 → Codeunit 12.InitGLEntry (local)
- Codeunit 12:4697 → Codeunit 12.CreateGLEntryBalAcc (local)
- Codeunit 12:4700 → Codeunit 12.InitGLEntry (local)
- Codeunit 12:4808 → Codeunit 12.CreateGLEntry (local)
- Codeunit 12:4827 → Codeunit 12.CreateGLEntryForTotalAmounts (local)
- Codeunit 12:4834 → Codeunit 12.CreateGLEntryForTotalAmounts (local)
- Codeunit 12:4841 → Codeunit 12.HandleDtldAdjustment (local)
- Codeunit 12:4844 → Codeunit 12.UpdateGLEntryNo (local)
- Codeunit 12:4845 → Codeunit 12.InsertGLEntry (local)
- Codeunit 12:4860 → Codeunit 12.CalcAddCurrForUnapplication (local)
- Codeunit 12:4871 → Codeunit 12.ABSMax (local)
- Codeunit 12:4872 → Codeunit 12.ABSMin (local)
- Codeunit 12:4885 → Codeunit 12.CalcLCYToAddCurr (local)
- Codeunit 22:136 → Codeunit 22.SetupSplitJnlLine (local)
- Codeunit 22:138 → Codeunit 22.IsNotInternalWhseMovement (local)
- Codeunit 22:140 → Codeunit 22.SplitJnlLine (local)
- Codeunit 22:144 → Codeunit 22.CorrectOutputValuationDate (local)
- Codeunit 22:172 → Codeunit 22.InsertOwnership (local)
- Codeunit 22:174 → Codeunit 22.InsertOwnership (local)
- Codeunit 22:183 → Codeunit 22.InsertOwnership (local)
- Codeunit 22:185 → Codeunit 22.InsertOwnership (local)
- Codeunit 22:190 → Codeunit 22.InsertOwnership (local)
- Codeunit 22:192 → Codeunit 22.InsertOwnership (local)
- Codeunit 22:335 → Codeunit 22.ReservationExists (local)
- Codeunit 22:349 → Codeunit 22.CheckItemTrackingOfComp (local)
- Codeunit 22:362 → Codeunit 22.CheckItemTrackingOfComp (local)
- Codeunit 22:394 → Codeunit 22.InsertConsumpEntry (local)
- Codeunit 22:396 → Codeunit 22.InsertConsumpEntry (local)
- Codeunit 22:413 → Codeunit 22.InsertConsumpEntry (local)
- Codeunit 22:437 → Codeunit 22.InsertCapLedgEntry (local)
- Codeunit 22:482 → Codeunit 22.ApplyCapNeed (local)
- Codeunit 22:493 → Codeunit 22.NextOperationExist (local)
- Codeunit 22:499 → Codeunit 22.InsertCapLedgEntry (local)
- Codeunit 22:501 → Codeunit 22.InsertCapLedgEntry (local)
- Codeunit 22:503 → Codeunit 22.FlushOperation (local)
- Codeunit 22:506 → Codeunit 22.CalcDirAndIndirCostAmts (local)
- Codeunit 22:508 → Codeunit 22.InsertCapValueEntry (local)
- Codeunit 22:509 → Codeunit 22.InsertCapValueEntry (local)
- Codeunit 22:536 → Codeunit 22.GetLocation (local)
- Codeunit 22:550 → Codeunit 22.UpdateProdOrderLine (local)
- Codeunit 22:552 → Codeunit 7301 (typed_variable)
- Codeunit 22:587 → Codeunit 22.TransReserveFromJobPlanningLine (local)
- Codeunit 22:615 → Codeunit 22.CorrectOutputValuationDate (local)
- Codeunit 22:616 → Codeunit 22.InitValueEntry (local)
- Codeunit 22:622 → Codeunit 22.UpdateUnitCost (local)
- Codeunit 22:643 → Codeunit 22.GetLocation (local)
- Codeunit 22:654 → Codeunit 7301 (typed_variable)
- Codeunit 22:828 → Codeunit 22.InsertItemReg (local)
- Codeunit 22:855 → Codeunit 22.GetSourceNo (local)
- Codeunit 22:862 → Codeunit 22.CalcCostPerUnit (local)
- Codeunit 22:864 → Codeunit 22.CalcCostPerUnit (local)
- Codeunit 22:877 → Codeunit 22.GetSourceNo (local)
- Codeunit 22:908 → Codeunit 22.UpdateAdjmtProp (local)
- Codeunit 22:910 → Codeunit 22.InsertItemReg (local)
- Codeunit 22:911 → Codeunit 22.InsertPostValueEntryToGL (local)
- Codeunit 22:937 → Codeunit 22.InitItemLedgEntry (local)
- Codeunit 22:938 → Codeunit 22.InitValueEntry (local)
- Codeunit 22:956 → Codeunit 22.ApplyItemLedgEntry (local)
- Codeunit 22:957 → Codeunit 22.CheckApplFromInProduction (local)
- Codeunit 22:958 → Codeunit 22.AutoTrack (local)
- Codeunit 22:961 → Codeunit 22.InsertTransferEntry (local)
- Codeunit 22:964 → Codeunit 22.InsertAsmItemEntryRelation (local)
- Codeunit 22:967 → Codeunit 22.InsertItemLedgEntry (local)
- Codeunit 22:969 → Codeunit 22.InsertApplEntry (local)
- Codeunit 22:988 → Codeunit 22.ValuateAppliedAvgEntry (local)
- Codeunit 22:992 → Codeunit 22.ValuateAppliedAvgEntry (local)
- Codeunit 22:996 → Codeunit 22.InsertValueEntry (local)
- Codeunit 22:1008 → Codeunit 22.InsertOHValueEntry (local)
- Codeunit 22:1013 → Codeunit 22.InsertVarValueEntry (local)
- Codeunit 22:1019 → Codeunit 22.IsBalanceExpectedCostFromRev (local)
- Codeunit 22:1020 → Codeunit 22.InsertBalanceExpCostRevEntry (local)
- Codeunit 22:1026 → Codeunit 22.InsertOHValueEntry (local)
- Codeunit 22:1034 → Codeunit 22.InsertVarValueEntry (local)
- Codeunit 22:1039 → Codeunit 22.UpdateItemApplnEntry (local)
- Codeunit 22:1089 → Codeunit 22.PostFlushedConsump (local)
- Codeunit 22:1169 → Codeunit 22.SetupSplitJnlLine (local)
- Codeunit 22:1170 → Codeunit 22.SplitJnlLine (local)
- Codeunit 22:1303 → Codeunit 22.ZeroApplication (local)
- Codeunit 22:1304 → Codeunit 22.InsertApplEntry (local)
- Codeunit 22:1312 → Codeunit 22.UpdateValuedByAverageCost (local)
- Codeunit 22:1315 → Codeunit 22.TouchEntry (local)
- Codeunit 22:1317 → Codeunit 22.TouchEntry (local)
- Codeunit 22:1320 → Codeunit 22.GetMaxAppliedValuationdate (local)
- Codeunit 22:1324 → Codeunit 22.Max (local)
- Codeunit 22:1326 → Codeunit 22.SetValuationDateAllValueEntrie (local)
- Codeunit 22:1328 → Codeunit 22.UpdateLinkedValuationUnapply (local)
- Codeunit 22:1371 → Codeunit 22.CostApply (local)
- Codeunit 22:1373 → Codeunit 22.CreateItemJNLLinefromEntry (local)
- Codeunit 22:1380 → Codeunit 22.ApplyItemLedgEntry (local)
- Codeunit 22:1381 → Codeunit 22.TouchItemEntryCost (local)
- Codeunit 22:1383 → Codeunit 22.EnsureValueEntryLoaded (local)
- Codeunit 22:1384 → Codeunit 22.GetValuationDate (local)
- Codeunit 22:1385 → Codeunit 22.UpdateLinkedValuationDate (local)
- Codeunit 22:1391 → Codeunit 22.UpdateValuedByAverageCost (local)
- Codeunit 22:1394 → Codeunit 22.CreateItemJNLLinefromEntry (local)
- Codeunit 22:1397 → Codeunit 22.ApplyItemLedgEntry (local)
- Codeunit 22:1398 → Codeunit 22.TouchItemEntryCost (local)
- Codeunit 22:1400 → Codeunit 22.EnsureValueEntryLoaded (local)
- Codeunit 22:1401 → Codeunit 22.GetValuationDate (local)
- Codeunit 22:1402 → Codeunit 22.UpdateLinkedValuationDate (local)
- Codeunit 22:1420 → Codeunit 22.CreateItemJNLLinefromEntry (local)
- Codeunit 22:1421 → Codeunit 22.InsertApplEntry (local)
- Codeunit 22:1425 → Codeunit 22.UpdateOutboundItemLedgEntry (local)
- Codeunit 22:1427 → Codeunit 22.EnsureValueEntryLoaded (local)
- Codeunit 22:1429 → Codeunit 22.GetAppliedFromValues (local)
- Codeunit 22:1430 → Codeunit 22.SetValuationDateAllValueEntrie (local)
- Codeunit 22:1431 → Codeunit 22.UpdateLinkedValuationDate (local)
- Codeunit 22:1432 → Codeunit 22.TouchItemEntryCost (local)
- Codeunit 22:1560 → Codeunit 22.MoveApplication (local)
- Codeunit 22:1568 → Codeunit 22.CheckApplication (local)
- Codeunit 22:1571 → Codeunit 22.ReservationPreventsApplication (local)
- Codeunit 22:1576 → Codeunit 22.AllowProdApplication (local)
- Codeunit 22:1647 → Codeunit 22.AllowProdApplication (local)
- Codeunit 22:1685 → Codeunit 22.InsertApplEntry (local)
- Codeunit 22:1689 → Codeunit 22.InsertApplEntry (local)
- Codeunit 22:1705 → Codeunit 22.InsertApplEntry (local)
- Codeunit 22:1714 → Codeunit 22.AutoTrack (local)
- Codeunit 22:1716 → Codeunit 22.EnsureValueEntryLoaded (local)
- Codeunit 22:1717 → Codeunit 22.GetValuationDate (local)
- Codeunit 22:1728 → Codeunit 22.InsertTransferEntry (local)
- Codeunit 22:1764 → Codeunit 22.InitItemLedgEntry (local)
- Codeunit 22:1776 → Codeunit 22.InsertCountryCode (local)
- Codeunit 22:1789 → Codeunit 22.InitTransValueEntry (local)
- Codeunit 22:1792 → Codeunit 22.InsertApplEntry (local)
- Codeunit 22:1797 → Codeunit 22.InsertApplEntry (local)
- Codeunit 22:1807 → Codeunit 22.ApplyItemLedgEntry (local)
- Codeunit 22:1808 → Codeunit 22.AutoTrack (local)
- Codeunit 22:1810 → Codeunit 22.InsertItemLedgEntry (local)
- Codeunit 22:1811 → Codeunit 22.InsertValueEntry (local)
- Codeunit 22:1813 → Codeunit 22.UpdateUnitCost (local)
- Codeunit 22:1895 → Codeunit 22.CopyCommentLines (local)
- Codeunit 22:1984 → Codeunit 22.InsertItemReg (local)
- Codeunit 22:2097 → Codeunit 22.InsertItemReg (local)
- Codeunit 22:2111 → Codeunit 22.SetValueEntry (local)
- Codeunit 22:2115 → Codeunit 22.SetValueEntry (local)
- Codeunit 22:2178 → Codeunit 22.GetOutputComplInvcdDate (local)
- Codeunit 22:2269 → Codeunit 22.GetLastDirectCostValEntry (local)
- Codeunit 22:2285 → Codeunit 22.GetAppliedFromValues (local)
- Codeunit 22:2296 → Codeunit 22.GetSourceNo (local)
- Codeunit 22:2364 → Codeunit 22.RetrieveCostPerUnitACY (local)
- Codeunit 22:2374 → Codeunit 22.CalcPosShares (local)
- Codeunit 22:2383 → Codeunit 22.CalcCostPerUnit (local)
- Codeunit 22:2387 → Codeunit 22.CalcCostPerUnit (local)
- Codeunit 22:2391 → Codeunit 22.CalcOutboundCostAmt (local)
- Codeunit 22:2401 → Codeunit 22.CalcPurchCorrShares (local)
- Codeunit 22:2497 → Codeunit 22.RoundAmtValueEntry (local)
- Codeunit 22:2530 → Codeunit 22.GetLastDirectCostValEntry (local)
- Codeunit 22:2532 → Codeunit 22.MoveValEntryDimToValEntryDim (local)
- Codeunit 22:2539 → Codeunit 22.RoundAmtValueEntry (local)
- Codeunit 22:2550 → Codeunit 22.IsFirstValueEntry (local)
- Codeunit 22:2556 → Codeunit 22.CalcCostPerUnit (local)
- Codeunit 22:2558 → Codeunit 22.CalcCostPerUnit (local)
- Codeunit 22:2567 → Codeunit 22.CalcCostPerUnit (local)
- Codeunit 22:2571 → Codeunit 22.CalcCostPerUnit (local)
- Codeunit 22:2575 → Codeunit 22.CalcCostPerUnit (local)
- Codeunit 22:2577 → Codeunit 22.UpdateItemLedgEntry (local)
- Codeunit 22:2593 → Codeunit 22.CalcExpectedCost (local)
- Codeunit 22:2606 → Codeunit 22.PostInventoryToGL (local)
- Codeunit 22:2612 → Codeunit 22.UpdateAdjmtProp (local)
- Codeunit 22:2614 → Codeunit 22.InsertItemReg (local)
- Codeunit 22:2615 → Codeunit 22.InsertPostValueEntryToGL (local)
- Codeunit 22:2653 → Codeunit 22.InsertValueEntry (local)
- Codeunit 22:2693 → Codeunit 22.CalcCostPerUnit (local)
- Codeunit 22:2695 → Codeunit 22.CalcCostPerUnit (local)
- Codeunit 22:2697 → Codeunit 22.InsertValueEntry (local)
- Codeunit 22:2709 → Codeunit 22.UpdateAvgCostAdjmtEntryPoint (local)
- Codeunit 22:2726 → Codeunit 22.VerifyInvoicedQty (local)
- Codeunit 22:2744 → Codeunit 22.UpdateOutboundItemLedgEntry (local)
- Codeunit 22:2771 → Codeunit 22.UpdateValuationDate (local)
- Codeunit 22:2801 → Codeunit 22.InitValueEntry (local)
- Codeunit 22:2807 → Codeunit 22.ValuateAppliedAvgEntry (local)
- Codeunit 22:2816 → Codeunit 22.CalcAdjustedCost (local)
- Codeunit 22:2848 → Codeunit 22.GetLastDirectCostValEntry (local)
- Codeunit 22:2952 → Codeunit 22.SetValuationDateAllValueEntrie (local)
- Codeunit 22:2958 → Codeunit 22.SetValuationDateAllValueEntrie (local)
- Codeunit 22:2965 → Codeunit 22.UpdateAvgCostAdjmtEntryPoint (local)
- Codeunit 22:2967 → Codeunit 22.UpdateLinkedValuationDate (local)
- Codeunit 22:2989 → Codeunit 22.GetLastDirectCostValEntry (local)
- Codeunit 22:2991 → Codeunit 22.UpdateValuationDate (local)
- Codeunit 22:3017 → Codeunit 22.GetLastDirectCostValEntry (local)
- Codeunit 22:3019 → Codeunit 22.UpdateValuationDate (local)
- Codeunit 22:3024 → Codeunit 22.GetMaxAppliedValuationdate (local)
- Codeunit 22:3026 → Codeunit 22.UpdateValuationDate (local)
- Codeunit 22:3319 → Codeunit 22.CalcExpCostToBalance (local)
- Codeunit 22:3321 → Codeunit 22.CalcExpCostToBalance (local)
- Codeunit 22:3324 → Codeunit 22.CalcExpCostToBalance (local)
- Codeunit 22:3326 → Codeunit 22.CalcExpCostToBalance (local)
- Codeunit 22:3461 → Codeunit 22.CheckExpirationDate (local)
- Codeunit 22:3462 → Codeunit 22.CheckItemTrackingInfo (local)
- Codeunit 22:3469 → Codeunit 22.SetupTempSplitItemJnlLine (local)
- Codeunit 22:3521 → Codeunit 22.InsertTempTrkgSpecification (local)
- Codeunit 22:3738 → Codeunit 22.InitCorrItemLedgEntry (local)
- Codeunit 22:3739 → Codeunit 22.InsertItemReg (local)
- Codeunit 22:3756 → Codeunit 22.InsertCorrValueEntry (local)
- Codeunit 22:3759 → Codeunit 22.InsertCorrValueEntry (local)
- Codeunit 22:3762 → Codeunit 22.InsertCorrValueEntry (local)
- Codeunit 22:3766 → Codeunit 22.InsertCorrValueEntry (local)
- Codeunit 22:3770 → Codeunit 22.UpdateOldItemLedgEntry (local)
- Codeunit 22:3771 → Codeunit 22.UpdateItemApplnEntry (local)
- Codeunit 22:3778 → Codeunit 22.ApplyItemLedgEntry (local)
- Codeunit 22:3779 → Codeunit 22.AutoTrack (local)
- Codeunit 22:3783 → Codeunit 22.UpdateAdjmtProp (local)
- Codeunit 22:3786 → Codeunit 22.UpdateOrigAppliedFromEntry (local)
- Codeunit 22:3787 → Codeunit 22.InsertApplEntry (local)
- Codeunit 22:3885 → Codeunit 22.PostInventoryToGL (local)
- Codeunit 22:3891 → Codeunit 22.UpdateAdjmtProp (local)
- Codeunit 22:3893 → Codeunit 22.InsertItemReg (local)
- Codeunit 22:3894 → Codeunit 22.InsertPostValueEntryToGL (local)
- Codeunit 22:4042 → Codeunit 22.SetAdjmtProp (local)
- Codeunit 22:4048 → Codeunit 22.SetItemAdjmtProp (local)
- Codeunit 22:4049 → Codeunit 22.SetOrderAdjmtProp (local)
- Codeunit 22:4075 → Codeunit 22.AllowAdjmtOnPosting (local)
- Codeunit 22:4077 → Codeunit 22.AllowAdjmtOnPosting (local)
- Codeunit 22:4112 → Codeunit 22.AllowAdjmtOnPosting (local)
- Codeunit 22:4176 → Codeunit 22.CalcRevExpCostToBalance (local)
- Codeunit 22:4189 → Codeunit 22.CalcCostPerUnit (local)
- Codeunit 22:4190 → Codeunit 22.CalcCostPerUnit (local)
- Codeunit 22:4203 → Codeunit 22.InsertValueEntry (local)
- Codeunit 22:4261 → Codeunit 22.IsPostToGL (local)
- Codeunit 22:4301 → Codeunit 22.UnApply (local)
- Codeunit 22:4338 → Codeunit 22.AllowProdApplication (local)
- Codeunit 22:4375 → Codeunit 22.ReApply (local)
- Codeunit 22:4434 → Codeunit 22.SetAdjmtProp (local)
- Codeunit 22:4439 → Codeunit 22.EnsureValueEntryLoaded (local)
- Codeunit 22:4477 → Codeunit 22.GetMaxValuationDate (local)
- Codeunit 22:4478 → Codeunit 22.Max (local)
- Codeunit 22:4601 → Codeunit 22.ItemUsedInConsumptionAndOutput (local)
- Codeunit 22:4604 → Codeunit 22.MaxConsumptionValuationDate (local)
- Codeunit 22:4616 → Codeunit 22.UpdateOutputEntryAndChain (local)
- Codeunit 22:4631 → Codeunit 22.UpdateLinkedValuationDate (local)
- Codeunit 22:4656 → Codeunit 22.InsertCapLedgEntry (local)
- Codeunit 22:4657 → Codeunit 22.CalcDirAndIndirCostAmts (local)
- Codeunit 22:4659 → Codeunit 22.InsertCapValueEntry (local)
- Codeunit 22:4660 → Codeunit 22.InsertCapValueEntry (local)
- Codeunit 22:4851 → Codeunit 22.GetLocation (local)
- Codeunit 22:4880 → Codeunit 22.CheckRemainingQty (local)
- Codeunit 22:4893 → Codeunit 22.CheckRemainingQty (local)
- Codeunit 70:150 → Codeunit 70.VendInvDiscRecExists (local)
- Codeunit 70:188 → Codeunit 70.CalculateInvoiceDiscount (local)

## Source-order evidence links
- Adjacent source observations (not CFG or runtime reachability): 3156

## Source traversal limitations
- Traversal truncated: false
- Unresolved targets: 0
- Discovered procedures in loaded objects: 455
- Visited procedures: 455
- Pending nodes at cap: 0
- Source statements line-verified: 3518
- Invalid source evidence: 0
- Variable-typed and event-based dispatch may not resolve statically.

## Coverage metrics
- Source nodes visited: 462
- Source call edges: 3879
- Source statements: 3518
- Unresolved source nodes: 0
- Discovered procedures: 455
- Visited procedures: 455
- Pending at cap: 0
- Source lines verified: 3518

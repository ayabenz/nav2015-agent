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
- codeunit/Codeunit90.txt:419 [data_or_transaction] `PurchLine.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit90.txt:420 [data_or_transaction] `PurchLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit90.txt:433 [branch] `IF (Status = Status::Open) OR (Status = Status::"Pending Prepayment") THEN BEGIN`
- codeunit/Codeunit90.txt:438 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Release Purchase Document",PurchHeader);`
- codeunit/Codeunit90.txt:439 [data_or_transaction] `TESTFIELD(Status,Status::Released);`
- codeunit/Codeunit90.txt:440 [state_assignment] `Status := PrevStatus;`
- codeunit/Codeunit90.txt:446 [state_assignment] `Status := Status::Released;`
- codeunit/Codeunit90.txt:449 [branch] `IF Receive OR Ship THEN`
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

### Codeunit 12 / object scope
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
- codeunit/Codeunit12.txt:183 [branch] `CASE "Account Type" OF`
- codeunit/Codeunit12.txt:204 [branch] `IF "Currency Code" = '' THEN BEGIN`
- codeunit/Codeunit12.txt:209 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:211 [data_or_transaction] `Currency.TESTFIELD("Amount Rounding Precision");`
- codeunit/Codeunit12.txt:212 [branch] `IF NOT "System-Created Entry" THEN BEGIN`
- codeunit/Codeunit12.txt:219 [branch] `IF "Additional-Currency Posting" = "Additional-Currency Posting"::None THEN BEGIN`
- codeunit/Codeunit12.txt:220 [branch] `IF Amount <> ROUND(Amount,Currency."Amount Rounding Precision") THEN`
- codeunit/Codeunit12.txt:224 [branch] `IF "Amount (LCY)" <> ROUND("Amount (LCY)") THEN`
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
- codeunit/Codeunit12.txt:391 [branch] `CASE "VAT Calculation Type" OF`
- codeunit/Codeunit12.txt:396 [branch] `IF "VAT Posting" = "VAT Posting"::"Automatic VAT Entry" THEN`
- codeunit/Codeunit12.txt:398 [branch] `IF "Gen. Posting Type" = "Gen. Posting Type"::Settlement THEN`
- codeunit/Codeunit12.txt:418 [branch] `CASE "VAT Posting" OF`
- codeunit/Codeunit12.txt:440 [branch] `ELSE BEGIN`
- codeunit/Codeunit12.txt:449 [branch] `WHILE SalesTaxCalculate.GetSalesTaxLine(TaxDetail2,VATAmount,VATBase) DO BEGIN`
- codeunit/Codeunit12.txt:451 [branch] `IF TaxDetailFound THEN`
- codeunit/Codeunit12.txt:472 [branch] `IF TaxDetailFound THEN`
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
- codeunit/Codeunit12.txt:705 [branch] `IF SummarizeGLEntries THEN`
- codeunit/Codeunit12.txt:706 [branch] `IF TempGLEntryVAT.FINDSET THEN`
- codeunit/Codeunit12.txt:707 [branch] `REPEAT`
- codeunit/Codeunit12.txt:717 [branch] `UNTIL (TempGLEntryVAT.NEXT = 0) OR InsertedTempVAT;`
- codeunit/Codeunit12.txt:718 [branch] `IF NOT InsertedTempVAT OR NOT SummarizeGLEntries THEN BEGIN`
- codeunit/Codeunit12.txt:729 [branch] `IF TempGLEntryVAT.FINDSET THEN BEGIN`
- codeunit/Codeunit12.txt:730 [branch] `REPEAT`
- codeunit/Codeunit12.txt:732 [branch] `UNTIL TempGLEntryVAT.NEXT = 0;`
- codeunit/Codeunit12.txt:751 [branch] `IF NOT "System-Created Entry" THEN`
- codeunit/Codeunit12.txt:752 [branch] `IF "Posting Date" = NORMALDATE("Posting Date") THEN`
- codeunit/Codeunit12.txt:753 [data_or_transaction] `GLAcc.TESTFIELD("Direct Posting",TRUE);`
- codeunit/Codeunit12.txt:754 [branch] `IF GLAcc."Omit Default Descr. in Jnl." THEN`
- codeunit/Codeunit12.txt:755 [branch] `IF DELCHR(Description,'=',' ') = '' THEN`
- codeunit/Codeunit12.txt:756 [data_or_transaction] `ERROR(`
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
- codeunit/Codeunit12.txt:1132 [branch] `IF "Account No." <> ICPartner.Code THEN`
- codeunit/Codeunit12.txt:1134 [branch] `IF ("Document Type" = "Document Type"::"Credit Memo") XOR (Amount > 0) THEN BEGIN`
- codeunit/Codeunit12.txt:1135 [data_or_transaction] `ICPartner.TESTFIELD("Receivables Account");`
- codeunit/Codeunit12.txt:1137 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:1138 [data_or_transaction] `ICPartner.TESTFIELD("Payables Account");`
- codeunit/Codeunit12.txt:1152 [branch] `IF JobLine THEN BEGIN`
- codeunit/Codeunit12.txt:1165 [branch] `IF GlobalGLEntry.FINDLAST THEN BEGIN`
- codeunit/Codeunit12.txt:1168 [branch] `END ELSE BEGIN`
- codeunit/Codeunit12.txt:1178 [data_or_transaction] `AccountingPeriod.SETRANGE(Closed,FALSE);`
- codeunit/Codeunit12.txt:1184 [branch] `IF NOT GenJnlTemplate.GET("Journal Template Name") THEN`
- codeunit/Codeunit12.txt:1188 [branch] `IF VATEntry.FINDLAST THEN`
- codeunit/Codeunit12.txt:1190 [branch] `ELSE`
- codeunit/Codeunit12.txt:1196 [branch] `IF GLReg.FINDLAST THEN`
- codeunit/Codeunit12.txt:1198 [branch] `ELSE`

### Codeunit 22 / object scope
Source: codeunit/Codeunit22.txt
- codeunit/Codeunit22.txt:137 [branch] `IF NOT PostItemJnlLine THEN`
- codeunit/Codeunit22.txt:140 [branch] `WHILE SplitJnlLine(ItemJnlLine,PostItemJnlLine) DO`
- codeunit/Codeunit22.txt:141 [branch] `IF PostItemJnlLine THEN`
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
- codeunit/Codeunit22.txt:631 [state_assignment] `Quantity := QtyBase;`
- codeunit/Codeunit22.txt:636 [branch] `IF ModifyProdOrderComp THEN BEGIN`
- codeunit/Codeunit22.txt:637 [branch] `IF NOT CalledFromInvtPutawayPick THEN`
- codeunit/Codeunit22.txt:642 [branch] `IF "Value Entry Type" <> "Value Entry Type"::Revaluation THEN BEGIN`
- codeunit/Codeunit22.txt:644 [branch] `IF Location."Bin Mandatory" AND (NOT CalledFromInvtPutawayPick) THEN BEGIN`
- codeunit/Codeunit22.txt:653 [branch] `IF PostWhseJnlLine THEN`
- codeunit/Codeunit22.txt:662 [branch] `IF "Unit Cost Calculation" = "Unit Cost Calculation"::Time THEN BEGIN`
- codeunit/Codeunit22.txt:663 [branch] `IF MfgSetup."Cost Incl. Setup" THEN`
- codeunit/Codeunit22.txt:665 [branch] `ELSE`
- codeunit/Codeunit22.txt:667 [branch] `END ELSE`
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
- codeunit/Codeunit22.txt:739 [branch] `IF ItemJnlLine."Output Quantity (Base)" > "Remaining Qty. (Base)" THEN`
- codeunit/Codeunit22.txt:743 [branch] `IF "Finished Qty. (Base)" < 0 THEN`
- codeunit/Codeunit22.txt:746 [branch] `IF "Remaining Qty. (Base)" < 0 THEN`
- codeunit/Codeunit22.txt:751 [branch] `IF ReTrack THEN BEGIN`
- codeunit/Codeunit22.txt:762 [branch] `IF CapLedgEntryNo = 0 THEN BEGIN`
- codeunit/Codeunit22.txt:764 [branch] `IF CapLedgEntry.FINDLAST THEN`
- codeunit/Codeunit22.txt:781 [state_assignment] `CapLedgEntry.Quantity := Qty;`
- codeunit/Codeunit22.txt:789 [branch] `IF "Unit Cost Calculation" = "Unit Cost Calculation"::Time THEN BEGIN`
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
- codeunit/Codeunit22.txt:984 [branch] `IF (Quantity = 0) AND ("Invoiced Quantity" <> 0) THEN BEGIN`
- codeunit/Codeunit22.txt:989 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:990 [branch] `IF (GlobalValueEntry."Valued Quantity" < 0) AND ("Entry Type" <> "Entry Type"::Transfer) THEN`
- codeunit/Codeunit22.txt:991 [branch] `IF Item."Costing Method" = Item."Costing Method"::Average THEN`
- codeunit/Codeunit22.txt:1001 [branch] `IF ("Value Entry Type" <> "Value Entry Type"::Rounding) AND (NOT Adjustment) THEN BEGIN`
- codeunit/Codeunit22.txt:1002 [branch] `IF GlobalItemLedgEntry.Positive THEN`
- codeunit/Codeunit22.txt:1018 [branch] `END ELSE BEGIN`
- codeunit/Codeunit22.txt:1019 [branch] `IF IsBalanceExpectedCostFromRev(ItemJnlLine) THEN`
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

## Cross-object and local dispatch edges
- Codeunit 90:186 → Codeunit 90.CreatePrepmtLines (local)
- Codeunit 90:263 → Codeunit 90.CopyAndCheckItemCharge (local)
- Codeunit 90:281 → Codeunit 90.CheckTrackingSpecification (local)
- Codeunit 90:283 → Codeunit 90.CheckWarehouse (local)
- Codeunit 90:298 → Codeunit 90.CheckTrackingSpecification (local)
- Codeunit 90:300 → Codeunit 90.CheckWarehouse (local)
- Codeunit 90:339 → Codeunit 90.InitProgressWindow (local)
- Codeunit 90:397 → "Release Sales Document" (symbolic_unresolved)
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
- Codeunit 12:29 → Codeunit 12.RunWithCheck (local)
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
- Codeunit 22:28 → Codeunit 22.RunWithCheck (local)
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
- Codeunit 22:587 → Codeunit 22.TransReserveFromJobPlanningLine (local)
- Codeunit 22:615 → Codeunit 22.CorrectOutputValuationDate (local)
- Codeunit 22:616 → Codeunit 22.InitValueEntry (local)
- Codeunit 22:622 → Codeunit 22.UpdateUnitCost (local)
- Codeunit 22:643 → Codeunit 22.GetLocation (local)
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
- Codeunit 22:587 → Codeunit 22.TransReserveFromJobPlanningLine (local)
- Codeunit 22:615 → Codeunit 22.CorrectOutputValuationDate (local)
- Codeunit 22:616 → Codeunit 22.InitValueEntry (local)
- Codeunit 22:622 → Codeunit 22.UpdateUnitCost (local)
- Codeunit 22:643 → Codeunit 22.GetLocation (local)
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

## Source traversal limitations
- Traversal truncated: false
- Unresolved targets: 0
- Discovered procedures in loaded objects: 407
- Visited procedures: 407
- Pending nodes at cap: 0
- Source statements line-verified: 3802
- Invalid source evidence: 0
- Variable-typed and event-based dispatch may not resolve statically.

## Coverage metrics
- Source nodes visited: 411
- Source call edges: 881
- Source statements: 3802
- Unresolved source nodes: 0
- Discovered procedures: 407
- Visited procedures: 407
- Pending at cap: 0
- Source lines verified: 3802

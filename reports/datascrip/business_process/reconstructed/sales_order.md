# Sales Order

Status: PARTIAL SOURCE-LEVEL RECONSTRUCTION; full control-flow coverage and runtime verification pending.

## Provenance
Source commit: 5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d
Source ZIP SHA256: d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86
Global fingerprint: 9fe850b617324e1c45a9a997f1acaff553c0acfee077e0494468344452582607
Candidate fingerprint: dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f

## Candidate evidence

### Page 42
Candidate: candidates/Page_42.md
Source object: page/Page42.txt
Candidate SHA256: 76827ceae5ffeca904190b8665d3b42ef3f9029c59499937d878ac377e41d117
Trace excerpts (not yet source-line verified):
- > transaction commit, or actual business outcome.
- - Maximum call depth: `5`
- - CALL edges: `325`
- - Procedures with condition analysis: `240`
- | Call edges | 325 |
- | Unresolved call targets | 0 |
- | Source effect commit | 12 |
- | Source effect error | 87 |
- ## 3. Procedure call paths
- - Call path: Page 42.ActionPostInvoiceClick
- - Condition analysis: analyzed
- **Source-level effects by branch**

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

### Codeunit 82
Candidate: candidates/Codeunit_82.md
Source object: codeunit/Codeunit82.txt
Candidate SHA256: 1e13c603b58ef2849fad8cee88e4623513240b099b679afe09114e599e767119
Trace excerpts (not yet source-line verified):
- > transaction commit, or actual business outcome.
- - Maximum call depth: `5`
- - CALL edges: `17`
- - Procedures with condition analysis: `15`
- | Call edges | 17 |
- | Unresolved call targets | 0 |
- | Source effect commit | 1 |
- | Source effect error | 2 |
- ## 3. Procedure call paths
- - Call path: Codeunit 82.Code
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

### Page 42 / object scope
Source: page/Page42.txt
- page/Page42.txt:29 [branch] `IF (UserMgt.GetSalesFilter() <> '') THEN BEGIN`
- page/Page42.txt:31 [data_or_transaction] `SETRANGE("Responsibility Center", UserMgt.GetSalesFilter());`
- page/Page42.txt:32 [data_or_transaction, branch] `IF tmpFlag THEN SETFILTER("Shortcut Dimension 2 Code", UserMgt.GetUserKpcZone);`
- page/Page42.txt:37 [data_or_transaction] `SETRANGE("Date Filter",0D,WORKDATE - 1);`
- page/Page42.txt:103 [branch] `IF "Responsibility Center" <> 'KPC DAERAH' THEN`
- page/Page42.txt:110 [data_or_transaction] `SlsLine.SETRANGE(SlsLine."Document Type", "Document Type");`
- page/Page42.txt:111 [data_or_transaction] `SlsLine.SETFILTER(SlsLine."Document No.", "No.");`
- page/Page42.txt:112 [data_or_transaction] `SlsLine.SETFILTER(SlsLine."Quantity Invoiced", '<>%1', 0);`
- page/Page42.txt:113 [branch] `IF SlsLine.FINDFIRST THEN`
- page/Page42.txt:153 [branch] `IF Rec_RespCenter."Enable SO Sales Chrg Amt" THEN`
- page/Page42.txt:155 [branch] `IF Status = Status::Open THEN`
- page/Page42.txt:161 [branch] `ELSE`
- page/Page42.txt:162 [branch] `IF Status = Status::Released THEN`
- page/Page42.txt:169 [branch] `ELSE`
- page/Page42.txt:178 [data_or_transaction] `SlsLine.SETRANGE(SlsLine."Document Type", "Document Type");`
- page/Page42.txt:179 [data_or_transaction] `SlsLine.SETFILTER(SlsLine."Document No.", "No.");`
- page/Page42.txt:180 [data_or_transaction] `SlsLine.SETFILTER(SlsLine."Quantity Invoiced", '<>%1', 0);`
- page/Page42.txt:181 [branch] `IF SlsLine.FINDFIRST THEN`
- page/Page42.txt:339 [branch] `IF (IsDtm = TRUE) AND ("Shipment No. DTS Mall ID" = '') THEN`
- page/Page42.txt:341 [data_or_transaction] `ERROR(TextErr03);`
- page/Page42.txt:347 [data_or_transaction] `ERROR('Kolom KTP/Passport No. tidak boleh kosong.');`
- page/Page42.txt:353 [branch] `IF ("VAT Bus. Posting Group" IN['NON PKP','PKP','WAPU','BUMN']) AND ("VAT Registration No." = '') THEN`
- page/Page42.txt:354 [data_or_transaction] `ERROR('Kolom VAT Registration No. tidak boleh kosong.');`
- page/Page42.txt:358 [branch] `IF("Dept/Div Beban Ongkir" = '') THEN`
- page/Page42.txt:359 [data_or_transaction] `ERROR('Maaf, Dept/Div Beban Ongkir masih kosong ');`
- page/Page42.txt:360 [branch] `IF("Tipe Franco" = "Tipe Franco"::" ") THEN`
- page/Page42.txt:361 [data_or_transaction] `ERROR('Maaf, Silakan pilih Tipe Franco Tujuan atau Gudang ');`
- page/Page42.txt:367 [data_or_transaction] `SalesLine.SETRANGE(Type, SalesLine.Type::"G/L Account");`
- page/Page42.txt:368 [data_or_transaction] `SalesLine.SETRANGE("Document No.", "No.");`
- page/Page42.txt:369 [branch] `IF SalesLine.FINDFIRST THEN`
- page/Page42.txt:370 [branch] `REPEAT`
- page/Page42.txt:371 [branch] `IF (SalesLine."Sales Charge Line Amount" <> 0) OR (SalesLine."Insentif Tambahan Line Amount" <> 0) THEN`
- page/Page42.txt:372 [data_or_transaction] `ERROR(Text006);`
- page/Page42.txt:373 [branch] `UNTIL SalesLine.NEXT = 0;`
- page/Page42.txt:378 [data_or_transaction] `SalesLine.SETFILTER(Type, 'Item|Resource|G/L Account');`
- page/Page42.txt:379 [data_or_transaction] `SalesLine.SETRANGE(SalesLine."Document No.", "No.");`
- page/Page42.txt:380 [branch] `IF SalesLine.FINDFIRST THEN REPEAT`
- page/Page42.txt:382 [branch] `UNTIL SalesLine.NEXT = 0;`
- page/Page42.txt:383 [branch] `IF (TotalAmountIncludingVAT = 0) THEN`
- page/Page42.txt:384 [data_or_transaction] `ERROR('Total Amount Incl. VAT tidak boleh 0');`
- page/Page42.txt:393 [branch] `IF lRec_RespCenter.GET("Responsibility Center") THEN BEGIN`
- page/Page42.txt:394 [branch] `IF (lRec_RespCenter."Warning Sales Charge") AND ("Sales Charge Amount" = 0) THEN`
- page/Page42.txt:396 [branch] `IF "No Charge" = FALSE THEN`
- page/Page42.txt:398 [data_or_transaction] `ERROR('Sales Charge Amount can not be blank.');`
- page/Page42.txt:403 [branch] `IF "External Doc. Required" THEN`
- page/Page42.txt:404 [branch] `IF "External Document No." = '' THEN`
- page/Page42.txt:405 [data_or_transaction] `ERROR('External Document No. harus diisi');`
- page/Page42.txt:409 [branch] `IF "Promised Delivery Date" <= "Order Date" THEN`
- page/Page42.txt:410 [data_or_transaction] `ERROR('Promise Delivery Date harus lebih dari Order Date');`
- page/Page42.txt:412 [branch] `IF "Tipe FP." = "Tipe FP."::" " THEN`
- page/Page42.txt:413 [data_or_transaction] `ERROR('Tipe FP. harus diisi');`
- page/Page42.txt:415 [branch] `IF "Salesperson Code" = '' THEN`
- page/Page42.txt:416 [data_or_transaction] `ERROR('Salesperson Code harus diisi');`
- page/Page42.txt:418 [branch] `IF "Payment Terms Code" = '' THEN`
- page/Page42.txt:419 [data_or_transaction] `ERROR('Payment Terms Code harus diisi');`
- page/Page42.txt:422 [branch] `IF "Ship-to Post Code" = '' THEN`
- page/Page42.txt:423 [data_or_transaction] `ERROR('Ship-to Post Code harus diisi');`
- page/Page42.txt:424 [branch] `IF "Shortcut Dimension 1 Code" = '' THEN`
- page/Page42.txt:425 [data_or_transaction] `ERROR('Department Code harus diisi');`
- page/Page42.txt:431 [data_or_transaction] `SalesLine.SETRANGE(Type, SalesLine.Type::Item);`
- page/Page42.txt:432 [data_or_transaction] `SalesLine.SETRANGE(SalesLine."Document No.", "No.");`
- page/Page42.txt:433 [branch] `IF SalesLine.FINDFIRST THEN REPEAT`
- page/Page42.txt:434 [branch] `IF SalesLine."Appl.-to Item Entry" = 0 THEN`
- page/Page42.txt:437 [data_or_transaction] `tItem.SETRANGE("No.",SalesLine."No.");`
- page/Page42.txt:438 [branch] `IF tItem.FINDFIRST THEN`
- page/Page42.txt:439 [branch] `IF tItem."BM Apply" THEN`
- page/Page42.txt:440 [data_or_transaction] `ERROR('"Appl.-to Item Entry" untuk Item No. "%1" harus diisi...', SalesLine."No.")`
- page/Page42.txt:442 [branch] `ELSE`
- page/Page42.txt:444 [branch] `UNTIL SalesLine.NEXT = 0;}`
- page/Page42.txt:446 [branch] `IF "Sell-to Customer No."<>"Bill-to Customer No." THEN`
- page/Page42.txt:447 [branch] `IF NOT CONFIRM(TextErr02) THEN`
- page/Page42.txt:450 [branch] `IF ("Order Date" > 022814D) THEN`
- page/Page42.txt:451 [branch] `IF ("Sell-to Customer No." = '35155') AND ("Shortcut Dimension 1 Code" IN ['364']) THEN`
- page/Page42.txt:452 [data_or_transaction] `ERROR('MK 35155 tidak bisa digunakan untuk Dept. Code 364');`
- page/Page42.txt:455 [branch] `IF VATBusinessPostingGroup.GET("VAT Bus. Posting Group") THEN`
- page/Page42.txt:458 [branch] `IF (VATBusinessPostingGroup."Tax Type"=VATBusinessPostingGroup."Tax Type"::" ")AND("Tax Invoice No. Series"<>'') THEN //AGC`
- page/Page42.txt:459 [data_or_transaction] `ERROR('"Tax Invoice No. Series" Harus blank..')`
- page/Page42.txt:461 [branch] `ELSE IF (VATBusinessPostingGroup."Tax Type"<>VATBusinessPostingGroup."Tax Type"::" ")AND("Tax Invoice No. Series"='') //AGC`
- page/Page42.txt:464 [data_or_transaction] `ERROR('"Tax Invoice No. Series" Harus Diisi..');`
- page/Page42.txt:466 [branch] `ELSE`
- page/Page42.txt:467 [data_or_transaction] `ERROR('"VAT Bus. Posting Group" Harus diisi');`
- page/Page42.txt:474 [data_or_transaction] `TESTFIELD("Tipe FP.");`
- page/Page42.txt:476 [branch] `IF ((month >= 6) AND (year = 2010)) OR (year > 2010) THEN`
- page/Page42.txt:478 [branch] `IF NOT Partial AND NOT "Non Partial" THEN`
- page/Page42.txt:480 [data_or_transaction] `ERROR('Pilih Partial atau Non Partial');`
- page/Page42.txt:484 [data_or_transaction] `TESTFIELD("Tipe Franco");`
- page/Page42.txt:487 [branch] `{IF NOT ( vSL."Location Code" = 'PLG') THEN`
- page/Page42.txt:489 [data_or_transaction] `vSL.SETRANGE(vSL."Document No.","No.");`
- page/Page42.txt:490 [data_or_transaction] `vSL.SETRANGE(vSL."Document Type","Document Type");`
- page/Page42.txt:491 [data_or_transaction] `vSL.SETRANGE(vSL."Location Code", "Location Code");`
- page/Page42.txt:492 [branch] `IF vSL.FINDFIRST THEN`
- page/Page42.txt:494 [data_or_transaction] `Vsalesperson.SETRANGE(Vsalesperson.Code,"Salesperson Code");`
- page/Page42.txt:495 [data_or_transaction] `Vsalesperson.SETRANGE(Vsalesperson.Blocked, TRUE );`
- page/Page42.txt:496 [branch] `IF Vsalesperson.FINDFIRST THEN`
- page/Page42.txt:497 [data_or_transaction] `ERROR('Status Sales Person '+Vsalesperson.Code+', Blocked');`
- page/Page42.txt:500 [data_or_transaction] `TESTFIELD("Promised Delivery Date");`
- page/Page42.txt:502 [branch] `IF ApprovalMgt.TestSalesPrepayment(Rec) THEN`
- page/Page42.txt:503 [data_or_transaction] `ERROR(STRSUBSTNO(Text001,"Document Type","No."))`
- page/Page42.txt:504 [branch] `ELSE BEGIN`
- page/Page42.txt:505 [branch] `IF ApprovalMgt.TestSalesPayment(Rec) THEN BEGIN`
- page/Page42.txt:506 [branch] `IF NOT CONFIRM(STRSUBSTNO(Text002,"Document Type","No.")) THEN`
- page/Page42.txt:508 [state_assignment] `Status := Status::"Pending Prepayment";`
- page/Page42.txt:511 [branch] `END ELSE`
- page/Page42.txt:549 [branch] `IF NOT ( "Responsibility Center" IN ['DIVISI I','DIV VIII']) THEN`
- page/Page42.txt:550 [data_or_transaction] `ERROR ('Import hanya untuk Divisi I dan Divisi VIII');`
- page/Page42.txt:562 [branch] `IF NOT ( "Sell-to Customer No." IN ['35155','07977', '84178']) THEN`
- page/Page42.txt:563 [data_or_transaction] `ERROR ('Kode Customer bukan 07977 atau 84178 (Group Danamon)');`
- page/Page42.txt:659 [branch] `IF ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader) THEN`
- page/Page42.txt:683 [data_or_transaction] `OrderPromisingLine.SETRANGE("Source Type","Document Type");`
- page/Page42.txt:684 [data_or_transaction] `OrderPromisingLine.SETRANGE("Source ID","No.");`
- page/Page42.txt:718 [branch] `IF ApprovalMgt.SendSalesApprovalRequest(Rec) THEN;`
- page/Page42.txt:727 [branch] `IF ApprovalMgt.CancelSalesApprovalRequest(Rec,TRUE,TRUE) THEN;`
- page/Page42.txt:760 [data_or_transaction, branch] `IF NOT FIND('=><') THEN`
- page/Page42.txt:785 [data_or_transaction, branch] `IF NOT FIND('=><') THEN`
- page/Page42.txt:838 [branch] `IF Selection = 1 THEN`
- page/Page42.txt:840 [branch] `ELSE IF Selection = 2 THEN`
- page/Page42.txt:867 [branch] `IF tCust.GET("Sell-to Customer No.") THEN`
- page/Page42.txt:868 [branch] `IF (tCust."VAT Bus. Posting Group" = 'BUMN') THEN BEGIN`
- page/Page42.txt:870 [data_or_transaction] `tSL.SETRANGE("Document Type", "Document Type");`
- page/Page42.txt:871 [data_or_transaction] `tSL.SETRANGE("Document No.", "No.");`
- page/Page42.txt:872 [branch] `IF tSL.FINDFIRST THEN REPEAT`
- page/Page42.txt:873 [branch] `IF "Currency Factor" <> 0 THEN`
- page/Page42.txt:875 [branch] `ELSE`
- page/Page42.txt:877 [branch] `UNTIL tSL.NEXT = 0;`
- page/Page42.txt:879 [branch] `IF (tmpTotalNilai <= 10000000) THEN BEGIN`
- page/Page42.txt:880 [branch] `IF "Code Transaction" <> '01' THEN`
- page/Page42.txt:881 [data_or_transaction] `ERROR(TextErr01,'<=','01');`
- page/Page42.txt:882 [branch] `END ELSE BEGIN`
- page/Page42.txt:883 [branch] `IF "Code Transaction" <> '03' THEN`
- page/Page42.txt:884 [data_or_transaction] `ERROR(TextErr01,'>','03');`
- page/Page42.txt:888 [branch] `IF ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader) THEN BEGIN`
- page/Page42.txt:889 [branch] `IF ApprovalMgt.TestSalesPrepayment(Rec) THEN`
- page/Page42.txt:890 [data_or_transaction] `ERROR(STRSUBSTNO(Text001,"Document Type","No."))`
- page/Page42.txt:891 [branch] `ELSE BEGIN`
- page/Page42.txt:892 [branch] `IF ApprovalMgt.TestSalesPayment(Rec) THEN`
- page/Page42.txt:893 [data_or_transaction] `ERROR(STRSUBSTNO(Text002,"Document Type","No."))`
- page/Page42.txt:894 [branch] `ELSE`
- page/Page42.txt:895 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Sales-Post + Print Invoice", Rec);`
- page/Page42.txt:904 [data_or_transaction] `SlsLine.SETRANGE(SlsLine."Document Type", "Document Type");`
- page/Page42.txt:905 [data_or_transaction] `SlsLine.SETFILTER(SlsLine."Document No.", "No.");`
- page/Page42.txt:906 [data_or_transaction] `SlsLine.SETFILTER(SlsLine."Quantity Invoiced", '<>%1', 0);`
- page/Page42.txt:907 [data_or_transaction, branch] `IF SlsLine.FIND('-') THEN`
- page/Page42.txt:968 [branch] `IF ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader) THEN`
- page/Page42.txt:980 [branch] `IF ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader) THEN`
- page/Page42.txt:993 [branch] `IF ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader) THEN`
- page/Page42.txt:1005 [branch] `IF ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader) THEN`
- page/Page42.txt:1060 [branch] `IF AssistEdit(xRec) THEN`
- page/Page42.txt:1070 [data_or_transaction] `VALIDATE("Shortcut Dimension 1 Code","Shortcut Dimension 1 Code");`
- page/Page42.txt:1072 [branch] `IF "Ex.Faktur Pengganti" THEN`
- page/Page42.txt:1073 [data_or_transaction] `ERROR('Please uncheck "Khusus CN Pengganti"');`
- page/Page42.txt:1079 [data_or_transaction] `Noseriesline.SETRANGE(Noseriesline."Series Code",'SO-364');`
- page/Page42.txt:1080 [data_or_transaction] `Noseriesline.SETRANGE(Noseriesline."Line No.",20000);`
- page/Page42.txt:1081 [branch] `IF Noseriesline.FINDFIRST THEN`
- page/Page42.txt:1086 [branch] `IF ("No." = codeno) AND ("Sell-to Customer No."='35155') THEN`
- page/Page42.txt:1088 [data_or_transaction] `ERROR('MK 35155 tidak bisa digunakan untuk Dept. Code 364');`
- page/Page42.txt:1094 [data_or_transaction] `Customer.SETFILTER("No.", "Sell-to Customer No.");`
- page/Page42.txt:1095 [branch] `IF Customer.FINDFIRST THEN`
- page/Page42.txt:1096 [branch] `IF Customer."Credit Limit (LCY)" = 0 THEN`
- page/Page42.txt:1100 [branch] `IF (Customer.IsDtm = TRUE) THEN`
- page/Page42.txt:1102 [branch] `ELSE`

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

### Codeunit 82 / object scope
Source: codeunit/Codeunit82.txt

### Codeunit 5763 / object scope
Source: codeunit/Codeunit5763.txt

### Codeunit 12 / object scope
Source: codeunit/Codeunit12.txt

### Codeunit 22 / object scope
Source: codeunit/Codeunit22.txt

### Page 42 / Post
Source: page/Page42.txt
- page/Page42.txt:1800 [branch] `IF "Job Queue Status" = "Job Queue Status"::"Scheduled for Posting" THEN`

### Page 42 / UpdateAllowed
Source: page/Page42.txt
- page/Page42.txt:1807 [branch] `IF CurrPage.EDITABLE = FALSE THEN`
- page/Page42.txt:1808 [data_or_transaction] `ERROR(Text000);`

### Page 42 / ApproveCalcInvDisc
Source: page/Page42.txt

### Page 42 / SelltoCustomerNoOnAfterValidat
Source: page/Page42.txt
- page/Page42.txt:1824 [branch] `IF GETFILTER("Sell-to Customer No.") = xRec."Sell-to Customer No." THEN`
- page/Page42.txt:1825 [branch] `IF "Sell-to Customer No." <> xRec."Sell-to Customer No." THEN`
- page/Page42.txt:1826 [data_or_transaction] `SETRANGE("Sell-to Customer No.");`

### Page 42 / SalespersonCodeOnAfterValidate
Source: page/Page42.txt

### Page 42 / BilltoCustomerNoOnAfterValidat
Source: page/Page42.txt

### Page 42 / ShortcutDimension1CodeOnAfterV
Source: page/Page42.txt

### Page 42 / ShortcutDimension2CodeOnAfterV
Source: page/Page42.txt

### Page 42 / PricesIncludingVATOnAfterValid
Source: page/Page42.txt

### Page 42 / Prepayment37OnAfterValidate
Source: page/Page42.txt

### Page 42 / SetDocNoVisible
Source: page/Page42.txt

### Page 42 / SetExtDocNoMandatoryCondition
Source: page/Page42.txt

### Page 42 / FillKMKPajak
Source: page/Page42.txt
- page/Page42.txt:1886 [data_or_transaction] `recCurrExch.SETRANGE("Starting Date","Posting Date");`
- page/Page42.txt:1887 [data_or_transaction] `recCurrExch.SETRANGE(recCurrExch."Currency Code","Currency Code");`
- page/Page42.txt:1888 [branch] `IF recCurrExch.FINDFIRST THEN BEGIN`
- page/Page42.txt:1892 [branch] `ELSE BEGIN`

### Page 42 / CheckVatKurs
Source: page/Page42.txt
- page/Page42.txt:1914 [branch] `IF "Posting Date" > D THEN BEGIN`
- page/Page42.txt:1915 [branch] `IF("Currency Code" <> '') THEN BEGIN`
- page/Page42.txt:1916 [data_or_transaction] `recCurrExch.SETRANGE("Starting Date","Posting Date");`
- page/Page42.txt:1917 [data_or_transaction] `recCurrExch.SETRANGE("Currency Code","Currency Code");`
- page/Page42.txt:1918 [branch] `IF recCurrExch.FINDFIRST THEN BEGIN`
- page/Page42.txt:1919 [branch] `IF (recCurrExch."VAT Relational Exch Rate Amt" = 0) THEN`
- page/Page42.txt:1920 [data_or_transaction] `ERROR('Kurs VAT masih kosong');`
- page/Page42.txt:1923 [branch] `IF ("KMK No." = '') OR ("KMK Date" = 0D) THEN BEGIN`
- page/Page42.txt:1924 [data_or_transaction] `ERROR('KMK No. atau KMK Date masih kosong');`

### Page 42 / ActionPostInvoiceClick
Source: page/Page42.txt
- page/Page42.txt:1950 [branch] `IF tCust.GET("Sell-to Customer No.") THEN`
- page/Page42.txt:1951 [branch] `IF (tCust."VAT Bus. Posting Group" = 'BUMN') THEN BEGIN`
- page/Page42.txt:1953 [data_or_transaction] `tSL.SETRANGE("Document Type", "Document Type");`
- page/Page42.txt:1954 [data_or_transaction] `tSL.SETRANGE("Document No.", "No.");`
- page/Page42.txt:1955 [branch] `IF tSL.FINDFIRST THEN REPEAT`
- page/Page42.txt:1956 [branch] `IF tSL.Quantity<>0 THEN`
- page/Page42.txt:1958 [branch] `IF "Currency Factor" <> 0 THEN`
- page/Page42.txt:1960 [branch] `ELSE`
- page/Page42.txt:1963 [branch] `UNTIL tSL.NEXT = 0;`
- page/Page42.txt:1965 [branch] `IF (tmpTotalNilai <= 10000000) THEN`
- page/Page42.txt:1967 [branch] `IF "Code Transaction" <> '04' THEN`
- page/Page42.txt:1968 [data_or_transaction] `ERROR(TextErr01,'<=','04');`
- page/Page42.txt:1970 [branch] `ELSE`
- page/Page42.txt:1972 [branch] `IF "Code Transaction" <> '03' THEN`
- page/Page42.txt:1973 [data_or_transaction] `ERROR(TextErr01,'>','03');`
- page/Page42.txt:1979 [branch] `IF ("No." <> '') THEN BEGIN`
- page/Page42.txt:1981 [data_or_transaction] `tSL.SETRANGE("Document No.", "No.");`
- page/Page42.txt:1982 [data_or_transaction] `tSL.SETRANGE("Document Type", "Document Type");`
- page/Page42.txt:1983 [data_or_transaction] `tSL.SETRANGE(Type,tSL.Type::Item);`
- page/Page42.txt:1984 [branch] `IF tSL.FINDFIRST THEN REPEAT`
- page/Page42.txt:1985 [branch] `IF tSL."No." = '' THEN`
- page/Page42.txt:1986 [data_or_transaction] `ERROR('Item No. masih kosong pada line no '+FORMAT(tSL."Line No."));`
- page/Page42.txt:1987 [branch] `UNTIL tSL.NEXT = 0;`
- page/Page42.txt:1991 [branch] `IF ("No." <> '') THEN BEGIN`
- page/Page42.txt:1993 [data_or_transaction] `tSL.SETRANGE("Document No.", "No.");`
- page/Page42.txt:1994 [data_or_transaction] `tSL.SETRANGE("Document Type", "Document Type");`
- page/Page42.txt:1995 [data_or_transaction] `tSL.SETRANGE(Type,tSL.Type::Resource);`
- page/Page42.txt:1996 [branch] `IF tSL.FINDFIRST THEN REPEAT`
- page/Page42.txt:1997 [branch] `IF tSL."No." = '' THEN`
- page/Page42.txt:1998 [data_or_transaction] `ERROR('Resource No. masih kosong pada line no '+FORMAT(tSL."Line No."));`
- page/Page42.txt:1999 [branch] `UNTIL tSL.NEXT = 0;`
- page/Page42.txt:2003 [branch] `IF ("No." <> '') THEN BEGIN`
- page/Page42.txt:2005 [data_or_transaction] `tSL.SETRANGE("Document No.", "No.");`
- page/Page42.txt:2006 [data_or_transaction] `tSL.SETRANGE("Document Type", "Document Type");`
- page/Page42.txt:2007 [branch] `IF tSL.FINDFIRST THEN REPEAT`
- page/Page42.txt:2008 [branch] `IF (tSL."Qty. to Invoice" = 0) AND (tSL."Insentif Tambahan Line Amount" > 0) THEN`
- page/Page42.txt:2009 [data_or_transaction] `ERROR('Tidak Bisa Proses Invoice Karena Insentif Tambahan Pada Baris '+FORMAT(tSL."Line No.")+', Quantity to Invoice-nya 0.');`
- page/Page42.txt:2010 [branch] `UNTIL tSL.NEXT = 0;`
- page/Page42.txt:2015 [branch] `IF ("No." <> '') THEN BEGIN`
- page/Page42.txt:2017 [data_or_transaction] `tSL.SETRANGE("Document No.", "No.");`
- page/Page42.txt:2018 [data_or_transaction] `tSL.SETRANGE("Document Type", "Document Type");`
- page/Page42.txt:2019 [branch] `IF tSL.FINDFIRST THEN REPEAT`
- page/Page42.txt:2020 [branch] `IF (tSL."Qty. to Invoice" > tSL."Quantity Shipped") THEN`
- page/Page42.txt:2021 [data_or_transaction] `ERROR('"Qty. to Invoice" tidak boleh lebih dari "Qty. Shipped". (Line No. : '+FORMAT(tSL."Line No.")+')');`
- page/Page42.txt:2022 [branch] `UNTIL tSL.NEXT = 0;`
- page/Page42.txt:2026 [data_or_transaction] `TESTFIELD("Promised Delivery Date");`
- page/Page42.txt:2027 [branch] `IF ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader) THEN BEGIN`
- page/Page42.txt:2028 [branch] `IF ApprovalMgt.TestSalesPrepayment(Rec) THEN`
- page/Page42.txt:2029 [data_or_transaction] `ERROR(STRSUBSTNO(Text001,"Document Type","No."))`
- page/Page42.txt:2030 [branch] `ELSE BEGIN`
- page/Page42.txt:2031 [branch] `IF ApprovalMgt.TestSalesPayment(Rec) THEN`
- page/Page42.txt:2032 [data_or_transaction] `ERROR(STRSUBSTNO(Text002,"Document Type","No."))`
- page/Page42.txt:2033 [branch] `ELSE`
- page/Page42.txt:2034 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Sales-Post (Y/N) Invoice",Rec);`
- page/Page42.txt:2041 [data_or_transaction] `SlsLine.SETRANGE(SlsLine."Document Type", "Document Type");`
- page/Page42.txt:2042 [data_or_transaction] `SlsLine.SETFILTER(SlsLine."Document No.", "No.");`
- page/Page42.txt:2043 [data_or_transaction] `SlsLine.SETFILTER(SlsLine."Quantity Invoiced", '<>%1', 0);`
- page/Page42.txt:2044 [data_or_transaction, branch] `IF SlsLine.FIND('-') THEN`

### Page 42 / ActionPostShipClick
Source: page/Page42.txt
- page/Page42.txt:2077 [branch] `{IF ("No." <> '') THEN BEGIN`
- page/Page42.txt:2079 [data_or_transaction] `tSL.SETRANGE("Document No.", "No.");`
- page/Page42.txt:2080 [branch] `IF tSL.FINDFIRST THEN REPEAT`
- page/Page42.txt:2081 [branch] `IF (tSL."Location Code" = 'MK') AND (tSL."Qty. to Ship" > 0) THEN`
- page/Page42.txt:2082 [data_or_transaction] `ERROR(Text0005, FORMAT(tSL."Line No."));`
- page/Page42.txt:2083 [branch] `UNTIL tSL.NEXT = 0;`
- page/Page42.txt:2087 [branch] `IF ("No." <> '') THEN BEGIN`
- page/Page42.txt:2089 [data_or_transaction] `tSL.SETRANGE("Document No.", "No.");`
- page/Page42.txt:2090 [data_or_transaction] `tSL.SETRANGE("Document Type", "Document Type");`
- page/Page42.txt:2091 [data_or_transaction] `tSL.SETRANGE(Type,tSL.Type::Item);`
- page/Page42.txt:2092 [branch] `IF tSL.FINDFIRST THEN REPEAT`
- page/Page42.txt:2093 [branch] `IF tSL."No." = '' THEN`
- page/Page42.txt:2094 [data_or_transaction] `ERROR('Item No. masih kosong pada line no '+FORMAT(tSL."Line No."));`
- page/Page42.txt:2095 [branch] `UNTIL tSL.NEXT = 0;`
- page/Page42.txt:2099 [branch] `IF ("No." <> '') THEN BEGIN`
- page/Page42.txt:2101 [data_or_transaction] `tSL.SETRANGE("Document No.", "No.");`
- page/Page42.txt:2102 [data_or_transaction] `tSL.SETRANGE("Document Type", "Document Type");`
- page/Page42.txt:2103 [data_or_transaction] `tSL.SETRANGE(Type,tSL.Type::Resource);`
- page/Page42.txt:2104 [branch] `IF tSL.FINDFIRST THEN REPEAT`
- page/Page42.txt:2105 [branch] `IF tSL."No." = '' THEN`
- page/Page42.txt:2106 [data_or_transaction] `ERROR('Resource No. masih kosong pada line no '+FORMAT(tSL."Line No."));`
- page/Page42.txt:2107 [branch] `UNTIL tSL.NEXT = 0;`
- page/Page42.txt:2111 [branch] `IF NOT ( vSL."Location Code" = 'PLG') THEN`
- page/Page42.txt:2113 [data_or_transaction] `vSL.SETRANGE(vSL."Document No.","No.");`
- page/Page42.txt:2114 [data_or_transaction] `vSL.SETRANGE(vSL."Document Type","Document Type");`
- page/Page42.txt:2115 [data_or_transaction] `vSL.SETRANGE(vSL."Location Code", "Location Code");`
- page/Page42.txt:2116 [branch] `IF vSL.FINDFIRST THEN`
- page/Page42.txt:2118 [data_or_transaction] `Vsalesperson.SETRANGE(Vsalesperson.Code,"Salesperson Code");`
- page/Page42.txt:2119 [data_or_transaction] `Vsalesperson.SETRANGE(Vsalesperson.Blocked, TRUE );`
- page/Page42.txt:2120 [branch] `IF Vsalesperson.FINDFIRST THEN`
- page/Page42.txt:2121 [data_or_transaction] `ERROR('Status Sales Person '+Vsalesperson.Code+', Blocked');`
- page/Page42.txt:2124 [data_or_transaction] `TESTFIELD("Promised Delivery Date");`
- page/Page42.txt:2127 [branch] `IF ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader) THEN BEGIN`
- page/Page42.txt:2128 [branch] `IF ApprovalMgt.TestSalesPrepayment(Rec) THEN`
- page/Page42.txt:2129 [data_or_transaction] `ERROR(STRSUBSTNO(Text001,"Document Type","No."))`
- page/Page42.txt:2130 [branch] `ELSE BEGIN`
- page/Page42.txt:2131 [branch] `IF ApprovalMgt.TestSalesPayment(Rec) THEN`
- page/Page42.txt:2132 [data_or_transaction] `ERROR(STRSUBSTNO(Text002,"Document Type","No."))`
- page/Page42.txt:2133 [branch] `ELSE`
- page/Page42.txt:2137 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Sales-Post (Y/N) Ship",Rec);`

### Page 42 / UpdateKodeTransaksiCustomer
Source: page/Page42.txt
- page/Page42.txt:2148 [branch] `IF LCustomer.GET(PCode) THEN`
- page/Page42.txt:2150 [branch] `IF CONFIRM('Kode transaksi di Master Customer akan diupdate juga. Lanjutkan ?') THEN`
- page/Page42.txt:2156 [branch] `ELSE`
- page/Page42.txt:2157 [data_or_transaction] `ERROR('Customer tidak ditemukan ... ');`

### Page 42 / ValidateKodeTransaksiStatus
Source: page/Page42.txt
- page/Page42.txt:2166 [branch] `CASE PItemVariantType OF`
- page/Page42.txt:2171 [branch] `IF VATBusinessPostingGroup.GET("VAT Bus. Posting Group") THEN`
- page/Page42.txt:2173 [branch] `IF VATBusinessPostingGroup."Tax Type" <> 0 THEN //selain foreign`
- page/Page42.txt:2174 [branch] `IF NOT ItemVariantTransaksi.GET('',PCode) THEN`
- page/Page42.txt:2175 [data_or_transaction] `ERROR('Kode Transaksi salah ... ');`
- page/Page42.txt:2180 [branch] `IF NOT ItemVariantStatus.GET('',PCode) THEN`
- page/Page42.txt:2181 [data_or_transaction] `ERROR('Kode Status salah ... ');`

### Page 42 / CheckZoneCode
Source: page/Page42.txt
- page/Page42.txt:2191 [branch] `IF "KPC Zone Code" <> '' THEN BEGIN`
- page/Page42.txt:2192 [branch] `IF KPCZone.GET("KPC Zone Code") THEN`
- page/Page42.txt:2193 [branch] `IF KPCZone."Area Code" <> "Shortcut Dimension 2 Code" THEN`
- page/Page42.txt:2194 [data_or_transaction] `ERROR('Area Code untuk ' + "KPC Zone Code" + ' seharusnya ' + KPCZone."Area Code");`

### Page 42 / SetKomisiSemesteran
Source: page/Page42.txt
- page/Page42.txt:2203 [branch] `IF UserMgt.GetSalesFilter IN ['MAS JKT','KPC DAERAH'] THEN BEGIN`

### Page 42 / CutOffAkhirTahun
Source: page/Page42.txt
- page/Page42.txt:2215 [branch] `IF ("No." <> '') THEN`
- page/Page42.txt:2218 [branch] `IF ("Posting Date" < DateFilter) THEN`
- page/Page42.txt:2221 [data_or_transaction] `tSL.SETRANGE("Document No.", "No.");`
- page/Page42.txt:2222 [data_or_transaction] `tSL.SETRANGE("Document Type", "Document Type");`
- page/Page42.txt:2223 [data_or_transaction] `tSL.SETRANGE(Type, tSL.Type::Item);`
- page/Page42.txt:2225 [branch] `IF (proses = 'whs') THEN`
- page/Page42.txt:2226 [data_or_transaction] `tSL.SETFILTER("Qty. To Whse. Shipment", '>%1',0);`
- page/Page42.txt:2227 [branch] `IF (proses = 'nwhs') THEN`
- page/Page42.txt:2228 [data_or_transaction] `tSL.SETFILTER("Qty. to Ship", '<>0');`
- page/Page42.txt:2230 [branch] `IF tSL.FINDFIRST THEN`
- page/Page42.txt:2231 [branch] `REPEAT`
- page/Page42.txt:2232 [branch] `IF NOT( tSL."Location Code" IN ['SA','SY']) THEN`
- page/Page42.txt:2234 [data_or_transaction] `ERROR('Proses tidak dapat digunakan, karena sedang dalam proses CUT OFF Akhir tahun');`
- page/Page42.txt:2236 [branch] `UNTIL tSL.NEXT = 0;`

### Page 42 / CheckDeptMAS
Source: page/Page42.txt
- page/Page42.txt:2247 [branch] `IF ("Shortcut Dimension 1 Code" = '') THEN`
- page/Page42.txt:2248 [data_or_transaction] `ERROR('Dept. Code masih kosong');`
- page/Page42.txt:2250 [branch] `IF NOT ("No." IN ['371-16-01582']) THEN`
- page/Page42.txt:2255 [data_or_transaction] `recSalesHeader.SETFILTER("Responsibility Center",'MAS JKT|KPC DAERAH|HYPER');`
- page/Page42.txt:2256 [data_or_transaction] `recSalesHeader.SETRANGE("Posting Date",0D,DateAkhir);`
- page/Page42.txt:2257 [data_or_transaction] `recSalesHeader.SETFILTER("Shortcut Dimension 1 Code",'%1..%2','401','499');`
- page/Page42.txt:2258 [data_or_transaction] `recSalesHeader.SETRANGE("No.","No.");`
- page/Page42.txt:2260 [branch] `IF recSalesHeader.COUNT > 0 THEN`
- page/Page42.txt:2261 [data_or_transaction] `ERROR('Dept Code kepala 4 baru digunakan mulai 2 Jan 2017');}`
- page/Page42.txt:2265 [data_or_transaction] `recSalesHeader.SETFILTER("Responsibility Center",'MAS JKT|KPC DAERAH|HYPER|E-COMM');`
- page/Page42.txt:2266 [data_or_transaction] `recSalesHeader.SETRANGE("Posting Date",DateAkhir,DateLama);`
- page/Page42.txt:2267 [data_or_transaction] `recSalesHeader.SETFILTER("Shortcut Dimension 1 Code",'%1..%2','301','399');`
- page/Page42.txt:2268 [data_or_transaction] `recSalesHeader.SETRANGE("No.","No.");`
- page/Page42.txt:2270 [branch] `IF recSalesHeader.COUNT > 0 THEN`
- page/Page42.txt:2271 [data_or_transaction] `ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');`
- page/Page42.txt:2274 [data_or_transaction] `recSalesHeader.SETFILTER("Responsibility Center",'MAS JKT|KPC DAERAH|HYPER|E-COMM');`
- page/Page42.txt:2276 [data_or_transaction] `recSalesHeader.SETFILTER("Shortcut Dimension 1 Code",'411|412|426|431|434|447|456|457|459|481');`
- page/Page42.txt:2277 [data_or_transaction] `recSalesHeader.SETRANGE("No.","No.");`
- page/Page42.txt:2280 [branch] `IF recSalesHeader.FINDFIRST THEN BEGIN`
- page/Page42.txt:2281 [branch] `IF (recSalesHeader."Posting Date" > 010119D)  THEN`
- page/Page42.txt:2282 [data_or_transaction] `ERROR('Dept Code %1 hanya bisa dipakai di tahun 2018',recSalesHeader."Shortcut Dimension 1 Code");`
- page/Page42.txt:2285 [branch] `IF ("Responsibility Center" IN ['MAS JKT','KPC DAERAH','HYPER','E-COMM']) THEN`
- page/Page42.txt:2291 [data_or_transaction] `ERROR('Dept Code %1 hanya bisa dipakai di tahun 2018',"Shortcut Dimension 1 Code");`
- page/Page42.txt:2297 [data_or_transaction] `ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');`

### Page 42 / LastReceiptDate
Source: page/Page42.txt
- page/Page42.txt:2310 [data_or_transaction] `SalesShipmentHeader.SETRANGE(SalesShipmentHeader."Order No.","No.");`
- page/Page42.txt:2312 [branch] `{IF SalesShipmentHeader.FINDLAST THEN BEGIN`
- page/Page42.txt:2318 [branch] `IF SalesShipmentHeader.FINDFIRST THEN BEGIN`
- page/Page42.txt:2320 [branch] `REPEAT`
- page/Page42.txt:2321 [branch] `IF (SalesShipmentHeader."Customer Receipt Date"<>0D) AND (SalesShipmentHeader."Customer Receipt Date">LastDate) THEN`
- page/Page42.txt:2323 [branch] `UNTIL SalesShipmentHeader.NEXT=0;`

### Page 42 / CheckTipeFranco
Source: page/Page42.txt
- page/Page42.txt:2332 [branch] `IF("Tipe Franco" = "Tipe Franco"::Jabodetabek) OR ("Tipe Franco" = "Tipe Franco"::"Franco Jkt") THEN`
- page/Page42.txt:2333 [data_or_transaction] `ERROR('Maaf, Tipe Franco Jabodetabek dan Franco JKT tidak boleh dipilih');`
- page/Page42.txt:2335 [branch] `IF("Ship-to Post Code" = '00000') THEN`
- page/Page42.txt:2336 [data_or_transaction] `ERROR('Ship to Post Code %1 tidak diperbolehkan ',"Ship-to Post Code");`

### Page 42 / CheckBlockStockTake
Source: page/Page42.txt
- page/Page42.txt:2347 [branch] `IF ("No." <> '') THEN BEGIN`
- page/Page42.txt:2353 [data_or_transaction] `SalesLine.SETRANGE("Document No.", "No.");`
- page/Page42.txt:2354 [data_or_transaction] `SalesLine.SETRANGE("Document Type", "Document Type");`
- page/Page42.txt:2355 [data_or_transaction] `SalesLine.SETRANGE(Type, SalesLine.Type::Item);`
- page/Page42.txt:2356 [branch] `IF CreateWhseShipment THEN`
- page/Page42.txt:2357 [data_or_transaction] `SalesLine.SETFILTER("Qty. To Whse. Shipment", '>%1',0)`
- page/Page42.txt:2358 [data_or_transaction, branch] `ELSE SalesLine.SETFILTER("Qty. to Ship", '<>0');`
- page/Page42.txt:2360 [branch] `IF SalesLine.FINDFIRST THEN`
- page/Page42.txt:2361 [branch] `REPEAT`
- page/Page42.txt:2362 [branch] `IF SalesLine."Location Code" = 'PLGx' THEN`
- page/Page42.txt:2364 [branch] `IF tblItem.GET(SalesLine."No.") THEN`
- page/Page42.txt:2377 [data_or_transaction] `ERROR('Item ' + FORMAT(SalesLine."No.")`
- page/Page42.txt:2382 [branch] `{ IF COPYSTR(tblItem."Item Category Code", 1 ,3) IN ['999'] THEN`
- page/Page42.txt:2383 [data_or_transaction] `ERROR('Item ' + FORMAT(SalesLine."No.")`
- page/Page42.txt:2390 [data_or_transaction] `ERROR('Item ' + FORMAT(SalesLine."No.")`
- page/Page42.txt:2397 [branch] `IF  SalesLine."Location Code" = 'PTCx' THEN`
- page/Page42.txt:2399 [branch] `IF tblItem.GET(SalesLine."No.") THEN`
- page/Page42.txt:2402 [data_or_transaction] `ERROR('Item ' + FORMAT(SalesLine."No.")`
- page/Page42.txt:2408 [branch] `IF SalesLine."Location Code" = 'STRx' THEN`
- page/Page42.txt:2410 [branch] `IF tblItem.GET(SalesLine."No.") THEN`
- page/Page42.txt:2416 [data_or_transaction] `ERROR('Item ' + FORMAT(SalesLine."No.")`
- page/Page42.txt:2421 [branch] `{ IF COPYSTR(tblItem."Item Category Code", 1 ,3) IN ['999'] THEN`
- page/Page42.txt:2422 [data_or_transaction] `ERROR('Item ' + FORMAT(SalesLine."No.")`
- page/Page42.txt:2429 [data_or_transaction] `ERROR('Item ' + FORMAT(SalesLine."No.")`
- page/Page42.txt:2437 [branch] `IF SalesLine."Location Code" IN ['CKGx'] THEN`
- page/Page42.txt:2439 [branch] `{IF SalesLine."No." IN ['PSN15','PSN15/3S','PSN25','PSN25/3S'] THEN`
- page/Page42.txt:2441 [data_or_transaction] `ERROR('Item ' + FORMAT(SalesLine."No.")`
- page/Page42.txt:2446 [branch] `IF tblItem.GET(SalesLine."No.") THEN`
- page/Page42.txt:2448 [branch] `{IF COPYSTR(tblItem."Item Category Code", 1 ,3) IN ['999'] THEN`
- page/Page42.txt:2449 [data_or_transaction] `ERROR('Item ' + FORMAT(SalesLine."No.")`
- page/Page42.txt:2460 [data_or_transaction] `ERROR('Item ' + FORMAT(SalesLine."No.")`
- page/Page42.txt:2469 [data_or_transaction] `ERROR('Item ' + FORMAT(SalesLine."No.")`
- page/Page42.txt:2476 [branch] `UNTIL SalesLine.NEXT = 0;`

### Page 42 / CheckECommerce
Source: page/Page42.txt
- page/Page42.txt:2485 [branch] `IF TODAY >= 090119D THEN`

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

### Codeunit 60 / object scope
Source: codeunit/Codeunit60.txt
- codeunit/Codeunit60.txt:19 [branch] `IF GET(SalesLine."Document Type",SalesLine."Document No.",SalesLine."Line No.") THEN;`

### Codeunit 82 / PostAndEmail
Source: codeunit/Codeunit82.txt

### Codeunit 82 / Code
Source: codeunit/Codeunit82.txt
- codeunit/Codeunit82.txt:50 [branch] `CASE "Document Type" OF`
- codeunit/Codeunit82.txt:54 [branch] `IF Selection = 0 THEN`
- codeunit/Codeunit82.txt:62 [branch] `IF Selection = 0 THEN`
- codeunit/Codeunit82.txt:67 [branch] `ELSE`
- codeunit/Codeunit82.txt:68 [branch] `IF NOT CONFIRM(ConfirmationMessage,FALSE,"Document Type") THEN`
- codeunit/Codeunit82.txt:75 [branch] `IF SalesSetup."Post & Print with Job Queue" AND NOT SendReportAsEmail THEN`
- codeunit/Codeunit82.txt:77 [branch] `ELSE BEGIN`
- codeunit/Codeunit82.txt:78 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Sales-Post",SalesHeader);`
- codeunit/Codeunit82.txt:81 [data_or_transaction] `COMMIT;`

### Codeunit 82 / GetReport
Source: codeunit/Codeunit82.txt
- codeunit/Codeunit82.txt:88 [branch] `CASE "Document Type" OF`
- codeunit/Codeunit82.txt:91 [branch] `IF Ship THEN BEGIN`
- codeunit/Codeunit82.txt:96 [branch] `IF Invoice THEN BEGIN`
- codeunit/Codeunit82.txt:104 [branch] `IF "Last Posting No." = '' THEN`
- codeunit/Codeunit82.txt:106 [branch] `ELSE`
- codeunit/Codeunit82.txt:113 [branch] `IF Receive THEN BEGIN`
- codeunit/Codeunit82.txt:118 [branch] `IF Invoice THEN BEGIN`
- codeunit/Codeunit82.txt:126 [branch] `IF "Last Posting No." = '' THEN`
- codeunit/Codeunit82.txt:128 [branch] `ELSE`

### Codeunit 82 / PrintReport
Source: codeunit/Codeunit82.txt
- codeunit/Codeunit82.txt:139 [data_or_transaction] `ReportSelection.SETRANGE(Usage,ReportUsage);`
- codeunit/Codeunit82.txt:141 [branch] `REPEAT`
- codeunit/Codeunit82.txt:142 [data_or_transaction] `ReportSelection.TESTFIELD("Report ID");`
- codeunit/Codeunit82.txt:143 [branch] `IF SendReportAsEmail THEN`
- codeunit/Codeunit82.txt:145 [branch] `ELSE`
- codeunit/Codeunit82.txt:146 [branch] `CASE ReportUsage OF`
- codeunit/Codeunit82.txt:160 [branch] `UNTIL ReportSelection.NEXT = 0;`

### Codeunit 82 / DoSendReportAsEmail
Source: codeunit/Codeunit82.txt
- codeunit/Codeunit82.txt:169 [branch] `CASE ReportId OF`
- codeunit/Codeunit82.txt:174 [branch] `ELSE`

### Codeunit 82 / SaveReportAsPdf
Source: codeunit/Codeunit82.txt
- codeunit/Codeunit82.txt:186 [branch] `CASE ReportUsage OF`
- codeunit/Codeunit82.txt:200 [branch] `IF NOT EXISTS(ServerAttachmentFilePath) THEN`
- codeunit/Codeunit82.txt:201 [data_or_transaction] `ERROR(ServerSaveAsPdfFailedErr);`

### Codeunit 82 / ConfirmationMessage
Source: codeunit/Codeunit82.txt
- codeunit/Codeunit82.txt:208 [branch] `IF SendReportAsEmail THEN`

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

### Codeunit 60 / CalculateInvoiceDiscount
Source: codeunit/Codeunit60.txt
- codeunit/Codeunit60.txt:47 [data_or_transaction] `SalesHeader.TESTFIELD("Customer Posting Group");`
- codeunit/Codeunit60.txt:51 [data_or_transaction] `SalesLine2.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit60.txt:52 [data_or_transaction] `SalesLine2.SETRANGE("Document No.","Document No.");`
- codeunit/Codeunit60.txt:53 [data_or_transaction] `SalesLine2.SETRANGE("System-Created Entry",TRUE);`
- codeunit/Codeunit60.txt:54 [data_or_transaction] `SalesLine2.SETRANGE(Type,SalesLine2.Type::"G/L Account");`
- codeunit/Codeunit60.txt:55 [data_or_transaction] `SalesLine2.SETRANGE("No.",CustPostingGr."Service Charge Acc.");`
- codeunit/Codeunit60.txt:56 [data_or_transaction, branch] `IF SalesLine2.FINDSET(TRUE,FALSE) THEN`
- codeunit/Codeunit60.txt:57 [branch] `REPEAT`
- codeunit/Codeunit60.txt:58 [data_or_transaction] `SalesLine2.VALIDATE("Unit Price",0);`
- codeunit/Codeunit60.txt:62 [branch] `UNTIL SalesLine2.NEXT = 0;`
- codeunit/Codeunit60.txt:65 [data_or_transaction] `SalesLine2.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit60.txt:66 [data_or_transaction] `SalesLine2.SETRANGE("Document No.","Document No.");`
- codeunit/Codeunit60.txt:67 [data_or_transaction] `SalesLine2.SETFILTER(Type,'<>0');`
- codeunit/Codeunit60.txt:68 [branch] `IF SalesLine2.FINDFIRST THEN;`
- codeunit/Codeunit60.txt:77 [branch] `IF NOT TemporaryHeader THEN`
- codeunit/Codeunit60.txt:80 [branch] `IF SalesHeader."Posting Date" = 0D THEN`
- codeunit/Codeunit60.txt:82 [branch] `ELSE`
- codeunit/Codeunit60.txt:88 [branch] `IF CustInvDisc."Service Charge" <> 0 THEN BEGIN`
- codeunit/Codeunit60.txt:89 [data_or_transaction] `CustPostingGr.TESTFIELD("Service Charge Acc.");`
- codeunit/Codeunit60.txt:90 [branch] `IF SalesHeader."Currency Code" = '' THEN`
- codeunit/Codeunit60.txt:92 [branch] `ELSE`
- codeunit/Codeunit60.txt:94 [branch] `IF TemporaryHeader THEN`
- codeunit/Codeunit60.txt:96 [branch] `IF NOT TempServiceChargeLine.ISEMPTY THEN BEGIN`
- codeunit/Codeunit60.txt:99 [branch] `IF SalesHeader."Prices Including VAT" THEN`
- codeunit/Codeunit60.txt:100 [data_or_transaction] `SalesLine2.VALIDATE(`
- codeunit/Codeunit60.txt:105 [branch] `ELSE`
- codeunit/Codeunit60.txt:106 [data_or_transaction] `SalesLine2.VALIDATE("Unit Price",CustInvDisc."Service Charge");`
- codeunit/Codeunit60.txt:108 [branch] `END ELSE BEGIN`
- codeunit/Codeunit60.txt:110 [data_or_transaction] `SalesLine2.SETRANGE("Document Type","Document Type");`
- codeunit/Codeunit60.txt:111 [data_or_transaction] `SalesLine2.SETRANGE("Document No.","Document No.");`
- codeunit/Codeunit60.txt:114 [branch] `IF TemporaryHeader THEN`
- codeunit/Codeunit60.txt:119 [data_or_transaction] `SalesLine2.VALIDATE("No.",CustPostingGr."Service Charge Acc.");`
- codeunit/Codeunit60.txt:121 [data_or_transaction] `SalesLine2.VALIDATE(Quantity,1);`
- codeunit/Codeunit60.txt:125 [data_or_transaction] `SalesLine2.VALIDATE("Return Qty. to Receive",SalesLine2.Quantity)`
- codeunit/Codeunit60.txt:126 [branch] `ELSE`
- codeunit/Codeunit60.txt:127 [data_or_transaction] `SalesLine2.VALIDATE("Qty. to Ship",SalesLine2.Quantity);`
- codeunit/Codeunit60.txt:128 [branch] `IF SalesHeader."Prices Including VAT" THEN`
- codeunit/Codeunit60.txt:129 [data_or_transaction] `SalesLine2.VALIDATE(`
- codeunit/Codeunit60.txt:134 [branch] `ELSE`
- codeunit/Codeunit60.txt:135 [data_or_transaction] `SalesLine2.VALIDATE("Unit Price",CustInvDisc."Service Charge");`
- codeunit/Codeunit60.txt:139 [branch] `END ELSE`
- codeunit/Codeunit60.txt:140 [data_or_transaction, branch] `IF TempServiceChargeLine.FINDSET(FALSE,FALSE) THEN`
- codeunit/Codeunit60.txt:141 [branch] `REPEAT`
- codeunit/Codeunit60.txt:142 [branch] `IF (TempServiceChargeLine."Shipment No." = '') AND (TempServiceChargeLine."Qty. Shipped Not Invoiced" = 0) THEN BEGIN`
- codeunit/Codeunit60.txt:144 [data_or_transaction] `SalesLine2.DELETE(TRUE);`
- codeunit/Codeunit60.txt:146 [branch] `UNTIL TempServiceChargeLine.NEXT = 0;`
- codeunit/Codeunit60.txt:148 [branch] `IF CustInvDiscRecExists(SalesHeader."Invoice Disc. Code") THEN BEGIN`
- codeunit/Codeunit60.txt:149 [branch] `IF InvDiscBase <> ChargeBase THEN`
- codeunit/Codeunit60.txt:155 [branch] `IF NOT TemporaryHeader THEN`

### Codeunit 60 / CustInvDiscRecExists
Source: codeunit/Codeunit60.txt
- codeunit/Codeunit60.txt:173 [data_or_transaction] `CustInvDisc.SETRANGE(Code,InvDiscCode);`

### Codeunit 60 / CalculateWithSalesHeader
Source: codeunit/Codeunit60.txt

### Codeunit 60 / CalculateIncDiscForHeader
Source: codeunit/Codeunit60.txt
- codeunit/Codeunit60.txt:195 [branch] `IF NOT SalesSetup."Calc. Inv. Discount" THEN`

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
- Page 42 / Post: IF=1, CASE=0, diagnostics=[]
- Page 42 / UpdateAllowed: IF=1, CASE=0, diagnostics=[]
- Page 42 / FillKMKPajak: IF=1, CASE=0, diagnostics=[]
- Page 42 / CheckVatKurs: IF=5, CASE=0, diagnostics=[]
- Page 42 / ActionPostInvoiceClick: IF=18, CASE=0, diagnostics=[]
- Page 42 / ActionPostShipClick: IF=10, CASE=0, diagnostics=[]
- Page 42 / UpdateKodeTransaksiCustomer: IF=2, CASE=0, diagnostics=[]
- Page 42 / ValidateKodeTransaksiStatus: IF=4, CASE=1, diagnostics=[]
- Page 42 / SetKomisiSemesteran: IF=1, CASE=0, diagnostics=[]
- Page 42 / CutOffAkhirTahun: IF=5, CASE=0, diagnostics=[]
- Page 42 / CheckDeptMAS: IF=5, CASE=0, diagnostics=[]
- Page 42 / LastReceiptDate: IF=1, CASE=0, diagnostics=[]
- Page 42 / CheckTipeFranco: IF=2, CASE=0, diagnostics=[]
- Page 42 / CheckBlockStockTake: IF=11, CASE=0, diagnostics=[]
- Page 42 / CheckECommerce: IF=1, CASE=0, diagnostics=[]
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
- Codeunit 82 / Code: IF=4, CASE=0, diagnostics=[]
- Codeunit 82 / GetReport: IF=2, CASE=0, diagnostics=[]
- Codeunit 82 / PrintReport: IF=1, CASE=1, diagnostics=[]
- Codeunit 82 / DoSendReportAsEmail: IF=0, CASE=1, diagnostics=[]
- Codeunit 82 / SaveReportAsPdf: IF=1, CASE=1, diagnostics=[]
- Codeunit 82 / ConfirmationMessage: IF=1, CASE=0, diagnostics=[]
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
- Codeunit 60 / CalculateInvoiceDiscount: IF=16, CASE=0, diagnostics=[]
- Codeunit 60 / CalculateIncDiscForHeader: IF=1, CASE=0, diagnostics=[]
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

## Guarded ledger/record effects (static provenance, not execution)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines -> Table 252.TESTFIELD [guards: unavailable] (target source line 5467, static only)
- Codeunit 80:213 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD [guards: unavailable] (target source line 4586, static only)
- Codeunit 80:213 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD [guards: unavailable] (target source line 4587, static only)
- Codeunit 80:213 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD [guards: unavailable] (target source line 4594, static only)
- Codeunit 80:255 -> Codeunit 80.CheckWarehouse -> Table 14.TESTFIELD [guards: unavailable] (target source line 4849, static only)
- Codeunit 80:272 -> Codeunit 80.CheckWarehouse -> Table 14.TESTFIELD [guards: unavailable] (target source line 4849, static only)
- Codeunit 80:454 -> Codeunit 60 -> Table 92.TESTFIELD [guards: unavailable] (target source line 89, static only)
- Codeunit 80:972 -> Codeunit 80.PostJobContractLine -> Table 37.TESTFIELD [guards: unavailable] (target source line 5872, static only)
- Codeunit 80:972 -> Codeunit 80.PostJobContractLine -> Table 37.TESTFIELD [guards: unavailable] (target source line 5874, static only)
- Codeunit 80:972 -> Codeunit 80.PostJobContractLine -> Table 37.TESTFIELD [guards: unavailable] (target source line 5875, static only)
- Codeunit 80:2899 -> Codeunit 80.PostItemChargePerOrder -> Table 37.TESTFIELD [guards: (if_true: NOT JobContractLine) AND (if_true: (Type = Type::Item) AND SalesHeader.Invoice) AND (if_true: (ItemChargeSalesLine."Qty. to Invoice" <> 0) OR
                   (ABS(ItemChargeSalesLine."Qty. Assigned") < ABS(ItemChargeSalesLine."Quantity Invoiced")))] (target source line 2934, static only)
- Codeunit 80:2899 -> Codeunit 80.PostItemChargePerOrder -> Table 37.TESTFIELD [guards: (if_true: NOT JobContractLine) AND (if_true: (Type = Type::Item) AND SalesHeader.Invoice) AND (if_true: (ItemChargeSalesLine."Qty. to Invoice" <> 0) OR
                   (ABS(ItemChargeSalesLine."Qty. Assigned") < ABS(ItemChargeSalesLine."Quantity Invoiced")))] (target source line 2935, static only)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines -> Table 252.TESTFIELD [guards: (if_true: QtyType = QtyType::Invoicing)] (target source line 5467, static only)
- Codeunit 80:3955 -> Codeunit 80.InvoiceRounding -> Table 4.TESTFIELD [guards: (if_false: RoundingLineInserted) AND (if_true: LastLineRetrieved AND SalesSetup."Invoice Rounding")] (target source line 3759, static only)
- Codeunit 80:3955 -> Codeunit 80.InvoiceRounding -> Table 92.TESTFIELD [guards: (if_false: RoundingLineInserted) AND (if_true: LastLineRetrieved AND SalesSetup."Invoice Rounding")] (target source line 3770, static only)
- Codeunit 80:4090 -> Codeunit 80.TestDeleteHeader -> Table 242.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3998, static only)
- Codeunit 80:4770 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD [guards: (if_true: QtyLeftToAssign)] (target source line 4586, static only)
- Codeunit 80:4770 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD [guards: (if_true: QtyLeftToAssign)] (target source line 4587, static only)
- Codeunit 80:4770 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD [guards: (if_true: QtyLeftToAssign)] (target source line 4594, static only)
- Codeunit 60:17 -> Codeunit 60.CalculateInvoiceDiscount -> Table 92.TESTFIELD [guards: unavailable] (target source line 89, static only)
- Codeunit 82:94 -> Codeunit 82.PrintReport -> Table 77.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 142, static only)
- Codeunit 82:99 -> Codeunit 82.PrintReport -> Table 77.TESTFIELD [guards: (if_true: Invoice)] (target source line 142, static only)
- Codeunit 82:109 -> Codeunit 82.PrintReport -> Table 77.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 142, static only)
- Codeunit 82:116 -> Codeunit 82.PrintReport -> Table 77.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 142, static only)
- Codeunit 82:121 -> Codeunit 82.PrintReport -> Table 77.TESTFIELD [guards: (if_true: Invoice)] (target source line 142, static only)
- Codeunit 82:131 -> Codeunit 82.PrintReport -> Table 77.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 142, static only)
- Codeunit 5763:132 -> Codeunit 5763.PostSourceDocument -> Table 36.VALIDATE [guards: no_enclosing_branch_identified] (target source line 361, static only)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (target source line 926, static only)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (target source line 931, static only)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (target source line 938, static only)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (target source line 940, static only)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 900.MODIFY [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (target source line 955, static only)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (target source line 974, static only)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (target source line 976, static only)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine -> Table 37.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (target source line 977, static only)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Purchase Line")] (target source line 1001, static only)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Purchase Line")] (target source line 1003, static only)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Purchase Line")] (target source line 1010, static only)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Purchase Line")] (target source line 1012, static only)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Purchase Line")] (target source line 1035, static only)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Purchase Line")] (target source line 1037, static only)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine -> Table 39.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Purchase Line")] (target source line 1038, static only)
- Codeunit 5763:328 -> Codeunit 5763.HandleTransferLine -> Table 5741.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Transfer Line")] (target source line 1061, static only)
- Codeunit 5763:328 -> Codeunit 5763.HandleTransferLine -> Table 5741.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Transfer Line")] (target source line 1076, static only)
- Codeunit 5763:328 -> Codeunit 5763.HandleTransferLine -> Table 5741.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Transfer Line")] (target source line 1077, static only)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Service Line")] (target source line 1101, static only)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Service Line")] (target source line 1104, static only)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Service Line")] (target source line 1105, static only)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Service Line")] (target source line 1126, static only)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Service Line")] (target source line 1127, static only)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine -> Table 5902.VALIDATE [guards: (case_arm: WhseShptLine2."Source Type" = DATABASE::"Service Line")] (target source line 1128, static only)
- Codeunit 5763:399 -> Codeunit 5763.PrintReport -> Table 77.TESTFIELD [guards: ambiguous_same_line_or_overlapping_branches] (target source line 504, static only)
- Codeunit 5763:403 -> Codeunit 5763.PrintReport -> Table 77.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Sales Line") AND (if_true: Print) AND (if_true: "Source Document" = "Source Document"::"Sales Order") AND (if_true: Invoice)] (target source line 504, static only)
- Codeunit 5763:434 -> Codeunit 5763.PrintReport -> Table 77.TESTFIELD [guards: ambiguous_same_line_or_overlapping_branches] (target source line 504, static only)
- Codeunit 5763:438 -> Codeunit 5763.PrintReport -> Table 77.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Purchase Line") AND (if_true: Print) AND (if_true: "Source Document" = "Source Document"::"Purchase Return Order") AND (if_true: Invoice)] (target source line 504, static only)
- Codeunit 5763:485 -> Codeunit 5763.PrintReport -> Table 77.TESTFIELD [guards: ambiguous_same_line_or_overlapping_branches] (target source line 504, static only)
- Codeunit 5763:489 -> Codeunit 5763.PrintReport -> Table 77.TESTFIELD [guards: (case_arm: "Source Type" = DATABASE::"Service Line") AND (if_true: Print) AND (if_true: "Source Document" = "Source Document"::"Service Order") AND (if_true: Invoice)] (target source line 504, static only)
- Codeunit 5763:1235 -> Codeunit 5763.code -> Table 7320.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 105, static only)
- Codeunit 5763:1235 -> Codeunit 5763.code -> Table 7320.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 107, static only)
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
- Codeunit 60:185 -> Codeunit 60.CalculateInvoiceDiscount -> Table 92.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 89, static only)
- Codeunit 60:200 -> Codeunit 60.CalculateInvoiceDiscount -> Table 92.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 89, static only)

## Callsite path conditions (static branch containment only)
- Page 42:2034 -> "Sales-Post (Y/N [(if_true: ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) AND (if_false: ApprovalMgt.TestSalesPrepayment(Rec)) AND (if_false: ApprovalMgt.TestSalesPayment(Rec))] (static containment, satisfiability unknown)
- Page 42:2034 -> Page 42.Post [(if_true: ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader)) AND (if_false: ApprovalMgt.TestSalesPrepayment(Rec)) AND (if_false: ApprovalMgt.TestSalesPayment(Rec))] (static containment, satisfiability unknown)
- Page 42:2137 -> "Sales-Post (Y/N [(if_true: ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader)) AND (if_false: ApprovalMgt.TestSalesPrepayment(Rec)) AND (if_false: ApprovalMgt.TestSalesPayment(Rec))] (static containment, satisfiability unknown)
- Page 42:2137 -> Page 42.Post [(if_true: ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader)) AND (if_false: ApprovalMgt.TestSalesPrepayment(Rec)) AND (if_false: ApprovalMgt.TestSalesPayment(Rec))] (static containment, satisfiability unknown)
- Codeunit 80:2835 -> Codeunit 80.ShouldPostWhseJnlLine [ambiguous branch association]
- Codeunit 80:2836 -> Codeunit 80.CreateWhseJnlLine [ambiguous branch association]
- Codeunit 80:2845 -> Codeunit 80.TransferReservToItemJnlLine [(if_true: NOT JobContractLine) AND (if_true: QtyToBeShippedBase <> 0) AND (if_false: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])] (static containment, satisfiability unknown)
- Codeunit 80:2878 -> Codeunit 7301 [(if_true: NOT JobContractLine) AND (if_true: PostWhseJnlLine) AND (if_true: TempWhseJnlLine2.FINDSET)] (static containment, satisfiability unknown)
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
- Codeunit 82:78 -> "Sales-Post" [(if_false: SalesSetup."Post & Print with Job Queue" AND NOT SendReportAsEmail)] (static containment, satisfiability unknown)
- Codeunit 82:79 -> Codeunit 82.GetReport [(if_false: SalesSetup."Post & Print with Job Queue" AND NOT SendReportAsEmail)] (static containment, satisfiability unknown)
- Codeunit 82:99 -> Codeunit 82.PrintReport [(if_true: Invoice)] (static containment, satisfiability unknown)
- Codeunit 82:121 -> Codeunit 82.PrintReport [(if_true: Invoice)] (static containment, satisfiability unknown)
- Codeunit 82:144 -> Codeunit 82.DoSendReportAsEmail [(if_true: SendReportAsEmail)] (static containment, satisfiability unknown)
- Codeunit 5763:86 -> Codeunit 5763.CheckItemTrkgPicked [(if_true: Location."Require Pick" AND ("Shipping Advice" = "Shipping Advice"::Complete))] (static containment, satisfiability unknown)
- Codeunit 5763:324 -> Codeunit 5763.HandleSalesLine [(case_arm: WhseShptLine2."Source Type" = DATABASE::"Sales Line")] (static containment, satisfiability unknown)
- Codeunit 5763:326 -> Codeunit 5763.HandlePurchaseLine [(case_arm: WhseShptLine2."Source Type" = DATABASE::"Purchase Line")] (static containment, satisfiability unknown)
- Codeunit 5763:328 -> Codeunit 5763.HandleTransferLine [(case_arm: WhseShptLine2."Source Type" = DATABASE::"Transfer Line")] (static containment, satisfiability unknown)
- Codeunit 5763:330 -> Codeunit 5763.HandleServiceLine [(case_arm: WhseShptLine2."Source Type" = DATABASE::"Service Line")] (static containment, satisfiability unknown)
- Codeunit 5763:399 -> Codeunit 5763.PrintReport [ambiguous branch association]
- Codeunit 5763:403 -> Codeunit 5763.PrintReport [(case_arm: "Source Type" = DATABASE::"Sales Line") AND (if_true: Print) AND (if_true: "Source Document" = "Source Document"::"Sales Order") AND (if_true: Invoice)] (static containment, satisfiability unknown)
- Codeunit 5763:434 -> Codeunit 5763.PrintReport [ambiguous branch association]
- Codeunit 5763:438 -> Codeunit 5763.PrintReport [(case_arm: "Source Type" = DATABASE::"Purchase Line") AND (if_true: Print) AND (if_true: "Source Document" = "Source Document"::"Purchase Return Order") AND (if_true: Invoice)] (static containment, satisfiability unknown)
- Codeunit 5763:485 -> Codeunit 5763.PrintReport [ambiguous branch association]
- Codeunit 5763:489 -> Codeunit 5763.PrintReport [(case_arm: "Source Type" = DATABASE::"Service Line") AND (if_true: Print) AND (if_true: "Source Document" = "Source Document"::"Service Order") AND (if_true: Invoice)] (static containment, satisfiability unknown)
- Codeunit 5763:729 -> Codeunit 5763.CreateWhseJnlLine [(if_true: Location."Bin Mandatory")] (static containment, satisfiability unknown)
- Codeunit 5763:735 -> Codeunit 7301 [(if_true: Location."Bin Mandatory") AND (if_true: TempWhseJnlLine2.FIND('-'))] (static containment, satisfiability unknown)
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
- Codeunit 60:148 -> Codeunit 60.CustInvDiscRecExists [ambiguous branch association]

## Cross-object dispatch to target record inventory (not proven execution)
- Codeunit 80:454 -> Codeunit 60.calculateinvoicediscount -> Table 92.TESTFIELD (target line 89, inventory only)

## Local callsite to callee record effects (static evidence only)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines -> Table 252.TESTFIELD (callee line 5467, not executed-path proof)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5481, not executed-path proof)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5483, not executed-path proof)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5495, not executed-path proof)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5498, not executed-path proof)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5500, not executed-path proof)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5504, not executed-path proof)
- Codeunit 80:160 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5505, not executed-path proof)
- Codeunit 80:213 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD (callee line 4586, not executed-path proof)
- Codeunit 80:213 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD (callee line 4587, not executed-path proof)
- Codeunit 80:213 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD (callee line 4594, not executed-path proof)
- Codeunit 80:255 -> Codeunit 80.CheckWarehouse -> Table 14.TESTFIELD (callee line 4849, not executed-path proof)
- Codeunit 80:272 -> Codeunit 80.CheckWarehouse -> Table 14.TESTFIELD (callee line 4849, not executed-path proof)
- Codeunit 80:972 -> Codeunit 80.PostJobContractLine -> Table 37.TESTFIELD (callee line 5872, not executed-path proof)
- Codeunit 80:972 -> Codeunit 80.PostJobContractLine -> Table 37.TESTFIELD (callee line 5874, not executed-path proof)
- Codeunit 80:972 -> Codeunit 80.PostJobContractLine -> Table 37.TESTFIELD (callee line 5875, not executed-path proof)
- Codeunit 80:2899 -> Codeunit 80.PostItemChargePerOrder -> Table 37.TESTFIELD (callee line 2934, not executed-path proof)
- Codeunit 80:2899 -> Codeunit 80.PostItemChargePerOrder -> Table 37.TESTFIELD (callee line 2935, not executed-path proof)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines -> Table 252.TESTFIELD (callee line 5467, not executed-path proof)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5481, not executed-path proof)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5483, not executed-path proof)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5495, not executed-path proof)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5498, not executed-path proof)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5500, not executed-path proof)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5504, not executed-path proof)
- Codeunit 80:3845 -> Codeunit 80.CreatePrepaymentLines -> None.VALIDATE (callee line 5505, not executed-path proof)
- Codeunit 80:3955 -> Codeunit 80.InvoiceRounding -> Table 4.TESTFIELD (callee line 3759, not executed-path proof)
- Codeunit 80:3955 -> Codeunit 80.InvoiceRounding -> Table 92.TESTFIELD (callee line 3770, not executed-path proof)
- Codeunit 80:4090 -> Codeunit 80.TestDeleteHeader -> Table 242.TESTFIELD (callee line 3998, not executed-path proof)
- Codeunit 80:4770 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD (callee line 4586, not executed-path proof)
- Codeunit 80:4770 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD (callee line 4587, not executed-path proof)
- Codeunit 80:4770 -> Codeunit 80.CopyAndCheckItemCharge -> Table 37.TESTFIELD (callee line 4594, not executed-path proof)
- Codeunit 60:17 -> Codeunit 60.CalculateInvoiceDiscount -> None.TESTFIELD (callee line 47, not executed-path proof)
- Codeunit 60:17 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 58, not executed-path proof)
- Codeunit 60:17 -> Codeunit 60.CalculateInvoiceDiscount -> Table 92.TESTFIELD (callee line 89, not executed-path proof)
- Codeunit 60:17 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 100, not executed-path proof)
- Codeunit 60:17 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 106, not executed-path proof)
- Codeunit 60:17 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 119, not executed-path proof)
- Codeunit 60:17 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 121, not executed-path proof)
- Codeunit 60:17 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 125, not executed-path proof)
- Codeunit 60:17 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 127, not executed-path proof)
- Codeunit 60:17 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 129, not executed-path proof)
- Codeunit 60:17 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 135, not executed-path proof)
- Codeunit 60:17 -> Codeunit 60.CalculateInvoiceDiscount -> None.DELETE (callee line 144, not executed-path proof)
- Codeunit 82:94 -> Codeunit 82.PrintReport -> Table 77.TESTFIELD (callee line 142, not executed-path proof)
- Codeunit 82:99 -> Codeunit 82.PrintReport -> Table 77.TESTFIELD (callee line 142, not executed-path proof)
- Codeunit 82:109 -> Codeunit 82.PrintReport -> Table 77.TESTFIELD (callee line 142, not executed-path proof)
- Codeunit 82:116 -> Codeunit 82.PrintReport -> Table 77.TESTFIELD (callee line 142, not executed-path proof)
- Codeunit 82:121 -> Codeunit 82.PrintReport -> Table 77.TESTFIELD (callee line 142, not executed-path proof)
- Codeunit 82:131 -> Codeunit 82.PrintReport -> Table 77.TESTFIELD (callee line 142, not executed-path proof)
- Codeunit 5763:132 -> Codeunit 5763.PostSourceDocument -> Table 36.VALIDATE (callee line 361, not executed-path proof)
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
- Codeunit 5763:399 -> Codeunit 5763.PrintReport -> Table 77.TESTFIELD (callee line 504, not executed-path proof)
- Codeunit 5763:403 -> Codeunit 5763.PrintReport -> Table 77.TESTFIELD (callee line 504, not executed-path proof)
- Codeunit 5763:434 -> Codeunit 5763.PrintReport -> Table 77.TESTFIELD (callee line 504, not executed-path proof)
- Codeunit 5763:438 -> Codeunit 5763.PrintReport -> Table 77.TESTFIELD (callee line 504, not executed-path proof)
- Codeunit 5763:485 -> Codeunit 5763.PrintReport -> Table 77.TESTFIELD (callee line 504, not executed-path proof)
- Codeunit 5763:489 -> Codeunit 5763.PrintReport -> Table 77.TESTFIELD (callee line 504, not executed-path proof)
- Codeunit 5763:1235 -> Codeunit 5763.code -> Table 7320.TESTFIELD (callee line 105, not executed-path proof)
- Codeunit 5763:1235 -> Codeunit 5763.code -> Table 7320.TESTFIELD (callee line 107, not executed-path proof)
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
- Codeunit 60:185 -> Codeunit 60.CalculateInvoiceDiscount -> None.TESTFIELD (callee line 47, not executed-path proof)
- Codeunit 60:185 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 58, not executed-path proof)
- Codeunit 60:185 -> Codeunit 60.CalculateInvoiceDiscount -> Table 92.TESTFIELD (callee line 89, not executed-path proof)
- Codeunit 60:185 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 100, not executed-path proof)
- Codeunit 60:185 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 106, not executed-path proof)
- Codeunit 60:185 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 119, not executed-path proof)
- Codeunit 60:185 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 121, not executed-path proof)
- Codeunit 60:185 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 125, not executed-path proof)
- Codeunit 60:185 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 127, not executed-path proof)
- Codeunit 60:185 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 129, not executed-path proof)
- Codeunit 60:185 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 135, not executed-path proof)
- Codeunit 60:185 -> Codeunit 60.CalculateInvoiceDiscount -> None.DELETE (callee line 144, not executed-path proof)
- Codeunit 60:200 -> Codeunit 60.CalculateInvoiceDiscount -> None.TESTFIELD (callee line 47, not executed-path proof)
- Codeunit 60:200 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 58, not executed-path proof)
- Codeunit 60:200 -> Codeunit 60.CalculateInvoiceDiscount -> Table 92.TESTFIELD (callee line 89, not executed-path proof)
- Codeunit 60:200 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 100, not executed-path proof)
- Codeunit 60:200 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 106, not executed-path proof)
- Codeunit 60:200 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 119, not executed-path proof)
- Codeunit 60:200 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 121, not executed-path proof)
- Codeunit 60:200 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 125, not executed-path proof)
- Codeunit 60:200 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 127, not executed-path proof)
- Codeunit 60:200 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 129, not executed-path proof)
- Codeunit 60:200 -> Codeunit 60.CalculateInvoiceDiscount -> None.VALIDATE (callee line 135, not executed-path proof)
- Codeunit 60:200 -> Codeunit 60.CalculateInvoiceDiscount -> None.DELETE (callee line 144, not executed-path proof)

## Typed record operations (explicit receivers only)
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
- codeunit/Codeunit80.txt:2934 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:2935 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:3071 SalesShptLine.TESTFIELD => Table 111 (typed_record)
- codeunit/Codeunit80.txt:3131 ReturnRcptLine.TESTFIELD => Table 6661 (typed_record)
- codeunit/Codeunit80.txt:3353 GenPostingSetup.TESTFIELD => Table 252 (typed_record)
- codeunit/Codeunit80.txt:3379 GenPostingSetup.TESTFIELD => Table 252 (typed_record)
- codeunit/Codeunit80.txt:3406 GenPostingSetup.TESTFIELD => Table 252 (typed_record)
- codeunit/Codeunit80.txt:3414 GenPostingSetup.TESTFIELD => Table 252 (typed_record)
- codeunit/Codeunit80.txt:3535 Currency.TESTFIELD => Table 4 (typed_record)
- codeunit/Codeunit80.txt:3759 Currency.TESTFIELD => Table 4 (typed_record)
- codeunit/Codeunit80.txt:3770 CustPostingGr.TESTFIELD => Table 92 (typed_record)
- codeunit/Codeunit80.txt:3998 SourceCodeSetup.TESTFIELD => Table 242 (typed_record)
- codeunit/Codeunit80.txt:4166 BlanketOrderSalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:4167 BlanketOrderSalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:4168 BlanketOrderSalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:4586 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:4587 SalesLine2.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:4594 SalesLine2.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:4849 Location.TESTFIELD => Table 14 (typed_record)
- codeunit/Codeunit80.txt:5467 GenPostingSetup.TESTFIELD => Table 252 (typed_record)
- codeunit/Codeunit80.txt:5481 TempPrepmtSalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5483 TempPrepmtSalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5495 TempPrepmtSalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5498 TempPrepmtSalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5500 TempPrepmtSalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5504 TempPrepmtSalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5505 TempPrepmtSalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit80.txt:5872 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:5874 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:5875 SalesLine.TESTFIELD => Table 37 (typed_record)
- codeunit/Codeunit80.txt:5891 SalesHeader.TESTFIELD => Table 36 (typed_record)
- codeunit/Codeunit80.txt:5892 SalesHeader.TESTFIELD => Table 36 (typed_record)
- codeunit/Codeunit80.txt:5893 SalesLine.TESTFIELD => Table 37 (typed_record)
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
- codeunit/Codeunit82.txt:142 ReportSelection.TESTFIELD => Table 77 (typed_record)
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
- codeunit/Codeunit60.txt:47 SalesHeader.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit60.txt:58 SalesLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit60.txt:89 CustPostingGr.TESTFIELD => Table 92 (typed_record)
- codeunit/Codeunit60.txt:100 SalesLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit60.txt:106 SalesLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit60.txt:119 SalesLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit60.txt:121 SalesLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit60.txt:125 SalesLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit60.txt:127 SalesLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit60.txt:129 SalesLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit60.txt:135 SalesLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit60.txt:144 SalesLine2.DELETE => None (unresolved_record_receiver)

## Branch-associated source effects (static containment, not executed paths)
- page/Page42.txt:1808 [if_true @1807] CurrPage.EDITABLE = FALSE => ERROR(Text000);
- page/Page42.txt:1920 [if_true @1919] (recCurrExch."VAT Relational Exch Rate Amt" = 0) => ERROR('Kurs VAT masih kosong');
- page/Page42.txt:1924 [if_true @1923] ("KMK No." = '') OR ("KMK Date" = 0D) => ERROR('KMK No. atau KMK Date masih kosong');
- page/Page42.txt:1968 [if_true @1967] "Code Transaction" <> '04' => ERROR(TextErr01,'<=','04');
- page/Page42.txt:1973 [if_true @1972] "Code Transaction" <> '03' => ERROR(TextErr01,'>','03');
- page/Page42.txt:1986 [if_true @1984] tSL.FINDFIRST => ERROR('Item No. masih kosong pada line no '+FORMAT(tSL."Line No."));
- page/Page42.txt:1998 [if_true @1996] tSL.FINDFIRST => ERROR('Resource No. masih kosong pada line no '+FORMAT(tSL."Line No."));
- page/Page42.txt:2009 [if_true @2007] tSL.FINDFIRST => ERROR('Tidak Bisa Proses Invoice Karena Insentif Tambahan Pada Baris '+FORMAT(tSL."Line No.")+', Quantity to Invoice-nya 0.');
- page/Page42.txt:2021 [if_true @2019] tSL.FINDFIRST => ERROR('"Qty. to Invoice" tidak boleh lebih dari "Qty. Shipped". (Line No. : '+FORMAT(tSL."Line No.")+')');
- page/Page42.txt:2029 [if_true @2028] ApprovalMgt.TestSalesPrepayment(Rec) => ERROR(STRSUBSTNO(Text001,"Document Type","No."))
- page/Page42.txt:2032 [if_true @2031] ApprovalMgt.TestSalesPayment(Rec) => ERROR(STRSUBSTNO(Text002,"Document Type","No."))
- page/Page42.txt:2094 [if_true @2092] tSL.FINDFIRST => ERROR('Item No. masih kosong pada line no '+FORMAT(tSL."Line No."));
- page/Page42.txt:2106 [if_true @2104] tSL.FINDFIRST => ERROR('Resource No. masih kosong pada line no '+FORMAT(tSL."Line No."));
- page/Page42.txt:2121 [if_true @2120] Vsalesperson.FINDFIRST => ERROR('Status Sales Person '+Vsalesperson.Code+', Blocked');
- page/Page42.txt:2129 [if_true @2128] ApprovalMgt.TestSalesPrepayment(Rec) => ERROR(STRSUBSTNO(Text001,"Document Type","No."))
- page/Page42.txt:2132 [if_true @2131] ApprovalMgt.TestSalesPayment(Rec) => ERROR(STRSUBSTNO(Text002,"Document Type","No."))
- page/Page42.txt:2150 [if_true @2148] LCustomer.GET(PCode) => IF CONFIRM('Kode transaksi di Master Customer akan diupdate juga. Lanjutkan ?') THEN
- page/Page42.txt:2157 [if_false @2148] LCustomer.GET(PCode) => ERROR('Customer tidak ditemukan ... ');
- page/Page42.txt:2175 [if_true @2174] NOT ItemVariantTransaksi.GET('',PCode) => ERROR('Kode Transaksi salah ... ');
- page/Page42.txt:2181 [if_true @2180] NOT ItemVariantStatus.GET('',PCode) => ERROR('Kode Status salah ... ');
- page/Page42.txt:2234 [if_true @2230] tSL.FINDFIRST => ERROR('Proses tidak dapat digunakan, karena sedang dalam proses CUT OFF Akhir tahun');
- page/Page42.txt:2248 [if_true @2247] ("Shortcut Dimension 1 Code" = '') => ERROR('Dept. Code masih kosong');
- page/Page42.txt:2261 [if_true @2250] NOT ("No." IN ['371-16-01582']) => ERROR('Dept Code kepala 4 baru digunakan mulai 2 Jan 2017');}
- page/Page42.txt:2271 [if_true @2250] NOT ("No." IN ['371-16-01582']) => ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');
- page/Page42.txt:2282 [if_true @2250] NOT ("No." IN ['371-16-01582']) => ERROR('Dept Code %1 hanya bisa dipakai di tahun 2018',recSalesHeader."Shortcut Dimension 1 Code");
- page/Page42.txt:2291 [if_true @2287] ("Posting Date" > 010119D)
                AND
                ("Shortcut Dimension 1 Code" IN ['411 => ERROR('Dept Code %1 hanya bisa dipakai di tahun 2018',"Shortcut Dimension 1 Code");
- page/Page42.txt:2297 [if_true @2293] ("Posting Date" > 010117D)
                AND
                (("Shortcut Dimension 1 Code" >= '301 => ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');
- page/Page42.txt:2333 [if_true @2332] ("Tipe Franco" = "Tipe Franco"::Jabodetabek) OR ("Tipe Franco" = "Tipe Franco"::"Franco Jkt") => ERROR('Maaf, Tipe Franco Jabodetabek dan Franco JKT tidak boleh dipilih');
- page/Page42.txt:2336 [if_true @2335] ("Ship-to Post Code" = '00000') => ERROR('Ship to Post Code %1 tidak diperbolehkan ',"Ship-to Post Code");
- page/Page42.txt:2377 [if_true @2360] SalesLine.FINDFIRST => ERROR('Item ' + FORMAT(SalesLine."No.")
- page/Page42.txt:2383 [if_true @2360] SalesLine.FINDFIRST => ERROR('Item ' + FORMAT(SalesLine."No.")
- page/Page42.txt:2390 [if_true @2360] SalesLine.FINDFIRST => ERROR('Item ' + FORMAT(SalesLine."No.")
- page/Page42.txt:2402 [if_true @2399] tblItem.GET(SalesLine."No.") => ERROR('Item ' + FORMAT(SalesLine."No.")
- page/Page42.txt:2416 [if_true @2410] tblItem.GET(SalesLine."No.") => ERROR('Item ' + FORMAT(SalesLine."No.")
- page/Page42.txt:2422 [if_true @2410] tblItem.GET(SalesLine."No.") => ERROR('Item ' + FORMAT(SalesLine."No.")
- page/Page42.txt:2429 [if_true @2426] tblItem."Item Category Code" IN [
                          '104-91000'
                         ] => ERROR('Item ' + FORMAT(SalesLine."No.")
- page/Page42.txt:2441 [if_true @2437] SalesLine."Location Code" IN ['CKGx'] => ERROR('Item ' + FORMAT(SalesLine."No.")
- page/Page42.txt:2449 [if_true @2446] tblItem.GET(SalesLine."No.") => ERROR('Item ' + FORMAT(SalesLine."No.")
- page/Page42.txt:2460 [if_true @2446] tblItem.GET(SalesLine."No.") => ERROR('Item ' + FORMAT(SalesLine."No.")
- page/Page42.txt:2469 [if_true @2466] tblItem."Item Category Code" IN [
                           '104-91000'
                          ] => ERROR('Item ' + FORMAT(SalesLine."No.")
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
- codeunit/Codeunit82.txt:201 [if_true @200] NOT EXISTS(ServerAttachmentFilePath) => ERROR(ServerSaveAsPdfFailedErr);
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
- codeunit/Codeunit60.txt:58 [if_true @56] SalesLine2.FINDSET(TRUE,FALSE) => SalesLine2.VALIDATE("Unit Price",0);
- codeunit/Codeunit60.txt:89 [if_true @88] CustInvDisc."Service Charge" <> 0 => CustPostingGr.TESTFIELD("Service Charge Acc.");
- codeunit/Codeunit60.txt:100 [if_true @99] SalesHeader."Prices Including VAT" => SalesLine2.VALIDATE(
- codeunit/Codeunit60.txt:106 [if_false @99] SalesHeader."Prices Including VAT" => SalesLine2.VALIDATE("Unit Price",CustInvDisc."Service Charge");
- codeunit/Codeunit60.txt:119 [if_false @96] NOT TempServiceChargeLine.ISEMPTY => SalesLine2.VALIDATE("No.",CustPostingGr."Service Charge Acc.");
- codeunit/Codeunit60.txt:121 [if_false @96] NOT TempServiceChargeLine.ISEMPTY => SalesLine2.VALIDATE(Quantity,1);
- codeunit/Codeunit60.txt:125 [if_true @122] SalesLine2."Document Type" IN
               [SalesLine2."Document Type"::"Return Order",SalesLine2. => SalesLine2.VALIDATE("Return Qty. to Receive",SalesLine2.Quantity)
- codeunit/Codeunit60.txt:127 [if_false @122] SalesLine2."Document Type" IN
               [SalesLine2."Document Type"::"Return Order",SalesLine2. => SalesLine2.VALIDATE("Qty. to Ship",SalesLine2.Quantity);
- codeunit/Codeunit60.txt:129 [if_true @128] SalesHeader."Prices Including VAT" => SalesLine2.VALIDATE(
- codeunit/Codeunit60.txt:135 [if_false @128] SalesHeader."Prices Including VAT" => SalesLine2.VALIDATE("Unit Price",CustInvDisc."Service Charge");
- codeunit/Codeunit7301.txt:100 [if_true @99] Location."Directed Put-away and Pick" => WhseEntry.Quantity := "Qty. (Absolute)" * Sign;
- codeunit/Codeunit7301.txt:104 [if_false @99] Location."Directed Put-away and Pick" => WhseEntry.Quantity := "Qty. (Absolute, Base)" * Sign;
- codeunit/Codeunit7301.txt:265 [if_true @264] WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.") => ERROR(Text001,"Serial No.");
- codeunit/Codeunit7301.txt:270 [if_true @267] ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt.") => TESTFIELD("Expiration Date");
- codeunit/Codeunit7301.txt:273 [if_true @272] (ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate) => TESTFIELD("Expiration Date",ExistingExpDate)

## Procedure-local source order (not runtime execution order)
### Page 42 / Post
Source: page/Page42.txt
- L1800 [conditional_branch] IF "Job Queue Status" = "Job Queue Status"::"Scheduled for Posting" THEN

### Page 42 / UpdateAllowed
Source: page/Page42.txt
- L1807 [conditional_branch] IF CurrPage.EDITABLE = FALSE THEN
- L1808 [validation] ERROR(Text000);

### Page 42 / SelltoCustomerNoOnAfterValidat
Source: page/Page42.txt
- L1824 [conditional_branch] IF GETFILTER("Sell-to Customer No.") = xRec."Sell-to Customer No." THEN
- L1825 [conditional_branch] IF "Sell-to Customer No." <> xRec."Sell-to Customer No." THEN

### Page 42 / FillKMKPajak
Source: page/Page42.txt
- L1888 [conditional_branch] IF recCurrExch.FINDFIRST THEN BEGIN
- L1892 [conditional_branch] ELSE BEGIN

### Page 42 / CheckVatKurs
Source: page/Page42.txt
- L1914 [conditional_branch] IF "Posting Date" > D THEN BEGIN
- L1915 [conditional_branch] IF("Currency Code" <> '') THEN BEGIN
- L1918 [conditional_branch] IF recCurrExch.FINDFIRST THEN BEGIN
- L1919 [conditional_branch] IF (recCurrExch."VAT Relational Exch Rate Amt" = 0) THEN
- L1920 [validation] ERROR('Kurs VAT masih kosong');
- L1923 [conditional_branch] IF ("KMK No." = '') OR ("KMK Date" = 0D) THEN BEGIN
- L1924 [validation] ERROR('KMK No. atau KMK Date masih kosong');

### Page 42 / ActionPostInvoiceClick
Source: page/Page42.txt
- L1950 [conditional_branch] IF tCust.GET("Sell-to Customer No.") THEN
- L1951 [conditional_branch] IF (tCust."VAT Bus. Posting Group" = 'BUMN') THEN BEGIN
- L1955 [conditional_branch] IF tSL.FINDFIRST THEN REPEAT
- L1956 [conditional_branch] IF tSL.Quantity<>0 THEN
- L1958 [conditional_branch] IF "Currency Factor" <> 0 THEN
- L1960 [conditional_branch] ELSE
- L1965 [conditional_branch] IF (tmpTotalNilai <= 10000000) THEN
- L1967 [conditional_branch] IF "Code Transaction" <> '04' THEN
- L1968 [validation] ERROR(TextErr01,'<=','04');
- L1970 [conditional_branch] ELSE
- L1972 [conditional_branch] IF "Code Transaction" <> '03' THEN
- L1973 [validation] ERROR(TextErr01,'>','03');
- L1979 [conditional_branch] IF ("No." <> '') THEN BEGIN
- L1984 [conditional_branch] IF tSL.FINDFIRST THEN REPEAT
- L1985 [conditional_branch] IF tSL."No." = '' THEN
- L1986 [validation] ERROR('Item No. masih kosong pada line no '+FORMAT(tSL."Line No."));
- L1991 [conditional_branch] IF ("No." <> '') THEN BEGIN
- L1996 [conditional_branch] IF tSL.FINDFIRST THEN REPEAT
- L1997 [conditional_branch] IF tSL."No." = '' THEN
- L1998 [validation] ERROR('Resource No. masih kosong pada line no '+FORMAT(tSL."Line No."));
- L2003 [conditional_branch] IF ("No." <> '') THEN BEGIN
- L2007 [conditional_branch] IF tSL.FINDFIRST THEN REPEAT
- L2008 [conditional_branch] IF (tSL."Qty. to Invoice" = 0) AND (tSL."Insentif Tambahan Line Amount" > 0) THEN
- L2009 [validation] ERROR('Tidak Bisa Proses Invoice Karena Insentif Tambahan Pada Baris '+FORMAT(tSL."Line No.")+', Quantity to Invoice-nya 0.');
- L2015 [conditional_branch] IF ("No." <> '') THEN BEGIN
- L2019 [conditional_branch] IF tSL.FINDFIRST THEN REPEAT
- L2020 [conditional_branch] IF (tSL."Qty. to Invoice" > tSL."Quantity Shipped") THEN
- L2021 [validation] ERROR('"Qty. to Invoice" tidak boleh lebih dari "Qty. Shipped". (Line No. : '+FORMAT(tSL."Line No.")+')');
- L2026 [validation] TESTFIELD("Promised Delivery Date");
- L2027 [conditional_branch] IF ApprovalMgt.PrePostApprovalCheck(Rec, PurchaseHeader) THEN BEGIN
- L2028 [conditional_branch] IF ApprovalMgt.TestSalesPrepayment(Rec) THEN
- L2029 [validation] ERROR(STRSUBSTNO(Text001,"Document Type","No."))
- L2030 [conditional_branch] ELSE BEGIN
- L2031 [conditional_branch] IF ApprovalMgt.TestSalesPayment(Rec) THEN
- L2032 [validation] ERROR(STRSUBSTNO(Text002,"Document Type","No."))
- L2033 [conditional_branch] ELSE
- L2044 [conditional_branch] IF SlsLine.FIND('-') THEN

### Page 42 / ActionPostShipClick
Source: page/Page42.txt
- L2077 [conditional_branch] {IF ("No." <> '') THEN BEGIN
- L2080 [conditional_branch] IF tSL.FINDFIRST THEN REPEAT
- L2081 [conditional_branch] IF (tSL."Location Code" = 'MK') AND (tSL."Qty. to Ship" > 0) THEN
- L2082 [validation] ERROR(Text0005, FORMAT(tSL."Line No."));
- L2087 [conditional_branch] IF ("No." <> '') THEN BEGIN
- L2092 [conditional_branch] IF tSL.FINDFIRST THEN REPEAT
- L2093 [conditional_branch] IF tSL."No." = '' THEN
- L2094 [validation] ERROR('Item No. masih kosong pada line no '+FORMAT(tSL."Line No."));
- L2099 [conditional_branch] IF ("No." <> '') THEN BEGIN
- L2104 [conditional_branch] IF tSL.FINDFIRST THEN REPEAT
- L2105 [conditional_branch] IF tSL."No." = '' THEN
- L2106 [validation] ERROR('Resource No. masih kosong pada line no '+FORMAT(tSL."Line No."));
- L2111 [conditional_branch] IF NOT ( vSL."Location Code" = 'PLG') THEN
- L2116 [conditional_branch] IF vSL.FINDFIRST THEN
- L2120 [conditional_branch] IF Vsalesperson.FINDFIRST THEN
- L2121 [validation] ERROR('Status Sales Person '+Vsalesperson.Code+', Blocked');
- L2124 [validation] TESTFIELD("Promised Delivery Date");
- L2127 [conditional_branch] IF ApprovalMgt.PrePostApprovalCheck(Rec,PurchaseHeader) THEN BEGIN
- L2128 [conditional_branch] IF ApprovalMgt.TestSalesPrepayment(Rec) THEN
- L2129 [validation] ERROR(STRSUBSTNO(Text001,"Document Type","No."))
- L2130 [conditional_branch] ELSE BEGIN
- L2131 [conditional_branch] IF ApprovalMgt.TestSalesPayment(Rec) THEN
- L2132 [validation] ERROR(STRSUBSTNO(Text002,"Document Type","No."))
- L2133 [conditional_branch] ELSE

### Page 42 / UpdateKodeTransaksiCustomer
Source: page/Page42.txt
- L2148 [conditional_branch] IF LCustomer.GET(PCode) THEN
- L2150 [validation, conditional_branch] IF CONFIRM('Kode transaksi di Master Customer akan diupdate juga. Lanjutkan ?') THEN
- L2156 [conditional_branch] ELSE
- L2157 [validation] ERROR('Customer tidak ditemukan ... ');

### Page 42 / ValidateKodeTransaksiStatus
Source: page/Page42.txt
- L2166 [conditional_branch] CASE PItemVariantType OF
- L2171 [conditional_branch] IF VATBusinessPostingGroup.GET("VAT Bus. Posting Group") THEN
- L2173 [conditional_branch] IF VATBusinessPostingGroup."Tax Type" <> 0 THEN //selain foreign
- L2174 [conditional_branch] IF NOT ItemVariantTransaksi.GET('',PCode) THEN
- L2175 [validation] ERROR('Kode Transaksi salah ... ');
- L2180 [conditional_branch] IF NOT ItemVariantStatus.GET('',PCode) THEN
- L2181 [validation] ERROR('Kode Status salah ... ');

### Page 42 / CheckZoneCode
Source: page/Page42.txt
- L2191 [conditional_branch] IF "KPC Zone Code" <> '' THEN BEGIN
- L2192 [conditional_branch] IF KPCZone.GET("KPC Zone Code") THEN
- L2193 [conditional_branch] IF KPCZone."Area Code" <> "Shortcut Dimension 2 Code" THEN
- L2194 [validation] ERROR('Area Code untuk ' + "KPC Zone Code" + ' seharusnya ' + KPCZone."Area Code");

### Page 42 / SetKomisiSemesteran
Source: page/Page42.txt
- L2203 [conditional_branch] IF UserMgt.GetSalesFilter IN ['MAS JKT','KPC DAERAH'] THEN BEGIN

### Page 42 / CutOffAkhirTahun
Source: page/Page42.txt
- L2215 [conditional_branch] IF ("No." <> '') THEN
- L2218 [conditional_branch] IF ("Posting Date" < DateFilter) THEN
- L2225 [conditional_branch] IF (proses = 'whs') THEN
- L2227 [conditional_branch] IF (proses = 'nwhs') THEN
- L2230 [conditional_branch] IF tSL.FINDFIRST THEN
- L2232 [conditional_branch] IF NOT( tSL."Location Code" IN ['SA','SY']) THEN
- L2234 [validation] ERROR('Proses tidak dapat digunakan, karena sedang dalam proses CUT OFF Akhir tahun');

### Page 42 / CheckDeptMAS
Source: page/Page42.txt
- L2247 [conditional_branch] IF ("Shortcut Dimension 1 Code" = '') THEN
- L2248 [validation] ERROR('Dept. Code masih kosong');
- L2250 [conditional_branch] IF NOT ("No." IN ['371-16-01582']) THEN
- L2260 [conditional_branch] IF recSalesHeader.COUNT > 0 THEN
- L2261 [validation] ERROR('Dept Code kepala 4 baru digunakan mulai 2 Jan 2017');}
- L2270 [conditional_branch] IF recSalesHeader.COUNT > 0 THEN
- L2271 [validation] ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');
- L2280 [conditional_branch] IF recSalesHeader.FINDFIRST THEN BEGIN
- L2281 [conditional_branch] IF (recSalesHeader."Posting Date" > 010119D)  THEN
- L2282 [validation] ERROR('Dept Code %1 hanya bisa dipakai di tahun 2018',recSalesHeader."Shortcut Dimension 1 Code");
- L2285 [conditional_branch] IF ("Responsibility Center" IN ['MAS JKT','KPC DAERAH','HYPER','E-COMM']) THEN
- L2291 [validation] ERROR('Dept Code %1 hanya bisa dipakai di tahun 2018',"Shortcut Dimension 1 Code");
- L2297 [validation] ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');

### Page 42 / LastReceiptDate
Source: page/Page42.txt
- L2312 [conditional_branch] {IF SalesShipmentHeader.FINDLAST THEN BEGIN
- L2318 [conditional_branch] IF SalesShipmentHeader.FINDFIRST THEN BEGIN
- L2321 [conditional_branch] IF (SalesShipmentHeader."Customer Receipt Date"<>0D) AND (SalesShipmentHeader."Customer Receipt Date">LastDate) THEN

### Page 42 / CheckTipeFranco
Source: page/Page42.txt
- L2332 [conditional_branch] IF("Tipe Franco" = "Tipe Franco"::Jabodetabek) OR ("Tipe Franco" = "Tipe Franco"::"Franco Jkt") THEN
- L2333 [validation] ERROR('Maaf, Tipe Franco Jabodetabek dan Franco JKT tidak boleh dipilih');
- L2335 [conditional_branch] IF("Ship-to Post Code" = '00000') THEN
- L2336 [validation] ERROR('Ship to Post Code %1 tidak diperbolehkan ',"Ship-to Post Code");

### Page 42 / CheckBlockStockTake
Source: page/Page42.txt
- L2347 [conditional_branch] IF ("No." <> '') THEN BEGIN
- L2356 [conditional_branch] IF CreateWhseShipment THEN
- L2358 [conditional_branch] ELSE SalesLine.SETFILTER("Qty. to Ship", '<>0');
- L2360 [conditional_branch] IF SalesLine.FINDFIRST THEN
- L2362 [conditional_branch] IF SalesLine."Location Code" = 'PLGx' THEN
- L2364 [conditional_branch] IF tblItem.GET(SalesLine."No.") THEN
- L2377 [validation] ERROR('Item ' + FORMAT(SalesLine."No.")
- L2382 [conditional_branch] { IF COPYSTR(tblItem."Item Category Code", 1 ,3) IN ['999'] THEN
- L2383 [validation] ERROR('Item ' + FORMAT(SalesLine."No.")
- L2390 [validation] ERROR('Item ' + FORMAT(SalesLine."No.")
- L2397 [conditional_branch] IF  SalesLine."Location Code" = 'PTCx' THEN
- L2399 [conditional_branch] IF tblItem.GET(SalesLine."No.") THEN
- L2402 [validation] ERROR('Item ' + FORMAT(SalesLine."No.")
- L2408 [conditional_branch] IF SalesLine."Location Code" = 'STRx' THEN
- L2410 [conditional_branch] IF tblItem.GET(SalesLine."No.") THEN
- L2416 [validation] ERROR('Item ' + FORMAT(SalesLine."No.")
- L2421 [conditional_branch] { IF COPYSTR(tblItem."Item Category Code", 1 ,3) IN ['999'] THEN
- L2422 [validation] ERROR('Item ' + FORMAT(SalesLine."No.")
- L2429 [validation] ERROR('Item ' + FORMAT(SalesLine."No.")
- L2437 [conditional_branch] IF SalesLine."Location Code" IN ['CKGx'] THEN
- L2439 [conditional_branch] {IF SalesLine."No." IN ['PSN15','PSN15/3S','PSN25','PSN25/3S'] THEN
- L2441 [validation] ERROR('Item ' + FORMAT(SalesLine."No.")
- L2446 [conditional_branch] IF tblItem.GET(SalesLine."No.") THEN
- L2448 [conditional_branch] {IF COPYSTR(tblItem."Item Category Code", 1 ,3) IN ['999'] THEN
- L2449 [validation] ERROR('Item ' + FORMAT(SalesLine."No.")
- L2460 [validation] ERROR('Item ' + FORMAT(SalesLine."No.")
- L2469 [validation] ERROR('Item ' + FORMAT(SalesLine."No.")

### Page 42 / CheckECommerce
Source: page/Page42.txt
- L2485 [conditional_branch] IF TODAY >= 090119D THEN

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

### Codeunit 82 / Code
Source: codeunit/Codeunit82.txt
- L50 [conditional_branch] CASE "Document Type" OF
- L54 [conditional_branch] IF Selection = 0 THEN
- L62 [conditional_branch] IF Selection = 0 THEN
- L67 [conditional_branch] ELSE
- L68 [validation, conditional_branch] IF NOT CONFIRM(ConfirmationMessage,FALSE,"Document Type") THEN
- L75 [conditional_branch] IF SalesSetup."Post & Print with Job Queue" AND NOT SendReportAsEmail THEN
- L77 [conditional_branch] ELSE BEGIN
- L81 [transaction_boundary] COMMIT;

### Codeunit 82 / GetReport
Source: codeunit/Codeunit82.txt
- L88 [conditional_branch] CASE "Document Type" OF
- L91 [conditional_branch] IF Ship THEN BEGIN
- L96 [conditional_branch] IF Invoice THEN BEGIN
- L104 [conditional_branch] IF "Last Posting No." = '' THEN
- L106 [conditional_branch] ELSE
- L113 [conditional_branch] IF Receive THEN BEGIN
- L118 [conditional_branch] IF Invoice THEN BEGIN
- L126 [conditional_branch] IF "Last Posting No." = '' THEN
- L128 [conditional_branch] ELSE

### Codeunit 82 / PrintReport
Source: codeunit/Codeunit82.txt
- L142 [validation] ReportSelection.TESTFIELD("Report ID");
- L143 [conditional_branch] IF SendReportAsEmail THEN
- L145 [conditional_branch] ELSE
- L146 [conditional_branch] CASE ReportUsage OF

### Codeunit 82 / DoSendReportAsEmail
Source: codeunit/Codeunit82.txt
- L169 [conditional_branch] CASE ReportId OF
- L174 [conditional_branch] ELSE

### Codeunit 82 / SaveReportAsPdf
Source: codeunit/Codeunit82.txt
- L186 [conditional_branch] CASE ReportUsage OF
- L200 [conditional_branch] IF NOT EXISTS(ServerAttachmentFilePath) THEN
- L201 [validation] ERROR(ServerSaveAsPdfFailedErr);

### Codeunit 82 / ConfirmationMessage
Source: codeunit/Codeunit82.txt
- L208 [conditional_branch] IF SendReportAsEmail THEN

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

### Codeunit 60 / CalculateInvoiceDiscount
Source: codeunit/Codeunit60.txt
- L47 [validation] SalesHeader.TESTFIELD("Customer Posting Group");
- L56 [conditional_branch] IF SalesLine2.FINDSET(TRUE,FALSE) THEN
- L58 [record_update] SalesLine2.VALIDATE("Unit Price",0);
- L68 [conditional_branch] IF SalesLine2.FINDFIRST THEN;
- L77 [conditional_branch] IF NOT TemporaryHeader THEN
- L80 [conditional_branch] IF SalesHeader."Posting Date" = 0D THEN
- L82 [conditional_branch] ELSE
- L88 [conditional_branch] IF CustInvDisc."Service Charge" <> 0 THEN BEGIN
- L89 [validation] CustPostingGr.TESTFIELD("Service Charge Acc.");
- L90 [conditional_branch] IF SalesHeader."Currency Code" = '' THEN
- L92 [conditional_branch] ELSE
- L94 [conditional_branch] IF TemporaryHeader THEN
- L96 [conditional_branch] IF NOT TempServiceChargeLine.ISEMPTY THEN BEGIN
- L99 [conditional_branch] IF SalesHeader."Prices Including VAT" THEN
- L100 [record_update] SalesLine2.VALIDATE(
- L105 [conditional_branch] ELSE
- L106 [record_update] SalesLine2.VALIDATE("Unit Price",CustInvDisc."Service Charge");
- L108 [conditional_branch] END ELSE BEGIN
- L114 [conditional_branch] IF TemporaryHeader THEN
- L119 [record_update] SalesLine2.VALIDATE("No.",CustPostingGr."Service Charge Acc.");
- L121 [record_update] SalesLine2.VALIDATE(Quantity,1);
- L125 [record_update] SalesLine2.VALIDATE("Return Qty. to Receive",SalesLine2.Quantity)
- L126 [conditional_branch] ELSE
- L127 [record_update] SalesLine2.VALIDATE("Qty. to Ship",SalesLine2.Quantity);
- L128 [conditional_branch] IF SalesHeader."Prices Including VAT" THEN
- L129 [record_update] SalesLine2.VALIDATE(
- L134 [conditional_branch] ELSE
- L135 [record_update] SalesLine2.VALIDATE("Unit Price",CustInvDisc."Service Charge");
- L139 [conditional_branch] END ELSE
- L140 [conditional_branch] IF TempServiceChargeLine.FINDSET(FALSE,FALSE) THEN
- L142 [conditional_branch] IF (TempServiceChargeLine."Shipment No." = '') AND (TempServiceChargeLine."Qty. Shipped Not Invoiced" = 0) THEN BEGIN
- L144 [record_delete] SalesLine2.DELETE(TRUE);
- L148 [conditional_branch] IF CustInvDiscRecExists(SalesHeader."Invoice Disc. Code") THEN BEGIN
- L149 [conditional_branch] IF InvDiscBase <> ChargeBase THEN
- L155 [conditional_branch] IF NOT TemporaryHeader THEN

### Codeunit 60 / CalculateIncDiscForHeader
Source: codeunit/Codeunit60.txt
- L195 [conditional_branch] IF NOT SalesSetup."Calc. Inv. Discount" THEN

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
### Conditional Branch (2336)
- page/Page42.txt:29 IF (UserMgt.GetSalesFilter() <> '') THEN BEGIN
- page/Page42.txt:32 IF tmpFlag THEN SETFILTER("Shortcut Dimension 2 Code", UserMgt.GetUserKpcZone);
- page/Page42.txt:103 IF "Responsibility Center" <> 'KPC DAERAH' THEN
- page/Page42.txt:113 IF SlsLine.FINDFIRST THEN
- page/Page42.txt:153 IF Rec_RespCenter."Enable SO Sales Chrg Amt" THEN
- page/Page42.txt:155 IF Status = Status::Open THEN
- page/Page42.txt:161 ELSE
- page/Page42.txt:162 IF Status = Status::Released THEN
- page/Page42.txt:169 ELSE
- page/Page42.txt:181 IF SlsLine.FINDFIRST THEN
- page/Page42.txt:339 IF (IsDtm = TRUE) AND ("Shipment No. DTS Mall ID" = '') THEN
- page/Page42.txt:353 IF ("VAT Bus. Posting Group" IN['NON PKP','PKP','WAPU','BUMN']) AND ("VAT Registration No." = '') THEN
- page/Page42.txt:358 IF("Dept/Div Beban Ongkir" = '') THEN
- page/Page42.txt:360 IF("Tipe Franco" = "Tipe Franco"::" ") THEN
- page/Page42.txt:369 IF SalesLine.FINDFIRST THEN
- page/Page42.txt:371 IF (SalesLine."Sales Charge Line Amount" <> 0) OR (SalesLine."Insentif Tambahan Line Amount" <> 0) THEN
- page/Page42.txt:380 IF SalesLine.FINDFIRST THEN REPEAT
- page/Page42.txt:383 IF (TotalAmountIncludingVAT = 0) THEN
- page/Page42.txt:393 IF lRec_RespCenter.GET("Responsibility Center") THEN BEGIN
- page/Page42.txt:394 IF (lRec_RespCenter."Warning Sales Charge") AND ("Sales Charge Amount" = 0) THEN
- page/Page42.txt:396 IF "No Charge" = FALSE THEN
- page/Page42.txt:403 IF "External Doc. Required" THEN
- page/Page42.txt:404 IF "External Document No." = '' THEN
- page/Page42.txt:409 IF "Promised Delivery Date" <= "Order Date" THEN
- page/Page42.txt:412 IF "Tipe FP." = "Tipe FP."::" " THEN
- Further observations appear in source-level reconstruction above.
### Ledger Reference (55)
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
- codeunit/Codeunit22.txt:2419 IF ValueEntry."Item Ledger Entry Type" = ValueEntry."Item Ledger Entry Type"::Transfer THEN
- Further observations appear in source-level reconstruction above.
### Record Delete (1)
- codeunit/Codeunit60.txt:144 SalesLine2.DELETE(TRUE);
### Record Insert (3)
- codeunit/Codeunit80.txt:756 ReturnRcptHeader.INSERT(TRUE);
- codeunit/Codeunit12.txt:2306 INSERT(TRUE);
- codeunit/Codeunit12.txt:2321 INSERT(TRUE);
### Record Update (83)
- page/Page42.txt:1070 VALIDATE("Shortcut Dimension 1 Code","Shortcut Dimension 1 Code");
- codeunit/Codeunit80.txt:90 VALIDATE("Currency Code");
- codeunit/Codeunit80.txt:94 VALIDATE("Document Date",PostingDate);
- codeunit/Codeunit80.txt:543 GLEntry.VALIDATE(GLEntry.Amount,(GLEntry.Amount + beamaterai));
- codeunit/Codeunit80.txt:544 GLEntry.VALIDATE(GLEntry."Debit Amount",(GLEntry."Debit Amount" + beamaterai));
- codeunit/Codeunit80.txt:3780 VALIDATE(Type,Type::"G/L Account");
- codeunit/Codeunit80.txt:3782 VALIDATE("No.",CustPostingGr."Invoice Rounding Account");
- codeunit/Codeunit80.txt:3783 VALIDATE(Quantity,1);
- codeunit/Codeunit80.txt:3785 VALIDATE("Return Qty. to Receive",Quantity)
- codeunit/Codeunit80.txt:3787 VALIDATE("Qty. to Ship",Quantity);
- codeunit/Codeunit80.txt:3789 VALIDATE("Unit Price",InvoiceRoundingAmount)
- codeunit/Codeunit80.txt:3791 VALIDATE(
- codeunit/Codeunit80.txt:3797 VALIDATE("Amount Including VAT",InvoiceRoundingAmount);
- codeunit/Codeunit80.txt:5431 VALIDATE("Qty. to Invoice","Qty. Shipped Not Invoiced");
- codeunit/Codeunit80.txt:5481 TempPrepmtSalesLine.VALIDATE(
- codeunit/Codeunit80.txt:5483 TempPrepmtSalesLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");
- codeunit/Codeunit80.txt:5495 TempPrepmtSalesLine.VALIDATE(Type,TempPrepmtSalesLine.Type::"G/L Account")
- codeunit/Codeunit80.txt:5498 TempPrepmtSalesLine.VALIDATE("No.",GenPostingSetup."Sales Prepayments Account");
- codeunit/Codeunit80.txt:5500 TempPrepmtSalesLine.VALIDATE(Quantity,-1);
- codeunit/Codeunit80.txt:5504 TempPrepmtSalesLine.VALIDATE("Unit Price","Prepmt Amt to Deduct");
- codeunit/Codeunit80.txt:5505 TempPrepmtSalesLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");
- codeunit/Codeunit80.txt:5898 TempICGenJnlLine.VALIDATE("Posting Date",SalesHeader."Posting Date");
- codeunit/Codeunit80.txt:5905 TempICGenJnlLine.VALIDATE("Account Type",TempICGenJnlLine."Account Type"::"IC Partner");
- codeunit/Codeunit80.txt:5906 TempICGenJnlLine.VALIDATE("Account No.",SalesLine."IC Partner Code");
- codeunit/Codeunit80.txt:5916 TempICGenJnlLine.VALIDATE("Bal. Account Type",TempICGenJnlLine."Bal. Account Type"::"G/L Account");
- Further observations appear in source-level reconstruction above.
### State Transition (32)
- page/Page42.txt:508 Status := Status::"Pending Prepayment";
- codeunit/Codeunit80.txt:483 ICHandledInboxTransaction.Status := ICHandledInboxTransaction.Status::Posted;
- codeunit/Codeunit80.txt:2775 ItemJnlLine.Quantity := -QtyToBeShipped;
- codeunit/Codeunit80.txt:3215 ItemJnlLine.Quantity := QtyToBeShipped;
- codeunit/Codeunit80.txt:3465 InvPostingBuffer[2].Quantity :=
- codeunit/Codeunit80.txt:3926 SalesLine.Quantity := SalesLineQty;
- codeunit/Codeunit80.txt:5213 SalesLine.Quantity := SalesLine.Quantity - QtyToAssign;
- codeunit/Codeunit80.txt:5702 Quantity := SalesOrderLine.Quantity;
- codeunit/Codeunit80.txt:6617 AsmHeader.Status := AsmHeader.Status::Open;
- codeunit/Codeunit5763.txt:544 WhseShptLine2.Status := WhseShptLine2.CalcStatusShptLine;
- codeunit/Codeunit5763.txt:677 Quantity := WhseShptLine."Qty. to Ship";
- codeunit/Codeunit12.txt:4335 GLEntry.Quantity := 0;
- codeunit/Codeunit22.txt:246 Quantity := "Quantity (Base)";
- codeunit/Codeunit22.txt:631 Quantity := QtyBase;
- codeunit/Codeunit22.txt:781 CapLedgEntry.Quantity := Qty;
- codeunit/Codeunit22.txt:1182 Quantity := "Quantity (Base)";
- codeunit/Codeunit22.txt:1767 NewItemLedgEntry.Quantity := -AppliedQty;
- codeunit/Codeunit22.txt:1906 ItemLedgEntry.Quantity := -Quantity;
- codeunit/Codeunit22.txt:1909 ItemLedgEntry.Quantity := Quantity;
- codeunit/Codeunit22.txt:2084 PhysInvtLedgEntry.Quantity := Quantity;
- codeunit/Codeunit22.txt:2160 ItemApplnEntry.Quantity := ItemApplnEntry.Quantity + Quantity;
- codeunit/Codeunit22.txt:2176 ItemApplnEntry.Quantity := Quantity;
- codeunit/Codeunit22.txt:3064 Quantity := Signed(NewQuantity);
- codeunit/Codeunit22.txt:3805 NewItemLedgEntry.Quantity := -OldItemLedgEntry.Quantity;
- codeunit/Codeunit22.txt:4741 Quantity := SignFactor * TempTrackingSpecification."Qty. to Handle";
- Further observations appear in source-level reconstruction above.
### Transaction Boundary (7)
- codeunit/Codeunit80.txt:440 COMMIT;
- codeunit/Codeunit80.txt:459 COMMIT;
- codeunit/Codeunit80.txt:464 ArchiveUnpostedOrder; // has a COMMIT;
- codeunit/Codeunit80.txt:6082 COMMIT;
- codeunit/Codeunit82.txt:81 COMMIT;
- codeunit/Codeunit5763.txt:114 COMMIT;
- codeunit/Codeunit5763.txt:129 COMMIT;
### Validation (393)
- page/Page42.txt:341 ERROR(TextErr03);
- page/Page42.txt:347 ERROR('Kolom KTP/Passport No. tidak boleh kosong.');
- page/Page42.txt:354 ERROR('Kolom VAT Registration No. tidak boleh kosong.');
- page/Page42.txt:359 ERROR('Maaf, Dept/Div Beban Ongkir masih kosong ');
- page/Page42.txt:361 ERROR('Maaf, Silakan pilih Tipe Franco Tujuan atau Gudang ');
- page/Page42.txt:372 ERROR(Text006);
- page/Page42.txt:384 ERROR('Total Amount Incl. VAT tidak boleh 0');
- page/Page42.txt:398 ERROR('Sales Charge Amount can not be blank.');
- page/Page42.txt:405 ERROR('External Document No. harus diisi');
- page/Page42.txt:410 ERROR('Promise Delivery Date harus lebih dari Order Date');
- page/Page42.txt:413 ERROR('Tipe FP. harus diisi');
- page/Page42.txt:416 ERROR('Salesperson Code harus diisi');
- page/Page42.txt:419 ERROR('Payment Terms Code harus diisi');
- page/Page42.txt:423 ERROR('Ship-to Post Code harus diisi');
- page/Page42.txt:425 ERROR('Department Code harus diisi');
- page/Page42.txt:440 ERROR('"Appl.-to Item Entry" untuk Item No. "%1" harus diisi...', SalesLine."No.")
- page/Page42.txt:447 IF NOT CONFIRM(TextErr02) THEN
- page/Page42.txt:452 ERROR('MK 35155 tidak bisa digunakan untuk Dept. Code 364');
- page/Page42.txt:459 ERROR('"Tax Invoice No. Series" Harus blank..')
- page/Page42.txt:464 ERROR('"Tax Invoice No. Series" Harus Diisi..');
- page/Page42.txt:467 ERROR('"VAT Bus. Posting Group" Harus diisi');
- page/Page42.txt:474 TESTFIELD("Tipe FP.");
- page/Page42.txt:480 ERROR('Pilih Partial atau Non Partial');
- page/Page42.txt:484 TESTFIELD("Tipe Franco");
- page/Page42.txt:497 ERROR('Status Sales Person '+Vsalesperson.Code+', Blocked');
- Further observations appear in source-level reconstruction above.

## Cross-object and local dispatch edges
- Page 42:472 → Page 42.CheckZoneCode (local)
- Page 42:776 → Page 42.CheckDeptMAS (local)
- Page 42:777 → Page 42.CheckTipeFranco (local)
- Page 42:778 → Page 42.CutOffAkhirTahun (local)
- Page 42:816 → Page 42.CheckBlockStockTake (local)
- Page 42:895 → "Sales-Post + Print Invoice" (symbolic_unresolved)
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
- Codeunit 5763:21 → Codeunit 5763.CheckDeptMAS (local)
- Codeunit 12:29 → Codeunit 12.RunWithCheck (local)
- Codeunit 22:28 → Codeunit 22.RunWithCheck (local)
- Page 42:2034 → "Sales-Post (Y/N (symbolic_unresolved)
- Page 42:2034 → Page 42.Post (local)
- Page 42:2065 → Page 42.CutOffAkhirTahun (local)
- Page 42:2067 → Page 42.CheckTipeFranco (local)
- Page 42:2137 → "Sales-Post (Y/N (symbolic_unresolved)
- Page 42:2137 → Page 42.Post (local)
- Page 42:2507 → Page 42.UpdateKodeTransaksiCustomer (local)
- Page 42:2507 → Page 42.ValidateKodeTransaksiStatus (local)
- Codeunit 80:2693 → Codeunit 80.GetCountryCode (local)
- Codeunit 80:2835 → Codeunit 80.ShouldPostWhseJnlLine (local)
- Codeunit 80:2836 → Codeunit 80.CreateWhseJnlLine (local)
- Codeunit 80:2845 → Codeunit 80.TransferReservToItemJnlLine (local)
- Codeunit 80:2878 → Codeunit 7301 (typed_variable)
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
- Codeunit 60:17 → Codeunit 60.CalculateInvoiceDiscount (local)
- Codeunit 82:78 → "Sales-Post" (symbolic_unresolved)
- Codeunit 82:79 → Codeunit 82.GetReport (local)
- Codeunit 82:94 → Codeunit 82.PrintReport (local)
- Codeunit 82:99 → Codeunit 82.PrintReport (local)
- Codeunit 82:109 → Codeunit 82.PrintReport (local)
- Codeunit 82:116 → Codeunit 82.PrintReport (local)
- Codeunit 82:121 → Codeunit 82.PrintReport (local)
- Codeunit 82:131 → Codeunit 82.PrintReport (local)
- Codeunit 82:144 → Codeunit 82.DoSendReportAsEmail (local)
- Codeunit 82:168 → Codeunit 82.SaveReportAsPdf (local)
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
- Codeunit 60:148 → Codeunit 60.CustInvDiscRecExists (local)
- Codeunit 60:185 → Codeunit 60.CalculateInvoiceDiscount (local)
- Codeunit 60:200 → Codeunit 60.CalculateInvoiceDiscount (local)

## Source-order evidence links
- Adjacent source observations (not CFG or runtime reachability): 3561

## Source traversal limitations
- Traversal truncated: false
- Unresolved targets: 0
- Discovered procedures in loaded objects: 501
- Visited procedures: 501
- Pending nodes at cap: 0
- Source statements line-verified: 3961
- Invalid source evidence: 0
- Variable-typed and event-based dispatch may not resolve statically.

## Coverage metrics
- Source nodes visited: 509
- Source call edges: 4314
- Source statements: 3961
- Unresolved source nodes: 0
- Discovered procedures: 501
- Visited procedures: 501
- Pending at cap: 0
- Source lines verified: 3961

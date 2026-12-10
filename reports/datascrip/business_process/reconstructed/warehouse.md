# Warehouse

Status: PARTIAL SOURCE-LEVEL RECONSTRUCTION; full control-flow coverage and runtime verification pending.

## Provenance
Source commit: 5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d
Source ZIP SHA256: d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86
Global fingerprint: 9fe850b617324e1c45a9a997f1acaff553c0acfee077e0494468344452582607
Candidate fingerprint: dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f

## Candidate evidence

### Codeunit 7307
Candidate: candidates/Codeunit_7307.md
Source object: codeunit/Codeunit7307.txt
Candidate SHA256: 7bb0a026b20cdcdd1c9524e8ffd2129cc110bbced11442cc4190d7b7f1ab064a
Trace excerpts (not yet source-line verified):
- > transaction commit, or actual business outcome.
- - Maximum call depth: `5`
- - CALL edges: `297`
- - Procedures with condition analysis: `231`
- | Call edges | 297 |
- | Unresolved call targets | 0 |
- | Source effect commit | 4 |
- | Source effect error | 37 |
- ## 3. Procedure call paths
- - Call path: Codeunit 7307.CalcBreakBulkQtyToPlace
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

## Gaps
Missing candidates: none
Branch semantics, ledger effects, document state changes, COMMIT and error paths require original C/AL source-line review.
Static traces do not prove runtime execution.

## Source-level reconstruction
Every statement below is anchored to the original C/AL export. Reachability is static, not runtime execution.

### Codeunit 7307 / object scope
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:81 [data_or_transaction] `WhseActivLine.SETRANGE("Activity Type",WhseActivLine."Activity Type");`
- codeunit/Codeunit7307.txt:82 [data_or_transaction] `WhseActivLine.SETRANGE("No.",WhseActivLine."No.");`
- codeunit/Codeunit7307.txt:83 [data_or_transaction] `WhseActivLine.SETFILTER("Qty. to Handle (Base)",'<>0');`
- codeunit/Codeunit7307.txt:84 [data_or_transaction, branch] `IF NOT WhseActivLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:85 [data_or_transaction] `ERROR(Text003);`
- codeunit/Codeunit7307.txt:102 [data_or_transaction, branch] `IF WhseActivLine.FIND('-') THEN BEGIN`
- codeunit/Codeunit7307.txt:104 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:108 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit7307.txt:111 [branch] `UNTIL WhseActivLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:116 [data_or_transaction, branch] `IF WhseActivLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:117 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:118 [branch] `IF Type <> Type::Movement THEN`
- codeunit/Codeunit7307.txt:120 [branch] `IF WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle" THEN`
- codeunit/Codeunit7307.txt:122 [branch] `ELSE BEGIN`
- codeunit/Codeunit7307.txt:125 [data_or_transaction] `WhseActivLine.VALIDATE("Qty. Outstanding",QtyDiff);`
- codeunit/Codeunit7307.txt:126 [branch] `IF WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff THEN // round off error- qty same, not base qty`
- codeunit/Codeunit7307.txt:128 [data_or_transaction] `WhseActivLine.VALIDATE("Qty. to Handle",QtyDiff);`
- codeunit/Codeunit7307.txt:129 [branch] `IF WhseActivLine."Qty. to Handle (Base)" > QtyBaseDiff THEN // round off error- qty same, not base qty`
- codeunit/Codeunit7307.txt:131 [branch] `IF HideDialog THEN`
- codeunit/Codeunit7307.txt:132 [data_or_transaction] `WhseActivLine.VALIDATE("Qty. to Handle",0);`
- codeunit/Codeunit7307.txt:133 [data_or_transaction] `WhseActivLine.VALIDATE(`
- codeunit/Codeunit7307.txt:149 [branch] `IF OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take THEN`
- codeunit/Codeunit7307.txt:151 [branch] `UNTIL LastLine;`
- codeunit/Codeunit7307.txt:155 [branch] `IF Location."Bin Mandatory" THEN BEGIN`
- codeunit/Codeunit7307.txt:161 [data_or_transaction] `WhseActivLine.SETRANGE("Activity Type",Type);`
- codeunit/Codeunit7307.txt:162 [data_or_transaction] `WhseActivLine.SETRANGE("No.","No.");`
- codeunit/Codeunit7307.txt:163 [data_or_transaction, branch] `IF WhseActivLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:164 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:174 [branch] `UNTIL WhseActivLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:175 [branch] `IF LineCount = 1 THEN`
- codeunit/Codeunit7307.txt:179 [data_or_transaction] `WhseActivLine.SETRANGE("Activity Type",Type);`
- codeunit/Codeunit7307.txt:180 [data_or_transaction] `WhseActivLine.SETRANGE("No.","No.");`
- codeunit/Codeunit7307.txt:181 [data_or_transaction] `WhseActivLine.SETFILTER("Qty. Outstanding",'<>%1',0);`
- codeunit/Codeunit7307.txt:182 [data_or_transaction, branch] `IF NOT WhseActivLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:183 [data_or_transaction] `DELETE(TRUE)`
- codeunit/Codeunit7307.txt:184 [branch] `ELSE BEGIN`
- codeunit/Codeunit7307.txt:188 [branch] `IF NOT HideDialog THEN`
- codeunit/Codeunit7307.txt:191 [branch] `IF NOT HideDialog THEN`
- codeunit/Codeunit7307.txt:211 [branch] `IF "Action Type" = "Action Type"::Take THEN BEGIN`
- codeunit/Codeunit7307.txt:214 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:221 [branch] `IF Location."Directed Put-away and Pick" THEN BEGIN`
- codeunit/Codeunit7307.txt:222 [state_assignment] `WhseJnlLine.Quantity := "Qty. to Handle";`
- codeunit/Codeunit7307.txt:230 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:231 [state_assignment] `WhseJnlLine.Quantity := "Qty. to Handle (Base)";`
- codeunit/Codeunit7307.txt:246 [branch] `CASE "Activity Type" OF`
- codeunit/Codeunit7307.txt:274 [branch] `IF "Serial No." <> '' THEN`
- codeunit/Codeunit7307.txt:275 [data_or_transaction] `TESTFIELD("Qty. per Unit of Measure",1);`
- codeunit/Codeunit7307.txt:298 [branch] `IF isFromHH THEN`
- codeunit/Codeunit7307.txt:301 [branch] `IF WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement" THEN BEGIN`
- codeunit/Codeunit7307.txt:303 [data_or_transaction] `RegisteredInvtMovementHdr.TRANSFERFIELDS(WhseActivHeader);`
- codeunit/Codeunit7307.txt:311 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:313 [data_or_transaction] `RegisteredWhseActivHeader.TRANSFERFIELDS(WhseActivHeader);`
- codeunit/Codeunit7307.txt:338 [branch] `IF RegisteredWhseActivHeader.Finished THEN BEGIN`
- codeunit/Codeunit7307.txt:352 [data_or_transaction] `WhseCommentLine.SETRANGE("Table Name",TableNameFrom);`
- codeunit/Codeunit7307.txt:353 [data_or_transaction] `WhseCommentLine.SETRANGE(Type,WhseActivHeader.Type);`
- codeunit/Codeunit7307.txt:354 [data_or_transaction] `WhseCommentLine.SETRANGE("No.",WhseActivHeader."No.");`
- codeunit/Codeunit7307.txt:357 [data_or_transaction, branch] `IF WhseCommentLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:358 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:365 [branch] `UNTIL WhseCommentLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:370 [branch] `IF WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement" THEN BEGIN`
- codeunit/Codeunit7307.txt:372 [data_or_transaction] `RegisteredInvtMovementLine.TRANSFERFIELDS(WhseActivLine);`
- codeunit/Codeunit7307.txt:374 [data_or_transaction] `RegisteredInvtMovementLine.VALIDATE(Quantity,WhseActivLine."Qty. to Handle");`
- codeunit/Codeunit7307.txt:376 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:378 [data_or_transaction] `RegisteredWhseActivLine.TRANSFERFIELDS(WhseActivLine);`
- codeunit/Codeunit7307.txt:381 [state_assignment] `RegisteredWhseActivLine.Quantity := WhseActivLine."Qty. to Handle";`
- codeunit/Codeunit7307.txt:392 [branch] `IF "Original Breakbulk" THEN`
- codeunit/Codeunit7307.txt:394 [branch] `IF ("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order" THEN`
- codeunit/Codeunit7307.txt:396 [branch] `ELSE`
- codeunit/Codeunit7307.txt:398 [branch] `CASE WhseDocType2 OF`
- codeunit/Codeunit7307.txt:400 [branch] `IF ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0) THEN BEGIN`
- codeunit/Codeunit7307.txt:407 [branch] `IF ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0) THEN BEGIN`
- codeunit/Codeunit7307.txt:414 [branch] `IF ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0) THEN BEGIN`
- codeunit/Codeunit7307.txt:421 [branch] `IF ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0) THEN BEGIN`
- codeunit/Codeunit7307.txt:428 [branch] `IF "Action Type" <> "Action Type"::Place THEN BEGIN`
- codeunit/Codeunit7307.txt:435 [branch] `IF "Action Type" <> "Action Type"::Take THEN BEGIN`
- codeunit/Codeunit7307.txt:444 [branch] `IF WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement" THEN`
- codeunit/Codeunit7307.txt:454 [branch] `CASE "Whse. Document Type" OF`
- codeunit/Codeunit7307.txt:456 [branch] `IF "Action Type" <> "Action Type"::Take THEN BEGIN`
- codeunit/Codeunit7307.txt:458 [data_or_transaction] `WhseShptHeader.VALIDATE(`
- codeunit/Codeunit7307.txt:463 [branch] `IF "Action Type" <> "Action Type"::Place THEN BEGIN`
- codeunit/Codeunit7307.txt:466 [data_or_transaction] `PostedWhseRcptLine.SETRANGE("No.",PostedWhseRcptHeader."No.");`
- codeunit/Codeunit7307.txt:467 [branch] `IF PostedWhseRcptLine.FINDFIRST THEN BEGIN`
- codeunit/Codeunit7307.txt:474 [data_or_transaction] `WhsePutAwayRqst.SETRANGE("Document Type",WhsePutAwayRqst."Document Type"::Receipt);`
- codeunit/Codeunit7307.txt:475 [data_or_transaction] `WhsePutAwayRqst.SETRANGE("Document No.",PostedWhseRcptHeader."No.");`
- codeunit/Codeunit7307.txt:482 [branch] `IF "Action Type" <> "Action Type"::Take THEN BEGIN`
- codeunit/Codeunit7307.txt:485 [data_or_transaction] `WhseInternalPickLine.SETRANGE("No.","Whse. Document No.");`
- codeunit/Codeunit7307.txt:486 [branch] `IF WhseInternalPickLine.FINDFIRST THEN BEGIN`
- codeunit/Codeunit7307.txt:496 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:502 [branch] `IF "Action Type" <> "Action Type"::Take THEN BEGIN`
- codeunit/Codeunit7307.txt:505 [data_or_transaction] `WhseInternalPutAwayLine.SETRANGE("No.","Whse. Document No.");`
- codeunit/Codeunit7307.txt:506 [branch] `IF WhseInternalPutAwayLine.FINDFIRST THEN BEGIN`
- codeunit/Codeunit7307.txt:516 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:522 [branch] `IF "Action Type" <> "Action Type"::Take THEN BEGIN`
- codeunit/Codeunit7307.txt:524 [data_or_transaction] `ProdOrder.CALCFIELDS("Completely Picked");`
- codeunit/Codeunit7307.txt:525 [branch] `IF ProdOrder."Completely Picked" THEN BEGIN`
- codeunit/Codeunit7307.txt:526 [data_or_transaction] `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Production);`
- codeunit/Codeunit7307.txt:527 [data_or_transaction] `WhsePickRqst.SETRANGE("Document No.",ProdOrder."No.");`
- codeunit/Codeunit7307.txt:528 [data_or_transaction] `WhsePickRqst.MODIFYALL("Completely Picked",TRUE);`
- codeunit/Codeunit7307.txt:534 [branch] `IF "Action Type" <> "Action Type"::Take THEN BEGIN`
- codeunit/Codeunit7307.txt:536 [branch] `IF AssemblyHeader.CompletelyPicked THEN BEGIN`
- codeunit/Codeunit7307.txt:537 [data_or_transaction] `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Assembly);`
- codeunit/Codeunit7307.txt:538 [data_or_transaction] `WhsePickRqst.SETRANGE("Document No.",AssemblyHeader."No.");`
- codeunit/Codeunit7307.txt:539 [data_or_transaction] `WhsePickRqst.MODIFYALL("Completely Picked",TRUE);`
- codeunit/Codeunit7307.txt:552 [branch] `IF QtyPerUOM = WhseShptLine."Qty. per Unit of Measure" THEN`
- codeunit/Codeunit7307.txt:554 [branch] `ELSE`
- codeunit/Codeunit7307.txt:562 [branch] `IF WhseShptLine."Completely Picked" AND (WhseShptLine."Qty. Picked" <> WhseShptLine.Quantity) THEN`
- codeunit/Codeunit7307.txt:565 [data_or_transaction] `WhseShptLine.VALIDATE("Qty. to Ship",WhseShptLine."Qty. Picked" - WhseShptLine."Qty. Shipped");`
- codeunit/Codeunit7307.txt:567 [state_assignment] `WhseShptLine.Status := WhseShptLine.CalcStatusShptLine;`
- codeunit/Codeunit7307.txt:579 [branch] `IF QtyPerUOM = PostedWhseRcptLine."Qty. per Unit of Measure" THEN`
- codeunit/Codeunit7307.txt:582 [branch] `ELSE`
- codeunit/Codeunit7307.txt:587 [state_assignment] `PostedWhseRcptLine.Status := PostedWhseRcptLine.GetLineStatus;`
- codeunit/Codeunit7307.txt:598 [branch] `ELSE BEGIN`
- codeunit/Codeunit7307.txt:601 [branch] `IF QtyPerUOM = WhseInternalPickLine."Qty. per Unit of Measure" THEN`
- codeunit/Codeunit7307.txt:604 [branch] `ELSE`
- codeunit/Codeunit7307.txt:608 [data_or_transaction] `WhseInternalPickLine.VALIDATE(`
- codeunit/Codeunit7307.txt:610 [state_assignment] `WhseInternalPickLine.Status := WhseInternalPickLine.CalcStatusPickLine;`
- codeunit/Codeunit7307.txt:622 [branch] `ELSE BEGIN`
- codeunit/Codeunit7307.txt:625 [branch] `IF QtyPerUOM = WhseInternalPutAwayLine."Qty. per Unit of Measure" THEN`
- codeunit/Codeunit7307.txt:628 [branch] `ELSE`
- codeunit/Codeunit7307.txt:633 [data_or_transaction] `WhseInternalPutAwayLine.VALIDATE(`
- codeunit/Codeunit7307.txt:635 [state_assignment] `WhseInternalPutAwayLine.Status := WhseInternalPutAwayLine.CalcStatusPutAwayLine;`
- codeunit/Codeunit7307.txt:645 [branch] `IF QtyPerUOM = ProdCompLine."Qty. per Unit of Measure" THEN`
- codeunit/Codeunit7307.txt:647 [branch] `ELSE`
- codeunit/Codeunit7307.txt:660 [branch] `IF QtyPerUOM = AssemblyLine."Qty. per Unit of Measure" THEN`
- codeunit/Codeunit7307.txt:662 [branch] `ELSE`
- codeunit/Codeunit7307.txt:670 [branch] `IF LocationCode = '' THEN`
- codeunit/Codeunit7307.txt:672 [branch] `ELSE`
- codeunit/Codeunit7307.txt:673 [branch] `IF Location.Code <> LocationCode THEN`
- codeunit/Codeunit7307.txt:682 [branch] `IF NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode) THEN`
- codeunit/Codeunit7307.txt:693 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit7307.txt:695 [branch] `ELSE`
- codeunit/Codeunit7307.txt:711 [branch] `IF "Action Type" = "Action Type"::Take THEN`
- codeunit/Codeunit7307.txt:729 [data_or_transaction] `SETFILTER("Qty. to Handle (Base)",'>0');`
- codeunit/Codeunit7307.txt:730 [data_or_transaction, branch] `IF FIND('-') THEN`
- codeunit/Codeunit7307.txt:731 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:732 [data_or_transaction] `SETRANGE("Qty. to Handle (Base)");`
- codeunit/Codeunit7307.txt:733 [data_or_transaction] `SETRANGE("Bin Code","Bin Code");`
- codeunit/Codeunit7307.txt:738 [data_or_transaction] `SETFILTER("Qty. to Handle (Base)",'>0');`
- codeunit/Codeunit7307.txt:739 [data_or_transaction] `FIND('+');`
- codeunit/Codeunit7307.txt:740 [data_or_transaction] `SETRANGE("Bin Code");`
- codeunit/Codeunit7307.txt:741 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit7307.txt:757 [data_or_transaction] `SETFILTER("Qty. to Handle (Base)",'<>0');`
- codeunit/Codeunit7307.txt:758 [data_or_transaction, branch] `IF FIND('-') THEN`
- codeunit/Codeunit7307.txt:759 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:760 [branch] `IF "Qty. to Handle (Base)" < 0 THEN BEGIN`
- codeunit/Codeunit7307.txt:765 [branch] `IF WhseLNRequired THEN`
- codeunit/Codeunit7307.txt:766 [data_or_transaction] `BinContent.SETRANGE("Lot No. Filter","Lot No.");`
- codeunit/Codeunit7307.txt:767 [branch] `IF WhseSNRequired THEN`
- codeunit/Codeunit7307.txt:768 [data_or_transaction] `BinContent.SETRANGE("Serial No. Filter","Serial No.");`
- codeunit/Codeunit7307.txt:773 [branch] `IF BreakBulkQtyBaseToPlace > 0 THEN`
- codeunit/Codeunit7307.txt:775 [branch] `ELSE`
- codeunit/Codeunit7307.txt:777 [branch] `IF AbsQtyToHandleBase <> ABS("Qty. to Handle (Base)") THEN BEGIN`
- codeunit/Codeunit7307.txt:781 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:785 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit7307.txt:797 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Item No.","Item No.");`
- codeunit/Codeunit7307.txt:798 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Bin Code","Bin Code");`
- codeunit/Codeunit7307.txt:799 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Location Code","Location Code");`
- codeunit/Codeunit7307.txt:800 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Action Type",BreakBulkWhseActivLine."Action Type"::Place);`
- codeunit/Codeunit7307.txt:801 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Variant Code","Variant Code");`
- codeunit/Codeunit7307.txt:802 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- codeunit/Codeunit7307.txt:803 [data_or_transaction] `BreakBulkWhseActivLine.SETFILTER("Breakbulk No.",'<>0');`
- codeunit/Codeunit7307.txt:804 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Activity Type",WhseActivHeader.Type);`
- codeunit/Codeunit7307.txt:805 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Lot No.","Lot No.");`
- codeunit/Codeunit7307.txt:806 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Serial No.","Serial No.");`
- codeunit/Codeunit7307.txt:807 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("No.",WhseActivHeader."No.");`
- codeunit/Codeunit7307.txt:808 [data_or_transaction, branch] `IF BreakBulkWhseActivLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:809 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:811 [branch] `UNTIL BreakBulkWhseActivLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:824 [branch] `IF NOT FromBinContent.Fixed THEN BEGIN`
- codeunit/Codeunit7307.txt:825 [data_or_transaction] `FromBinContent.CALCFIELDS(`
- codeunit/Codeunit7307.txt:850 [data_or_transaction, branch] `IF WhseActivLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:851 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:853 [branch] `IF NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place) THEN`
- codeunit/Codeunit7307.txt:855 [branch] `UNTIL WhseActivLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:858 [data_or_transaction, branch] `IF TempWhseActivLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:859 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:860 [data_or_transaction] `TempWhseActivLine.SETRANGE("Item No.",TempWhseActivLine."Item No.");`
- codeunit/Codeunit7307.txt:862 [branch] `IF WhseSNRequired OR WhseLNRequired THEN`
- codeunit/Codeunit7307.txt:863 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:864 [branch] `IF WhseSNRequired THEN BEGIN`
- codeunit/Codeunit7307.txt:865 [data_or_transaction] `TempWhseActivLine.TESTFIELD("Serial No.");`
- codeunit/Codeunit7307.txt:866 [data_or_transaction] `TempWhseActivLine.TESTFIELD("Qty. (Base)",1);`
- codeunit/Codeunit7307.txt:868 [branch] `IF WhseLNRequired THEN`
- codeunit/Codeunit7307.txt:869 [data_or_transaction] `TempWhseActivLine.TESTFIELD("Lot No.");`
- codeunit/Codeunit7307.txt:870 [branch] `UNTIL TempWhseActivLine.NEXT = 0`
- codeunit/Codeunit7307.txt:871 [branch] `ELSE BEGIN`
- codeunit/Codeunit7307.txt:872 [data_or_transaction] `TempWhseActivLine.FIND('+');`
- codeunit/Codeunit7307.txt:875 [data_or_transaction] `TempWhseActivLine.SETRANGE("Item No.");`
- codeunit/Codeunit7307.txt:876 [branch] `UNTIL TempWhseActivLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:881 [data_or_transaction] `TempWhseActivLine.SETRANGE("Breakbulk No.",0);`
- codeunit/Codeunit7307.txt:882 [data_or_transaction, branch] `IF TempWhseActivLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:883 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:886 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source Type",TempWhseActivLine."Source Type");`
- codeunit/Codeunit7307.txt:887 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source Subtype",TempWhseActivLine."Source Subtype");`
- codeunit/Codeunit7307.txt:888 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source No.",TempWhseActivLine."Source No.");`
- codeunit/Codeunit7307.txt:889 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source Line No.",TempWhseActivLine."Source Line No.");`
- codeunit/Codeunit7307.txt:890 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source Subline No.",TempWhseActivLine."Source Subline No.");`
- codeunit/Codeunit7307.txt:891 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:893 [data_or_transaction] `TempWhseActivLine.SETRANGE("Item No.",TempWhseActivLine."Item No.");`
- codeunit/Codeunit7307.txt:895 [data_or_transaction] `TempWhseActivLine.SETRANGE("Serial No.",TempWhseActivLine."Serial No.");`
- codeunit/Codeunit7307.txt:896 [data_or_transaction] `TempWhseActivLine.SETRANGE("Lot No.",TempWhseActivLine."Lot No.");`
- codeunit/Codeunit7307.txt:898 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:900 [branch] `UNTIL TempWhseActivLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:903 [branch] `IF QtyToRegisterBase > QtyAvailToRegisterBase THEN`
- codeunit/Codeunit7307.txt:905 [branch] `IF QtyAvailToInsertBase < 0 THEN`
- codeunit/Codeunit7307.txt:906 [data_or_transaction] `ERROR(Text004);`
- codeunit/Codeunit7307.txt:908 [branch] `IF TempWhseActivLine."Serial No." <> '' THEN`
- codeunit/Codeunit7307.txt:909 [branch] `IF CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase THEN`
- codeunit/Codeunit7307.txt:910 [data_or_transaction] `ERROR(Text005,TempWhseActivLine.FIELDCAPTION("Serial No."),TempWhseActivLine."Serial No.");`
- codeunit/Codeunit7307.txt:911 [branch] `IF TempWhseActivLine."Lot No." <> '' THEN`
- codeunit/Codeunit7307.txt:912 [branch] `IF CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase THEN`
- codeunit/Codeunit7307.txt:913 [data_or_transaction] `ERROR(Text005,TempWhseActivLine.FIELDCAPTION("Lot No."),TempWhseActivLine."Lot No.");`
- codeunit/Codeunit7307.txt:916 [data_or_transaction] `TempWhseActivLine.SETRANGE("Serial No.");`
- codeunit/Codeunit7307.txt:917 [data_or_transaction] `TempWhseActivLine.SETRANGE("Lot No.");`
- codeunit/Codeunit7307.txt:918 [data_or_transaction] `TempWhseActivLine.SETRANGE("Item No.");`
- codeunit/Codeunit7307.txt:919 [branch] `UNTIL TempWhseActivLine.NEXT = 0; // Per Lot/SN`
- codeunit/Codeunit7307.txt:921 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source Type");`
- codeunit/Codeunit7307.txt:922 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source Subtype");`
- codeunit/Codeunit7307.txt:923 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source No.");`
- codeunit/Codeunit7307.txt:924 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source Line No.");`
- codeunit/Codeunit7307.txt:925 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source Subline No.");`
- codeunit/Codeunit7307.txt:926 [branch] `UNTIL TempWhseActivLine.NEXT = 0;   // Per document`
- codeunit/Codeunit7307.txt:942 [branch] `IF NOT (WhseSNRequired OR WhseLNRequired) THEN`
- codeunit/Codeunit7307.txt:949 [branch] `IF QtyToRegisterBase > 0 THEN BEGIN`
- codeunit/Codeunit7307.txt:966 [branch] `ELSE`
- codeunit/Codeunit7307.txt:968 [branch] `CASE WhseDocType2 OF`
- codeunit/Codeunit7307.txt:988 [branch] `IF WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement" THEN`
- codeunit/Codeunit7307.txt:989 [branch] `CASE WhseActivLine2."Source Type" OF`
- codeunit/Codeunit7307.txt:1011 [branch] `IF WhseActivLine."Source Type" = DATABASE::"Prod. Order Component" THEN BEGIN`
- codeunit/Codeunit7307.txt:1014 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:1044 [data_or_transaction] `SETRANGE("Serial No.",WhseActivLine2."Serial No.");`
- codeunit/Codeunit7307.txt:1045 [data_or_transaction] `SETRANGE("Lot No.",WhseActivLine2."Lot No.");`
- codeunit/Codeunit7307.txt:1046 [branch] `IF FINDSET THEN`
- codeunit/Codeunit7307.txt:1047 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:1048 [branch] `IF "Quantity (Base)" > "Qty. Registered (Base)" THEN BEGIN`
- codeunit/Codeunit7307.txt:1049 [branch] `IF QtyToRegisterBase > ("Quantity (Base)" - "Qty. Registered (Base)") THEN BEGIN`
- codeunit/Codeunit7307.txt:1053 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:1058 [branch] `IF NOT UpdateTempTracking(WhseActivLine2,QtyToHandleBase,TempTrackingSpecification) THEN BEGIN`
- codeunit/Codeunit7307.txt:1060 [data_or_transaction] `TempTrackingSpecification.SETRANGE("Serial No.",WhseActivLine2."Serial No.");`
- codeunit/Codeunit7307.txt:1061 [data_or_transaction] `TempTrackingSpecification.SETRANGE("Lot No.",WhseActivLine2."Lot No.");`
- codeunit/Codeunit7307.txt:1062 [branch] `IF TempTrackingSpecification.FINDFIRST THEN BEGIN`
- codeunit/Codeunit7307.txt:1071 [branch] `UNTIL (NEXT = 0) OR (QtyToRegisterBase = 0);`
- codeunit/Codeunit7307.txt:1082 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Serial No.",WhseActivLine."Serial No.");`
- codeunit/Codeunit7307.txt:1083 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Lot No.",WhseActivLine."Lot No.");`
- codeunit/Codeunit7307.txt:1084 [data_or_transaction, branch] `IF WhseItemTrkgLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:1085 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:1088 [branch] `UNTIL WhseItemTrkgLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:1109 [branch] `ELSE`
- codeunit/Codeunit7307.txt:1111 [branch] `CASE WhseDocType2 OF`
- codeunit/Codeunit7307.txt:1152 [branch] `IF WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement" THEN`
- codeunit/Codeunit7307.txt:1153 [branch] `CASE WhseActivLine."Source Document" OF`
- codeunit/Codeunit7307.txt:1169 [data_or_transaction] `WhseActivLine2.SETRANGE("Activity Type",WhseActivLine."Activity Type");`
- codeunit/Codeunit7307.txt:1170 [data_or_transaction] `WhseActivLine2.SETRANGE("No.",WhseActivLine."No.");`
- codeunit/Codeunit7307.txt:1171 [data_or_transaction] `WhseActivLine2.SETFILTER("Action Type",'<%1',WhseActivLine2."Action Type"::Place);`
- codeunit/Codeunit7307.txt:1172 [data_or_transaction] `WhseActivLine2.SETFILTER("Qty. to Handle (Base)",'<>0');`
- codeunit/Codeunit7307.txt:1173 [data_or_transaction] `WhseActivLine2.SETRANGE("Breakbulk No.",0);`
- codeunit/Codeunit7307.txt:1174 [data_or_transaction, branch] `IF WhseActivLine2.FIND('-') THEN`
- codeunit/Codeunit7307.txt:1175 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:1177 [branch] `UNTIL WhseActivLine2.NEXT = 0;`
- codeunit/Codeunit7307.txt:1198 [branch] `IF WhseItemTrkgLine2.FINDLAST THEN`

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
- codeunit/Codeunit5763.txt:117 [data_or_transaction] `FINDSET(TRUE,TRUE);`
- codeunit/Codeunit5763.txt:118 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:119 [data_or_transaction] `SETRANGE("Source Type","Source Type");`
- codeunit/Codeunit5763.txt:120 [data_or_transaction] `SETRANGE("Source Subtype","Source Subtype");`
- codeunit/Codeunit5763.txt:121 [data_or_transaction] `SETRANGE("Source No.","Source No.");`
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

### Codeunit 7307 / Code
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:81 [data_or_transaction] `WhseActivLine.SETRANGE("Activity Type",WhseActivLine."Activity Type");`
- codeunit/Codeunit7307.txt:82 [data_or_transaction] `WhseActivLine.SETRANGE("No.",WhseActivLine."No.");`
- codeunit/Codeunit7307.txt:83 [data_or_transaction] `WhseActivLine.SETFILTER("Qty. to Handle (Base)",'<>0');`
- codeunit/Codeunit7307.txt:84 [data_or_transaction, branch] `IF NOT WhseActivLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:85 [data_or_transaction] `ERROR(Text003);`
- codeunit/Codeunit7307.txt:102 [data_or_transaction, branch] `IF WhseActivLine.FIND('-') THEN BEGIN`
- codeunit/Codeunit7307.txt:104 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:108 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit7307.txt:111 [branch] `UNTIL WhseActivLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:116 [data_or_transaction, branch] `IF WhseActivLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:117 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:118 [branch] `IF Type <> Type::Movement THEN`
- codeunit/Codeunit7307.txt:120 [branch] `IF WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle" THEN`
- codeunit/Codeunit7307.txt:122 [branch] `ELSE BEGIN`
- codeunit/Codeunit7307.txt:125 [data_or_transaction] `WhseActivLine.VALIDATE("Qty. Outstanding",QtyDiff);`
- codeunit/Codeunit7307.txt:126 [branch] `IF WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff THEN // round off error- qty same, not base qty`
- codeunit/Codeunit7307.txt:128 [data_or_transaction] `WhseActivLine.VALIDATE("Qty. to Handle",QtyDiff);`
- codeunit/Codeunit7307.txt:129 [branch] `IF WhseActivLine."Qty. to Handle (Base)" > QtyBaseDiff THEN // round off error- qty same, not base qty`
- codeunit/Codeunit7307.txt:131 [branch] `IF HideDialog THEN`
- codeunit/Codeunit7307.txt:132 [data_or_transaction] `WhseActivLine.VALIDATE("Qty. to Handle",0);`
- codeunit/Codeunit7307.txt:133 [data_or_transaction] `WhseActivLine.VALIDATE(`
- codeunit/Codeunit7307.txt:149 [branch] `IF OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take THEN`
- codeunit/Codeunit7307.txt:151 [branch] `UNTIL LastLine;`
- codeunit/Codeunit7307.txt:155 [branch] `IF Location."Bin Mandatory" THEN BEGIN`
- codeunit/Codeunit7307.txt:161 [data_or_transaction] `WhseActivLine.SETRANGE("Activity Type",Type);`
- codeunit/Codeunit7307.txt:162 [data_or_transaction] `WhseActivLine.SETRANGE("No.","No.");`
- codeunit/Codeunit7307.txt:163 [data_or_transaction, branch] `IF WhseActivLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:164 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:174 [branch] `UNTIL WhseActivLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:175 [branch] `IF LineCount = 1 THEN`
- codeunit/Codeunit7307.txt:179 [data_or_transaction] `WhseActivLine.SETRANGE("Activity Type",Type);`
- codeunit/Codeunit7307.txt:180 [data_or_transaction] `WhseActivLine.SETRANGE("No.","No.");`
- codeunit/Codeunit7307.txt:181 [data_or_transaction] `WhseActivLine.SETFILTER("Qty. Outstanding",'<>%1',0);`
- codeunit/Codeunit7307.txt:182 [data_or_transaction, branch] `IF NOT WhseActivLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:183 [data_or_transaction] `DELETE(TRUE)`
- codeunit/Codeunit7307.txt:184 [branch] `ELSE BEGIN`
- codeunit/Codeunit7307.txt:188 [branch] `IF NOT HideDialog THEN`
- codeunit/Codeunit7307.txt:191 [branch] `IF NOT HideDialog THEN`

### Codeunit 7307 / RegisterWhseJnlLine
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:211 [branch] `IF "Action Type" = "Action Type"::Take THEN BEGIN`
- codeunit/Codeunit7307.txt:214 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:221 [branch] `IF Location."Directed Put-away and Pick" THEN BEGIN`
- codeunit/Codeunit7307.txt:222 [state_assignment] `WhseJnlLine.Quantity := "Qty. to Handle";`
- codeunit/Codeunit7307.txt:230 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:231 [state_assignment] `WhseJnlLine.Quantity := "Qty. to Handle (Base)";`
- codeunit/Codeunit7307.txt:246 [branch] `CASE "Activity Type" OF`
- codeunit/Codeunit7307.txt:274 [branch] `IF "Serial No." <> '' THEN`
- codeunit/Codeunit7307.txt:275 [data_or_transaction] `TESTFIELD("Qty. per Unit of Measure",1);`

### Codeunit 7307 / CreateRegActivHeader
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:298 [branch] `IF isFromHH THEN`
- codeunit/Codeunit7307.txt:301 [branch] `IF WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement" THEN BEGIN`
- codeunit/Codeunit7307.txt:303 [data_or_transaction] `RegisteredInvtMovementHdr.TRANSFERFIELDS(WhseActivHeader);`
- codeunit/Codeunit7307.txt:311 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:313 [data_or_transaction] `RegisteredWhseActivHeader.TRANSFERFIELDS(WhseActivHeader);`
- codeunit/Codeunit7307.txt:338 [branch] `IF RegisteredWhseActivHeader.Finished THEN BEGIN`
- codeunit/Codeunit7307.txt:352 [data_or_transaction] `WhseCommentLine.SETRANGE("Table Name",TableNameFrom);`
- codeunit/Codeunit7307.txt:353 [data_or_transaction] `WhseCommentLine.SETRANGE(Type,WhseActivHeader.Type);`
- codeunit/Codeunit7307.txt:354 [data_or_transaction] `WhseCommentLine.SETRANGE("No.",WhseActivHeader."No.");`
- codeunit/Codeunit7307.txt:357 [data_or_transaction, branch] `IF WhseCommentLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:358 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:365 [branch] `UNTIL WhseCommentLine.NEXT = 0;`

### Codeunit 7307 / CreateRegActivLine
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:370 [branch] `IF WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement" THEN BEGIN`
- codeunit/Codeunit7307.txt:372 [data_or_transaction] `RegisteredInvtMovementLine.TRANSFERFIELDS(WhseActivLine);`
- codeunit/Codeunit7307.txt:374 [data_or_transaction] `RegisteredInvtMovementLine.VALIDATE(Quantity,WhseActivLine."Qty. to Handle");`
- codeunit/Codeunit7307.txt:376 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:378 [data_or_transaction] `RegisteredWhseActivLine.TRANSFERFIELDS(WhseActivLine);`
- codeunit/Codeunit7307.txt:381 [state_assignment] `RegisteredWhseActivLine.Quantity := WhseActivLine."Qty. to Handle";`

### Codeunit 7307 / UpdateWhseSourceDocLine
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:392 [branch] `IF "Original Breakbulk" THEN`
- codeunit/Codeunit7307.txt:394 [branch] `IF ("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order" THEN`
- codeunit/Codeunit7307.txt:396 [branch] `ELSE`
- codeunit/Codeunit7307.txt:398 [branch] `CASE WhseDocType2 OF`
- codeunit/Codeunit7307.txt:400 [branch] `IF ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0) THEN BEGIN`
- codeunit/Codeunit7307.txt:407 [branch] `IF ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0) THEN BEGIN`
- codeunit/Codeunit7307.txt:414 [branch] `IF ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0) THEN BEGIN`
- codeunit/Codeunit7307.txt:421 [branch] `IF ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0) THEN BEGIN`
- codeunit/Codeunit7307.txt:428 [branch] `IF "Action Type" <> "Action Type"::Place THEN BEGIN`
- codeunit/Codeunit7307.txt:435 [branch] `IF "Action Type" <> "Action Type"::Take THEN BEGIN`
- codeunit/Codeunit7307.txt:444 [branch] `IF WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement" THEN`

### Codeunit 7307 / UpdateWhseDocHeader
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:454 [branch] `CASE "Whse. Document Type" OF`
- codeunit/Codeunit7307.txt:456 [branch] `IF "Action Type" <> "Action Type"::Take THEN BEGIN`
- codeunit/Codeunit7307.txt:458 [data_or_transaction] `WhseShptHeader.VALIDATE(`
- codeunit/Codeunit7307.txt:463 [branch] `IF "Action Type" <> "Action Type"::Place THEN BEGIN`
- codeunit/Codeunit7307.txt:466 [data_or_transaction] `PostedWhseRcptLine.SETRANGE("No.",PostedWhseRcptHeader."No.");`
- codeunit/Codeunit7307.txt:467 [branch] `IF PostedWhseRcptLine.FINDFIRST THEN BEGIN`
- codeunit/Codeunit7307.txt:474 [data_or_transaction] `WhsePutAwayRqst.SETRANGE("Document Type",WhsePutAwayRqst."Document Type"::Receipt);`
- codeunit/Codeunit7307.txt:475 [data_or_transaction] `WhsePutAwayRqst.SETRANGE("Document No.",PostedWhseRcptHeader."No.");`
- codeunit/Codeunit7307.txt:482 [branch] `IF "Action Type" <> "Action Type"::Take THEN BEGIN`
- codeunit/Codeunit7307.txt:485 [data_or_transaction] `WhseInternalPickLine.SETRANGE("No.","Whse. Document No.");`
- codeunit/Codeunit7307.txt:486 [branch] `IF WhseInternalPickLine.FINDFIRST THEN BEGIN`
- codeunit/Codeunit7307.txt:496 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:502 [branch] `IF "Action Type" <> "Action Type"::Take THEN BEGIN`
- codeunit/Codeunit7307.txt:505 [data_or_transaction] `WhseInternalPutAwayLine.SETRANGE("No.","Whse. Document No.");`
- codeunit/Codeunit7307.txt:506 [branch] `IF WhseInternalPutAwayLine.FINDFIRST THEN BEGIN`
- codeunit/Codeunit7307.txt:516 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:522 [branch] `IF "Action Type" <> "Action Type"::Take THEN BEGIN`
- codeunit/Codeunit7307.txt:524 [data_or_transaction] `ProdOrder.CALCFIELDS("Completely Picked");`
- codeunit/Codeunit7307.txt:525 [branch] `IF ProdOrder."Completely Picked" THEN BEGIN`
- codeunit/Codeunit7307.txt:526 [data_or_transaction] `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Production);`
- codeunit/Codeunit7307.txt:527 [data_or_transaction] `WhsePickRqst.SETRANGE("Document No.",ProdOrder."No.");`
- codeunit/Codeunit7307.txt:528 [data_or_transaction] `WhsePickRqst.MODIFYALL("Completely Picked",TRUE);`
- codeunit/Codeunit7307.txt:534 [branch] `IF "Action Type" <> "Action Type"::Take THEN BEGIN`
- codeunit/Codeunit7307.txt:536 [branch] `IF AssemblyHeader.CompletelyPicked THEN BEGIN`
- codeunit/Codeunit7307.txt:537 [data_or_transaction] `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Assembly);`
- codeunit/Codeunit7307.txt:538 [data_or_transaction] `WhsePickRqst.SETRANGE("Document No.",AssemblyHeader."No.");`
- codeunit/Codeunit7307.txt:539 [data_or_transaction] `WhsePickRqst.MODIFYALL("Completely Picked",TRUE);`

### Codeunit 7307 / UpdateWhseShptLine
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:552 [branch] `IF QtyPerUOM = WhseShptLine."Qty. per Unit of Measure" THEN`
- codeunit/Codeunit7307.txt:554 [branch] `ELSE`
- codeunit/Codeunit7307.txt:562 [branch] `IF WhseShptLine."Completely Picked" AND (WhseShptLine."Qty. Picked" <> WhseShptLine.Quantity) THEN`
- codeunit/Codeunit7307.txt:565 [data_or_transaction] `WhseShptLine.VALIDATE("Qty. to Ship",WhseShptLine."Qty. Picked" - WhseShptLine."Qty. Shipped");`
- codeunit/Codeunit7307.txt:567 [state_assignment] `WhseShptLine.Status := WhseShptLine.CalcStatusShptLine;`

### Codeunit 7307 / UpdatePostedWhseRcptLine
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:579 [branch] `IF QtyPerUOM = PostedWhseRcptLine."Qty. per Unit of Measure" THEN`
- codeunit/Codeunit7307.txt:582 [branch] `ELSE`
- codeunit/Codeunit7307.txt:587 [state_assignment] `PostedWhseRcptLine.Status := PostedWhseRcptLine.GetLineStatus;`

### Codeunit 7307 / UpdateWhseIntPickLine
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:598 [branch] `ELSE BEGIN`
- codeunit/Codeunit7307.txt:601 [branch] `IF QtyPerUOM = WhseInternalPickLine."Qty. per Unit of Measure" THEN`
- codeunit/Codeunit7307.txt:604 [branch] `ELSE`
- codeunit/Codeunit7307.txt:608 [data_or_transaction] `WhseInternalPickLine.VALIDATE(`
- codeunit/Codeunit7307.txt:610 [state_assignment] `WhseInternalPickLine.Status := WhseInternalPickLine.CalcStatusPickLine;`

### Codeunit 7307 / UpdateWhseIntPutAwayLine
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:622 [branch] `ELSE BEGIN`
- codeunit/Codeunit7307.txt:625 [branch] `IF QtyPerUOM = WhseInternalPutAwayLine."Qty. per Unit of Measure" THEN`
- codeunit/Codeunit7307.txt:628 [branch] `ELSE`
- codeunit/Codeunit7307.txt:633 [data_or_transaction] `WhseInternalPutAwayLine.VALIDATE(`
- codeunit/Codeunit7307.txt:635 [state_assignment] `WhseInternalPutAwayLine.Status := WhseInternalPutAwayLine.CalcStatusPutAwayLine;`

### Codeunit 7307 / UpdateProdCompLine
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:645 [branch] `IF QtyPerUOM = ProdCompLine."Qty. per Unit of Measure" THEN`
- codeunit/Codeunit7307.txt:647 [branch] `ELSE`

### Codeunit 7307 / UpdateAssemblyLine
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:660 [branch] `IF QtyPerUOM = AssemblyLine."Qty. per Unit of Measure" THEN`
- codeunit/Codeunit7307.txt:662 [branch] `ELSE`

### Codeunit 7307 / LocationGet
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:670 [branch] `IF LocationCode = '' THEN`
- codeunit/Codeunit7307.txt:672 [branch] `ELSE`
- codeunit/Codeunit7307.txt:673 [branch] `IF Location.Code <> LocationCode THEN`

### Codeunit 7307 / GetItemUnitOfMeasure2
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:682 [branch] `IF NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode) THEN`

### Codeunit 7307 / UpdateTempBinContentBuffer
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:693 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit7307.txt:695 [branch] `ELSE`
- codeunit/Codeunit7307.txt:711 [branch] `IF "Action Type" = "Action Type"::Take THEN`

### Codeunit 7307 / CheckBin
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:729 [data_or_transaction] `SETFILTER("Qty. to Handle (Base)",'>0');`
- codeunit/Codeunit7307.txt:730 [data_or_transaction, branch] `IF FIND('-') THEN`
- codeunit/Codeunit7307.txt:731 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:732 [data_or_transaction] `SETRANGE("Qty. to Handle (Base)");`
- codeunit/Codeunit7307.txt:733 [data_or_transaction] `SETRANGE("Bin Code","Bin Code");`
- codeunit/Codeunit7307.txt:738 [data_or_transaction] `SETFILTER("Qty. to Handle (Base)",'>0');`
- codeunit/Codeunit7307.txt:739 [data_or_transaction] `FIND('+');`
- codeunit/Codeunit7307.txt:740 [data_or_transaction] `SETRANGE("Bin Code");`
- codeunit/Codeunit7307.txt:741 [branch] `UNTIL NEXT = 0;`

### Codeunit 7307 / CheckBinContent
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:757 [data_or_transaction] `SETFILTER("Qty. to Handle (Base)",'<>0');`
- codeunit/Codeunit7307.txt:758 [data_or_transaction, branch] `IF FIND('-') THEN`
- codeunit/Codeunit7307.txt:759 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:760 [branch] `IF "Qty. to Handle (Base)" < 0 THEN BEGIN`
- codeunit/Codeunit7307.txt:765 [branch] `IF WhseLNRequired THEN`
- codeunit/Codeunit7307.txt:766 [data_or_transaction] `BinContent.SETRANGE("Lot No. Filter","Lot No.");`
- codeunit/Codeunit7307.txt:767 [branch] `IF WhseSNRequired THEN`
- codeunit/Codeunit7307.txt:768 [data_or_transaction] `BinContent.SETRANGE("Serial No. Filter","Serial No.");`
- codeunit/Codeunit7307.txt:773 [branch] `IF BreakBulkQtyBaseToPlace > 0 THEN`
- codeunit/Codeunit7307.txt:775 [branch] `ELSE`
- codeunit/Codeunit7307.txt:777 [branch] `IF AbsQtyToHandleBase <> ABS("Qty. to Handle (Base)") THEN BEGIN`
- codeunit/Codeunit7307.txt:781 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:785 [branch] `UNTIL NEXT = 0;`

### Codeunit 7307 / CalcBreakBulkQtyToPlace
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:797 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Item No.","Item No.");`
- codeunit/Codeunit7307.txt:798 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Bin Code","Bin Code");`
- codeunit/Codeunit7307.txt:799 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Location Code","Location Code");`
- codeunit/Codeunit7307.txt:800 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Action Type",BreakBulkWhseActivLine."Action Type"::Place);`
- codeunit/Codeunit7307.txt:801 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Variant Code","Variant Code");`
- codeunit/Codeunit7307.txt:802 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- codeunit/Codeunit7307.txt:803 [data_or_transaction] `BreakBulkWhseActivLine.SETFILTER("Breakbulk No.",'<>0');`
- codeunit/Codeunit7307.txt:804 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Activity Type",WhseActivHeader.Type);`
- codeunit/Codeunit7307.txt:805 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Lot No.","Lot No.");`
- codeunit/Codeunit7307.txt:806 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("Serial No.","Serial No.");`
- codeunit/Codeunit7307.txt:807 [data_or_transaction] `BreakBulkWhseActivLine.SETRANGE("No.",WhseActivHeader."No.");`
- codeunit/Codeunit7307.txt:808 [data_or_transaction, branch] `IF BreakBulkWhseActivLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:809 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:811 [branch] `UNTIL BreakBulkWhseActivLine.NEXT = 0;`

### Codeunit 7307 / DeleteBinContent
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:824 [branch] `IF NOT FromBinContent.Fixed THEN BEGIN`
- codeunit/Codeunit7307.txt:825 [data_or_transaction] `FromBinContent.CALCFIELDS(`

### Codeunit 7307 / CheckWhseItemTrkgLine
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:850 [data_or_transaction, branch] `IF WhseActivLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:851 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:853 [branch] `IF NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place) THEN`
- codeunit/Codeunit7307.txt:855 [branch] `UNTIL WhseActivLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:858 [data_or_transaction, branch] `IF TempWhseActivLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:859 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:860 [data_or_transaction] `TempWhseActivLine.SETRANGE("Item No.",TempWhseActivLine."Item No.");`
- codeunit/Codeunit7307.txt:862 [branch] `IF WhseSNRequired OR WhseLNRequired THEN`
- codeunit/Codeunit7307.txt:863 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:864 [branch] `IF WhseSNRequired THEN BEGIN`
- codeunit/Codeunit7307.txt:865 [data_or_transaction] `TempWhseActivLine.TESTFIELD("Serial No.");`
- codeunit/Codeunit7307.txt:866 [data_or_transaction] `TempWhseActivLine.TESTFIELD("Qty. (Base)",1);`
- codeunit/Codeunit7307.txt:868 [branch] `IF WhseLNRequired THEN`
- codeunit/Codeunit7307.txt:869 [data_or_transaction] `TempWhseActivLine.TESTFIELD("Lot No.");`
- codeunit/Codeunit7307.txt:870 [branch] `UNTIL TempWhseActivLine.NEXT = 0`
- codeunit/Codeunit7307.txt:871 [branch] `ELSE BEGIN`
- codeunit/Codeunit7307.txt:872 [data_or_transaction] `TempWhseActivLine.FIND('+');`
- codeunit/Codeunit7307.txt:875 [data_or_transaction] `TempWhseActivLine.SETRANGE("Item No.");`
- codeunit/Codeunit7307.txt:876 [branch] `UNTIL TempWhseActivLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:881 [data_or_transaction] `TempWhseActivLine.SETRANGE("Breakbulk No.",0);`
- codeunit/Codeunit7307.txt:882 [data_or_transaction, branch] `IF TempWhseActivLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:883 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:886 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source Type",TempWhseActivLine."Source Type");`
- codeunit/Codeunit7307.txt:887 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source Subtype",TempWhseActivLine."Source Subtype");`
- codeunit/Codeunit7307.txt:888 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source No.",TempWhseActivLine."Source No.");`
- codeunit/Codeunit7307.txt:889 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source Line No.",TempWhseActivLine."Source Line No.");`
- codeunit/Codeunit7307.txt:890 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source Subline No.",TempWhseActivLine."Source Subline No.");`
- codeunit/Codeunit7307.txt:891 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:893 [data_or_transaction] `TempWhseActivLine.SETRANGE("Item No.",TempWhseActivLine."Item No.");`
- codeunit/Codeunit7307.txt:895 [data_or_transaction] `TempWhseActivLine.SETRANGE("Serial No.",TempWhseActivLine."Serial No.");`
- codeunit/Codeunit7307.txt:896 [data_or_transaction] `TempWhseActivLine.SETRANGE("Lot No.",TempWhseActivLine."Lot No.");`
- codeunit/Codeunit7307.txt:898 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:900 [branch] `UNTIL TempWhseActivLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:903 [branch] `IF QtyToRegisterBase > QtyAvailToRegisterBase THEN`
- codeunit/Codeunit7307.txt:905 [branch] `IF QtyAvailToInsertBase < 0 THEN`
- codeunit/Codeunit7307.txt:906 [data_or_transaction] `ERROR(Text004);`
- codeunit/Codeunit7307.txt:908 [branch] `IF TempWhseActivLine."Serial No." <> '' THEN`
- codeunit/Codeunit7307.txt:909 [branch] `IF CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase THEN`
- codeunit/Codeunit7307.txt:910 [data_or_transaction] `ERROR(Text005,TempWhseActivLine.FIELDCAPTION("Serial No."),TempWhseActivLine."Serial No.");`
- codeunit/Codeunit7307.txt:911 [branch] `IF TempWhseActivLine."Lot No." <> '' THEN`
- codeunit/Codeunit7307.txt:912 [branch] `IF CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase THEN`
- codeunit/Codeunit7307.txt:913 [data_or_transaction] `ERROR(Text005,TempWhseActivLine.FIELDCAPTION("Lot No."),TempWhseActivLine."Lot No.");`
- codeunit/Codeunit7307.txt:916 [data_or_transaction] `TempWhseActivLine.SETRANGE("Serial No.");`
- codeunit/Codeunit7307.txt:917 [data_or_transaction] `TempWhseActivLine.SETRANGE("Lot No.");`
- codeunit/Codeunit7307.txt:918 [data_or_transaction] `TempWhseActivLine.SETRANGE("Item No.");`
- codeunit/Codeunit7307.txt:919 [branch] `UNTIL TempWhseActivLine.NEXT = 0; // Per Lot/SN`
- codeunit/Codeunit7307.txt:921 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source Type");`
- codeunit/Codeunit7307.txt:922 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source Subtype");`
- codeunit/Codeunit7307.txt:923 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source No.");`
- codeunit/Codeunit7307.txt:924 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source Line No.");`
- codeunit/Codeunit7307.txt:925 [data_or_transaction] `TempWhseActivLine.SETRANGE("Source Subline No.");`
- codeunit/Codeunit7307.txt:926 [branch] `UNTIL TempWhseActivLine.NEXT = 0;   // Per document`

### Codeunit 7307 / RegisterWhseItemTrkgLine
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:942 [branch] `IF NOT (WhseSNRequired OR WhseLNRequired) THEN`
- codeunit/Codeunit7307.txt:949 [branch] `IF QtyToRegisterBase > 0 THEN BEGIN`
- codeunit/Codeunit7307.txt:966 [branch] `ELSE`
- codeunit/Codeunit7307.txt:968 [branch] `CASE WhseDocType2 OF`
- codeunit/Codeunit7307.txt:988 [branch] `IF WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement" THEN`
- codeunit/Codeunit7307.txt:989 [branch] `CASE WhseActivLine2."Source Type" OF`
- codeunit/Codeunit7307.txt:1011 [branch] `IF WhseActivLine."Source Type" = DATABASE::"Prod. Order Component" THEN BEGIN`
- codeunit/Codeunit7307.txt:1014 [branch] `END ELSE BEGIN`

### Codeunit 7307 / InitTempTrackingSpecification
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1044 [data_or_transaction] `SETRANGE("Serial No.",WhseActivLine2."Serial No.");`
- codeunit/Codeunit7307.txt:1045 [data_or_transaction] `SETRANGE("Lot No.",WhseActivLine2."Lot No.");`
- codeunit/Codeunit7307.txt:1046 [branch] `IF FINDSET THEN`
- codeunit/Codeunit7307.txt:1047 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:1048 [branch] `IF "Quantity (Base)" > "Qty. Registered (Base)" THEN BEGIN`
- codeunit/Codeunit7307.txt:1049 [branch] `IF QtyToRegisterBase > ("Quantity (Base)" - "Qty. Registered (Base)") THEN BEGIN`
- codeunit/Codeunit7307.txt:1053 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:1058 [branch] `IF NOT UpdateTempTracking(WhseActivLine2,QtyToHandleBase,TempTrackingSpecification) THEN BEGIN`
- codeunit/Codeunit7307.txt:1060 [data_or_transaction] `TempTrackingSpecification.SETRANGE("Serial No.",WhseActivLine2."Serial No.");`
- codeunit/Codeunit7307.txt:1061 [data_or_transaction] `TempTrackingSpecification.SETRANGE("Lot No.",WhseActivLine2."Lot No.");`
- codeunit/Codeunit7307.txt:1062 [branch] `IF TempTrackingSpecification.FINDFIRST THEN BEGIN`
- codeunit/Codeunit7307.txt:1071 [branch] `UNTIL (NEXT = 0) OR (QtyToRegisterBase = 0);`

### Codeunit 7307 / CalcQtyAvailToRegisterBase
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1082 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Serial No.",WhseActivLine."Serial No.");`
- codeunit/Codeunit7307.txt:1083 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Lot No.",WhseActivLine."Lot No.");`
- codeunit/Codeunit7307.txt:1084 [data_or_transaction, branch] `IF WhseItemTrkgLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:1085 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:1088 [branch] `UNTIL WhseItemTrkgLine.NEXT = 0;`

### Codeunit 7307 / SourceLineQtyBase
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1109 [branch] `ELSE`
- codeunit/Codeunit7307.txt:1111 [branch] `CASE WhseDocType2 OF`
- codeunit/Codeunit7307.txt:1152 [branch] `IF WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement" THEN`
- codeunit/Codeunit7307.txt:1153 [branch] `CASE WhseActivLine."Source Document" OF`
- codeunit/Codeunit7307.txt:1169 [data_or_transaction] `WhseActivLine2.SETRANGE("Activity Type",WhseActivLine."Activity Type");`
- codeunit/Codeunit7307.txt:1170 [data_or_transaction] `WhseActivLine2.SETRANGE("No.",WhseActivLine."No.");`
- codeunit/Codeunit7307.txt:1171 [data_or_transaction] `WhseActivLine2.SETFILTER("Action Type",'<%1',WhseActivLine2."Action Type"::Place);`
- codeunit/Codeunit7307.txt:1172 [data_or_transaction] `WhseActivLine2.SETFILTER("Qty. to Handle (Base)",'<>0');`
- codeunit/Codeunit7307.txt:1173 [data_or_transaction] `WhseActivLine2.SETRANGE("Breakbulk No.",0);`
- codeunit/Codeunit7307.txt:1174 [data_or_transaction, branch] `IF WhseActivLine2.FIND('-') THEN`
- codeunit/Codeunit7307.txt:1175 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:1177 [branch] `UNTIL WhseActivLine2.NEXT = 0;`

### Codeunit 7307 / CalcQtyAvailToInsertBase
Source: codeunit/Codeunit7307.txt

### Codeunit 7307 / InsertRegWhseItemTrkgLine
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1198 [branch] `IF WhseItemTrkgLine2.FINDLAST THEN`

### Codeunit 7307 / SetPointer
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1233 [branch] `ELSE`
- codeunit/Codeunit7307.txt:1235 [branch] `CASE WhseDocType2 OF`
- codeunit/Codeunit7307.txt:1292 [branch] `IF WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement" THEN BEGIN`
- codeunit/Codeunit7307.txt:1298 [branch] `IF WhseActivLine."Source Type" = DATABASE::"Prod. Order Component" THEN BEGIN`

### Codeunit 7307 / SetPointerFilter
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1314 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Source Type",WhseItemTrkgLine2."Source Type");`
- codeunit/Codeunit7307.txt:1315 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Source Subtype",WhseItemTrkgLine2."Source Subtype");`
- codeunit/Codeunit7307.txt:1316 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Source ID",WhseItemTrkgLine2."Source ID");`
- codeunit/Codeunit7307.txt:1317 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Source Batch Name",WhseItemTrkgLine2."Source Batch Name");`
- codeunit/Codeunit7307.txt:1318 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Source Prod. Order Line",WhseItemTrkgLine2."Source Prod. Order Line");`
- codeunit/Codeunit7307.txt:1319 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Source Ref. No.",WhseItemTrkgLine2."Source Ref. No.");`
- codeunit/Codeunit7307.txt:1320 [data_or_transaction] `WhseItemTrkgLine.SETRANGE("Location Code",WhseItemTrkgLine2."Location Code");`

### Codeunit 7307 / ShowHideDialog
Source: codeunit/Codeunit7307.txt

### Codeunit 7307 / CalcTotalAvailQtyToPick
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1348 [data_or_transaction] `Item.SETRANGE("Location Filter","Location Code");`
- codeunit/Codeunit7307.txt:1349 [data_or_transaction] `Item.SETRANGE("Variant Filter","Variant Code");`
- codeunit/Codeunit7307.txt:1350 [branch] `IF "Lot No." <> '' THEN BEGIN`
- codeunit/Codeunit7307.txt:1351 [branch] `IF LNRequired THEN`
- codeunit/Codeunit7307.txt:1352 [data_or_transaction] `Item.SETRANGE("Lot No. Filter","Lot No.")`
- codeunit/Codeunit7307.txt:1353 [branch] `ELSE`
- codeunit/Codeunit7307.txt:1354 [data_or_transaction] `Item.SETFILTER("Lot No. Filter",'%1|%2',"Lot No.",'')`
- codeunit/Codeunit7307.txt:1355 [branch] `END ELSE`
- codeunit/Codeunit7307.txt:1356 [data_or_transaction] `Item.SETRANGE("Lot No. Filter");`
- codeunit/Codeunit7307.txt:1357 [branch] `IF "Serial No." <> '' THEN BEGIN`
- codeunit/Codeunit7307.txt:1358 [branch] `IF SNRequired THEN`
- codeunit/Codeunit7307.txt:1359 [data_or_transaction] `Item.SETRANGE("Serial No. Filter","Serial No.")`
- codeunit/Codeunit7307.txt:1360 [branch] `ELSE`
- codeunit/Codeunit7307.txt:1361 [data_or_transaction] `Item.SETFILTER("Serial No. Filter",'%1|%2',"Serial No.",'');`
- codeunit/Codeunit7307.txt:1362 [branch] `END ELSE`
- codeunit/Codeunit7307.txt:1363 [data_or_transaction] `Item.SETRANGE("Serial No. Filter");`
- codeunit/Codeunit7307.txt:1364 [data_or_transaction] `Item.CALCFIELDS("Reserved Qty. on Inventory");`
- codeunit/Codeunit7307.txt:1370 [data_or_transaction] `WhseEntry.SETRANGE("Item No.","Item No.");`
- codeunit/Codeunit7307.txt:1371 [data_or_transaction] `WhseEntry.SETRANGE("Location Code","Location Code");`
- codeunit/Codeunit7307.txt:1372 [data_or_transaction] `WhseEntry.SETRANGE("Variant Code","Variant Code");`
- codeunit/Codeunit7307.txt:1373 [branch] `IF "Lot No." <> '' THEN`
- codeunit/Codeunit7307.txt:1374 [branch] `IF LNRequired THEN`
- codeunit/Codeunit7307.txt:1375 [data_or_transaction] `WhseEntry.SETRANGE("Lot No.","Lot No.")`
- codeunit/Codeunit7307.txt:1376 [branch] `ELSE`
- codeunit/Codeunit7307.txt:1377 [data_or_transaction] `WhseEntry.SETFILTER("Lot No.",'%1|%2',"Lot No.",'');`
- codeunit/Codeunit7307.txt:1378 [branch] `IF "Serial No." <> '' THEN`
- codeunit/Codeunit7307.txt:1379 [branch] `IF SNRequired THEN`
- codeunit/Codeunit7307.txt:1380 [data_or_transaction] `WhseEntry.SETRANGE("Serial No.","Serial No.")`
- codeunit/Codeunit7307.txt:1381 [branch] `ELSE`
- codeunit/Codeunit7307.txt:1382 [data_or_transaction] `WhseEntry.SETFILTER("Serial No.",'%1|%2',"Serial No.",'');`
- codeunit/Codeunit7307.txt:1386 [data_or_transaction] `WhseEntry.SETFILTER("Bin Type Code",'<>%1',CreatePick.GetBinTypeFilter(0)); // Pick from all but Receive area`
- codeunit/Codeunit7307.txt:1400 [branch] `IF SubTotalBase < 0 THEN BEGIN`
- codeunit/Codeunit7307.txt:1408 [branch] `IF ABS(SubTotalBase) < QtyReservedOnPickShipBase + LineReservedQtyBase THEN`
- codeunit/Codeunit7307.txt:1416 [branch] `END ELSE`
- codeunit/Codeunit7307.txt:1418 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:1421 [data_or_transaction] `ItemLedgEntry.SETRANGE("Item No.","Item No.");`
- codeunit/Codeunit7307.txt:1422 [data_or_transaction] `ItemLedgEntry.SETRANGE("Variant Code","Variant Code");`
- codeunit/Codeunit7307.txt:1423 [data_or_transaction] `ItemLedgEntry.SETRANGE(Open,TRUE);`
- codeunit/Codeunit7307.txt:1424 [data_or_transaction] `ItemLedgEntry.SETRANGE("Location Code","Location Code");`
- codeunit/Codeunit7307.txt:1426 [branch] `IF SNRequired THEN`
- codeunit/Codeunit7307.txt:1427 [data_or_transaction] `ItemLedgEntry.SETRANGE("Serial No.","Serial No.")`
- codeunit/Codeunit7307.txt:1428 [branch] `ELSE`
- codeunit/Codeunit7307.txt:1429 [data_or_transaction] `ItemLedgEntry.SETFILTER("Serial No.",'%1|%2',"Serial No.",'');`
- codeunit/Codeunit7307.txt:1431 [branch] `IF LNRequired THEN`
- codeunit/Codeunit7307.txt:1432 [data_or_transaction] `ItemLedgEntry.SETRANGE("Lot No.","Lot No.")`
- codeunit/Codeunit7307.txt:1433 [branch] `ELSE`
- codeunit/Codeunit7307.txt:1434 [data_or_transaction] `ItemLedgEntry.SETFILTER("Lot No.",'%1|%2',"Lot No.",'');`

### Codeunit 7307 / CalcQtyPickedNotShipped
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1465 [data_or_transaction] `ReservEntry.SETRANGE("Item No.","Item No.");`
- codeunit/Codeunit7307.txt:1466 [data_or_transaction] `ReservEntry.SETRANGE("Variant Code","Variant Code");`
- codeunit/Codeunit7307.txt:1467 [data_or_transaction] `ReservEntry.SETRANGE("Location Code","Location Code");`
- codeunit/Codeunit7307.txt:1468 [data_or_transaction] `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Surplus);`
- codeunit/Codeunit7307.txt:1470 [branch] `IF SNRequired THEN`
- codeunit/Codeunit7307.txt:1471 [data_or_transaction] `ReservEntry.SETRANGE("Serial No.","Serial No.")`
- codeunit/Codeunit7307.txt:1472 [branch] `ELSE`
- codeunit/Codeunit7307.txt:1473 [data_or_transaction] `ReservEntry.SETFILTER("Serial No.",'%1|%2',"Serial No.",'');`
- codeunit/Codeunit7307.txt:1475 [branch] `IF LNRequired THEN`
- codeunit/Codeunit7307.txt:1476 [data_or_transaction] `ReservEntry.SETRANGE("Lot No.","Lot No.")`
- codeunit/Codeunit7307.txt:1477 [branch] `ELSE`
- codeunit/Codeunit7307.txt:1478 [data_or_transaction] `ReservEntry.SETFILTER("Lot No.",'%1|%2',"Lot No.",'');`
- codeunit/Codeunit7307.txt:1480 [data_or_transaction, branch] `IF ReservEntry.FIND('-') THEN`
- codeunit/Codeunit7307.txt:1481 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:1490 [branch] `UNTIL ReservEntry.NEXT = 0;`
- codeunit/Codeunit7307.txt:1492 [branch] `IF SNRequired OR LNRequired THEN BEGIN`
- codeunit/Codeunit7307.txt:1493 [data_or_transaction] `RegWhseActivLine.SETRANGE("Activity Type","Activity Type");`
- codeunit/Codeunit7307.txt:1494 [data_or_transaction] `RegWhseActivLine.SETRANGE("No.","No.");`
- codeunit/Codeunit7307.txt:1495 [data_or_transaction] `RegWhseActivLine.SETRANGE("Line No.","Line No.");`
- codeunit/Codeunit7307.txt:1496 [data_or_transaction] `RegWhseActivLine.SETRANGE("Lot No.","Lot No.");`
- codeunit/Codeunit7307.txt:1497 [data_or_transaction] `RegWhseActivLine.SETRANGE("Serial No.","Serial No.");`
- codeunit/Codeunit7307.txt:1498 [data_or_transaction] `RegWhseActivLine.SETRANGE("Bin Code","Bin Code");`
- codeunit/Codeunit7307.txt:1499 [branch] `IF RegWhseActivLine.FINDSET THEN`
- codeunit/Codeunit7307.txt:1500 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:1502 [branch] `UNTIL RegWhseActivLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:1504 [branch] `END ELSE`

### Codeunit 7307 / GetItem
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1513 [branch] `IF ItemNo <> Item."No." THEN`

### Codeunit 7307 / EnsureAuthorizationOfSourceDoc
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1525 [data_or_transaction] `SETRANGE("Source Type",DATABASE::"Sales Line");`
- codeunit/Codeunit7307.txt:1526 [data_or_transaction] `SETRANGE("Source Document","Source Document"::"Sales Order");`
- codeunit/Codeunit7307.txt:1527 [branch] `IF FINDSET THEN`
- codeunit/Codeunit7307.txt:1528 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:1529 [branch] `IF SalesHeader.GET(SalesHeader."Document Type"::Order,"Source No.") THEN`
- codeunit/Codeunit7307.txt:1530 [branch] `IF DOPaymentMgt.IsValidPaymentMethod(SalesHeader."Payment Method Code") AND DOPaymentMgt.IsAuthorizationRequired THEN`
- codeunit/Codeunit7307.txt:1532 [branch] `UNTIL NEXT = 0;`

### Codeunit 7307 / UpdateTempTracking
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1547 [branch] `IF WhseActivLine."Source Type" = DATABASE::"Prod. Order Component" THEN BEGIN`
- codeunit/Codeunit7307.txt:1550 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7307.txt:1556 [data_or_transaction] `TempTrackingSpecification.SETRANGE("Serial No.","Serial No.");`
- codeunit/Codeunit7307.txt:1557 [data_or_transaction] `TempTrackingSpecification.SETRANGE("Lot No.","Lot No.");`
- codeunit/Codeunit7307.txt:1558 [branch] `IF TempTrackingSpecification.ISEMPTY THEN BEGIN`

### Codeunit 7307 / CheckItemTrackingInfoBlocked
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1585 [branch] `IF (SerialNo = '') AND (LotNo = '') THEN`
- codeunit/Codeunit7307.txt:1588 [branch] `IF SerialNo <> '' THEN`
- codeunit/Codeunit7307.txt:1589 [branch] `IF SerialNoInfo.GET(ItemNo,VariantCode,SerialNo) THEN`
- codeunit/Codeunit7307.txt:1590 [data_or_transaction] `SerialNoInfo.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit7307.txt:1592 [branch] `IF LotNo <> '' THEN`
- codeunit/Codeunit7307.txt:1593 [branch] `IF LotNoInfo.GET(ItemNo,VariantCode,LotNo) THEN`
- codeunit/Codeunit7307.txt:1594 [data_or_transaction] `LotNoInfo.TESTFIELD(Blocked,FALSE);`

### Codeunit 7307 / UpdateWindow
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1599 [branch] `IF NOT HideDialog THEN`
- codeunit/Codeunit7307.txt:1600 [branch] `CASE ControlNo OF`

### Codeunit 7307 / CheckLines
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1620 [data_or_transaction, branch] `IF WhseActivLine.FIND('-') THEN`
- codeunit/Codeunit7307.txt:1621 [branch] `REPEAT`
- codeunit/Codeunit7307.txt:1625 [data_or_transaction] `WhseActivLine.TESTFIELD("Item No.");`
- codeunit/Codeunit7307.txt:1629 [data_or_transaction] `WhseActivLine.TESTFIELD("Destination No.");`
- codeunit/Codeunit7307.txt:1633 [branch] `IF Location."Bin Mandatory" THEN BEGIN`
- codeunit/Codeunit7307.txt:1634 [data_or_transaction] `WhseActivLine.TESTFIELD("Unit of Measure Code");`
- codeunit/Codeunit7307.txt:1635 [data_or_transaction] `WhseActivLine.TESTFIELD("Bin Code");`
- codeunit/Codeunit7307.txt:1646 [branch] `UNTIL WhseActivLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:1649 [branch] `IF Location."Bin Mandatory" THEN BEGIN`
- codeunit/Codeunit7307.txt:1654 [branch] `IF "Registering No." = '' THEN BEGIN`
- codeunit/Codeunit7307.txt:1655 [data_or_transaction] `TESTFIELD("Registering No. Series");`

### Codeunit 7307 / UpdateSourceDocForInvtMovement
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1671 [branch] `CASE "Source Document" OF`
- codeunit/Codeunit7307.txt:1686 [branch] `ELSE`

### Codeunit 7307 / GetNextTempEntryNo
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1693 [branch] `IF TempTrackingSpecification.FINDLAST THEN`

### Codeunit 7307 / PickFinished
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1708 [data_or_transaction] `lRec_WhseActHeader.SETRANGE(Type,par_WhseActLine."Activity Type");`
- codeunit/Codeunit7307.txt:1709 [data_or_transaction] `lRec_WhseActHeader.SETRANGE("No.",par_WhseActLine."No.");`
- codeunit/Codeunit7307.txt:1710 [branch] `IF lRec_WhseActHeader.FINDFIRST THEN BEGIN`
- codeunit/Codeunit7307.txt:1716 [branch] `IF par_fromHH THEN`
- codeunit/Codeunit7307.txt:1737 [data_or_transaction] `MODIFY(TRUE);`
- codeunit/Codeunit7307.txt:1740 [data_or_transaction] `lRec_WhseActLine.SETRANGE("Activity Type", Type);`
- codeunit/Codeunit7307.txt:1741 [data_or_transaction] `lRec_WhseActLine.SETRANGE("No.", "No.");`
- codeunit/Codeunit7307.txt:1742 [data_or_transaction] `lRec_WhseActLine.SETRANGE("Action Type", lRec_WhseActLine."Action Type"::Take);`
- codeunit/Codeunit7307.txt:1743 [data_or_transaction] `lRec_WhseActLine.SETRANGE(Processed, FALSE);`
- codeunit/Codeunit7307.txt:1744 [data_or_transaction, branch] `IF lRec_WhseActLine.FIND('-') THEN REPEAT`
- codeunit/Codeunit7307.txt:1747 [branch] `UNTIL lRec_WhseActLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:1749 [data_or_transaction] `lRec_WhseShipmHeader.SETRANGE(lRec_WhseShipmHeader."No.","Shipment/Receipt No.");`
- codeunit/Codeunit7307.txt:1750 [data_or_transaction, branch] `IF lRec_WhseShipmHeader.FIND('-') THEN BEGIN`
- codeunit/Codeunit7307.txt:1753 [branch] `IF par_fromHH THEN`
- codeunit/Codeunit7307.txt:1755 [branch] `ELSE`

### Codeunit 7307 / PickFinishedFromRegisteredPick
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1769 [branch] `IF NOT par_RegisteredPick.Finished THEN BEGIN //T19.02`
- codeunit/Codeunit7307.txt:1774 [branch] `IF par_RegisteredPick."Assigned User ID" = '' THEN BEGIN`
- codeunit/Codeunit7307.txt:1785 [data_or_transaction] `lRec_RegWhseActLine.SETRANGE("Activity Type", Type);`
- codeunit/Codeunit7307.txt:1786 [data_or_transaction] `lRec_RegWhseActLine.SETRANGE("No.", "No.");`
- codeunit/Codeunit7307.txt:1787 [data_or_transaction] `lRec_RegWhseActLine.SETRANGE("Action Type", lRec_RegWhseActLine."Action Type"::Take);`
- codeunit/Codeunit7307.txt:1788 [data_or_transaction] `lRec_RegWhseActLine.SETRANGE(Processed, FALSE);`
- codeunit/Codeunit7307.txt:1789 [data_or_transaction, branch] `IF lRec_RegWhseActLine.FIND('-') THEN REPEAT`
- codeunit/Codeunit7307.txt:1792 [branch] `UNTIL lRec_RegWhseActLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:1794 [data_or_transaction] `lRec_WhseShipmHeader.SETRANGE(lRec_WhseShipmHeader."No.","Shipment/Receipt No.");`
- codeunit/Codeunit7307.txt:1795 [data_or_transaction, branch] `IF lRec_WhseShipmHeader.FIND('-') THEN BEGIN`

### Codeunit 7307 / UndoPickFinished
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1823 [data_or_transaction] `lRec_RegWhseActLine.SETRANGE("Activity Type", Type);`
- codeunit/Codeunit7307.txt:1824 [data_or_transaction] `lRec_RegWhseActLine.SETRANGE("No.", "No.");`
- codeunit/Codeunit7307.txt:1825 [data_or_transaction] `lRec_RegWhseActLine.SETRANGE("Action Type", lRec_RegWhseActLine."Action Type"::Take);`
- codeunit/Codeunit7307.txt:1826 [data_or_transaction] `lRec_RegWhseActLine.SETRANGE(Processed, FALSE);`
- codeunit/Codeunit7307.txt:1827 [data_or_transaction, branch] `IF lRec_RegWhseActLine.FIND('-') THEN REPEAT`
- codeunit/Codeunit7307.txt:1830 [branch] `UNTIL lRec_RegWhseActLine.NEXT = 0;`
- codeunit/Codeunit7307.txt:1832 [data_or_transaction] `lRec_WhseShipmHeader.SETRANGE(lRec_WhseShipmHeader."No.","Shipment/Receipt No.");`
- codeunit/Codeunit7307.txt:1833 [data_or_transaction, branch] `IF lRec_WhseShipmHeader.FIND('-') THEN BEGIN`

### Codeunit 7307 / SetAssigned
Source: codeunit/Codeunit7307.txt
- codeunit/Codeunit7307.txt:1849 [branch] `IF par_FromHH THEN`
- codeunit/Codeunit7307.txt:1852 [branch] `IF par_WhseActHeader."Assigned User ID" = '' THEN`
- codeunit/Codeunit7307.txt:1854 [branch] `IF par_WhseActHeader."Assignment Date" = 0D THEN`
- codeunit/Codeunit7307.txt:1856 [branch] `IF par_WhseActHeader."Assignment Time" = 0T THEN`

### Codeunit 7307 / setFromHH
Source: codeunit/Codeunit7307.txt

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
- codeunit/Codeunit5763.txt:117 [data_or_transaction] `FINDSET(TRUE,TRUE);`
- codeunit/Codeunit5763.txt:118 [branch] `REPEAT`
- codeunit/Codeunit5763.txt:119 [data_or_transaction] `SETRANGE("Source Type","Source Type");`
- codeunit/Codeunit5763.txt:120 [data_or_transaction] `SETRANGE("Source Subtype","Source Subtype");`
- codeunit/Codeunit5763.txt:121 [data_or_transaction] `SETRANGE("Source No.","Source No.");`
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

## Cross-object and local dispatch edges
- Codeunit 7307:86 → Codeunit 7307.CheckWhseItemTrkgLine (local)
- Codeunit 7307:89 → Codeunit 7307.LocationGet (local)
- Codeunit 7307:91 → Codeunit 7307.UpdateWindow (local)
- Codeunit 7307:103 → Codeunit 7307.CreateRegActivHeader (local)
- Codeunit 7307:106 → Codeunit 7307.UpdateWindow (local)
- Codeunit 7307:107 → Codeunit 7307.UpdateWindow (local)
- Codeunit 7307:109 → Codeunit 7307.RegisterWhseJnlLine (local)
- Codeunit 7307:110 → Codeunit 7307.CreateRegActivLine (local)
- Codeunit 7307:119 → Codeunit 7307.UpdateWhseSourceDocLine (local)
- Codeunit 7307:147 → Codeunit 7307.UpdateWhseDocHeader (local)
- Codeunit 7307:150 → Codeunit 7307.DeleteBinContent (local)
- Codeunit 7307:220 → Codeunit 7307.LocationGet (local)
- Codeunit 7307:225 → Codeunit 7307.GetItemUnitOfMeasure2 (local)
- Codeunit 7307:401 → Codeunit 7307.UpdateWhseShptLine (local)
- Codeunit 7307:404 → Codeunit 7307.RegisterWhseItemTrkgLine (local)
- Codeunit 7307:408 → Codeunit 7307.UpdateWhseIntPickLine (local)
- Codeunit 7307:411 → Codeunit 7307.RegisterWhseItemTrkgLine (local)
- Codeunit 7307:415 → Codeunit 7307.UpdateProdCompLine (local)
- Codeunit 7307:418 → Codeunit 7307.RegisterWhseItemTrkgLine (local)
- Codeunit 7307:422 → Codeunit 7307.UpdateAssemblyLine (local)
- Codeunit 7307:425 → Codeunit 7307.RegisterWhseItemTrkgLine (local)
- Codeunit 7307:429 → Codeunit 7307.UpdatePostedWhseRcptLine (local)
- Codeunit 7307:432 → Codeunit 7307.RegisterWhseItemTrkgLine (local)
- Codeunit 7307:436 → Codeunit 7307.UpdateWhseIntPutAwayLine (local)
- Codeunit 7307:439 → Codeunit 7307.RegisterWhseItemTrkgLine (local)
- Codeunit 7307:445 → Codeunit 7307.UpdateSourceDocForInvtMovement (local)
- Codeunit 7307:769 → Codeunit 7307.CalcBreakBulkQtyToPlace (local)
- Codeunit 7307:770 → Codeunit 7307.GetItem (local)
- Codeunit 7307:894 → Codeunit 7307.CalcQtyAvailToInsertBase (local)
- Codeunit 7307:902 → Codeunit 7307.CalcQtyAvailToRegisterBase (local)
- Codeunit 7307:909 → Codeunit 7307.CalcTotalAvailQtyToPick (local)
- Codeunit 7307:912 → Codeunit 7307.CalcTotalAvailQtyToPick (local)
- Codeunit 7307:945 → Codeunit 7307.InitTempTrackingSpecification (local)
- Codeunit 7307:953 → Codeunit 7307.InsertRegWhseItemTrkgLine (local)
- Codeunit 7307:1004 → Codeunit 7307.GetNextTempEntryNo (local)
- Codeunit 7307:1041 → Codeunit 7307.SetPointerFilter (local)
- Codeunit 7307:1058 → Codeunit 7307.UpdateTempTracking (local)
- Codeunit 7307:1081 → Codeunit 7307.SetPointerFilter (local)
- Codeunit 7307:1187 → Codeunit 7307.SetPointerFilter (local)
- Codeunit 7307:1189 → Codeunit 7307.SourceLineQtyBase (local)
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
- Codeunit 5763:767 → Codeunit 5763.GetItemUnitOfMeasure2 (local)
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
- Codeunit 50051:69 → Codeunit 50051.CekPostOwnTransfer (local)
- Codeunit 50051:596 → Codeunit 50051.ValidateOwnerField (local)
- Codeunit 50051:673 → Codeunit 50051.InitCode39 (local)
- Codeunit 50051:729 → Codeunit 50051.CreateBMPHeader (local)
- Codeunit 50051:732 → Codeunit 50051.CreateBarcodeDetail (local)
- Codeunit 7307:86 → Codeunit 7307.CheckWhseItemTrkgLine (local)
- Codeunit 7307:89 → Codeunit 7307.LocationGet (local)
- Codeunit 7307:91 → Codeunit 7307.UpdateWindow (local)
- Codeunit 7307:103 → Codeunit 7307.CreateRegActivHeader (local)
- Codeunit 7307:106 → Codeunit 7307.UpdateWindow (local)
- Codeunit 7307:107 → Codeunit 7307.UpdateWindow (local)
- Codeunit 7307:109 → Codeunit 7307.RegisterWhseJnlLine (local)
- Codeunit 7307:110 → Codeunit 7307.CreateRegActivLine (local)
- Codeunit 7307:119 → Codeunit 7307.UpdateWhseSourceDocLine (local)
- Codeunit 7307:147 → Codeunit 7307.UpdateWhseDocHeader (local)
- Codeunit 7307:150 → Codeunit 7307.DeleteBinContent (local)
- Codeunit 7307:220 → Codeunit 7307.LocationGet (local)
- Codeunit 7307:225 → Codeunit 7307.GetItemUnitOfMeasure2 (local)
- Codeunit 7307:401 → Codeunit 7307.UpdateWhseShptLine (local)
- Codeunit 7307:404 → Codeunit 7307.RegisterWhseItemTrkgLine (local)
- Codeunit 7307:408 → Codeunit 7307.UpdateWhseIntPickLine (local)
- Codeunit 7307:411 → Codeunit 7307.RegisterWhseItemTrkgLine (local)
- Codeunit 7307:415 → Codeunit 7307.UpdateProdCompLine (local)
- Codeunit 7307:418 → Codeunit 7307.RegisterWhseItemTrkgLine (local)
- Codeunit 7307:422 → Codeunit 7307.UpdateAssemblyLine (local)
- Codeunit 7307:425 → Codeunit 7307.RegisterWhseItemTrkgLine (local)
- Codeunit 7307:429 → Codeunit 7307.UpdatePostedWhseRcptLine (local)
- Codeunit 7307:432 → Codeunit 7307.RegisterWhseItemTrkgLine (local)
- Codeunit 7307:436 → Codeunit 7307.UpdateWhseIntPutAwayLine (local)
- Codeunit 7307:439 → Codeunit 7307.RegisterWhseItemTrkgLine (local)
- Codeunit 7307:445 → Codeunit 7307.UpdateSourceDocForInvtMovement (local)
- Codeunit 7307:769 → Codeunit 7307.CalcBreakBulkQtyToPlace (local)
- Codeunit 7307:770 → Codeunit 7307.GetItem (local)
- Codeunit 7307:894 → Codeunit 7307.CalcQtyAvailToInsertBase (local)
- Codeunit 7307:902 → Codeunit 7307.CalcQtyAvailToRegisterBase (local)
- Codeunit 7307:909 → Codeunit 7307.CalcTotalAvailQtyToPick (local)
- Codeunit 7307:912 → Codeunit 7307.CalcTotalAvailQtyToPick (local)
- Codeunit 7307:945 → Codeunit 7307.InitTempTrackingSpecification (local)
- Codeunit 7307:953 → Codeunit 7307.InsertRegWhseItemTrkgLine (local)
- Codeunit 7307:1004 → Codeunit 7307.GetNextTempEntryNo (local)
- Codeunit 7307:1041 → Codeunit 7307.SetPointerFilter (local)
- Codeunit 7307:1058 → Codeunit 7307.UpdateTempTracking (local)
- Codeunit 7307:1081 → Codeunit 7307.SetPointerFilter (local)
- Codeunit 7307:1187 → Codeunit 7307.SetPointerFilter (local)
- Codeunit 7307:1189 → Codeunit 7307.SourceLineQtyBase (local)
- Codeunit 7307:1208 → Codeunit 7307.SetPointer (local)
- Codeunit 7307:1313 → Codeunit 7307.SetPointer (local)
- Codeunit 7307:1346 → Codeunit 7307.GetItem (local)
- Codeunit 7307:1347 → Codeunit 7307.LocationGet (local)
- Codeunit 7307:1439 → Codeunit 7307.CalcQtyPickedNotShipped (local)
- Codeunit 7307:1542 → Codeunit 7307.GetNextTempEntryNo (local)
- Codeunit 7307:1623 → Codeunit 7307.UpdateWindow (local)
- Codeunit 7307:1637 → Codeunit 7307.UpdateTempBinContentBuffer (local)
- Codeunit 7307:1644 → Codeunit 7307.CheckItemTrackingInfoBlocked (local)
- Codeunit 7307:1674 → Codeunit 7307.UpdateProdCompLine (local)
- Codeunit 7307:1677 → Codeunit 7307.RegisterWhseItemTrkgLine (local)
- Codeunit 7307:1681 → Codeunit 7307.UpdateAssemblyLine (local)
- Codeunit 7307:1684 → Codeunit 7307.RegisterWhseItemTrkgLine (local)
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
- Codeunit 5763:767 → Codeunit 5763.GetItemUnitOfMeasure2 (local)
- Codeunit 5763:1235 → Codeunit 5763.code (local)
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
- Codeunit 50051:69 → Codeunit 50051.CekPostOwnTransfer (local)
- Codeunit 50051:596 → Codeunit 50051.ValidateOwnerField (local)
- Codeunit 50051:673 → Codeunit 50051.InitCode39 (local)
- Codeunit 50051:729 → Codeunit 50051.CreateBMPHeader (local)
- Codeunit 50051:732 → Codeunit 50051.CreateBarcodeDetail (local)

## Source traversal limitations
- Traversal truncated: false
- Unresolved targets: 0
- Discovered procedures in loaded objects: 114
- Visited procedures: 114
- Pending nodes at cap: 0
- Source statements line-verified: 1895
- Invalid source evidence: 0
- Variable-typed and event-based dispatch may not resolve statically.

## Coverage metrics
- Source nodes visited: 118
- Source call edges: 187
- Source statements: 1895
- Unresolved source nodes: 0
- Discovered procedures: 114
- Visited procedures: 114
- Pending at cap: 0
- Source lines verified: 1895

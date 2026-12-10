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
- codeunit/Codeunit7307.txt:193 [data_or_transaction] `COMMIT;`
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
- codeunit/Codeunit7307.txt:193 [data_or_transaction] `COMMIT;`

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
- codeunit/Codeunit7307.txt:1658 [data_or_transaction] `COMMIT;`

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

### Codeunit 414 / object scope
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
- codeunit/Codeunit414.txt:210 [branch] `IF Status = Status::Open THEN`
- codeunit/Codeunit414.txt:212 [state_assignment] `Status := Status::Open;`
- codeunit/Codeunit414.txt:214 [branch] `IF "Document Type" <> "Document Type"::Order THEN`
- codeunit/Codeunit414.txt:221 [data_or_transaction] `MODIFY(TRUE);`
- codeunit/Codeunit414.txt:222 [branch] `IF "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"] THEN`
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
- codeunit/Codeunit414.txt:305 [branch] `IF ApprovalManagement.CheckApprSalesDocument(SalesHeader) THEN BEGIN`
- codeunit/Codeunit414.txt:306 [branch] `CASE Status OF`
- codeunit/Codeunit414.txt:308 [data_or_transaction] `ERROR(Text003);`
- codeunit/Codeunit414.txt:312 [branch] `END ELSE`
- codeunit/Codeunit414.txt:321 [data_or_transaction] `SalesLines.SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit414.txt:322 [data_or_transaction] `SalesLines.SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit414.txt:323 [data_or_transaction] `SalesLines.SETFILTER("Prepmt. Line Amount",'<>%1',0);`
- codeunit/Codeunit414.txt:324 [data_or_transaction, branch] `IF SalesLines.FIND('-') THEN`
- codeunit/Codeunit414.txt:325 [branch] `REPEAT`
- codeunit/Codeunit414.txt:326 [branch] `IF SalesLines."Prepmt. Amt. Inv." <> SalesLines."Prepmt. Line Amount" THEN`
- codeunit/Codeunit414.txt:328 [branch] `UNTIL SalesLines.NEXT = 0;`
- codeunit/Codeunit414.txt:340 [branch] `IF UserSetup."Unlimited Sales Approval" THEN`
- codeunit/Codeunit414.txt:343 [branch] `IF AppAmountLCY > UserSetup."Sales Amount Approval Limit" THEN`
- codeunit/Codeunit414.txt:344 [data_or_transaction] `ERROR(Text002);`
- codeunit/Codeunit414.txt:354 [data_or_transaction] `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit414.txt:355 [data_or_transaction] `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit414.txt:356 [branch] `IF SalesLine.FINDSET THEN`
- codeunit/Codeunit414.txt:357 [branch] `REPEAT`
- codeunit/Codeunit414.txt:358 [branch] `IF SalesLine.AsmToOrderExists(AsmHeader) THEN`
- codeunit/Codeunit414.txt:359 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Release Assembly Document",AsmHeader);`
- codeunit/Codeunit414.txt:360 [branch] `UNTIL SalesLine.NEXT = 0;`
- codeunit/Codeunit414.txt:369 [data_or_transaction] `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- codeunit/Codeunit414.txt:370 [data_or_transaction] `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- codeunit/Codeunit414.txt:371 [branch] `IF SalesLine.FINDSET THEN`
- codeunit/Codeunit414.txt:372 [branch] `REPEAT`
- codeunit/Codeunit414.txt:373 [branch] `IF SalesLine.AsmToOrderExists(AsmHeader) THEN`
- codeunit/Codeunit414.txt:375 [branch] `UNTIL SalesLine.NEXT = 0;`
- codeunit/Codeunit414.txt:385 [branch] `IF "Document Type" = "Document Type"::"Return Order" THEN`
- codeunit/Codeunit414.txt:386 [branch] `IF CONFIRM('Apakah RSO ini memiliki COS Pengganti ?') THEN BEGIN`
- codeunit/Codeunit414.txt:387 [data_or_transaction] `SalesHeader1.SETRANGE(SalesHeader1."Document Type",SalesHeader1."Document Type"::Order);`
- codeunit/Codeunit414.txt:388 [data_or_transaction] `SalesHeader1.SETRANGE(SalesHeader1."Responsibility Center","Responsibility Center");`
- codeunit/Codeunit414.txt:391 [data_or_transaction] `SalesHeader1.SETRANGE(SalesHeader1."Ex.Faktur Pengganti",TRUE);`
- codeunit/Codeunit414.txt:392 [branch] `IF PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK THEN`
- codeunit/Codeunit414.txt:394 [branch] `ELSE`
- codeunit/Codeunit414.txt:399 [branch] `IF Flag THEN BEGIN`
- codeunit/Codeunit414.txt:403 [branch] `END ELSE BEGIN`
- codeunit/Codeunit414.txt:416 [branch] `IF (recSalesHeader."Shortcut Dimension 1 Code" = '') THEN`
- codeunit/Codeunit414.txt:417 [data_or_transaction] `ERROR('Dept. Code masih kosong');`
- codeunit/Codeunit414.txt:427 [data_or_transaction] `ERROR('Dept Code %1 hanya bisa dipakai di tahun 2019',recSalesHeader."Shortcut Dimension 1 Code");  }`

### Codeunit 415 / object scope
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
- codeunit/Codeunit415.txt:199 [branch] `IF Status = Status::Open THEN`
- codeunit/Codeunit415.txt:203 [branch] `IF (PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL') THEN`
- codeunit/Codeunit415.txt:204 [data_or_transaction] `ERROR('Untuk reopen PO ini silakan terlebih dahulu minta reject kepada %1',PurchHeader."Approval Now" );`
- codeunit/Codeunit415.txt:207 [branch] `IF "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"] THEN`
- codeunit/Codeunit415.txt:209 [state_assignment] `Status := Status::Open;`
- codeunit/Codeunit415.txt:211 [data_or_transaction] `MODIFY(TRUE);`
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
- codeunit/Codeunit415.txt:299 [branch] `IF ApprovalManagement.CheckApprPurchaseDocument(PurchHeader) THEN BEGIN`
- codeunit/Codeunit415.txt:300 [branch] `CASE Status OF`
- codeunit/Codeunit415.txt:302 [data_or_transaction] `ERROR(Text003);`
- codeunit/Codeunit415.txt:306 [branch] `END ELSE`
- codeunit/Codeunit415.txt:315 [data_or_transaction] `PurchaseLines.SETRANGE("Document Type",PurchaseHeader."Document Type");`
- codeunit/Codeunit415.txt:316 [data_or_transaction] `PurchaseLines.SETRANGE("Document No.",PurchaseHeader."No.");`
- codeunit/Codeunit415.txt:317 [data_or_transaction] `PurchaseLines.SETFILTER("Prepmt. Line Amount",'<>%1',0);`
- codeunit/Codeunit415.txt:318 [data_or_transaction, branch] `IF PurchaseLines.FIND('-') THEN`
- codeunit/Codeunit415.txt:319 [branch] `REPEAT`
- codeunit/Codeunit415.txt:320 [branch] `IF PurchaseLines."Prepmt. Amt. Inv." <> PurchaseLines."Prepmt. Line Amount" THEN`
- codeunit/Codeunit415.txt:322 [branch] `UNTIL PurchaseLines.NEXT = 0;`
- codeunit/Codeunit415.txt:334 [branch] `IF UserSetup."Unlimited Purchase Approval" THEN`
- codeunit/Codeunit415.txt:337 [branch] `IF AppAmountLCY > UserSetup."Purchase Amount Approval Limit" THEN`
- codeunit/Codeunit415.txt:338 [data_or_transaction] `ERROR(Text002);`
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
- codeunit/Codeunit415.txt:433 [branch] `IF (recPurchaseHeader."Shortcut Dimension 1 Code" = '') THEN`
- codeunit/Codeunit415.txt:434 [data_or_transaction] `ERROR('Dept. Code masih kosong');`
- codeunit/Codeunit415.txt:445 [data_or_transaction] `ERROR('Dept Code %1 hanya bisa dipakai di tahun 2019',recPurchaseHeader."Shortcut Dimension 1 Code");     }`

### Codeunit 416 / object scope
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
- codeunit/Codeunit416.txt:88 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Release Service Document",ServHeader);`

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

### Codeunit 5704 / object scope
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
- codeunit/Codeunit5704.txt:425 [branch] `IF Rec_Loc.GET(TransShptHeader2."Transfer-from Code") AND Rec_Loc.Ownership THEN`
- codeunit/Codeunit5704.txt:426 [branch] `IF (TransShptLine2.Owner <> '') THEN`
- codeunit/Codeunit5704.txt:428 [branch] `ELSE`
- codeunit/Codeunit5704.txt:452 [state_assignment] `ItemJnlLine.Quantity := TransShptLine2.Quantity;`
- codeunit/Codeunit5704.txt:484 [branch] `IF (Rec_Item."Item Tracking Code" <> '') THEN`
- codeunit/Codeunit5704.txt:486 [branch] `ELSE`
- codeunit/Codeunit5704.txt:500 [data_or_transaction] `InvtCommentLine.SETRANGE("Document Type",FromDocumentType);`
- codeunit/Codeunit5704.txt:501 [data_or_transaction] `InvtCommentLine.SETRANGE("No.",FromNumber);`
- codeunit/Codeunit5704.txt:502 [data_or_transaction, branch] `IF InvtCommentLine.FIND('-') THEN`
- codeunit/Codeunit5704.txt:503 [branch] `REPEAT`
- codeunit/Codeunit5704.txt:508 [branch] `UNTIL InvtCommentLine.NEXT = 0;`
- codeunit/Codeunit5704.txt:517 [data_or_transaction] `TransLine.SETRANGE("Document No.",TransHeader."No.");`
- codeunit/Codeunit5704.txt:518 [branch] `IF TransLine.FINDFIRST THEN BEGIN`
- codeunit/Codeunit5704.txt:526 [branch] `IF TransferLine."Line No." = 0 THEN`
- codeunit/Codeunit5704.txt:527 [branch] `IF NOT DimMgt.CheckDimIDComb(TransferHeader."Dimension Set ID") THEN`
- codeunit/Codeunit5704.txt:528 [data_or_transaction] `ERROR(`
- codeunit/Codeunit5704.txt:531 [branch] `IF TransferLine."Line No." <> 0 THEN`
- codeunit/Codeunit5704.txt:532 [branch] `IF NOT DimMgt.CheckDimIDComb(TransferLine."Dimension Set ID") THEN`
- codeunit/Codeunit5704.txt:533 [data_or_transaction] `ERROR(`
- codeunit/Codeunit5704.txt:545 [branch] `IF TransferLine."Line No." = 0 THEN`
- codeunit/Codeunit5704.txt:546 [branch] `IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferHeader."Dimension Set ID") THEN`
- codeunit/Codeunit5704.txt:547 [data_or_transaction] `ERROR(Text007,TransHeader."No.",TransferLine."Line No.",DimMgt.GetDimValuePostingErr);`
- codeunit/Codeunit5704.txt:549 [branch] `IF TransferLine."Line No." <> 0 THEN`
- codeunit/Codeunit5704.txt:550 [branch] `IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferLine."Dimension Set ID") THEN`
- codeunit/Codeunit5704.txt:551 [data_or_transaction] `ERROR(Text007,TransHeader."No.",TransferLine."Line No.",DimMgt.GetDimValuePostingErr);`
- codeunit/Codeunit5704.txt:563 [data_or_transaction] `TransLine3.SETRANGE("Document No.",FromDocNo);`
- codeunit/Codeunit5704.txt:564 [branch] `IF TransLine3.FINDLAST THEN`
- codeunit/Codeunit5704.txt:576 [branch] `IF WhsePosting THEN BEGIN`
- codeunit/Codeunit5704.txt:582 [branch] `IF ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2) THEN BEGIN`
- codeunit/Codeunit5704.txt:583 [data_or_transaction] `TempHandlingSpecification2.SETRANGE("Buffer Status",0);`
- codeunit/Codeunit5704.txt:584 [data_or_transaction, branch] `IF TempHandlingSpecification2.FIND('-') THEN BEGIN`
- codeunit/Codeunit5704.txt:585 [branch] `REPEAT`
- codeunit/Codeunit5704.txt:586 [branch] `IF WhsePosting OR WhseShip OR InvtPickPutaway THEN BEGIN`
- codeunit/Codeunit5704.txt:589 [branch] `IF WhseSNRequired OR WhseLNRequired THEN BEGIN`
- codeunit/Codeunit5704.txt:608 [branch] `UNTIL TempHandlingSpecification2.NEXT = 0;`
- codeunit/Codeunit5704.txt:611 [branch] `END ELSE`
- codeunit/Codeunit5704.txt:620 [data_or_transaction] `TempHandlingSpecification.SETRANGE("Source Prod. Order Line",ToTransLine."Derived From Line No.");`
- codeunit/Codeunit5704.txt:621 [data_or_transaction, branch] `IF TempHandlingSpecification.FIND('-') THEN BEGIN`
- codeunit/Codeunit5704.txt:622 [branch] `REPEAT`
- codeunit/Codeunit5704.txt:626 [branch] `UNTIL TempHandlingSpecification.NEXT = 0;`
- codeunit/Codeunit5704.txt:630 [branch] `IF TransferQty > 0 THEN`
- codeunit/Codeunit5704.txt:641 [branch] `IF Location."Require Pick" OR Location."Require Shipment" THEN BEGIN`
- codeunit/Codeunit5704.txt:642 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit5704.txt:644 [branch] `ELSE`
- codeunit/Codeunit5704.txt:655 [branch] `IF ShowError THEN`
- codeunit/Codeunit5704.txt:656 [data_or_transaction] `ERROR(`
- codeunit/Codeunit5704.txt:666 [branch] `IF LocationCode = '' THEN`
- codeunit/Codeunit5704.txt:668 [branch] `ELSE`
- codeunit/Codeunit5704.txt:669 [branch] `IF Location.Code <> LocationCode THEN`
- codeunit/Codeunit5704.txt:682 [state_assignment] `Quantity := OriginalQuantity;`
- codeunit/Codeunit5704.txt:685 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit5704.txt:686 [branch] `IF WMSMgmt.CreateWhseJnlLine(ItemJnlLine,1,WhseJnlLine,FALSE) THEN BEGIN`
- codeunit/Codeunit5704.txt:690 [data_or_transaction, branch] `IF TempWhseJnlLine2.FIND('-') THEN`
- codeunit/Codeunit5704.txt:691 [branch] `REPEAT`
- codeunit/Codeunit5704.txt:694 [branch] `UNTIL TempWhseJnlLine2.NEXT = 0;`
- codeunit/Codeunit5704.txt:710 [data_or_transaction] `TransLine.SETRANGE("Document No.",TransHeader."No.");`
- codeunit/Codeunit5704.txt:711 [data_or_transaction, branch] `IF TransLine.FIND('-') THEN`
- codeunit/Codeunit5704.txt:712 [branch] `REPEAT`
- codeunit/Codeunit5704.txt:717 [branch] `UNTIL TransLine.NEXT = 0;`
- codeunit/Codeunit5704.txt:727 [data_or_transaction] `SETFILTER("Variant Filter",TransLine."Variant Code");`
- codeunit/Codeunit5704.txt:728 [data_or_transaction] `SETFILTER("Location Filter",TransLine."Transfer-from Code");`
- codeunit/Codeunit5704.txt:729 [data_or_transaction] `CALCFIELDS(Inventory);`
- codeunit/Codeunit5704.txt:730 [branch] `IF Inventory <= 0 THEN`
- codeunit/Codeunit5704.txt:731 [data_or_transaction] `ERROR(Text009,TransLine."Item No.");`
- codeunit/Codeunit5704.txt:741 [branch] `REPEAT`
- codeunit/Codeunit5704.txt:743 [branch] `IF  NeedCheckWarehouse THEN`
- codeunit/Codeunit5704.txt:745 [branch] `UNTIL TransLine2.NEXT = 0;`

### Codeunit 5980 / object scope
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
- codeunit/Codeunit5980.txt:199 [branch] `CASE "Document Type" OF`
- codeunit/Codeunit5980.txt:214 [branch] `IF NOT (PassedShip OR PassedInvoice OR PassedConsume) THEN`
- codeunit/Codeunit5980.txt:215 [data_or_transaction] `ERROR(Text001);`
- codeunit/Codeunit5980.txt:217 [branch] `IF Invoice AND ("Document Type" <> "Document Type"::"Credit Memo") THEN`
- codeunit/Codeunit5980.txt:218 [data_or_transaction] `TESTFIELD("Due Date");`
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
- codeunit/Codeunit5980.txt:279 [data_or_transaction] `SourceCodeSetup.TESTFIELD("Deleted Document");`
- codeunit/Codeunit5980.txt:282 [branch] `IF ("Shipping No. Series" <> '') AND ("Shipping No." <> '') THEN BEGIN`
- codeunit/Codeunit5980.txt:283 [data_or_transaction] `ServiceShptHeader.TRANSFERFIELDS(ServiceHeader);`
- codeunit/Codeunit5980.txt:296 [data_or_transaction] `ServiceInvHeader.TRANSFERFIELDS(ServiceHeader);`
- codeunit/Codeunit5980.txt:297 [branch] `IF "Posting No." <> '' THEN`
- codeunit/Codeunit5980.txt:299 [branch] `IF "Document Type" = "Document Type"::Invoice THEN BEGIN`
- codeunit/Codeunit5980.txt:302 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5980.txt:319 [data_or_transaction] `ServiceCrMemoHeader.TRANSFERFIELDS(ServiceHeader);`
- codeunit/Codeunit5980.txt:320 [branch] `IF "Posting No." <> '' THEN`
- codeunit/Codeunit5980.txt:338 [branch] `IF NOT GLSetup.OptimGLEntLockForMultiuserEnv THEN BEGIN`
- codeunit/Codeunit5980.txt:340 [data_or_transaction, branch] `IF GLEntry.FIND('+') THEN;`
- codeunit/Codeunit5980.txt:348 [branch] `IF ServiceShptHeader."No." <> '' THEN BEGIN`
- codeunit/Codeunit5980.txt:357 [branch] `IF ServiceInvHeader."No." <> '' THEN BEGIN`
- codeunit/Codeunit5980.txt:366 [branch] `IF ServiceCrMemoHeader."No." <> '' THEN BEGIN`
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
- codeunit/Codeunit5980.txt:418 [data_or_transaction] `SETRANGE("Source Type",WarehouseShipmentLine."Source Type");`
- codeunit/Codeunit5980.txt:419 [data_or_transaction] `SETRANGE("Source ID",WarehouseShipmentLine."Source No.");`
- codeunit/Codeunit5980.txt:420 [data_or_transaction] `SETRANGE("Source Subtype",WarehouseShipmentLine."Source Subtype");`
- codeunit/Codeunit5980.txt:421 [data_or_transaction] `SETRANGE("Source Ref. No.",WarehouseShipmentLine."Source Line No.");`
- codeunit/Codeunit5980.txt:422 [branch] `IF NOT FINDSET THEN`
- codeunit/Codeunit5980.txt:424 [branch] `REPEAT`
- codeunit/Codeunit5980.txt:425 [data_or_transaction] `TempTrackingSpecification.TRANSFERFIELDS(TempReservationEntry,TRUE);`
- codeunit/Codeunit5980.txt:428 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit5980.txt:442 [data_or_transaction] `SETRANGE("Source Type",TempWarehouseShipmentLine."Source Type");`
- codeunit/Codeunit5980.txt:443 [data_or_transaction] `SETRANGE("Source ID",TempWarehouseShipmentLine."Source No.");`
- codeunit/Codeunit5980.txt:444 [data_or_transaction] `SETRANGE("Source Subtype",TempWarehouseShipmentLine."Source Subtype");`
- codeunit/Codeunit5980.txt:445 [data_or_transaction] `SETRANGE("Source Ref. No.",TempWarehouseShipmentLine."Source Line No.");`
- codeunit/Codeunit5980.txt:446 [branch] `IF NOT FINDSET THEN`
- codeunit/Codeunit5980.txt:448 [branch] `REPEAT`
- codeunit/Codeunit5980.txt:452 [branch] `IF EntriesExist THEN`
- codeunit/Codeunit5980.txt:455 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit5980.txt:465 [data_or_transaction] `SETRANGE("Document Type",ServHeaderDocType);`
- codeunit/Codeunit5980.txt:466 [data_or_transaction] `SETRANGE("Document No.",ServHeaderNo);`
- codeunit/Codeunit5980.txt:467 [data_or_transaction] `SETFILTER(Type,'<>%1',Type::" ");`
- codeunit/Codeunit5980.txt:468 [branch] `IF FINDSET THEN`
- codeunit/Codeunit5980.txt:469 [branch] `REPEAT`
- codeunit/Codeunit5980.txt:470 [branch] `IF GenJnlCheckLine.DateNotAllowed("Posting Date") THEN`
- codeunit/Codeunit5980.txt:472 [branch] `UNTIL NEXT = 0;`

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

### Codeunit 5705 / object scope
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:36 [branch] `IF Status = Status::Open THEN BEGIN`
- codeunit/Codeunit5705.txt:37 [codeunit_dispatch] `CODEUNIT.RUN(CODEUNIT::"Release Transfer Document",Rec);`
- codeunit/Codeunit5705.txt:38 [state_assignment] `Status := Status::Open;`
- codeunit/Codeunit5705.txt:40 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit5705.txt:41 [state_assignment] `Status := Status::Released;`
- codeunit/Codeunit5705.txt:48 [data_or_transaction] `TESTFIELD("Transfer-from Code");`
- codeunit/Codeunit5705.txt:49 [data_or_transaction] `TESTFIELD("Transfer-to Code");`
- codeunit/Codeunit5705.txt:50 [branch] `IF "Transfer-from Code" = "Transfer-to Code" THEN`
- codeunit/Codeunit5705.txt:54 [data_or_transaction] `TESTFIELD("In-Transit Code");`
- codeunit/Codeunit5705.txt:55 [data_or_transaction] `TESTFIELD(Status,Status::Released);`
- codeunit/Codeunit5705.txt:56 [data_or_transaction] `TESTFIELD("Posting Date");`
- codeunit/Codeunit5705.txt:64 [data_or_transaction] `TransLine.SETRANGE("Document No.","No.");`
- codeunit/Codeunit5705.txt:65 [data_or_transaction] `TransLine.SETRANGE("Derived From Line No.",0);`
- codeunit/Codeunit5705.txt:66 [data_or_transaction] `TransLine.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit5705.txt:67 [data_or_transaction] `TransLine.SETFILTER("Qty. to Receive",'<>0');`
- codeunit/Codeunit5705.txt:68 [data_or_transaction, branch] `IF NOT TransLine.FIND('-') THEN`
- codeunit/Codeunit5705.txt:69 [data_or_transaction] `ERROR(Text001);`
- codeunit/Codeunit5705.txt:73 [branch] `IF NOT (WhseReceive OR InvtPickPutaway) THEN`
- codeunit/Codeunit5705.txt:77 [branch] `IF Location."Bin Mandatory" AND NOT (WhseReceive OR InvtPickPutaway) THEN`
- codeunit/Codeunit5705.txt:89 [data_or_transaction] `InvtSetup.TESTFIELD("Posted Transfer Rcpt. Nos.");`
- codeunit/Codeunit5705.txt:90 [data_or_transaction] `InventoryPostingSetup.SETRANGE("Location Code","Transfer-from Code");`
- codeunit/Codeunit5705.txt:92 [data_or_transaction] `InventoryPostingSetup.SETRANGE("Location Code","Transfer-to Code");`
- codeunit/Codeunit5705.txt:96 [branch] `IF NoSeriesLine.FINDLAST THEN;`
- codeunit/Codeunit5705.txt:97 [branch] `IF InvtSetup."Automatic Cost Posting" THEN BEGIN`
- codeunit/Codeunit5705.txt:99 [branch] `IF GLEntry.FINDLAST THEN;`
- codeunit/Codeunit5705.txt:103 [branch] `IF GenerateItemJnl(TransHeader) THEN //T21.01`
- codeunit/Codeunit5705.txt:108 [branch] `IF WhseReceive THEN`
- codeunit/Codeunit5705.txt:114 [branch] `IF NOT "Transfer to Item Journal" THEN`
- codeunit/Codeunit5705.txt:119 [branch] `IF lVar_GenerateItemJnl THEN //T21.01`
- codeunit/Codeunit5705.txt:190 [data_or_transaction] `Rec_PBH.SETFILTER("Whse. Recpt. No.", TempWhseRcptHeader."No.");`
- codeunit/Codeunit5705.txt:191 [branch] `IF Rec_PBH.FINDFIRST THEN`
- codeunit/Codeunit5705.txt:212 [branch] `IF InvtSetup."Copy Comments Order to Rcpt." THEN BEGIN`
- codeunit/Codeunit5705.txt:217 [branch] `IF WhseReceive THEN BEGIN`
- codeunit/Codeunit5705.txt:224 [branch] `IF WhseReceive THEN`
- codeunit/Codeunit5705.txt:226 [branch] `IF InvtPickPutaway THEN`
- codeunit/Codeunit5705.txt:229 [data_or_transaction] `TransLine.SETRANGE(Quantity);`
- codeunit/Codeunit5705.txt:230 [data_or_transaction] `TransLine.SETRANGE("Qty. to Receive");`
- codeunit/Codeunit5705.txt:231 [data_or_transaction, branch] `IF TransLine.FIND('-') THEN`
- codeunit/Codeunit5705.txt:232 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:236 [branch] `IF TransLine."Item No." <> '' THEN BEGIN`
- codeunit/Codeunit5705.txt:238 [data_or_transaction] `Item.TESTFIELD(Blocked,FALSE);`
- codeunit/Codeunit5705.txt:247 [state_assignment] `TransRcptLine.Quantity := TransLine."Qty. to Receive";`
- codeunit/Codeunit5705.txt:278 [branch] `IF TransLine."Qty. to Receive" > 0 THEN BEGIN`
- codeunit/Codeunit5705.txt:292 [branch] `IF lVar_GenerateItemJnl THEN`
- codeunit/Codeunit5705.txt:299 [branch] `IF WhseReceive THEN BEGIN`
- codeunit/Codeunit5705.txt:302 [data_or_transaction] `WhseRcptLine.SETRANGE("No.",WhseRcptHeader."No.");`
- codeunit/Codeunit5705.txt:303 [data_or_transaction] `WhseRcptLine.SETRANGE("Source Type",DATABASE::"Transfer Line");`
- codeunit/Codeunit5705.txt:304 [data_or_transaction] `WhseRcptLine.SETRANGE("Source No.",TransLine."Document No.");`
- codeunit/Codeunit5705.txt:305 [data_or_transaction] `WhseRcptLine.SETRANGE("Source Line No.",TransLine."Line No.");`
- codeunit/Codeunit5705.txt:307 [data_or_transaction] `WhseRcptLine.TESTFIELD("Qty. to Receive",TransRcptLine.Quantity);`
- codeunit/Codeunit5705.txt:312 [branch] `IF WhsePosting THEN`
- codeunit/Codeunit5705.txt:315 [branch] `UNTIL TransLine.NEXT = 0;`
- codeunit/Codeunit5705.txt:330 [branch] `IF WhsePosting THEN`
- codeunit/Codeunit5705.txt:333 [data_or_transaction] `TransLine.SETFILTER(Quantity,'<>0');`
- codeunit/Codeunit5705.txt:334 [data_or_transaction] `TransLine.SETFILTER("Qty. to Receive",'<>0');`
- codeunit/Codeunit5705.txt:335 [data_or_transaction, branch] `IF TransLine.FIND('-') THEN`
- codeunit/Codeunit5705.txt:336 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:337 [data_or_transaction] `TransLine.VALIDATE("Quantity Received",TransLine."Quantity Received" + TransLine."Qty. to Receive");`
- codeunit/Codeunit5705.txt:343 [branch] `UNTIL TransLine.NEXT = 0;`
- codeunit/Codeunit5705.txt:345 [branch] `IF WhseReceive THEN`
- codeunit/Codeunit5705.txt:348 [branch] `IF WhseReceive THEN BEGIN`
- codeunit/Codeunit5705.txt:356 [data_or_transaction] `TransLine.SETRANGE(Quantity);`
- codeunit/Codeunit5705.txt:357 [data_or_transaction] `TransLine.SETRANGE("Qty. to Receive");`
- codeunit/Codeunit5705.txt:359 [branch] `IF NOT HeaderDeleted THEN BEGIN`
- codeunit/Codeunit5705.txt:364 [branch] `IF NOT InvtPickPutaway THEN`
- codeunit/Codeunit5705.txt:365 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit5705.txt:370 [branch] `IF lVar_GenerateItemJnl THEN BEGIN  //Post Item Jnl`
- codeunit/Codeunit5705.txt:372 [data_or_transaction] `Rec_ItemJnl.SETRANGE("Journal Template Name",TransRcptHeader."Journal Template Name");`
- codeunit/Codeunit5705.txt:373 [data_or_transaction] `Rec_ItemJnl.SETRANGE("Journal Batch Name",TransRcptHeader."Journal Batch Name");`
- codeunit/Codeunit5705.txt:374 [data_or_transaction] `Rec_ItemJnl.SETRANGE("Posted Transfer Receipt No.", TransRcptHeader."No.");`
- codeunit/Codeunit5705.txt:375 [data_or_transaction] `Rec_ItemJnl.SETRANGE("P2B Document No.", TransRcptHeader."P2B Document No.");`
- codeunit/Codeunit5705.txt:376 [branch] `IF Rec_ItemJnl.FINDSET THEN BEGIN`
- codeunit/Codeunit5705.txt:391 [branch] `IF "Transfer to Item Journal" THEN`
- codeunit/Codeunit5705.txt:393 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit5705.txt:397 [data_or_transaction] `ItemJnlLineList.SETFILTER("Journal Template Name","Journal Template Name");`
- codeunit/Codeunit5705.txt:398 [data_or_transaction] `ItemJnlLineList.SETFILTER("Journal Batch Name","Journal Batch Name");`
- codeunit/Codeunit5705.txt:468 [branch] `IF Rec_Loc.GET(TransRcptHeader2."Transfer-to Code") AND Rec_Loc.Ownership THEN`
- codeunit/Codeunit5705.txt:469 [branch] `IF (TransRcptLine2.Owner <> '') THEN`
- codeunit/Codeunit5705.txt:471 [branch] `ELSE`
- codeunit/Codeunit5705.txt:496 [state_assignment] `ItemJnlLine.Quantity := TransRcptLine2.Quantity;`
- codeunit/Codeunit5705.txt:516 [branch] `IF TransHeader."In-Transit Code" <> '' THEN BEGIN`
- codeunit/Codeunit5705.txt:517 [branch] `IF NewLocation.Code <> TransHeader."In-Transit Code" THEN`
- codeunit/Codeunit5705.txt:537 [branch] `IF (TransRcptHeader2."Transfer Type" = TransRcptHeader2."Transfer Type"::Loan) THEN BEGIN`
- codeunit/Codeunit5705.txt:545 [data_or_transaction] `ItemLedgerEntry.SETRANGE("Document No.",TransRcptHeader2."No.");`
- codeunit/Codeunit5705.txt:546 [data_or_transaction] `ItemLedgerEntry.SETRANGE("Item No.",TransRcptLine2."Item No.");`
- codeunit/Codeunit5705.txt:547 [data_or_transaction] `ItemLedgerEntry.SETFILTER("Due Date",'=''''');`
- codeunit/Codeunit5705.txt:548 [data_or_transaction, branch] `IF ItemLedgerEntry.FIND('-')THEN`
- codeunit/Codeunit5705.txt:549 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:553 [branch] `UNTIL ItemLedgerEntry.NEXT = 0;}`
- codeunit/Codeunit5705.txt:563 [data_or_transaction] `InvtCommentLine.SETRANGE("Document Type",FromDocumentType);`
- codeunit/Codeunit5705.txt:564 [data_or_transaction] `InvtCommentLine.SETRANGE("No.",FromNumber);`
- codeunit/Codeunit5705.txt:565 [data_or_transaction, branch] `IF InvtCommentLine.FIND('-') THEN`
- codeunit/Codeunit5705.txt:566 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:571 [branch] `UNTIL InvtCommentLine.NEXT = 0;`
- codeunit/Codeunit5705.txt:580 [data_or_transaction] `TransLine.SETRANGE("Document No.",TransHeader."No.");`
- codeunit/Codeunit5705.txt:581 [branch] `IF TransLine.FINDFIRST THEN BEGIN`
- codeunit/Codeunit5705.txt:589 [branch] `IF TransferLine."Line No." = 0 THEN`
- codeunit/Codeunit5705.txt:590 [branch] `IF NOT DimMgt.CheckDimIDComb(TransferHeader."Dimension Set ID") THEN`
- codeunit/Codeunit5705.txt:591 [data_or_transaction] `ERROR(`
- codeunit/Codeunit5705.txt:594 [branch] `IF TransferLine."Line No." <> 0 THEN`
- codeunit/Codeunit5705.txt:595 [branch] `IF NOT DimMgt.CheckDimIDComb(TransferLine."Dimension Set ID") THEN`
- codeunit/Codeunit5705.txt:596 [data_or_transaction] `ERROR(`
- codeunit/Codeunit5705.txt:608 [branch] `IF TransferLine."Line No." = 0 THEN`
- codeunit/Codeunit5705.txt:609 [branch] `IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferHeader."Dimension Set ID") THEN`
- codeunit/Codeunit5705.txt:610 [data_or_transaction] `ERROR(`
- codeunit/Codeunit5705.txt:614 [branch] `IF TransferLine."Line No." <> 0 THEN`
- codeunit/Codeunit5705.txt:615 [branch] `IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferLine."Dimension Set ID") THEN`
- codeunit/Codeunit5705.txt:616 [data_or_transaction] `ERROR(`
- codeunit/Codeunit5705.txt:636 [data_or_transaction] `TransLine4.SETRANGE("Document No.",TransLine3."Document No.");`
- codeunit/Codeunit5705.txt:637 [data_or_transaction] `TransLine4.SETRANGE("Derived From Line No.",TransLine3."Line No.");`
- codeunit/Codeunit5705.txt:638 [data_or_transaction, branch] `IF TransLine4.FIND('-') THEN BEGIN`
- codeunit/Codeunit5705.txt:645 [data_or_transaction] `T337.SETRANGE("Source ID",TransLine3."Document No.");`
- codeunit/Codeunit5705.txt:646 [data_or_transaction] `T337.SETRANGE("Source Ref. No.");`
- codeunit/Codeunit5705.txt:647 [data_or_transaction] `T337.SETRANGE("Source Type",DATABASE::"Transfer Line");`
- codeunit/Codeunit5705.txt:648 [data_or_transaction] `T337.SETRANGE("Source Subtype",1);`
- codeunit/Codeunit5705.txt:649 [data_or_transaction] `T337.SETRANGE("Source Batch Name",'');`
- codeunit/Codeunit5705.txt:650 [data_or_transaction] `T337.SETRANGE("Source Prod. Order Line",TransLine3."Line No.");`
- codeunit/Codeunit5705.txt:651 [data_or_transaction] `T337.SETFILTER("Qty. to Handle (Base)",'<>0');`
- codeunit/Codeunit5705.txt:656 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:657 [branch] `IF TrackingSpecificationExists THEN BEGIN`
- codeunit/Codeunit5705.txt:658 [data_or_transaction] `TempDerivedSpecification.SETRANGE("Source Ref. No.",TransLine4."Line No.");`
- codeunit/Codeunit5705.txt:659 [branch] `IF TempDerivedSpecification.FINDFIRST THEN BEGIN`
- codeunit/Codeunit5705.txt:662 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5705.txt:667 [branch] `IF TransLine4."Qty. to Receive (Base)" <= BaseQtyToReceive THEN BEGIN`
- codeunit/Codeunit5705.txt:672 [state_assignment] `TransLine4.Quantity :=`
- codeunit/Codeunit5705.txt:676 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5705.txt:679 [state_assignment] `TransLine4.Quantity := TransLine4.Quantity - QtyToReceive;`
- codeunit/Codeunit5705.txt:684 [branch] `IF TransLine4."Quantity (Base)" = 0 THEN`
- codeunit/Codeunit5705.txt:686 [branch] `ELSE BEGIN`
- codeunit/Codeunit5705.txt:701 [branch] `UNTIL (TransLine4.NEXT = 0) OR (BaseQtyToReceive = 0);`
- codeunit/Codeunit5705.txt:704 [branch] `IF BaseQtyToReceive <> 0 THEN`
- codeunit/Codeunit5705.txt:705 [data_or_transaction] `ERROR(Text008);`
- codeunit/Codeunit5705.txt:716 [branch] `IF ItemJnlPostLine.CollectItemEntryRelation(TempItemEntryRelation) THEN BEGIN`
- codeunit/Codeunit5705.txt:717 [data_or_transaction, branch] `IF TempItemEntryRelation.FIND('-') THEN BEGIN`
- codeunit/Codeunit5705.txt:718 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:724 [branch] `UNTIL TempItemEntryRelation.NEXT = 0;`
- codeunit/Codeunit5705.txt:727 [branch] `END ELSE`
- codeunit/Codeunit5705.txt:738 [data_or_transaction, branch] `IF TransLine2.FIND('-') THEN`
- codeunit/Codeunit5705.txt:739 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:741 [branch] `IF Location."Require Receive" OR Location."Require Put-away" THEN BEGIN`
- codeunit/Codeunit5705.txt:742 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit5705.txt:744 [branch] `ELSE`
- codeunit/Codeunit5705.txt:755 [branch] `IF ShowError THEN`
- codeunit/Codeunit5705.txt:756 [data_or_transaction] `ERROR(`
- codeunit/Codeunit5705.txt:762 [branch] `UNTIL TransLine2.NEXT = 0;`
- codeunit/Codeunit5705.txt:771 [branch] `IF ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification) THEN`
- codeunit/Codeunit5705.txt:772 [data_or_transaction, branch] `IF TempHandlingSpecification.FIND('-') THEN`
- codeunit/Codeunit5705.txt:773 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:781 [branch] `UNTIL TempHandlingSpecification.NEXT = 0;`
- codeunit/Codeunit5705.txt:786 [branch] `IF LocationCode = '' THEN`
- codeunit/Codeunit5705.txt:788 [branch] `ELSE`
- codeunit/Codeunit5705.txt:789 [branch] `IF Location.Code <> LocationCode THEN`
- codeunit/Codeunit5705.txt:802 [state_assignment] `Quantity := OriginalQuantity;`
- codeunit/Codeunit5705.txt:805 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit5705.txt:806 [branch] `IF WMSMgmt.CreateWhseJnlLine(ItemJnlLine,1,WhseJnlLine,TRUE) THEN BEGIN`
- codeunit/Codeunit5705.txt:809 [data_or_transaction, branch] `IF TempWhseJnlLine2.FIND('-') THEN`
- codeunit/Codeunit5705.txt:810 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:813 [branch] `UNTIL TempWhseJnlLine2.NEXT = 0;`
- codeunit/Codeunit5705.txt:857 [branch] `IF lRec_ItemJnl."P2B Document No." <> '' THEN BEGIN`
- codeunit/Codeunit5705.txt:859 [branch] `IF (lRec_Loc."Use in P2B") OR (lRec_Loc."Use as Loan") THEN`
- codeunit/Codeunit5705.txt:870 [state_assignment] `lRec_ItemJnl.Quantity := TransRcptLine2.Quantity;`
- codeunit/Codeunit5705.txt:888 [data_or_transaction] `ItemNo.SETFILTER("No.", TransRcptLine2."Item No.") ;`
- codeunit/Codeunit5705.txt:891 [data_or_transaction] `lRec_ItemJnl.VALIDATE("Unit Amount",AverageCostLCY);`
- codeunit/Codeunit5705.txt:892 [data_or_transaction] `lRec_ItemJnl.VALIDATE("Unit Cost",AverageCostLCY);`
- codeunit/Codeunit5705.txt:895 [branch] `IF TransHeader."In-Transit Code" <> '' THEN BEGIN`
- codeunit/Codeunit5705.txt:896 [branch] `IF NewLocation.Code <> TransHeader."In-Transit Code" THEN`
- codeunit/Codeunit5705.txt:911 [data_or_transaction] `tRE.SETRANGE("Item No.", TransLine3."Item No.");`
- codeunit/Codeunit5705.txt:912 [data_or_transaction] `tRE.SETRANGE("Location Code", TransLine3."Transfer-to Code");`
- codeunit/Codeunit5705.txt:913 [data_or_transaction] `tRE.SETRANGE("Source Type", DATABASE::"Transfer Line");`
- codeunit/Codeunit5705.txt:914 [data_or_transaction] `tRE.SETRANGE("Source ID", TransLine3."Document No.");`
- codeunit/Codeunit5705.txt:915 [branch] `IF TransLine3."Quantity Shipped" > 0 THEN`
- codeunit/Codeunit5705.txt:916 [data_or_transaction] `tRE.SETRANGE("Source Prod. Order Line", TransLine3."Line No.")`
- codeunit/Codeunit5705.txt:917 [branch] `ELSE`
- codeunit/Codeunit5705.txt:918 [data_or_transaction] `tRE.SETRANGE("Source Ref. No.", TransLine3."Line No.");`
- codeunit/Codeunit5705.txt:919 [data_or_transaction, branch] `IF tRE.FIND('-') THEN`
- codeunit/Codeunit5705.txt:925 [data_or_transaction] `ItemLedgerEntry.SETRANGE("Document No.",TransRcptHeader2."No.");`
- codeunit/Codeunit5705.txt:926 [data_or_transaction] `ItemLedgerEntry.SETRANGE("Document Type",ItemLedgerEntry."Document Type"::"Transfer Receipt");`
- codeunit/Codeunit5705.txt:927 [data_or_transaction] `ItemLedgerEntry.SETRANGE("Document Line No.",TransRcptLine2."Line No.");`
- codeunit/Codeunit5705.txt:928 [data_or_transaction] `ItemLedgerEntry.SETRANGE(Open,TRUE);`
- codeunit/Codeunit5705.txt:929 [branch] `IF ItemLedgerEntry.FINDSET THEN BEGIN`
- codeunit/Codeunit5705.txt:933 [data_or_transaction] `tReservEntry.SETRANGE(Positive,FALSE);`
- codeunit/Codeunit5705.txt:934 [data_or_transaction, branch] `IF tReservEntry.FIND('+') THEN`
- codeunit/Codeunit5705.txt:936 [branch] `ELSE`
- codeunit/Codeunit5705.txt:939 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:968 [state_assignment] `tReservEntry.Quantity := -ItemLedgerEntry.Quantity; //T21.02`
- codeunit/Codeunit5705.txt:999 [branch] `UNTIL ItemLedgerEntry.NEXT = 0;   //T21.02`
- codeunit/Codeunit5705.txt:1016 [data_or_transaction] `ItemJrnlLine.SETFILTER("Journal Template Name",TransRcptHeader."Journal Template Name");`
- codeunit/Codeunit5705.txt:1017 [data_or_transaction] `ItemJrnlLine.SETFILTER("Journal Batch Name",TransRcptHeader."Journal Batch Name");`
- codeunit/Codeunit5705.txt:1019 [branch] `IF ItemJrnlLine.FINDLAST THEN`
- codeunit/Codeunit5705.txt:1035 [data_or_transaction] `ItemJnlBatch.SETFILTER("Journal Template Name",TransRcptHeader."Journal Template Name");`
- codeunit/Codeunit5705.txt:1036 [data_or_transaction] `ItemJnlBatch.SETFILTER(Name,TransRcptHeader."Journal Batch Name");`
- codeunit/Codeunit5705.txt:1038 [data_or_transaction, branch] `IF ItemJnlBatch.FIND('-') THEN`
- codeunit/Codeunit5705.txt:1040 [branch] `IF ItemJnlBatch."No. Series" <> '' THEN`
- codeunit/Codeunit5705.txt:1043 [data_or_transaction] `ItemJnlLine.SETRANGE("Journal Template Name",TransRcptHeader."Journal Template Name");`
- codeunit/Codeunit5705.txt:1044 [data_or_transaction] `ItemJnlLine.SETRANGE("Journal Batch Name",TransRcptHeader."Journal Batch Name");`
- codeunit/Codeunit5705.txt:1045 [data_or_transaction] `ItemJnlLine.SETRANGE("Order Type",ItemJnlLine."Order Type"::Transfer);`
- codeunit/Codeunit5705.txt:1047 [data_or_transaction, branch] `IF ItemJnlLine.FIND('+') THEN`
- codeunit/Codeunit5705.txt:1049 [branch] `IF ItemJnlLine."Order No." <> TransRcptHeader."Transfer Order No." THEN`
- codeunit/Codeunit5705.txt:1051 [branch] `IF NoSeriesLine."Increment-by No." <= 1 THEN`
- codeunit/Codeunit5705.txt:1053 [branch] `ELSE`
- codeunit/Codeunit5705.txt:1056 [branch] `ELSE`
- codeunit/Codeunit5705.txt:1059 [branch] `ELSE`
- codeunit/Codeunit5705.txt:1090 [branch] `IF No <> '' THEN BEGIN`
- codeunit/Codeunit5705.txt:1092 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:1094 [branch] `IF IsDigit THEN BEGIN`
- codeunit/Codeunit5705.txt:1095 [branch] `IF EndPos = 0 THEN`
- codeunit/Codeunit5705.txt:1100 [branch] `UNTIL (i = 0) OR (StartPos <> 0) AND NOT IsDigit;`
- codeunit/Codeunit5705.txt:1114 [branch] `IF StartPos > 1 THEN`
- codeunit/Codeunit5705.txt:1116 [branch] `IF EndPos < STRLEN(DocNo) THEN`
- codeunit/Codeunit5705.txt:1120 [branch] `IF FixedLength > OldLength THEN`
- codeunit/Codeunit5705.txt:1122 [branch] `IF OldLength > NewLength THEN`
- codeunit/Codeunit5705.txt:1124 [branch] `IF STRLEN(StartNo) + STRLEN(ZeroNo) + STRLEN(NewNo) + STRLEN(EndNo)  > 20 THEN`
- codeunit/Codeunit5705.txt:1125 [data_or_transaction] `ERROR(`
- codeunit/Codeunit5705.txt:1144 [branch] `IF lRec_Location.Ownership THEN`
- codeunit/Codeunit5705.txt:1149 [branch] `IF lRec_Location."Auto Post Item Journal" THEN`
- codeunit/Codeunit5705.txt:1152 [branch] `IF (lVar_Condition1) AND (lVar_Condition2) THEN`
- codeunit/Codeunit5705.txt:1154 [branch] `ELSE`
- codeunit/Codeunit5705.txt:1172 [data_or_transaction] `ItemJnlLine.VALIDATE("Journal Template Name",TransRcptHeader2."Journal Template Name");`
- codeunit/Codeunit5705.txt:1173 [data_or_transaction] `ItemJnlLine.VALIDATE("Journal Batch Name",TransRcptHeader2."Journal Batch Name");`
- codeunit/Codeunit5705.txt:1174 [data_or_transaction] `ItemJnlLine.VALIDATE("Gen. Bus. Posting Group",TransRcptHeader2."Gen. Bus. Posting Group");`
- codeunit/Codeunit5705.txt:1175 [data_or_transaction] `ItemJnlLine.VALIDATE("Posting Date",TransRcptHeader2."Posting Date");`
- codeunit/Codeunit5705.txt:1193 [branch] `IF ItemJnlLine."P2B Document No." <> '' THEN BEGIN`
- codeunit/Codeunit5705.txt:1195 [branch] `IF (Rec_Loc."Use in P2B") OR (Rec_Loc."Use as Loan") THEN`
- codeunit/Codeunit5705.txt:1200 [data_or_transaction] `ItemJnlLine.VALIDATE("Item No.",TransRcptLine2."Item No.");`

### Codeunit 7313 / object scope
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
- codeunit/Codeunit7313.txt:248 [data_or_transaction, branch] `IF TempWhseActivLine.FIND('-') THEN BEGIN`
- codeunit/Codeunit7313.txt:249 [branch] `REPEAT`
- codeunit/Codeunit7313.txt:257 [branch] `UNTIL TempWhseActivLine.NEXT = 0;`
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
- codeunit/Codeunit7313.txt:370 [data_or_transaction] `Bin2.SETRANGE("Location Code",Location.Code);`
- codeunit/Codeunit7313.txt:371 [data_or_transaction] `Bin2.SETFILTER(Code,'<>%1&<>%2&<>%3',Location."Receipt Bin Code",Location."Shipment Bin Code",`
- codeunit/Codeunit7313.txt:373 [branch] `IF Bin2.FINDFIRST THEN BEGIN`
- codeunit/Codeunit7313.txt:376 [branch] `END ELSE BEGIN`
- codeunit/Codeunit7313.txt:390 [data_or_transaction] `WhseActivHeader.VALIDATE("Assigned User ID",AssignedID);`
- codeunit/Codeunit7313.txt:397 [data_or_transaction] `WhseActivHeader.INSERT(TRUE);`
- codeunit/Codeunit7313.txt:398 [data_or_transaction] `COMMIT;`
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
- codeunit/Codeunit7313.txt:472 [branch] `IF Location."Bin Mandatory" THEN BEGIN`
- codeunit/Codeunit7313.txt:474 [branch] `IF NOT EmptyZoneBin AND Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit7313.txt:476 [branch] `IF QtyToPutAwayBase >= RemQtyToPutAwayBase THEN BEGIN`
- codeunit/Codeunit7313.txt:479 [branch] `END ELSE`
- codeunit/Codeunit7313.txt:481 [branch] `END ELSE`
- codeunit/Codeunit7313.txt:485 [branch] `IF QtyToPutAwayBase > 0 THEN BEGIN`
- codeunit/Codeunit7313.txt:487 [branch] `IF NewBinContent AND Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit7313.txt:501 [branch] `IF ("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0) THEN BEGIN`
- codeunit/Codeunit7313.txt:503 [branch] `IF ("Maximum Cubage" <> 0) AND (PutAwayItemUOM.Cubage <> 0) THEN BEGIN`
- codeunit/Codeunit7313.txt:505 [branch] `IF AvailPerCubageBase < 0 THEN`
- codeunit/Codeunit7313.txt:507 [branch] `IF AvailPerCubageBase < QtyToPutAwayBase THEN`
- codeunit/Codeunit7313.txt:510 [branch] `IF ("Maximum Weight" <> 0) AND (PutAwayItemUOM.Weight <> 0) THEN BEGIN`
- codeunit/Codeunit7313.txt:512 [branch] `IF AvailPerWeightBase < 0 THEN`
- codeunit/Codeunit7313.txt:514 [branch] `IF AvailPerWeightBase < QtyToPutAwayBase THEN`
- codeunit/Codeunit7313.txt:553 [branch] `CASE Location."Special Equipment" OF`
- codeunit/Codeunit7313.txt:557 [branch] `IF Bin."Special Equipment Code" <> '' THEN`
- codeunit/Codeunit7313.txt:560 [branch] `IF SKU."Special Equipment Code" <> '' THEN`
- codeunit/Codeunit7313.txt:567 [branch] `IF SKU."Special Equipment Code" <> '' THEN`
- codeunit/Codeunit7313.txt:570 [branch] `IF Item."Special Equipment Code" <> '' THEN`
- codeunit/Codeunit7313.txt:581 [branch] `IF LocationCode <> Location.Code THEN`
- codeunit/Codeunit7313.txt:595 [branch] `IF Item."No." <> ItemNo THEN BEGIN`
- codeunit/Codeunit7313.txt:603 [branch] `IF NOT SKU.GET(Location.Code,Item."No.",PostedWhseRcptLine."Variant Code") THEN`
- codeunit/Codeunit7313.txt:613 [branch] `IF ProductGroup.GET(Item."Item Category Code",Item."Product Group Code") THEN`
- codeunit/Codeunit7313.txt:615 [branch] `ELSE`
- codeunit/Codeunit7313.txt:622 [branch] `IF NOT Location."Directed Put-away and Pick" THEN BEGIN`
- codeunit/Codeunit7313.txt:637 [branch] `IF NOT PutAwayItemUOM.GET(Item."No.",SKU."Put-away Unit of Measure Code") THEN`
- codeunit/Codeunit7313.txt:638 [branch] `IF NOT PutAwayItemUOM.GET(Item."No.",Item."Put-away Unit of Measure Code") THEN`
- codeunit/Codeunit7313.txt:640 [branch] `END ELSE`
- codeunit/Codeunit7313.txt:644 [branch] `IF NOT PutAwayItemUOM.GET(Item."No.",Item."Put-away Unit of Measure Code") THEN`
- codeunit/Codeunit7313.txt:650 [branch] `IF SKU."Put-away Template Code" <> '' THEN BEGIN`
- codeunit/Codeunit7313.txt:651 [branch] `IF SKU."Put-away Template Code" <> PutAwayTemplHeader.Code THEN`
- codeunit/Codeunit7313.txt:652 [branch] `IF NOT PutAwayTemplHeader.GET(SKU."Put-away Template Code") THEN`
- codeunit/Codeunit7313.txt:656 [branch] `IF NOT PutAwayTemplHeader.GET(Item."Put-away Template Code") THEN`
- codeunit/Codeunit7313.txt:660 [branch] `END ELSE`
- codeunit/Codeunit7313.txt:664 [branch] `IF NOT PutAwayTemplHeader.GET(Item."Put-away Template Code") THEN`
- codeunit/Codeunit7313.txt:668 [branch] `END ELSE`
- codeunit/Codeunit7313.txt:703 [data_or_transaction] `Found := TempWhseActivHeader.FIND('-');`
- codeunit/Codeunit7313.txt:704 [branch] `IF Found THEN BEGIN`
- codeunit/Codeunit7313.txt:706 [data_or_transaction] `WhseActivLine.SETRANGE("Activity Type",WhseActivHeader.Type);`
- codeunit/Codeunit7313.txt:707 [data_or_transaction] `WhseActivLine.SETRANGE("No.",WhseActivHeader."No.");`
- codeunit/Codeunit7313.txt:719 [branch] `IF Found THEN BEGIN`
- codeunit/Codeunit7313.txt:721 [data_or_transaction] `WhseActivLine.SETRANGE("Activity Type",WhseActivHeader.Type);`
- codeunit/Codeunit7313.txt:722 [data_or_transaction] `WhseActivLine.SETRANGE("No.",WhseActivHeader."No.");`
- codeunit/Codeunit7313.txt:752 [data_or_transaction, branch] `IF TempWhseItemTrkgLine.FIND('-') THEN`
- codeunit/Codeunit7313.txt:753 [branch] `REPEAT`
- codeunit/Codeunit7313.txt:757 [branch] `UNTIL TempWhseItemTrkgLine.NEXT = 0;`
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
- codeunit/Codeunit7313.txt:823 [branch] `IF Bin.Dedicated = TRUE THEN`
- codeunit/Codeunit7313.txt:827 [data_or_transaction] `SETRANGE("Location Code",Bin."Location Code");`
- codeunit/Codeunit7313.txt:828 [data_or_transaction] `SETRANGE("Zone Code",Bin."Zone Code");`
- codeunit/Codeunit7313.txt:829 [data_or_transaction] `SETRANGE("Bin Code",Bin.Code);`
- codeunit/Codeunit7313.txt:830 [branch] `IF FINDSET THEN`
- codeunit/Codeunit7313.txt:831 [branch] `REPEAT`
- codeunit/Codeunit7313.txt:832 [branch] `IF Fixed OR Default THEN`
- codeunit/Codeunit7313.txt:834 [branch] `UNTIL NEXT = 0;`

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
- codeunit/Codeunit60.txt:173 [data_or_transaction] `CustInvDisc.SETRANGE(Code,InvDiscCode);`
- codeunit/Codeunit60.txt:195 [branch] `IF NOT SalesSetup."Calc. Inv. Discount" THEN`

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

### Codeunit 5705 / PostItemJnlLine
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:468 [branch] `IF Rec_Loc.GET(TransRcptHeader2."Transfer-to Code") AND Rec_Loc.Ownership THEN`
- codeunit/Codeunit5705.txt:469 [branch] `IF (TransRcptLine2.Owner <> '') THEN`
- codeunit/Codeunit5705.txt:471 [branch] `ELSE`
- codeunit/Codeunit5705.txt:496 [state_assignment] `ItemJnlLine.Quantity := TransRcptLine2.Quantity;`
- codeunit/Codeunit5705.txt:516 [branch] `IF TransHeader."In-Transit Code" <> '' THEN BEGIN`
- codeunit/Codeunit5705.txt:517 [branch] `IF NewLocation.Code <> TransHeader."In-Transit Code" THEN`
- codeunit/Codeunit5705.txt:537 [branch] `IF (TransRcptHeader2."Transfer Type" = TransRcptHeader2."Transfer Type"::Loan) THEN BEGIN`
- codeunit/Codeunit5705.txt:545 [data_or_transaction] `ItemLedgerEntry.SETRANGE("Document No.",TransRcptHeader2."No.");`
- codeunit/Codeunit5705.txt:546 [data_or_transaction] `ItemLedgerEntry.SETRANGE("Item No.",TransRcptLine2."Item No.");`
- codeunit/Codeunit5705.txt:547 [data_or_transaction] `ItemLedgerEntry.SETFILTER("Due Date",'=''''');`
- codeunit/Codeunit5705.txt:548 [data_or_transaction, branch] `IF ItemLedgerEntry.FIND('-')THEN`
- codeunit/Codeunit5705.txt:549 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:553 [branch] `UNTIL ItemLedgerEntry.NEXT = 0;}`

### Codeunit 5705 / CopyCommentLines
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:563 [data_or_transaction] `InvtCommentLine.SETRANGE("Document Type",FromDocumentType);`
- codeunit/Codeunit5705.txt:564 [data_or_transaction] `InvtCommentLine.SETRANGE("No.",FromNumber);`
- codeunit/Codeunit5705.txt:565 [data_or_transaction, branch] `IF InvtCommentLine.FIND('-') THEN`
- codeunit/Codeunit5705.txt:566 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:571 [branch] `UNTIL InvtCommentLine.NEXT = 0;`

### Codeunit 5705 / CheckDim
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:580 [data_or_transaction] `TransLine.SETRANGE("Document No.",TransHeader."No.");`
- codeunit/Codeunit5705.txt:581 [branch] `IF TransLine.FINDFIRST THEN BEGIN`

### Codeunit 5705 / CheckDimComb
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:589 [branch] `IF TransferLine."Line No." = 0 THEN`
- codeunit/Codeunit5705.txt:590 [branch] `IF NOT DimMgt.CheckDimIDComb(TransferHeader."Dimension Set ID") THEN`
- codeunit/Codeunit5705.txt:591 [data_or_transaction] `ERROR(`
- codeunit/Codeunit5705.txt:594 [branch] `IF TransferLine."Line No." <> 0 THEN`
- codeunit/Codeunit5705.txt:595 [branch] `IF NOT DimMgt.CheckDimIDComb(TransferLine."Dimension Set ID") THEN`
- codeunit/Codeunit5705.txt:596 [data_or_transaction] `ERROR(`

### Codeunit 5705 / CheckDimValuePosting
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:608 [branch] `IF TransferLine."Line No." = 0 THEN`
- codeunit/Codeunit5705.txt:609 [branch] `IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferHeader."Dimension Set ID") THEN`
- codeunit/Codeunit5705.txt:610 [data_or_transaction] `ERROR(`
- codeunit/Codeunit5705.txt:614 [branch] `IF TransferLine."Line No." <> 0 THEN`
- codeunit/Codeunit5705.txt:615 [branch] `IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferLine."Dimension Set ID") THEN`
- codeunit/Codeunit5705.txt:616 [data_or_transaction] `ERROR(`

### Codeunit 5705 / SetHideValidationDialog
Source: codeunit/Codeunit5705.txt

### Codeunit 5705 / WriteDownDerivedLines
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:636 [data_or_transaction] `TransLine4.SETRANGE("Document No.",TransLine3."Document No.");`
- codeunit/Codeunit5705.txt:637 [data_or_transaction] `TransLine4.SETRANGE("Derived From Line No.",TransLine3."Line No.");`
- codeunit/Codeunit5705.txt:638 [data_or_transaction, branch] `IF TransLine4.FIND('-') THEN BEGIN`
- codeunit/Codeunit5705.txt:645 [data_or_transaction] `T337.SETRANGE("Source ID",TransLine3."Document No.");`
- codeunit/Codeunit5705.txt:646 [data_or_transaction] `T337.SETRANGE("Source Ref. No.");`
- codeunit/Codeunit5705.txt:647 [data_or_transaction] `T337.SETRANGE("Source Type",DATABASE::"Transfer Line");`
- codeunit/Codeunit5705.txt:648 [data_or_transaction] `T337.SETRANGE("Source Subtype",1);`
- codeunit/Codeunit5705.txt:649 [data_or_transaction] `T337.SETRANGE("Source Batch Name",'');`
- codeunit/Codeunit5705.txt:650 [data_or_transaction] `T337.SETRANGE("Source Prod. Order Line",TransLine3."Line No.");`
- codeunit/Codeunit5705.txt:651 [data_or_transaction] `T337.SETFILTER("Qty. to Handle (Base)",'<>0');`
- codeunit/Codeunit5705.txt:656 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:657 [branch] `IF TrackingSpecificationExists THEN BEGIN`
- codeunit/Codeunit5705.txt:658 [data_or_transaction] `TempDerivedSpecification.SETRANGE("Source Ref. No.",TransLine4."Line No.");`
- codeunit/Codeunit5705.txt:659 [branch] `IF TempDerivedSpecification.FINDFIRST THEN BEGIN`
- codeunit/Codeunit5705.txt:662 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5705.txt:667 [branch] `IF TransLine4."Qty. to Receive (Base)" <= BaseQtyToReceive THEN BEGIN`
- codeunit/Codeunit5705.txt:672 [state_assignment] `TransLine4.Quantity :=`
- codeunit/Codeunit5705.txt:676 [branch] `END ELSE BEGIN`
- codeunit/Codeunit5705.txt:679 [state_assignment] `TransLine4.Quantity := TransLine4.Quantity - QtyToReceive;`
- codeunit/Codeunit5705.txt:684 [branch] `IF TransLine4."Quantity (Base)" = 0 THEN`
- codeunit/Codeunit5705.txt:686 [branch] `ELSE BEGIN`
- codeunit/Codeunit5705.txt:701 [branch] `UNTIL (TransLine4.NEXT = 0) OR (BaseQtyToReceive = 0);`
- codeunit/Codeunit5705.txt:704 [branch] `IF BaseQtyToReceive <> 0 THEN`
- codeunit/Codeunit5705.txt:705 [data_or_transaction] `ERROR(Text008);`

### Codeunit 5705 / InsertRcptEntryRelation
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:716 [branch] `IF ItemJnlPostLine.CollectItemEntryRelation(TempItemEntryRelation) THEN BEGIN`
- codeunit/Codeunit5705.txt:717 [data_or_transaction, branch] `IF TempItemEntryRelation.FIND('-') THEN BEGIN`
- codeunit/Codeunit5705.txt:718 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:724 [branch] `UNTIL TempItemEntryRelation.NEXT = 0;`
- codeunit/Codeunit5705.txt:727 [branch] `END ELSE`

### Codeunit 5705 / CheckWarehouse
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:738 [data_or_transaction, branch] `IF TransLine2.FIND('-') THEN`
- codeunit/Codeunit5705.txt:739 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:741 [branch] `IF Location."Require Receive" OR Location."Require Put-away" THEN BEGIN`
- codeunit/Codeunit5705.txt:742 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit5705.txt:744 [branch] `ELSE`
- codeunit/Codeunit5705.txt:755 [branch] `IF ShowError THEN`
- codeunit/Codeunit5705.txt:756 [data_or_transaction] `ERROR(`
- codeunit/Codeunit5705.txt:762 [branch] `UNTIL TransLine2.NEXT = 0;`

### Codeunit 5705 / SaveTempWhseSplitSpec
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:771 [branch] `IF ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification) THEN`
- codeunit/Codeunit5705.txt:772 [data_or_transaction, branch] `IF TempHandlingSpecification.FIND('-') THEN`
- codeunit/Codeunit5705.txt:773 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:781 [branch] `UNTIL TempHandlingSpecification.NEXT = 0;`

### Codeunit 5705 / GetLocation
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:786 [branch] `IF LocationCode = '' THEN`
- codeunit/Codeunit5705.txt:788 [branch] `ELSE`
- codeunit/Codeunit5705.txt:789 [branch] `IF Location.Code <> LocationCode THEN`

### Codeunit 5705 / PostWhseJnlLine
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:802 [state_assignment] `Quantity := OriginalQuantity;`
- codeunit/Codeunit5705.txt:805 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit5705.txt:806 [branch] `IF WMSMgmt.CreateWhseJnlLine(ItemJnlLine,1,WhseJnlLine,TRUE) THEN BEGIN`
- codeunit/Codeunit5705.txt:809 [data_or_transaction, branch] `IF TempWhseJnlLine2.FIND('-') THEN`
- codeunit/Codeunit5705.txt:810 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:813 [branch] `UNTIL TempWhseJnlLine2.NEXT = 0;`

### Codeunit 5705 / SetWhseRcptHeader
Source: codeunit/Codeunit5705.txt

### Codeunit 5705 / PostItemJnlLineNegative
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:857 [branch] `IF lRec_ItemJnl."P2B Document No." <> '' THEN BEGIN`
- codeunit/Codeunit5705.txt:859 [branch] `IF (lRec_Loc."Use in P2B") OR (lRec_Loc."Use as Loan") THEN`
- codeunit/Codeunit5705.txt:870 [state_assignment] `lRec_ItemJnl.Quantity := TransRcptLine2.Quantity;`
- codeunit/Codeunit5705.txt:888 [data_or_transaction] `ItemNo.SETFILTER("No.", TransRcptLine2."Item No.") ;`
- codeunit/Codeunit5705.txt:891 [data_or_transaction] `lRec_ItemJnl.VALIDATE("Unit Amount",AverageCostLCY);`
- codeunit/Codeunit5705.txt:892 [data_or_transaction] `lRec_ItemJnl.VALIDATE("Unit Cost",AverageCostLCY);`
- codeunit/Codeunit5705.txt:895 [branch] `IF TransHeader."In-Transit Code" <> '' THEN BEGIN`
- codeunit/Codeunit5705.txt:896 [branch] `IF NewLocation.Code <> TransHeader."In-Transit Code" THEN`
- codeunit/Codeunit5705.txt:911 [data_or_transaction] `tRE.SETRANGE("Item No.", TransLine3."Item No.");`
- codeunit/Codeunit5705.txt:912 [data_or_transaction] `tRE.SETRANGE("Location Code", TransLine3."Transfer-to Code");`
- codeunit/Codeunit5705.txt:913 [data_or_transaction] `tRE.SETRANGE("Source Type", DATABASE::"Transfer Line");`
- codeunit/Codeunit5705.txt:914 [data_or_transaction] `tRE.SETRANGE("Source ID", TransLine3."Document No.");`
- codeunit/Codeunit5705.txt:915 [branch] `IF TransLine3."Quantity Shipped" > 0 THEN`
- codeunit/Codeunit5705.txt:916 [data_or_transaction] `tRE.SETRANGE("Source Prod. Order Line", TransLine3."Line No.")`
- codeunit/Codeunit5705.txt:917 [branch] `ELSE`
- codeunit/Codeunit5705.txt:918 [data_or_transaction] `tRE.SETRANGE("Source Ref. No.", TransLine3."Line No.");`
- codeunit/Codeunit5705.txt:919 [data_or_transaction, branch] `IF tRE.FIND('-') THEN`
- codeunit/Codeunit5705.txt:925 [data_or_transaction] `ItemLedgerEntry.SETRANGE("Document No.",TransRcptHeader2."No.");`
- codeunit/Codeunit5705.txt:926 [data_or_transaction] `ItemLedgerEntry.SETRANGE("Document Type",ItemLedgerEntry."Document Type"::"Transfer Receipt");`
- codeunit/Codeunit5705.txt:927 [data_or_transaction] `ItemLedgerEntry.SETRANGE("Document Line No.",TransRcptLine2."Line No.");`
- codeunit/Codeunit5705.txt:928 [data_or_transaction] `ItemLedgerEntry.SETRANGE(Open,TRUE);`
- codeunit/Codeunit5705.txt:929 [branch] `IF ItemLedgerEntry.FINDSET THEN BEGIN`
- codeunit/Codeunit5705.txt:933 [data_or_transaction] `tReservEntry.SETRANGE(Positive,FALSE);`
- codeunit/Codeunit5705.txt:934 [data_or_transaction, branch] `IF tReservEntry.FIND('+') THEN`
- codeunit/Codeunit5705.txt:936 [branch] `ELSE`
- codeunit/Codeunit5705.txt:939 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:968 [state_assignment] `tReservEntry.Quantity := -ItemLedgerEntry.Quantity; //T21.02`
- codeunit/Codeunit5705.txt:999 [branch] `UNTIL ItemLedgerEntry.NEXT = 0;   //T21.02`

### Codeunit 5705 / GetNewLineNo
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:1016 [data_or_transaction] `ItemJrnlLine.SETFILTER("Journal Template Name",TransRcptHeader."Journal Template Name");`
- codeunit/Codeunit5705.txt:1017 [data_or_transaction] `ItemJrnlLine.SETFILTER("Journal Batch Name",TransRcptHeader."Journal Batch Name");`
- codeunit/Codeunit5705.txt:1019 [branch] `IF ItemJrnlLine.FINDLAST THEN`

### Codeunit 5705 / GetDocNo
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:1035 [data_or_transaction] `ItemJnlBatch.SETFILTER("Journal Template Name",TransRcptHeader."Journal Template Name");`
- codeunit/Codeunit5705.txt:1036 [data_or_transaction] `ItemJnlBatch.SETFILTER(Name,TransRcptHeader."Journal Batch Name");`
- codeunit/Codeunit5705.txt:1038 [data_or_transaction, branch] `IF ItemJnlBatch.FIND('-') THEN`
- codeunit/Codeunit5705.txt:1040 [branch] `IF ItemJnlBatch."No. Series" <> '' THEN`
- codeunit/Codeunit5705.txt:1043 [data_or_transaction] `ItemJnlLine.SETRANGE("Journal Template Name",TransRcptHeader."Journal Template Name");`
- codeunit/Codeunit5705.txt:1044 [data_or_transaction] `ItemJnlLine.SETRANGE("Journal Batch Name",TransRcptHeader."Journal Batch Name");`
- codeunit/Codeunit5705.txt:1045 [data_or_transaction] `ItemJnlLine.SETRANGE("Order Type",ItemJnlLine."Order Type"::Transfer);`
- codeunit/Codeunit5705.txt:1047 [data_or_transaction, branch] `IF ItemJnlLine.FIND('+') THEN`
- codeunit/Codeunit5705.txt:1049 [branch] `IF ItemJnlLine."Order No." <> TransRcptHeader."Transfer Order No." THEN`
- codeunit/Codeunit5705.txt:1051 [branch] `IF NoSeriesLine."Increment-by No." <= 1 THEN`
- codeunit/Codeunit5705.txt:1053 [branch] `ELSE`
- codeunit/Codeunit5705.txt:1056 [branch] `ELSE`
- codeunit/Codeunit5705.txt:1059 [branch] `ELSE`

### Codeunit 5705 / IncrementNoText
Source: codeunit/Codeunit5705.txt

### Codeunit 5705 / GetIntegerPos
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:1090 [branch] `IF No <> '' THEN BEGIN`
- codeunit/Codeunit5705.txt:1092 [branch] `REPEAT`
- codeunit/Codeunit5705.txt:1094 [branch] `IF IsDigit THEN BEGIN`
- codeunit/Codeunit5705.txt:1095 [branch] `IF EndPos = 0 THEN`
- codeunit/Codeunit5705.txt:1100 [branch] `UNTIL (i = 0) OR (StartPos <> 0) AND NOT IsDigit;`

### Codeunit 5705 / ReplaceNoText
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:1114 [branch] `IF StartPos > 1 THEN`
- codeunit/Codeunit5705.txt:1116 [branch] `IF EndPos < STRLEN(DocNo) THEN`
- codeunit/Codeunit5705.txt:1120 [branch] `IF FixedLength > OldLength THEN`
- codeunit/Codeunit5705.txt:1122 [branch] `IF OldLength > NewLength THEN`
- codeunit/Codeunit5705.txt:1124 [branch] `IF STRLEN(StartNo) + STRLEN(ZeroNo) + STRLEN(NewNo) + STRLEN(EndNo)  > 20 THEN`
- codeunit/Codeunit5705.txt:1125 [data_or_transaction] `ERROR(`

### Codeunit 5705 / GenerateItemJnl
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:1144 [branch] `IF lRec_Location.Ownership THEN`
- codeunit/Codeunit5705.txt:1149 [branch] `IF lRec_Location."Auto Post Item Journal" THEN`
- codeunit/Codeunit5705.txt:1152 [branch] `IF (lVar_Condition1) AND (lVar_Condition2) THEN`
- codeunit/Codeunit5705.txt:1154 [branch] `ELSE`

### Codeunit 5705 / InsertItemJnlLine
Source: codeunit/Codeunit5705.txt
- codeunit/Codeunit5705.txt:1172 [data_or_transaction] `ItemJnlLine.VALIDATE("Journal Template Name",TransRcptHeader2."Journal Template Name");`
- codeunit/Codeunit5705.txt:1173 [data_or_transaction] `ItemJnlLine.VALIDATE("Journal Batch Name",TransRcptHeader2."Journal Batch Name");`
- codeunit/Codeunit5705.txt:1174 [data_or_transaction] `ItemJnlLine.VALIDATE("Gen. Bus. Posting Group",TransRcptHeader2."Gen. Bus. Posting Group");`
- codeunit/Codeunit5705.txt:1175 [data_or_transaction] `ItemJnlLine.VALIDATE("Posting Date",TransRcptHeader2."Posting Date");`
- codeunit/Codeunit5705.txt:1193 [branch] `IF ItemJnlLine."P2B Document No." <> '' THEN BEGIN`
- codeunit/Codeunit5705.txt:1195 [branch] `IF (Rec_Loc."Use in P2B") OR (Rec_Loc."Use as Loan") THEN`
- codeunit/Codeunit5705.txt:1200 [data_or_transaction] `ItemJnlLine.VALIDATE("Item No.",TransRcptLine2."Item No.");`
- codeunit/Codeunit5705.txt:1201 [data_or_transaction] `ItemJnlLine.VALIDATE("Salespers./Purch. Code",TransRcptHeader2."Salesperson Code");`
- codeunit/Codeunit5705.txt:1202 [data_or_transaction] `ItemJnlLine.VALIDATE("Shortcut Dimension 1 Code",TransRcptLine2."Shortcut Dimension 1 Code");`
- codeunit/Codeunit5705.txt:1203 [data_or_transaction] `ItemJnlLine.VALIDATE("Shortcut Dimension 2 Code",TransRcptLine2."Shortcut Dimension 2 Code");`
- codeunit/Codeunit5705.txt:1204 [data_or_transaction] `ItemJnlLine.VALIDATE("Location Code",TransRcptHeader2."Transfer-to Code");`
- codeunit/Codeunit5705.txt:1205 [data_or_transaction] `ItemJnlLine.VALIDATE(Quantity,TransRcptLine2."Quantity Received");`
- codeunit/Codeunit5705.txt:1208 [data_or_transaction] `{ItemNo.SETFILTER("No.", TransRcptLine2."Item No.") ;`
- codeunit/Codeunit5705.txt:1209 [data_or_transaction] `ItemNo.FIND('-') ;`
- codeunit/Codeunit5705.txt:1211 [data_or_transaction] `ItemJnlLine.VALIDATE("Unit Cost",AverageCostLCY);`
- codeunit/Codeunit5705.txt:1212 [data_or_transaction] `ItemJnlLine.VALIDATE("Unit Amount",AverageCostLCY);     FDR tutup 17 jun 2014   }`
- codeunit/Codeunit5705.txt:1239 [branch] `IF TransHeader."In-Transit Code" <> '' THEN BEGIN`
- codeunit/Codeunit5705.txt:1240 [branch] `IF NewLocation.Code <> TransHeader."In-Transit Code" THEN`
- codeunit/Codeunit5705.txt:1259 [data_or_transaction] `tRE.SETRANGE("Item No.", TransLine3."Item No.");`
- codeunit/Codeunit5705.txt:1260 [data_or_transaction] `tRE.SETRANGE("Location Code", TransLine3."Transfer-to Code");`
- codeunit/Codeunit5705.txt:1261 [data_or_transaction] `tRE.SETRANGE("Source Type", DATABASE::"Transfer Line");`
- codeunit/Codeunit5705.txt:1262 [data_or_transaction] `tRE.SETRANGE("Source ID", TransLine3."Document No.");`
- codeunit/Codeunit5705.txt:1263 [branch] `IF TransLine3."Quantity Shipped" > 0 THEN`
- codeunit/Codeunit5705.txt:1264 [data_or_transaction] `tRE.SETRANGE("Source Prod. Order Line", TransLine3."Line No.")`
- codeunit/Codeunit5705.txt:1265 [branch] `ELSE`
- codeunit/Codeunit5705.txt:1266 [data_or_transaction] `tRE.SETRANGE("Source Ref. No.", TransLine3."Line No.");`
- codeunit/Codeunit5705.txt:1267 [data_or_transaction, branch] `IF tRE.FIND('-') THEN`
- codeunit/Codeunit5705.txt:1271 [data_or_transaction, branch] `IF tReservEntry.FIND('+') THEN`
- codeunit/Codeunit5705.txt:1273 [branch] `ELSE`
- codeunit/Codeunit5705.txt:1299 [state_assignment] `tReservEntry.Quantity := -ItemJnlLine.Quantity; {}`

### Codeunit 241 / object scope
Source: codeunit/Codeunit241.txt
- codeunit/Codeunit241.txt:18 [branch] `REPEAT`
- codeunit/Codeunit241.txt:19 [branch] `IF (FORMAT("Gen. Bus. Posting Group") = '') THEN`
- codeunit/Codeunit241.txt:21 [data_or_transaction] `ERROR('Gen. Bus. Posting Group harus diisi.')`
- codeunit/Codeunit241.txt:23 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit241.txt:50 [data_or_transaction] `ItemJnlTemplate.TESTFIELD("Force Posting Report",FALSE);`
- codeunit/Codeunit241.txt:51 [branch] `IF ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '') THEN`
- codeunit/Codeunit241.txt:54 [branch] `IF NOT gVar_SkipConfirm THEN //T21.01`
- codeunit/Codeunit241.txt:55 [branch] `IF NOT CONFIRM(Text001,FALSE) THEN`
- codeunit/Codeunit241.txt:62 [branch] `IF "Line No." = 0 THEN`
- codeunit/Codeunit241.txt:64 [branch] `ELSE BEGIN`
- codeunit/Codeunit241.txt:65 [branch] `IF NOT gVar_SkipConfirm THEN BEGIN //T21.01`
- codeunit/Codeunit241.txt:66 [branch] `IF TempJnlBatchName = "Journal Batch Name" THEN`
- codeunit/Codeunit241.txt:68 [branch] `ELSE`
- codeunit/Codeunit241.txt:75 [data_or_transaction, branch] `IF NOT FIND('=><') OR (TempJnlBatchName <> "Journal Batch Name") THEN BEGIN`
- codeunit/Codeunit241.txt:78 [data_or_transaction] `SETRANGE("Journal Template Name","Journal Template Name");`
- codeunit/Codeunit241.txt:79 [data_or_transaction] `SETRANGE("Journal Batch Name","Journal Batch Name");`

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

### Codeunit 241 / Code
Source: codeunit/Codeunit241.txt
- codeunit/Codeunit241.txt:50 [data_or_transaction] `ItemJnlTemplate.TESTFIELD("Force Posting Report",FALSE);`
- codeunit/Codeunit241.txt:51 [branch] `IF ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '') THEN`
- codeunit/Codeunit241.txt:54 [branch] `IF NOT gVar_SkipConfirm THEN //T21.01`
- codeunit/Codeunit241.txt:55 [branch] `IF NOT CONFIRM(Text001,FALSE) THEN`
- codeunit/Codeunit241.txt:62 [branch] `IF "Line No." = 0 THEN`
- codeunit/Codeunit241.txt:64 [branch] `ELSE BEGIN`
- codeunit/Codeunit241.txt:65 [branch] `IF NOT gVar_SkipConfirm THEN BEGIN //T21.01`
- codeunit/Codeunit241.txt:66 [branch] `IF TempJnlBatchName = "Journal Batch Name" THEN`
- codeunit/Codeunit241.txt:68 [branch] `ELSE`
- codeunit/Codeunit241.txt:75 [data_or_transaction, branch] `IF NOT FIND('=><') OR (TempJnlBatchName <> "Journal Batch Name") THEN BEGIN`
- codeunit/Codeunit241.txt:78 [data_or_transaction] `SETRANGE("Journal Template Name","Journal Template Name");`
- codeunit/Codeunit241.txt:79 [data_or_transaction] `SETRANGE("Journal Batch Name","Journal Batch Name");`

### Codeunit 241 / SkipConfirmation
Source: codeunit/Codeunit241.txt

### Codeunit 23 / object scope
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:81 [data_or_transaction] `SETRANGE("Journal Template Name","Journal Template Name");`
- codeunit/Codeunit23.txt:82 [data_or_transaction] `SETRANGE("Journal Batch Name","Journal Batch Name");`
- codeunit/Codeunit23.txt:86 [branch] `IF STRLEN(INCSTR(ItemJnlBatch.Name)) > MAXSTRLEN(ItemJnlBatch.Name) THEN`
- codeunit/Codeunit23.txt:93 [branch] `IF ItemJnlTemplate.Recurring THEN BEGIN`
- codeunit/Codeunit23.txt:94 [data_or_transaction] `SETRANGE("Posting Date",0D,WORKDATE);`
- codeunit/Codeunit23.txt:95 [data_or_transaction] `SETFILTER("Expiration Date",'%1 | %2..',0D,WORKDATE);`
- codeunit/Codeunit23.txt:98 [data_or_transaction, branch] `IF NOT FIND('=><') THEN BEGIN`
- codeunit/Codeunit23.txt:100 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit23.txt:106 [branch] `IF ItemJnlTemplate.Recurring THEN`
- codeunit/Codeunit23.txt:112 [branch] `ELSE`
- codeunit/Codeunit23.txt:124 [branch] `IF ItemLedgEntry.FINDLAST THEN;`
- codeunit/Codeunit23.txt:125 [branch] `IF WhseTransaction THEN BEGIN`
- codeunit/Codeunit23.txt:127 [branch] `IF WhseEntry.FINDLAST THEN;`
- codeunit/Codeunit23.txt:131 [branch] `IF ItemReg.FINDLAST THEN`
- codeunit/Codeunit23.txt:133 [branch] `ELSE`
- codeunit/Codeunit23.txt:137 [branch] `IF WhseReg.FINDLAST THEN`
- codeunit/Codeunit23.txt:139 [branch] `ELSE`
- codeunit/Codeunit23.txt:151 [branch] `IF NOT ItemReg.FINDLAST OR (ItemReg."No." <> ItemRegNo) THEN`
- codeunit/Codeunit23.txt:153 [branch] `IF NOT WhseReg.FINDLAST OR (WhseReg."No." <> WhseRegNo) THEN`
- codeunit/Codeunit23.txt:159 [branch] `IF "Line No." = 0 THEN`
- codeunit/Codeunit23.txt:171 [branch] `IF "Line No." <> 0 THEN BEGIN`
- codeunit/Codeunit23.txt:172 [branch] `IF ItemJnlTemplate.Recurring THEN BEGIN`
- codeunit/Codeunit23.txt:174 [branch] `END ELSE`
- codeunit/Codeunit23.txt:176 [branch] `IF ItemJnlBatch."No. Series" <> '' THEN`
- codeunit/Codeunit23.txt:178 [branch] `IF NoSeries.FINDSET THEN`
- codeunit/Codeunit23.txt:179 [branch] `REPEAT`
- codeunit/Codeunit23.txt:182 [branch] `UNTIL NoSeries.NEXT = 0;`
- codeunit/Codeunit23.txt:185 [branch] `IF PhysInvtCount THEN`
- codeunit/Codeunit23.txt:189 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit23.txt:197 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit23.txt:205 [branch] `REPEAT`
- codeunit/Codeunit23.txt:228 [branch] `IF NEXT = 0 THEN`
- codeunit/Codeunit23.txt:230 [branch] `UNTIL "Line No." = StartLineNo;`
- codeunit/Codeunit23.txt:246 [branch] `REPEAT`
- codeunit/Codeunit23.txt:251 [data_or_transaction] `TESTFIELD("Document No.",NoSeriesMgt.GetNextNo(ItemJnlBatch."No. Series","Posting Date",FALSE));`
- codeunit/Codeunit23.txt:252 [branch] `IF NOT EmptyLine THEN`
- codeunit/Codeunit23.txt:257 [branch] `IF "Inventory Value Per" <> "Inventory Value Per"::" " THEN`
- codeunit/Codeunit23.txt:259 [branch] `ELSE`
- codeunit/Codeunit23.txt:269 [branch] `IF NOT ItemJnlPostLine.GetPostItemJnlLine THEN`
- codeunit/Codeunit23.txt:271 [branch] `IF "Value Entry Type" <> "Value Entry Type"::Revaluation THEN BEGIN`
- codeunit/Codeunit23.txt:277 [branch] `IF IsPhysInvtCount(ItemJnlTemplate,"Phys Invt Counting Period Code","Phys Invt Counting Period Type") THEN BEGIN`
- codeunit/Codeunit23.txt:278 [branch] `IF NOT PhysInvtCount THEN BEGIN`
- codeunit/Codeunit23.txt:284 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit23.txt:295 [branch] `REPEAT`
- codeunit/Codeunit23.txt:299 [branch] `IF ItemJnlLine2."Posting Date" <> 0D THEN`
- codeunit/Codeunit23.txt:300 [data_or_transaction] `ItemJnlLine2.VALIDATE("Posting Date",CALCDATE(ItemJnlLine2."Recurring Frequency",ItemJnlLine2."Posting Date"));`
- codeunit/Codeunit23.txt:304 [state_assignment] `ItemJnlLine2.Quantity := 0;`
- codeunit/Codeunit23.txt:309 [branch] `UNTIL ItemJnlLine2.NEXT = 0;`
- codeunit/Codeunit23.txt:319 [data_or_transaction] `ItemJnlLine2.SETFILTER("Item No.",'<>%1','');`
- codeunit/Codeunit23.txt:320 [branch] `IF ItemJnlLine2.FINDLAST THEN; // Remember the last line`
- codeunit/Codeunit23.txt:326 [data_or_transaction] `ItemJnlLine3.SETRANGE("Journal Template Name","Journal Template Name");`
- codeunit/Codeunit23.txt:327 [data_or_transaction] `ItemJnlLine3.SETRANGE("Journal Batch Name","Journal Batch Name");`
- codeunit/Codeunit23.txt:328 [branch] `IF NOT ItemJnlLine3.FINDLAST THEN`
- codeunit/Codeunit23.txt:329 [branch] `IF INCSTR("Journal Batch Name") <> '' THEN BEGIN`
- codeunit/Codeunit23.txt:332 [branch] `IF ItemJnlBatch.INSERT THEN;`
- codeunit/Codeunit23.txt:336 [data_or_transaction] `ItemJnlLine3.SETRANGE("Journal Batch Name","Journal Batch Name");`
- codeunit/Codeunit23.txt:354 [branch] `IF "Posting No. Series" = '' THEN`
- codeunit/Codeunit23.txt:356 [branch] `ELSE`
- codeunit/Codeunit23.txt:357 [branch] `IF NOT EmptyLine THEN`
- codeunit/Codeunit23.txt:358 [branch] `IF "Document No." = LastDocNo THEN`
- codeunit/Codeunit23.txt:360 [branch] `ELSE BEGIN`
- codeunit/Codeunit23.txt:361 [branch] `IF NOT NoSeries.GET("Posting No. Series") THEN BEGIN`
- codeunit/Codeunit23.txt:363 [branch] `IF NoOfPostingNoSeries > ARRAYLEN(NoSeriesMgt2) THEN`
- codeunit/Codeunit23.txt:364 [data_or_transaction] `ERROR(`
- codeunit/Codeunit23.txt:384 [branch] `IF "Item No." <> '' THEN`
- codeunit/Codeunit23.txt:385 [branch] `IF ItemJnlTemplate.Recurring THEN BEGIN`
- codeunit/Codeunit23.txt:386 [data_or_transaction] `TESTFIELD("Recurring Method");`
- codeunit/Codeunit23.txt:387 [data_or_transaction] `TESTFIELD("Recurring Frequency");`
- codeunit/Codeunit23.txt:388 [branch] `IF "Recurring Method" = "Recurring Method"::Variable THEN`
- codeunit/Codeunit23.txt:389 [data_or_transaction] `TESTFIELD(Quantity);`
- codeunit/Codeunit23.txt:390 [branch] `END ELSE BEGIN`
- codeunit/Codeunit23.txt:392 [data_or_transaction] `TESTFIELD("Recurring Method",0);`
- codeunit/Codeunit23.txt:393 [data_or_transaction] `TESTFIELD("Recurring Frequency",NULDF);`
- codeunit/Codeunit23.txt:401 [branch] `IF ("Item No." <> '') AND ("Recurring Method" <> 0) THEN BEGIN // Not recurring`
- codeunit/Codeunit23.txt:406 [data_or_transaction] `AccountingPeriod.SETRANGE("Starting Date",0D,"Posting Date");`
- codeunit/Codeunit23.txt:407 [branch] `IF NOT AccountingPeriod.FINDLAST THEN`
- codeunit/Codeunit23.txt:441 [branch] `IF ItemJnlLine.Amount <> 0 THEN BEGIN`
- codeunit/Codeunit23.txt:451 [data_or_transaction] `SETRANGE("Item No.",ItemJnlLine."Item No.");`
- codeunit/Codeunit23.txt:452 [data_or_transaction] `SETRANGE(Positive,TRUE);`
- codeunit/Codeunit23.txt:460 [data_or_transaction] `SETRANGE("Location Code",ItemJnlLine."Location Code");`
- codeunit/Codeunit23.txt:466 [data_or_transaction] `SETRANGE("Variant Code",ItemJnlLine."Variant Code");`
- codeunit/Codeunit23.txt:467 [branch] `IF FINDSET THEN`
- codeunit/Codeunit23.txt:468 [branch] `REPEAT`
- codeunit/Codeunit23.txt:469 [branch] `IF IncludeEntryInCalc(ItemLedgEntry4,PostingDate,IncludeExpectedCost) THEN BEGIN`
- codeunit/Codeunit23.txt:473 [branch] `IF "Remaining Quantity" <> Quantity THEN`
- codeunit/Codeunit23.txt:474 [state_assignment] `ItemJnlLine4.Quantity :=`
- codeunit/Codeunit23.txt:476 [branch] `ELSE`
- codeunit/Codeunit23.txt:477 [state_assignment] `ItemJnlLine4.Quantity := Quantity;`
- codeunit/Codeunit23.txt:490 [branch] `IF ItemJnlLine4.Quantity <> 0 THEN BEGIN`
- codeunit/Codeunit23.txt:500 [branch] `ELSE`
- codeunit/Codeunit23.txt:512 [branch] `IF RemQuantity = 0 THEN BEGIN`
- codeunit/Codeunit23.txt:513 [branch] `IF NEXT > 0 THEN`
- codeunit/Codeunit23.txt:514 [branch] `REPEAT`
- codeunit/Codeunit23.txt:515 [branch] `IF IncludeEntryInCalc(ItemLedgEntry4,PostingDate,IncludeExpectedCost) THEN BEGIN`
- codeunit/Codeunit23.txt:517 [branch] `IF RemQuantity > 0 THEN`
- codeunit/Codeunit23.txt:518 [data_or_transaction] `ERROR(Text008 + Text009,ItemJnlLine4."Item No.");`
- codeunit/Codeunit23.txt:520 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit23.txt:524 [branch] `END ELSE BEGIN`
- codeunit/Codeunit23.txt:525 [branch] `REPEAT`
- codeunit/Codeunit23.txt:527 [branch] `UNTIL IncludeEntryInCalc(ItemLedgEntry4,PostingDate,IncludeExpectedCost) OR IsLastEntry;`
- codeunit/Codeunit23.txt:528 [branch] `IF IsLastEntry OR (RemQuantity < 0) THEN`
- codeunit/Codeunit23.txt:529 [data_or_transaction] `ERROR(Text008 + Text009,ItemJnlLine4."Item No.");`
- codeunit/Codeunit23.txt:536 [branch] `IF ItemJnlLine4.Amount <> 0 THEN BEGIN`
- codeunit/Codeunit23.txt:537 [branch] `IF IncludeExpectedCost AND NOT ItemLedgEntry5."Completely Invoiced" THEN BEGIN`
- codeunit/Codeunit23.txt:542 [branch] `END ELSE`
- codeunit/Codeunit23.txt:546 [branch] `END ELSE BEGIN`
- codeunit/Codeunit23.txt:547 [branch] `REPEAT`
- codeunit/Codeunit23.txt:549 [branch] `UNTIL IncludeEntryInCalc(ItemLedgEntry4,PostingDate,IncludeExpectedCost) OR IsLastEntry;`
- codeunit/Codeunit23.txt:550 [branch] `IF IsLastEntry THEN`
- codeunit/Codeunit23.txt:551 [data_or_transaction] `ERROR(Text008 + Text009,ItemJnlLine4."Item No.");`
- codeunit/Codeunit23.txt:553 [branch] `END ELSE`
- codeunit/Codeunit23.txt:555 [branch] `UNTIL NOT DistributeCosts;`
- codeunit/Codeunit23.txt:558 [branch] `IF ItemJnlLine."Update Standard Cost" THEN`
- codeunit/Codeunit23.txt:566 [branch] `IF IncludeExpectedCost THEN`
- codeunit/Codeunit23.txt:578 [branch] `IF SKU.GET("Location Code","Item No.","Variant Code") THEN BEGIN`
- codeunit/Codeunit23.txt:579 [data_or_transaction] `SKU.VALIDATE("Standard Cost","Unit Cost (Revalued)");`
- codeunit/Codeunit23.txt:581 [branch] `END ELSE BEGIN`
- codeunit/Codeunit23.txt:583 [data_or_transaction] `Item.VALIDATE("Standard Cost","Unit Cost (Revalued)");`
- codeunit/Codeunit23.txt:608 [branch] `IF RemainingQty <> ItemJnlLine.Quantity THEN`
- codeunit/Codeunit23.txt:609 [data_or_transaction] `ERROR(Text008 + Text009,ItemJnlLine."Item No.");`
- codeunit/Codeunit23.txt:619 [state_assignment] `Quantity := OriginalQuantity;`
- codeunit/Codeunit23.txt:622 [branch] `IF NOT ("Entry Type" IN ["Entry Type"::Consumption,"Entry Type"::Output]) THEN`
- codeunit/Codeunit23.txt:623 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit23.txt:624 [branch] `IF WMSMgmt.CreateWhseJnlLine(ItemJnlLine,ItemJnlTemplate.Type,WhseJnlLine,FALSE) THEN BEGIN`
- codeunit/Codeunit23.txt:626 [branch] `IF TempWhseJnlLine2.FINDSET THEN`
- codeunit/Codeunit23.txt:627 [branch] `REPEAT`
- codeunit/Codeunit23.txt:630 [branch] `UNTIL TempWhseJnlLine2.NEXT = 0;`
- codeunit/Codeunit23.txt:633 [branch] `IF "Entry Type" = "Entry Type"::Transfer THEN BEGIN`
- codeunit/Codeunit23.txt:635 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit23.txt:636 [branch] `IF WMSMgmt.CreateWhseJnlLine(ItemJnlLine,ItemJnlTemplate.Type,WhseJnlLine,TRUE) THEN BEGIN`
- codeunit/Codeunit23.txt:638 [branch] `IF TempWhseJnlLine2.FINDSET THEN`
- codeunit/Codeunit23.txt:639 [branch] `REPEAT`
- codeunit/Codeunit23.txt:642 [branch] `UNTIL TempWhseJnlLine2.NEXT = 0;`
- codeunit/Codeunit23.txt:652 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit23.txt:654 [branch] `CASE "Entry Type" OF`
- codeunit/Codeunit23.txt:658 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit23.txt:667 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit23.txt:670 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit23.txt:672 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit23.txt:681 [branch] `IF LocationCode = '' THEN`
- codeunit/Codeunit23.txt:683 [branch] `ELSE`
- codeunit/Codeunit23.txt:684 [branch] `IF Location.Code <> LocationCode THEN`
- codeunit/Codeunit23.txt:715 [branch] `IF ItemJnlLine2.FINDSET THEN`
- codeunit/Codeunit23.txt:716 [branch] `REPEAT`
- codeunit/Codeunit23.txt:717 [branch] `IF NOT TempSKU.GET(ItemJnlLine2."Location Code",ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code") THEN`
- codeunit/Codeunit23.txt:719 [branch] `UNTIL ItemJnlLine2.NEXT = 0;`
- codeunit/Codeunit23.txt:721 [branch] `IF TempSKU.FINDSET THEN`
- codeunit/Codeunit23.txt:722 [branch] `REPEAT`
- codeunit/Codeunit23.txt:724 [branch] `IF QtyinItemJnlLine < 0 THEN BEGIN`
- codeunit/Codeunit23.txt:726 [data_or_transaction] `Item.SETFILTER("Location Filter",TempSKU."Location Code");`
- codeunit/Codeunit23.txt:727 [data_or_transaction] `Item.SETFILTER("Variant Filter",TempSKU."Variant Code");`
- codeunit/Codeunit23.txt:728 [data_or_transaction] `Item.CALCFIELDS("Reserved Qty. on Inventory","Net Change");`
- codeunit/Codeunit23.txt:731 [branch] `IF (Item."Reserved Qty. on Inventory" > 0) AND (AvailableQty < ABS(QtyinItemJnlLine)) THEN`
- codeunit/Codeunit23.txt:736 [data_or_transaction] `ERROR('');`
- codeunit/Codeunit23.txt:738 [branch] `UNTIL TempSKU.NEXT = 0 ;`
- codeunit/Codeunit23.txt:758 [data_or_transaction] `ItemJnlLine.SETRANGE("Item No.",TempSKU."Item No.");`
- codeunit/Codeunit23.txt:759 [data_or_transaction] `ItemJnlLine.SETRANGE("Location Code",TempSKU."Location Code");`
- codeunit/Codeunit23.txt:760 [data_or_transaction] `ItemJnlLine.SETRANGE("Variant Code",TempSKU."Variant Code");`
- codeunit/Codeunit23.txt:762 [branch] `REPEAT`
- codeunit/Codeunit23.txt:770 [branch] `ELSE`
- codeunit/Codeunit23.txt:773 [branch] `UNTIL ItemJnlLine.NEXT = 0;`
- codeunit/Codeunit23.txt:781 [branch] `IF ItemJnlLine."Order Type" <> ItemJnlLine."Order Type"::Production THEN`
- codeunit/Codeunit23.txt:785 [data_or_transaction] `SETRANGE("Item No.",SKU."Item No.");`
- codeunit/Codeunit23.txt:786 [data_or_transaction] `SETRANGE("Location Code",SKU."Location Code");`
- codeunit/Codeunit23.txt:787 [data_or_transaction] `SETRANGE("Variant Code",SKU."Variant Code");`
- codeunit/Codeunit23.txt:788 [data_or_transaction] `SETRANGE("Source Type",DATABASE::"Prod. Order Component");`
- codeunit/Codeunit23.txt:789 [data_or_transaction] `SETRANGE("Source ID",ItemJnlLine."Order No.");`
- codeunit/Codeunit23.txt:790 [branch] `IF ISEMPTY THEN`

### Codeunit 23 / Code
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:81 [data_or_transaction] `SETRANGE("Journal Template Name","Journal Template Name");`
- codeunit/Codeunit23.txt:82 [data_or_transaction] `SETRANGE("Journal Batch Name","Journal Batch Name");`
- codeunit/Codeunit23.txt:86 [branch] `IF STRLEN(INCSTR(ItemJnlBatch.Name)) > MAXSTRLEN(ItemJnlBatch.Name) THEN`
- codeunit/Codeunit23.txt:93 [branch] `IF ItemJnlTemplate.Recurring THEN BEGIN`
- codeunit/Codeunit23.txt:94 [data_or_transaction] `SETRANGE("Posting Date",0D,WORKDATE);`
- codeunit/Codeunit23.txt:95 [data_or_transaction] `SETFILTER("Expiration Date",'%1 | %2..',0D,WORKDATE);`
- codeunit/Codeunit23.txt:98 [data_or_transaction, branch] `IF NOT FIND('=><') THEN BEGIN`
- codeunit/Codeunit23.txt:100 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit23.txt:106 [branch] `IF ItemJnlTemplate.Recurring THEN`
- codeunit/Codeunit23.txt:112 [branch] `ELSE`
- codeunit/Codeunit23.txt:124 [branch] `IF ItemLedgEntry.FINDLAST THEN;`
- codeunit/Codeunit23.txt:125 [branch] `IF WhseTransaction THEN BEGIN`
- codeunit/Codeunit23.txt:127 [branch] `IF WhseEntry.FINDLAST THEN;`
- codeunit/Codeunit23.txt:131 [branch] `IF ItemReg.FINDLAST THEN`
- codeunit/Codeunit23.txt:133 [branch] `ELSE`
- codeunit/Codeunit23.txt:137 [branch] `IF WhseReg.FINDLAST THEN`
- codeunit/Codeunit23.txt:139 [branch] `ELSE`
- codeunit/Codeunit23.txt:151 [branch] `IF NOT ItemReg.FINDLAST OR (ItemReg."No." <> ItemRegNo) THEN`
- codeunit/Codeunit23.txt:153 [branch] `IF NOT WhseReg.FINDLAST OR (WhseReg."No." <> WhseRegNo) THEN`
- codeunit/Codeunit23.txt:159 [branch] `IF "Line No." = 0 THEN`
- codeunit/Codeunit23.txt:171 [branch] `IF "Line No." <> 0 THEN BEGIN`
- codeunit/Codeunit23.txt:172 [branch] `IF ItemJnlTemplate.Recurring THEN BEGIN`
- codeunit/Codeunit23.txt:174 [branch] `END ELSE`
- codeunit/Codeunit23.txt:176 [branch] `IF ItemJnlBatch."No. Series" <> '' THEN`
- codeunit/Codeunit23.txt:178 [branch] `IF NoSeries.FINDSET THEN`
- codeunit/Codeunit23.txt:179 [branch] `REPEAT`
- codeunit/Codeunit23.txt:182 [branch] `UNTIL NoSeries.NEXT = 0;`
- codeunit/Codeunit23.txt:185 [branch] `IF PhysInvtCount THEN`
- codeunit/Codeunit23.txt:189 [data_or_transaction] `COMMIT;`
- codeunit/Codeunit23.txt:197 [data_or_transaction] `COMMIT;`

### Codeunit 23 / CheckLines
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:205 [branch] `REPEAT`
- codeunit/Codeunit23.txt:228 [branch] `IF NEXT = 0 THEN`
- codeunit/Codeunit23.txt:230 [branch] `UNTIL "Line No." = StartLineNo;`

### Codeunit 23 / PostLines
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:246 [branch] `REPEAT`
- codeunit/Codeunit23.txt:251 [data_or_transaction] `TESTFIELD("Document No.",NoSeriesMgt.GetNextNo(ItemJnlBatch."No. Series","Posting Date",FALSE));`
- codeunit/Codeunit23.txt:252 [branch] `IF NOT EmptyLine THEN`
- codeunit/Codeunit23.txt:257 [branch] `IF "Inventory Value Per" <> "Inventory Value Per"::" " THEN`
- codeunit/Codeunit23.txt:259 [branch] `ELSE`
- codeunit/Codeunit23.txt:269 [branch] `IF NOT ItemJnlPostLine.GetPostItemJnlLine THEN`
- codeunit/Codeunit23.txt:271 [branch] `IF "Value Entry Type" <> "Value Entry Type"::Revaluation THEN BEGIN`
- codeunit/Codeunit23.txt:277 [branch] `IF IsPhysInvtCount(ItemJnlTemplate,"Phys Invt Counting Period Code","Phys Invt Counting Period Type") THEN BEGIN`
- codeunit/Codeunit23.txt:278 [branch] `IF NOT PhysInvtCount THEN BEGIN`
- codeunit/Codeunit23.txt:284 [branch] `UNTIL NEXT = 0;`

### Codeunit 23 / HandleRecurringLine
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:295 [branch] `REPEAT`
- codeunit/Codeunit23.txt:299 [branch] `IF ItemJnlLine2."Posting Date" <> 0D THEN`
- codeunit/Codeunit23.txt:300 [data_or_transaction] `ItemJnlLine2.VALIDATE("Posting Date",CALCDATE(ItemJnlLine2."Recurring Frequency",ItemJnlLine2."Posting Date"));`
- codeunit/Codeunit23.txt:304 [state_assignment] `ItemJnlLine2.Quantity := 0;`
- codeunit/Codeunit23.txt:309 [branch] `UNTIL ItemJnlLine2.NEXT = 0;`

### Codeunit 23 / HandleNonRecurringLine
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:319 [data_or_transaction] `ItemJnlLine2.SETFILTER("Item No.",'<>%1','');`
- codeunit/Codeunit23.txt:320 [branch] `IF ItemJnlLine2.FINDLAST THEN; // Remember the last line`
- codeunit/Codeunit23.txt:326 [data_or_transaction] `ItemJnlLine3.SETRANGE("Journal Template Name","Journal Template Name");`
- codeunit/Codeunit23.txt:327 [data_or_transaction] `ItemJnlLine3.SETRANGE("Journal Batch Name","Journal Batch Name");`
- codeunit/Codeunit23.txt:328 [branch] `IF NOT ItemJnlLine3.FINDLAST THEN`
- codeunit/Codeunit23.txt:329 [branch] `IF INCSTR("Journal Batch Name") <> '' THEN BEGIN`
- codeunit/Codeunit23.txt:332 [branch] `IF ItemJnlBatch.INSERT THEN;`
- codeunit/Codeunit23.txt:336 [data_or_transaction] `ItemJnlLine3.SETRANGE("Journal Batch Name","Journal Batch Name");`

### Codeunit 23 / ConstructPostingNumber
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:354 [branch] `IF "Posting No. Series" = '' THEN`
- codeunit/Codeunit23.txt:356 [branch] `ELSE`
- codeunit/Codeunit23.txt:357 [branch] `IF NOT EmptyLine THEN`
- codeunit/Codeunit23.txt:358 [branch] `IF "Document No." = LastDocNo THEN`
- codeunit/Codeunit23.txt:360 [branch] `ELSE BEGIN`
- codeunit/Codeunit23.txt:361 [branch] `IF NOT NoSeries.GET("Posting No. Series") THEN BEGIN`
- codeunit/Codeunit23.txt:363 [branch] `IF NoOfPostingNoSeries > ARRAYLEN(NoSeriesMgt2) THEN`
- codeunit/Codeunit23.txt:364 [data_or_transaction] `ERROR(`

### Codeunit 23 / CheckRecurringLine
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:384 [branch] `IF "Item No." <> '' THEN`
- codeunit/Codeunit23.txt:385 [branch] `IF ItemJnlTemplate.Recurring THEN BEGIN`
- codeunit/Codeunit23.txt:386 [data_or_transaction] `TESTFIELD("Recurring Method");`
- codeunit/Codeunit23.txt:387 [data_or_transaction] `TESTFIELD("Recurring Frequency");`
- codeunit/Codeunit23.txt:388 [branch] `IF "Recurring Method" = "Recurring Method"::Variable THEN`
- codeunit/Codeunit23.txt:389 [data_or_transaction] `TESTFIELD(Quantity);`
- codeunit/Codeunit23.txt:390 [branch] `END ELSE BEGIN`
- codeunit/Codeunit23.txt:392 [data_or_transaction] `TESTFIELD("Recurring Method",0);`
- codeunit/Codeunit23.txt:393 [data_or_transaction] `TESTFIELD("Recurring Frequency",NULDF);`

### Codeunit 23 / MakeRecurringTexts
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:401 [branch] `IF ("Item No." <> '') AND ("Recurring Method" <> 0) THEN BEGIN // Not recurring`
- codeunit/Codeunit23.txt:406 [data_or_transaction] `AccountingPeriod.SETRANGE("Starting Date",0D,"Posting Date");`
- codeunit/Codeunit23.txt:407 [branch] `IF NOT AccountingPeriod.FINDLAST THEN`

### Codeunit 23 / ItemJnlPostSumLine
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:441 [branch] `IF ItemJnlLine.Amount <> 0 THEN BEGIN`
- codeunit/Codeunit23.txt:451 [data_or_transaction] `SETRANGE("Item No.",ItemJnlLine."Item No.");`
- codeunit/Codeunit23.txt:452 [data_or_transaction] `SETRANGE(Positive,TRUE);`
- codeunit/Codeunit23.txt:460 [data_or_transaction] `SETRANGE("Location Code",ItemJnlLine."Location Code");`
- codeunit/Codeunit23.txt:466 [data_or_transaction] `SETRANGE("Variant Code",ItemJnlLine."Variant Code");`
- codeunit/Codeunit23.txt:467 [branch] `IF FINDSET THEN`
- codeunit/Codeunit23.txt:468 [branch] `REPEAT`
- codeunit/Codeunit23.txt:469 [branch] `IF IncludeEntryInCalc(ItemLedgEntry4,PostingDate,IncludeExpectedCost) THEN BEGIN`
- codeunit/Codeunit23.txt:473 [branch] `IF "Remaining Quantity" <> Quantity THEN`
- codeunit/Codeunit23.txt:474 [state_assignment] `ItemJnlLine4.Quantity :=`
- codeunit/Codeunit23.txt:476 [branch] `ELSE`
- codeunit/Codeunit23.txt:477 [state_assignment] `ItemJnlLine4.Quantity := Quantity;`
- codeunit/Codeunit23.txt:490 [branch] `IF ItemJnlLine4.Quantity <> 0 THEN BEGIN`
- codeunit/Codeunit23.txt:500 [branch] `ELSE`
- codeunit/Codeunit23.txt:512 [branch] `IF RemQuantity = 0 THEN BEGIN`
- codeunit/Codeunit23.txt:513 [branch] `IF NEXT > 0 THEN`
- codeunit/Codeunit23.txt:514 [branch] `REPEAT`
- codeunit/Codeunit23.txt:515 [branch] `IF IncludeEntryInCalc(ItemLedgEntry4,PostingDate,IncludeExpectedCost) THEN BEGIN`
- codeunit/Codeunit23.txt:517 [branch] `IF RemQuantity > 0 THEN`
- codeunit/Codeunit23.txt:518 [data_or_transaction] `ERROR(Text008 + Text009,ItemJnlLine4."Item No.");`
- codeunit/Codeunit23.txt:520 [branch] `UNTIL NEXT = 0;`
- codeunit/Codeunit23.txt:524 [branch] `END ELSE BEGIN`
- codeunit/Codeunit23.txt:525 [branch] `REPEAT`
- codeunit/Codeunit23.txt:527 [branch] `UNTIL IncludeEntryInCalc(ItemLedgEntry4,PostingDate,IncludeExpectedCost) OR IsLastEntry;`
- codeunit/Codeunit23.txt:528 [branch] `IF IsLastEntry OR (RemQuantity < 0) THEN`
- codeunit/Codeunit23.txt:529 [data_or_transaction] `ERROR(Text008 + Text009,ItemJnlLine4."Item No.");`
- codeunit/Codeunit23.txt:536 [branch] `IF ItemJnlLine4.Amount <> 0 THEN BEGIN`
- codeunit/Codeunit23.txt:537 [branch] `IF IncludeExpectedCost AND NOT ItemLedgEntry5."Completely Invoiced" THEN BEGIN`
- codeunit/Codeunit23.txt:542 [branch] `END ELSE`
- codeunit/Codeunit23.txt:546 [branch] `END ELSE BEGIN`
- codeunit/Codeunit23.txt:547 [branch] `REPEAT`
- codeunit/Codeunit23.txt:549 [branch] `UNTIL IncludeEntryInCalc(ItemLedgEntry4,PostingDate,IncludeExpectedCost) OR IsLastEntry;`
- codeunit/Codeunit23.txt:550 [branch] `IF IsLastEntry THEN`
- codeunit/Codeunit23.txt:551 [data_or_transaction] `ERROR(Text008 + Text009,ItemJnlLine4."Item No.");`
- codeunit/Codeunit23.txt:553 [branch] `END ELSE`
- codeunit/Codeunit23.txt:555 [branch] `UNTIL NOT DistributeCosts;`
- codeunit/Codeunit23.txt:558 [branch] `IF ItemJnlLine."Update Standard Cost" THEN`

### Codeunit 23 / IncludeEntryInCalc
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:566 [branch] `IF IncludeExpectedCost THEN`

### Codeunit 23 / UpdateStdCost
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:578 [branch] `IF SKU.GET("Location Code","Item No.","Variant Code") THEN BEGIN`
- codeunit/Codeunit23.txt:579 [data_or_transaction] `SKU.VALIDATE("Standard Cost","Unit Cost (Revalued)");`
- codeunit/Codeunit23.txt:581 [branch] `END ELSE BEGIN`
- codeunit/Codeunit23.txt:583 [data_or_transaction] `Item.VALIDATE("Standard Cost","Unit Cost (Revalued)");`

### Codeunit 23 / CheckRemainingQty
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:608 [branch] `IF RemainingQty <> ItemJnlLine.Quantity THEN`
- codeunit/Codeunit23.txt:609 [data_or_transaction] `ERROR(Text008 + Text009,ItemJnlLine."Item No.");`

### Codeunit 23 / PostWhseJnlLine
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:619 [state_assignment] `Quantity := OriginalQuantity;`
- codeunit/Codeunit23.txt:622 [branch] `IF NOT ("Entry Type" IN ["Entry Type"::Consumption,"Entry Type"::Output]) THEN`
- codeunit/Codeunit23.txt:623 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit23.txt:624 [branch] `IF WMSMgmt.CreateWhseJnlLine(ItemJnlLine,ItemJnlTemplate.Type,WhseJnlLine,FALSE) THEN BEGIN`
- codeunit/Codeunit23.txt:626 [branch] `IF TempWhseJnlLine2.FINDSET THEN`
- codeunit/Codeunit23.txt:627 [branch] `REPEAT`
- codeunit/Codeunit23.txt:630 [branch] `UNTIL TempWhseJnlLine2.NEXT = 0;`
- codeunit/Codeunit23.txt:633 [branch] `IF "Entry Type" = "Entry Type"::Transfer THEN BEGIN`
- codeunit/Codeunit23.txt:635 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit23.txt:636 [branch] `IF WMSMgmt.CreateWhseJnlLine(ItemJnlLine,ItemJnlTemplate.Type,WhseJnlLine,TRUE) THEN BEGIN`
- codeunit/Codeunit23.txt:638 [branch] `IF TempWhseJnlLine2.FINDSET THEN`
- codeunit/Codeunit23.txt:639 [branch] `REPEAT`
- codeunit/Codeunit23.txt:642 [branch] `UNTIL TempWhseJnlLine2.NEXT = 0;`

### Codeunit 23 / CheckWMSBin
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:652 [branch] `IF Location."Bin Mandatory" THEN`
- codeunit/Codeunit23.txt:654 [branch] `CASE "Entry Type" OF`
- codeunit/Codeunit23.txt:658 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit23.txt:667 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit23.txt:670 [branch] `IF Location."Directed Put-away and Pick" THEN`
- codeunit/Codeunit23.txt:672 [branch] `IF Location."Bin Mandatory" THEN`

### Codeunit 23 / GetLocation
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:681 [branch] `IF LocationCode = '' THEN`
- codeunit/Codeunit23.txt:683 [branch] `ELSE`
- codeunit/Codeunit23.txt:684 [branch] `IF Location.Code <> LocationCode THEN`

### Codeunit 23 / GetWhseRegNo
Source: codeunit/Codeunit23.txt

### Codeunit 23 / GetItemRegNo
Source: codeunit/Codeunit23.txt

### Codeunit 23 / IsPhysInvtCount
Source: codeunit/Codeunit23.txt

### Codeunit 23 / CheckItemAvailability
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:715 [branch] `IF ItemJnlLine2.FINDSET THEN`
- codeunit/Codeunit23.txt:716 [branch] `REPEAT`
- codeunit/Codeunit23.txt:717 [branch] `IF NOT TempSKU.GET(ItemJnlLine2."Location Code",ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code") THEN`
- codeunit/Codeunit23.txt:719 [branch] `UNTIL ItemJnlLine2.NEXT = 0;`
- codeunit/Codeunit23.txt:721 [branch] `IF TempSKU.FINDSET THEN`
- codeunit/Codeunit23.txt:722 [branch] `REPEAT`
- codeunit/Codeunit23.txt:724 [branch] `IF QtyinItemJnlLine < 0 THEN BEGIN`
- codeunit/Codeunit23.txt:726 [data_or_transaction] `Item.SETFILTER("Location Filter",TempSKU."Location Code");`
- codeunit/Codeunit23.txt:727 [data_or_transaction] `Item.SETFILTER("Variant Filter",TempSKU."Variant Code");`
- codeunit/Codeunit23.txt:728 [data_or_transaction] `Item.CALCFIELDS("Reserved Qty. on Inventory","Net Change");`
- codeunit/Codeunit23.txt:731 [branch] `IF (Item."Reserved Qty. on Inventory" > 0) AND (AvailableQty < ABS(QtyinItemJnlLine)) THEN`
- codeunit/Codeunit23.txt:736 [data_or_transaction] `ERROR('');`
- codeunit/Codeunit23.txt:738 [branch] `UNTIL TempSKU.NEXT = 0 ;`

### Codeunit 23 / InsertTempSKU
Source: codeunit/Codeunit23.txt

### Codeunit 23 / CalcRequiredQty
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:758 [data_or_transaction] `ItemJnlLine.SETRANGE("Item No.",TempSKU."Item No.");`
- codeunit/Codeunit23.txt:759 [data_or_transaction] `ItemJnlLine.SETRANGE("Location Code",TempSKU."Location Code");`
- codeunit/Codeunit23.txt:760 [data_or_transaction] `ItemJnlLine.SETRANGE("Variant Code",TempSKU."Variant Code");`
- codeunit/Codeunit23.txt:762 [branch] `REPEAT`
- codeunit/Codeunit23.txt:770 [branch] `ELSE`
- codeunit/Codeunit23.txt:773 [branch] `UNTIL ItemJnlLine.NEXT = 0;`

### Codeunit 23 / SelfReservedQty
Source: codeunit/Codeunit23.txt
- codeunit/Codeunit23.txt:781 [branch] `IF ItemJnlLine."Order Type" <> ItemJnlLine."Order Type"::Production THEN`
- codeunit/Codeunit23.txt:785 [data_or_transaction] `SETRANGE("Item No.",SKU."Item No.");`
- codeunit/Codeunit23.txt:786 [data_or_transaction] `SETRANGE("Location Code",SKU."Location Code");`
- codeunit/Codeunit23.txt:787 [data_or_transaction] `SETRANGE("Variant Code",SKU."Variant Code");`
- codeunit/Codeunit23.txt:788 [data_or_transaction] `SETRANGE("Source Type",DATABASE::"Prod. Order Component");`
- codeunit/Codeunit23.txt:789 [data_or_transaction] `SETRANGE("Source ID",ItemJnlLine."Order No.");`
- codeunit/Codeunit23.txt:790 [branch] `IF ISEMPTY THEN`

## Conditional structure (static AST, not runtime reachability)
- Codeunit 7307 / Code: IF=16, CASE=0, diagnostics=[]
- Codeunit 7307 / RegisterWhseJnlLine: IF=3, CASE=1, diagnostics=[]
- Codeunit 7307 / CreateRegActivHeader: IF=4, CASE=0, diagnostics=[]
- Codeunit 7307 / CreateRegActivLine: IF=1, CASE=0, diagnostics=[]
- Codeunit 7307 / UpdateWhseSourceDocLine: IF=8, CASE=1, diagnostics=[]
- Codeunit 7307 / UpdateWhseDocHeader: IF=8, CASE=0, diagnostics=[]
- Codeunit 7307 / UpdateWhseShptLine: IF=2, CASE=0, diagnostics=[]
- Codeunit 7307 / UpdatePostedWhseRcptLine: IF=1, CASE=0, diagnostics=[]
- Codeunit 7307 / UpdateWhseIntPickLine: IF=2, CASE=0, diagnostics=[]
- Codeunit 7307 / UpdateWhseIntPutAwayLine: IF=2, CASE=0, diagnostics=[]
- Codeunit 7307 / UpdateProdCompLine: IF=1, CASE=0, diagnostics=[]
- Codeunit 7307 / UpdateAssemblyLine: IF=1, CASE=0, diagnostics=[]
- Codeunit 7307 / LocationGet: IF=2, CASE=0, diagnostics=[]
- Codeunit 7307 / GetItemUnitOfMeasure2: IF=2, CASE=0, diagnostics=[]
- Codeunit 7307 / UpdateTempBinContentBuffer: IF=2, CASE=0, diagnostics=[]
- Codeunit 7307 / CheckBin: IF=1, CASE=0, diagnostics=[]
- Codeunit 7307 / CheckBinContent: IF=5, CASE=0, diagnostics=[]
- Codeunit 7307 / CalcBreakBulkQtyToPlace: IF=1, CASE=0, diagnostics=[]
- Codeunit 7307 / DeleteBinContent: IF=1, CASE=0, diagnostics=[]
- Codeunit 7307 / CheckWhseItemTrkgLine: IF=13, CASE=0, diagnostics=[]
- Codeunit 7307 / RegisterWhseItemTrkgLine: IF=7, CASE=2, diagnostics=[]
- Codeunit 7307 / InitTempTrackingSpecification: IF=3, CASE=0, diagnostics=[]
- Codeunit 7307 / CalcQtyAvailToRegisterBase: IF=1, CASE=0, diagnostics=[]
- Codeunit 7307 / SourceLineQtyBase: IF=12, CASE=2, diagnostics=[]
- Codeunit 7307 / InsertRegWhseItemTrkgLine: IF=1, CASE=0, diagnostics=[]
- Codeunit 7307 / SetPointer: IF=3, CASE=1, diagnostics=[]
- Codeunit 7307 / CalcTotalAvailQtyToPick: IF=13, CASE=0, diagnostics=[]
- Codeunit 7307 / CalcQtyPickedNotShipped: IF=5, CASE=0, diagnostics=[]
- Codeunit 7307 / GetItem: IF=1, CASE=0, diagnostics=[]
- Codeunit 7307 / EnsureAuthorizationOfSourceDoc: IF=1, CASE=0, diagnostics=[]
- Codeunit 7307 / UpdateTempTracking: IF=2, CASE=0, diagnostics=[]
- Codeunit 7307 / CheckItemTrackingInfoBlocked: IF=5, CASE=0, diagnostics=[]
- Codeunit 7307 / UpdateWindow: IF=1, CASE=1, diagnostics=[]
- Codeunit 7307 / CheckLines: IF=6, CASE=0, diagnostics=[]
- Codeunit 7307 / UpdateSourceDocForInvtMovement: IF=1, CASE=0, diagnostics=[]
- Codeunit 7307 / GetNextTempEntryNo: IF=1, CASE=0, diagnostics=[]
- Codeunit 7307 / PickFinished: IF=5, CASE=0, diagnostics=[]
- Codeunit 7307 / PickFinishedFromRegisteredPick: IF=4, CASE=0, diagnostics=[]
- Codeunit 7307 / UndoPickFinished: IF=2, CASE=0, diagnostics=[]
- Codeunit 7307 / SetAssigned: IF=4, CASE=0, diagnostics=[]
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
- Codeunit 414 / Reopen: IF=2, CASE=0, diagnostics=[]
- Codeunit 414 / PerformManualRelease: IF=8, CASE=1, diagnostics=[]
- Codeunit 414 / TestPrepayment: IF=1, CASE=0, diagnostics=[]
- Codeunit 414 / TestApprovalLimit: IF=2, CASE=0, diagnostics=[]
- Codeunit 414 / ReleaseATOs: IF=1, CASE=0, diagnostics=[]
- Codeunit 414 / ReopenATOs: IF=1, CASE=0, diagnostics=[]
- Codeunit 414 / CheckSO: IF=2, CASE=0, diagnostics=[]
- Codeunit 414 / CheckDept: IF=1, CASE=0, diagnostics=[]
- Codeunit 415 / Reopen: IF=2, CASE=0, diagnostics=[]
- Codeunit 415 / PerformManualRelease: IF=7, CASE=1, diagnostics=[]
- Codeunit 415 / TestPrepayment: IF=1, CASE=0, diagnostics=[]
- Codeunit 415 / TestApprovalLimit: IF=2, CASE=0, diagnostics=[]
- Codeunit 415 / SendEmailPORelease: IF=15, CASE=0, diagnostics=[]
- Codeunit 415 / CheckDept: IF=1, CASE=0, diagnostics=[]
- Codeunit 416 / Reopen: IF=2, CASE=0, diagnostics=[]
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
- Codeunit 5705 / PostItemJnlLine: IF=4, CASE=0, diagnostics=[]
- Codeunit 5705 / CopyCommentLines: IF=1, CASE=0, diagnostics=[]
- Codeunit 5705 / CheckDim: IF=1, CASE=0, diagnostics=[]
- Codeunit 5705 / CheckDimComb: IF=4, CASE=0, diagnostics=[]
- Codeunit 5705 / CheckDimValuePosting: IF=4, CASE=0, diagnostics=[]
- Codeunit 5705 / WriteDownDerivedLines: IF=5, CASE=0, diagnostics=[]
- Codeunit 5705 / InsertRcptEntryRelation: IF=2, CASE=0, diagnostics=[]
- Codeunit 5705 / CheckWarehouse: IF=5, CASE=0, diagnostics=[]
- Codeunit 5705 / SaveTempWhseSplitSpec: IF=2, CASE=0, diagnostics=[]
- Codeunit 5705 / GetLocation: IF=2, CASE=0, diagnostics=[]
- Codeunit 5705 / PostWhseJnlLine: IF=3, CASE=0, diagnostics=[]
- Codeunit 5705 / PostItemJnlLineNegative: IF=7, CASE=0, diagnostics=[]
- Codeunit 5705 / GetNewLineNo: IF=1, CASE=0, diagnostics=[]
- Codeunit 5705 / GetDocNo: IF=5, CASE=0, diagnostics=[]
- Codeunit 5705 / GetIntegerPos: IF=3, CASE=0, diagnostics=[]
- Codeunit 5705 / ReplaceNoText: IF=5, CASE=0, diagnostics=[]
- Codeunit 5705 / GenerateItemJnl: IF=3, CASE=0, diagnostics=[]
- Codeunit 5705 / InsertItemJnlLine: IF=8, CASE=0, diagnostics=[]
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
- Codeunit 60 / CalculateInvoiceDiscount: IF=16, CASE=0, diagnostics=[]
- Codeunit 60 / CalculateIncDiscForHeader: IF=1, CASE=0, diagnostics=[]
- Codeunit 70 / CalculateInvoiceDiscount: IF=16, CASE=0, diagnostics=[]
- Codeunit 70 / CalculateIncDiscForHeader: IF=1, CASE=0, diagnostics=[]
- Codeunit 241 / Code: IF=7, CASE=0, diagnostics=[]
- Codeunit 23 / Code: IF=18, CASE=0, diagnostics=[]
- Codeunit 23 / CheckLines: IF=4, CASE=0, diagnostics=[]
- Codeunit 23 / PostLines: IF=7, CASE=0, diagnostics=[]
- Codeunit 23 / HandleRecurringLine: IF=2, CASE=0, diagnostics=[]
- Codeunit 23 / HandleNonRecurringLine: IF=5, CASE=0, diagnostics=[]
- Codeunit 23 / ConstructPostingNumber: IF=4, CASE=0, diagnostics=[]
- Codeunit 23 / CheckRecurringLine: IF=1, CASE=0, diagnostics=[]
- Codeunit 23 / MakeRecurringTexts: IF=1, CASE=0, diagnostics=[]
- Codeunit 23 / ItemJnlPostSumLine: IF=15, CASE=0, diagnostics=[]
- Codeunit 23 / CheckRemainingQty: IF=1, CASE=0, diagnostics=[]
- Codeunit 23 / PostWhseJnlLine: IF=8, CASE=0, diagnostics=[]
- Codeunit 23 / CheckWMSBin: IF=5, CASE=1, diagnostics=[]
- Codeunit 23 / GetLocation: IF=2, CASE=0, diagnostics=[]
- Codeunit 23 / CheckItemAvailability: IF=5, CASE=0, diagnostics=[]
- Codeunit 23 / SelfReservedQty: IF=2, CASE=0, diagnostics=[]

## Branch-associated source effects (static containment, not executed paths)
- codeunit/Codeunit7307.txt:85 [if_true @84] NOT WhseActivLine.FIND('-') => ERROR(Text003);
- codeunit/Codeunit7307.txt:125 [if_false @120] WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle" => WhseActivLine.VALIDATE("Qty. Outstanding",QtyDiff);
- codeunit/Codeunit7307.txt:128 [if_false @120] WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle" => WhseActivLine.VALIDATE("Qty. to Handle",QtyDiff);
- codeunit/Codeunit7307.txt:132 [if_true @131] HideDialog => WhseActivLine.VALIDATE("Qty. to Handle",0);
- codeunit/Codeunit7307.txt:133 [if_false @120] WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle" => WhseActivLine.VALIDATE(
- codeunit/Codeunit7307.txt:183 [if_true @182] NOT WhseActivLine.FIND('-') => DELETE(TRUE)
- codeunit/Codeunit7307.txt:222 [if_true @221] Location."Directed Put-away and Pick" => WhseJnlLine.Quantity := "Qty. to Handle";
- codeunit/Codeunit7307.txt:231 [if_false @221] Location."Directed Put-away and Pick" => WhseJnlLine.Quantity := "Qty. to Handle (Base)";
- codeunit/Codeunit7307.txt:275 [if_true @274] "Serial No." <> '' => TESTFIELD("Qty. per Unit of Measure",1);
- codeunit/Codeunit7307.txt:374 [if_true @370] WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement" => RegisteredInvtMovementLine.VALIDATE(Quantity,WhseActivLine."Qty. to Handle");
- codeunit/Codeunit7307.txt:381 [if_false @370] WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement" => RegisteredWhseActivLine.Quantity := WhseActivLine."Qty. to Handle";
- codeunit/Codeunit7307.txt:528 [if_true @525] ProdOrder."Completely Picked" => WhsePickRqst.MODIFYALL("Completely Picked",TRUE);
- codeunit/Codeunit7307.txt:539 [if_true @536] AssemblyHeader.CompletelyPicked => WhsePickRqst.MODIFYALL("Completely Picked",TRUE);
- codeunit/Codeunit7307.txt:608 [if_false @594] WhseInternalPickLine."Qty. (Base)" =
         WhseInternalPickLine."Qty. Picked (Base)" + QtyToHandl => WhseInternalPickLine.VALIDATE(
- codeunit/Codeunit7307.txt:610 [if_false @594] WhseInternalPickLine."Qty. (Base)" =
         WhseInternalPickLine."Qty. Picked (Base)" + QtyToHandl => WhseInternalPickLine.Status := WhseInternalPickLine.CalcStatusPickLine;
- codeunit/Codeunit7307.txt:633 [if_false @618] WhseInternalPutAwayLine."Qty. (Base)" =
         WhseInternalPutAwayLine."Qty. Put Away (Base)" + Qt => WhseInternalPutAwayLine.VALIDATE(
- codeunit/Codeunit7307.txt:635 [if_false @618] WhseInternalPutAwayLine."Qty. (Base)" =
         WhseInternalPutAwayLine."Qty. Put Away (Base)" + Qt => WhseInternalPutAwayLine.Status := WhseInternalPutAwayLine.CalcStatusPutAwayLine;
- codeunit/Codeunit7307.txt:865 [if_true @862] WhseSNRequired OR WhseLNRequired => TempWhseActivLine.TESTFIELD("Serial No.");
- codeunit/Codeunit7307.txt:869 [if_true @868] WhseLNRequired => TempWhseActivLine.TESTFIELD("Lot No.");
- codeunit/Codeunit7307.txt:906 [if_true @905] QtyAvailToInsertBase < 0 => ERROR(Text004);
- codeunit/Codeunit7307.txt:910 [if_true @909] CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase => ERROR(Text005,TempWhseActivLine.FIELDCAPTION("Serial No."),TempWhseActivLine."Serial No.");
- codeunit/Codeunit7307.txt:913 [if_true @912] CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase => ERROR(Text005,TempWhseActivLine.FIELDCAPTION("Lot No."),TempWhseActivLine."Lot No.");
- codeunit/Codeunit7307.txt:1590 [if_true @1589] SerialNoInfo.GET(ItemNo,VariantCode,SerialNo) => SerialNoInfo.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit7307.txt:1594 [if_true @1593] LotNoInfo.GET(ItemNo,VariantCode,LotNo) => LotNoInfo.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit7307.txt:1629 [if_true @1626] (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND
               (WhseActivL => WhseActivLine.TESTFIELD("Destination No.");
- codeunit/Codeunit7307.txt:1634 [if_true @1633] Location."Bin Mandatory" => WhseActivLine.TESTFIELD("Unit of Measure Code");
- codeunit/Codeunit7307.txt:1635 [if_true @1633] Location."Bin Mandatory" => WhseActivLine.TESTFIELD("Bin Code");
- codeunit/Codeunit7307.txt:1655 [if_true @1654] "Registering No." = '' => TESTFIELD("Registering No. Series");
- codeunit/Codeunit7307.txt:1658 [if_true @1654] "Registering No." = '' => COMMIT;
- codeunit/Codeunit7307.txt:1737 [if_true @1710] lRec_WhseActHeader.FINDFIRST => MODIFY(TRUE);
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
- codeunit/Codeunit7301.txt:100 [if_true @99] Location."Directed Put-away and Pick" => WhseEntry.Quantity := "Qty. (Absolute)" * Sign;
- codeunit/Codeunit7301.txt:104 [if_false @99] Location."Directed Put-away and Pick" => WhseEntry.Quantity := "Qty. (Absolute, Base)" * Sign;
- codeunit/Codeunit7301.txt:265 [if_true @264] WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.") => ERROR(Text001,"Serial No.");
- codeunit/Codeunit7301.txt:270 [if_true @267] ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt.") => TESTFIELD("Expiration Date");
- codeunit/Codeunit7301.txt:273 [if_true @272] (ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate) => TESTFIELD("Expiration Date",ExistingExpDate)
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
- codeunit/Codeunit5705.txt:591 [if_true @590] NOT DimMgt.CheckDimIDComb(TransferHeader."Dimension Set ID") => ERROR(
- codeunit/Codeunit5705.txt:596 [if_true @595] NOT DimMgt.CheckDimIDComb(TransferLine."Dimension Set ID") => ERROR(
- codeunit/Codeunit5705.txt:610 [if_true @609] NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferHeader."Dimension Set ID") => ERROR(
- codeunit/Codeunit5705.txt:616 [if_true @615] NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferLine."Dimension Set ID") => ERROR(
- codeunit/Codeunit5705.txt:672 [if_true @667] TransLine4."Qty. to Receive (Base)" <= BaseQtyToReceive => TransLine4.Quantity :=
- codeunit/Codeunit5705.txt:679 [if_false @667] TransLine4."Qty. to Receive (Base)" <= BaseQtyToReceive => TransLine4.Quantity := TransLine4.Quantity - QtyToReceive;
- codeunit/Codeunit5705.txt:705 [if_true @704] BaseQtyToReceive <> 0 => ERROR(Text008);
- codeunit/Codeunit5705.txt:756 [if_true @755] ShowError => ERROR(
- codeunit/Codeunit5705.txt:968 [if_true @929] ItemLedgerEntry.FINDSET => tReservEntry.Quantity := -ItemLedgerEntry.Quantity; //T21.02
- codeunit/Codeunit5705.txt:1125 [if_true @1124] STRLEN(StartNo) + STRLEN(ZeroNo) + STRLEN(NewNo) + STRLEN(EndNo)  > 20 => ERROR(
- codeunit/Codeunit5705.txt:1299 [if_true @1267] tRE.FIND('-') => tReservEntry.Quantity := -ItemJnlLine.Quantity; {}
- codeunit/Codeunit7313.txt:345 [if_true @344] "Serial No." <> '' => WhseActivLine.TESTFIELD("Qty. per Unit of Measure",1);
- codeunit/Codeunit7313.txt:782 [if_true @781] Location."Directed Put-away and Pick" => Quantity := "Qty. Cross-Docked (Base)" / PutAwayItemUOM."Qty. per Unit of Measure"
- codeunit/Codeunit7313.txt:784 [if_false @781] Location."Directed Put-away and Pick" => Quantity := "Qty. Cross-Docked";
- codeunit/Codeunit7313.txt:805 [if_true @804] Location."Directed Put-away and Pick" => Quantity := ("Qty. (Base)" - "Qty. Cross-Docked (Base)") / PutAwayItemUOM."Qty. per Unit of Measure"
- codeunit/Codeunit7313.txt:807 [if_false @804] Location."Directed Put-away and Pick" => Quantity := Quantity - "Qty. Cross-Docked";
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
- codeunit/Codeunit241.txt:55 [if_true @54] NOT gVar_SkipConfirm => IF NOT CONFIRM(Text001,FALSE) THEN
- codeunit/Codeunit23.txt:100 [if_true @98] NOT FIND('=><') => COMMIT;
- codeunit/Codeunit23.txt:300 [if_true @299] ItemJnlLine2."Posting Date" <> 0D => ItemJnlLine2.VALIDATE("Posting Date",CALCDATE(ItemJnlLine2."Recurring Frequency",ItemJnlLine2."Posting Date"));
- codeunit/Codeunit23.txt:304 [if_true @301] (ItemJnlLine2."Recurring Method" = ItemJnlLine2."Recurring Method"::Variable) AND
           (ItemJn => ItemJnlLine2.Quantity := 0;
- codeunit/Codeunit23.txt:364 [if_true @363] NoOfPostingNoSeries > ARRAYLEN(NoSeriesMgt2) => ERROR(
- codeunit/Codeunit23.txt:389 [if_true @388] "Recurring Method" = "Recurring Method"::Variable => TESTFIELD(Quantity);
- codeunit/Codeunit23.txt:474 [if_true @473] "Remaining Quantity" <> Quantity => ItemJnlLine4.Quantity :=
- codeunit/Codeunit23.txt:477 [if_false @473] "Remaining Quantity" <> Quantity => ItemJnlLine4.Quantity := Quantity;
- codeunit/Codeunit23.txt:518 [if_true @517] RemQuantity > 0 => ERROR(Text008 + Text009,ItemJnlLine4."Item No.");
- codeunit/Codeunit23.txt:529 [if_true @528] IsLastEntry OR (RemQuantity < 0) => ERROR(Text008 + Text009,ItemJnlLine4."Item No.");
- codeunit/Codeunit23.txt:551 [if_true @550] IsLastEntry => ERROR(Text008 + Text009,ItemJnlLine4."Item No.");
- codeunit/Codeunit23.txt:609 [if_true @608] RemainingQty <> ItemJnlLine.Quantity => ERROR(Text008 + Text009,ItemJnlLine."Item No.");
- codeunit/Codeunit23.txt:736 [if_true @732] NOT CONFIRM(
                   Text010,FALSE,TempSKU.FIELDCAPTION("Item No."),TempSKU."Item No.",Te => ERROR('');

## Procedure-local source order (not runtime execution order)
### Codeunit 7307 / Code
Source: codeunit/Codeunit7307.txt
- L84 [conditional_branch] IF NOT WhseActivLine.FIND('-') THEN
- L85 [validation] ERROR(Text003);
- L102 [conditional_branch] IF WhseActivLine.FIND('-') THEN BEGIN
- L108 [conditional_branch] IF Location."Bin Mandatory" THEN
- L116 [conditional_branch] IF WhseActivLine.FIND('-') THEN
- L118 [conditional_branch] IF Type <> Type::Movement THEN
- L120 [conditional_branch] IF WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle" THEN
- L122 [conditional_branch] ELSE BEGIN
- L125 [record_update] WhseActivLine.VALIDATE("Qty. Outstanding",QtyDiff);
- L126 [conditional_branch] IF WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff THEN // round off error- qty same, not base qty
- L128 [record_update] WhseActivLine.VALIDATE("Qty. to Handle",QtyDiff);
- L129 [conditional_branch] IF WhseActivLine."Qty. to Handle (Base)" > QtyBaseDiff THEN // round off error- qty same, not base qty
- L131 [conditional_branch] IF HideDialog THEN
- L132 [record_update] WhseActivLine.VALIDATE("Qty. to Handle",0);
- L133 [record_update] WhseActivLine.VALIDATE(
- L149 [conditional_branch] IF OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take THEN
- L155 [conditional_branch] IF Location."Bin Mandatory" THEN BEGIN
- L163 [conditional_branch] IF WhseActivLine.FIND('-') THEN
- L175 [conditional_branch] IF LineCount = 1 THEN
- L182 [conditional_branch] IF NOT WhseActivLine.FIND('-') THEN
- L183 [record_delete] DELETE(TRUE)
- L184 [conditional_branch] ELSE BEGIN
- L188 [conditional_branch] IF NOT HideDialog THEN
- L191 [conditional_branch] IF NOT HideDialog THEN
- L193 [transaction_boundary] COMMIT;

### Codeunit 7307 / RegisterWhseJnlLine
Source: codeunit/Codeunit7307.txt
- L211 [conditional_branch] IF "Action Type" = "Action Type"::Take THEN BEGIN
- L214 [conditional_branch] END ELSE BEGIN
- L221 [conditional_branch] IF Location."Directed Put-away and Pick" THEN BEGIN
- L222 [state_transition] WhseJnlLine.Quantity := "Qty. to Handle";
- L230 [conditional_branch] END ELSE BEGIN
- L231 [state_transition] WhseJnlLine.Quantity := "Qty. to Handle (Base)";
- L246 [conditional_branch] CASE "Activity Type" OF
- L274 [conditional_branch] IF "Serial No." <> '' THEN
- L275 [validation] TESTFIELD("Qty. per Unit of Measure",1);

### Codeunit 7307 / CreateRegActivHeader
Source: codeunit/Codeunit7307.txt
- L298 [conditional_branch] IF isFromHH THEN
- L301 [conditional_branch] IF WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement" THEN BEGIN
- L311 [conditional_branch] END ELSE BEGIN
- L338 [conditional_branch] IF RegisteredWhseActivHeader.Finished THEN BEGIN
- L357 [conditional_branch] IF WhseCommentLine.FIND('-') THEN

### Codeunit 7307 / CreateRegActivLine
Source: codeunit/Codeunit7307.txt
- L370 [conditional_branch] IF WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement" THEN BEGIN
- L374 [record_update] RegisteredInvtMovementLine.VALIDATE(Quantity,WhseActivLine."Qty. to Handle");
- L376 [conditional_branch] END ELSE BEGIN
- L381 [state_transition] RegisteredWhseActivLine.Quantity := WhseActivLine."Qty. to Handle";

### Codeunit 7307 / UpdateWhseSourceDocLine
Source: codeunit/Codeunit7307.txt
- L392 [conditional_branch] IF "Original Breakbulk" THEN
- L394 [conditional_branch] IF ("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order" THEN
- L396 [conditional_branch] ELSE
- L398 [conditional_branch] CASE WhseDocType2 OF
- L400 [conditional_branch] IF ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0) THEN BEGIN
- L407 [conditional_branch] IF ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0) THEN BEGIN
- L414 [conditional_branch] IF ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0) THEN BEGIN
- L421 [conditional_branch] IF ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0) THEN BEGIN
- L428 [conditional_branch] IF "Action Type" <> "Action Type"::Place THEN BEGIN
- L435 [conditional_branch] IF "Action Type" <> "Action Type"::Take THEN BEGIN
- L444 [conditional_branch] IF WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement" THEN

### Codeunit 7307 / UpdateWhseDocHeader
Source: codeunit/Codeunit7307.txt
- L454 [conditional_branch] CASE "Whse. Document Type" OF
- L456 [conditional_branch] IF "Action Type" <> "Action Type"::Take THEN BEGIN
- L458 [record_update] WhseShptHeader.VALIDATE(
- L463 [conditional_branch] IF "Action Type" <> "Action Type"::Place THEN BEGIN
- L467 [conditional_branch] IF PostedWhseRcptLine.FINDFIRST THEN BEGIN
- L482 [conditional_branch] IF "Action Type" <> "Action Type"::Take THEN BEGIN
- L486 [conditional_branch] IF WhseInternalPickLine.FINDFIRST THEN BEGIN
- L496 [conditional_branch] END ELSE BEGIN
- L502 [conditional_branch] IF "Action Type" <> "Action Type"::Take THEN BEGIN
- L506 [conditional_branch] IF WhseInternalPutAwayLine.FINDFIRST THEN BEGIN
- L516 [conditional_branch] END ELSE BEGIN
- L522 [conditional_branch] IF "Action Type" <> "Action Type"::Take THEN BEGIN
- L525 [conditional_branch] IF ProdOrder."Completely Picked" THEN BEGIN
- L528 [record_update] WhsePickRqst.MODIFYALL("Completely Picked",TRUE);
- L534 [conditional_branch] IF "Action Type" <> "Action Type"::Take THEN BEGIN
- L536 [conditional_branch] IF AssemblyHeader.CompletelyPicked THEN BEGIN
- L539 [record_update] WhsePickRqst.MODIFYALL("Completely Picked",TRUE);

### Codeunit 7307 / UpdateWhseShptLine
Source: codeunit/Codeunit7307.txt
- L552 [conditional_branch] IF QtyPerUOM = WhseShptLine."Qty. per Unit of Measure" THEN
- L554 [conditional_branch] ELSE
- L562 [conditional_branch] IF WhseShptLine."Completely Picked" AND (WhseShptLine."Qty. Picked" <> WhseShptLine.Quantity) THEN
- L565 [record_update] WhseShptLine.VALIDATE("Qty. to Ship",WhseShptLine."Qty. Picked" - WhseShptLine."Qty. Shipped");
- L567 [state_transition] WhseShptLine.Status := WhseShptLine.CalcStatusShptLine;

### Codeunit 7307 / UpdatePostedWhseRcptLine
Source: codeunit/Codeunit7307.txt
- L579 [conditional_branch] IF QtyPerUOM = PostedWhseRcptLine."Qty. per Unit of Measure" THEN
- L582 [conditional_branch] ELSE
- L587 [state_transition] PostedWhseRcptLine.Status := PostedWhseRcptLine.GetLineStatus;

### Codeunit 7307 / UpdateWhseIntPickLine
Source: codeunit/Codeunit7307.txt
- L598 [conditional_branch] ELSE BEGIN
- L601 [conditional_branch] IF QtyPerUOM = WhseInternalPickLine."Qty. per Unit of Measure" THEN
- L604 [conditional_branch] ELSE
- L608 [record_update] WhseInternalPickLine.VALIDATE(
- L610 [state_transition] WhseInternalPickLine.Status := WhseInternalPickLine.CalcStatusPickLine;

### Codeunit 7307 / UpdateWhseIntPutAwayLine
Source: codeunit/Codeunit7307.txt
- L622 [conditional_branch] ELSE BEGIN
- L625 [conditional_branch] IF QtyPerUOM = WhseInternalPutAwayLine."Qty. per Unit of Measure" THEN
- L628 [conditional_branch] ELSE
- L633 [record_update] WhseInternalPutAwayLine.VALIDATE(
- L635 [state_transition] WhseInternalPutAwayLine.Status := WhseInternalPutAwayLine.CalcStatusPutAwayLine;

### Codeunit 7307 / UpdateProdCompLine
Source: codeunit/Codeunit7307.txt
- L645 [conditional_branch] IF QtyPerUOM = ProdCompLine."Qty. per Unit of Measure" THEN
- L647 [conditional_branch] ELSE

### Codeunit 7307 / UpdateAssemblyLine
Source: codeunit/Codeunit7307.txt
- L660 [conditional_branch] IF QtyPerUOM = AssemblyLine."Qty. per Unit of Measure" THEN
- L662 [conditional_branch] ELSE

### Codeunit 7307 / LocationGet
Source: codeunit/Codeunit7307.txt
- L670 [conditional_branch] IF LocationCode = '' THEN
- L672 [conditional_branch] ELSE
- L673 [conditional_branch] IF Location.Code <> LocationCode THEN

### Codeunit 7307 / GetItemUnitOfMeasure2
Source: codeunit/Codeunit7307.txt
- L682 [conditional_branch] IF NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode) THEN

### Codeunit 7307 / UpdateTempBinContentBuffer
Source: codeunit/Codeunit7307.txt
- L693 [conditional_branch] IF Location."Directed Put-away and Pick" THEN
- L695 [conditional_branch] ELSE
- L711 [conditional_branch] IF "Action Type" = "Action Type"::Take THEN

### Codeunit 7307 / CheckBin
Source: codeunit/Codeunit7307.txt
- L730 [conditional_branch] IF FIND('-') THEN

### Codeunit 7307 / CheckBinContent
Source: codeunit/Codeunit7307.txt
- L758 [conditional_branch] IF FIND('-') THEN
- L760 [conditional_branch] IF "Qty. to Handle (Base)" < 0 THEN BEGIN
- L765 [conditional_branch] IF WhseLNRequired THEN
- L767 [conditional_branch] IF WhseSNRequired THEN
- L773 [conditional_branch] IF BreakBulkQtyBaseToPlace > 0 THEN
- L775 [conditional_branch] ELSE
- L777 [conditional_branch] IF AbsQtyToHandleBase <> ABS("Qty. to Handle (Base)") THEN BEGIN
- L781 [conditional_branch] END ELSE BEGIN

### Codeunit 7307 / CalcBreakBulkQtyToPlace
Source: codeunit/Codeunit7307.txt
- L808 [conditional_branch] IF BreakBulkWhseActivLine.FIND('-') THEN

### Codeunit 7307 / DeleteBinContent
Source: codeunit/Codeunit7307.txt
- L824 [conditional_branch] IF NOT FromBinContent.Fixed THEN BEGIN

### Codeunit 7307 / CheckWhseItemTrkgLine
Source: codeunit/Codeunit7307.txt
- L850 [conditional_branch] IF WhseActivLine.FIND('-') THEN
- L853 [conditional_branch] IF NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place) THEN
- L858 [conditional_branch] IF TempWhseActivLine.FIND('-') THEN
- L862 [conditional_branch] IF WhseSNRequired OR WhseLNRequired THEN
- L864 [conditional_branch] IF WhseSNRequired THEN BEGIN
- L865 [validation] TempWhseActivLine.TESTFIELD("Serial No.");
- L866 [validation] TempWhseActivLine.TESTFIELD("Qty. (Base)",1);
- L868 [conditional_branch] IF WhseLNRequired THEN
- L869 [validation] TempWhseActivLine.TESTFIELD("Lot No.");
- L871 [conditional_branch] ELSE BEGIN
- L882 [conditional_branch] IF TempWhseActivLine.FIND('-') THEN
- L903 [conditional_branch] IF QtyToRegisterBase > QtyAvailToRegisterBase THEN
- L905 [conditional_branch] IF QtyAvailToInsertBase < 0 THEN
- L906 [validation] ERROR(Text004);
- L908 [conditional_branch] IF TempWhseActivLine."Serial No." <> '' THEN
- L909 [conditional_branch] IF CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase THEN
- L910 [validation] ERROR(Text005,TempWhseActivLine.FIELDCAPTION("Serial No."),TempWhseActivLine."Serial No.");
- L911 [conditional_branch] IF TempWhseActivLine."Lot No." <> '' THEN
- L912 [conditional_branch] IF CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase THEN
- L913 [validation] ERROR(Text005,TempWhseActivLine.FIELDCAPTION("Lot No."),TempWhseActivLine."Lot No.");

### Codeunit 7307 / RegisterWhseItemTrkgLine
Source: codeunit/Codeunit7307.txt
- L942 [conditional_branch] IF NOT (WhseSNRequired OR WhseLNRequired) THEN
- L949 [conditional_branch] IF QtyToRegisterBase > 0 THEN BEGIN
- L966 [conditional_branch] ELSE
- L968 [conditional_branch] CASE WhseDocType2 OF
- L988 [conditional_branch] IF WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement" THEN
- L989 [conditional_branch] CASE WhseActivLine2."Source Type" OF
- L1011 [conditional_branch] IF WhseActivLine."Source Type" = DATABASE::"Prod. Order Component" THEN BEGIN
- L1014 [conditional_branch] END ELSE BEGIN

### Codeunit 7307 / InitTempTrackingSpecification
Source: codeunit/Codeunit7307.txt
- L1046 [conditional_branch] IF FINDSET THEN
- L1048 [conditional_branch] IF "Quantity (Base)" > "Qty. Registered (Base)" THEN BEGIN
- L1049 [conditional_branch] IF QtyToRegisterBase > ("Quantity (Base)" - "Qty. Registered (Base)") THEN BEGIN
- L1053 [conditional_branch] END ELSE BEGIN
- L1058 [conditional_branch] IF NOT UpdateTempTracking(WhseActivLine2,QtyToHandleBase,TempTrackingSpecification) THEN BEGIN
- L1062 [conditional_branch] IF TempTrackingSpecification.FINDFIRST THEN BEGIN

### Codeunit 7307 / CalcQtyAvailToRegisterBase
Source: codeunit/Codeunit7307.txt
- L1084 [conditional_branch] IF WhseItemTrkgLine.FIND('-') THEN

### Codeunit 7307 / SourceLineQtyBase
Source: codeunit/Codeunit7307.txt
- L1109 [conditional_branch] ELSE
- L1111 [conditional_branch] CASE WhseDocType2 OF
- L1152 [conditional_branch] IF WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement" THEN
- L1153 [conditional_branch] CASE WhseActivLine."Source Document" OF
- L1174 [conditional_branch] IF WhseActivLine2.FIND('-') THEN

### Codeunit 7307 / InsertRegWhseItemTrkgLine
Source: codeunit/Codeunit7307.txt
- L1198 [conditional_branch] IF WhseItemTrkgLine2.FINDLAST THEN

### Codeunit 7307 / SetPointer
Source: codeunit/Codeunit7307.txt
- L1233 [conditional_branch] ELSE
- L1235 [conditional_branch] CASE WhseDocType2 OF
- L1292 [conditional_branch] IF WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement" THEN BEGIN
- L1298 [conditional_branch] IF WhseActivLine."Source Type" = DATABASE::"Prod. Order Component" THEN BEGIN

### Codeunit 7307 / CalcTotalAvailQtyToPick
Source: codeunit/Codeunit7307.txt
- L1350 [conditional_branch] IF "Lot No." <> '' THEN BEGIN
- L1351 [conditional_branch] IF LNRequired THEN
- L1353 [conditional_branch] ELSE
- L1355 [conditional_branch] END ELSE
- L1357 [conditional_branch] IF "Serial No." <> '' THEN BEGIN
- L1358 [conditional_branch] IF SNRequired THEN
- L1360 [conditional_branch] ELSE
- L1362 [conditional_branch] END ELSE
- L1373 [conditional_branch] IF "Lot No." <> '' THEN
- L1374 [conditional_branch] IF LNRequired THEN
- L1376 [conditional_branch] ELSE
- L1378 [conditional_branch] IF "Serial No." <> '' THEN
- L1379 [conditional_branch] IF SNRequired THEN
- L1381 [conditional_branch] ELSE
- L1400 [conditional_branch] IF SubTotalBase < 0 THEN BEGIN
- L1408 [conditional_branch] IF ABS(SubTotalBase) < QtyReservedOnPickShipBase + LineReservedQtyBase THEN
- L1416 [conditional_branch] END ELSE
- L1418 [conditional_branch] END ELSE BEGIN
- L1426 [conditional_branch] IF SNRequired THEN
- L1428 [conditional_branch] ELSE
- L1431 [conditional_branch] IF LNRequired THEN
- L1433 [conditional_branch] ELSE

### Codeunit 7307 / CalcQtyPickedNotShipped
Source: codeunit/Codeunit7307.txt
- L1470 [conditional_branch] IF SNRequired THEN
- L1472 [conditional_branch] ELSE
- L1475 [conditional_branch] IF LNRequired THEN
- L1477 [conditional_branch] ELSE
- L1480 [conditional_branch] IF ReservEntry.FIND('-') THEN
- L1492 [conditional_branch] IF SNRequired OR LNRequired THEN BEGIN
- L1499 [conditional_branch] IF RegWhseActivLine.FINDSET THEN
- L1504 [conditional_branch] END ELSE

### Codeunit 7307 / GetItem
Source: codeunit/Codeunit7307.txt
- L1513 [conditional_branch] IF ItemNo <> Item."No." THEN

### Codeunit 7307 / EnsureAuthorizationOfSourceDoc
Source: codeunit/Codeunit7307.txt
- L1527 [conditional_branch] IF FINDSET THEN
- L1529 [conditional_branch] IF SalesHeader.GET(SalesHeader."Document Type"::Order,"Source No.") THEN
- L1530 [conditional_branch] IF DOPaymentMgt.IsValidPaymentMethod(SalesHeader."Payment Method Code") AND DOPaymentMgt.IsAuthorizationRequired THEN

### Codeunit 7307 / UpdateTempTracking
Source: codeunit/Codeunit7307.txt
- L1547 [conditional_branch] IF WhseActivLine."Source Type" = DATABASE::"Prod. Order Component" THEN BEGIN
- L1550 [conditional_branch] END ELSE BEGIN
- L1558 [conditional_branch] IF TempTrackingSpecification.ISEMPTY THEN BEGIN

### Codeunit 7307 / CheckItemTrackingInfoBlocked
Source: codeunit/Codeunit7307.txt
- L1585 [conditional_branch] IF (SerialNo = '') AND (LotNo = '') THEN
- L1588 [conditional_branch] IF SerialNo <> '' THEN
- L1589 [conditional_branch] IF SerialNoInfo.GET(ItemNo,VariantCode,SerialNo) THEN
- L1590 [validation] SerialNoInfo.TESTFIELD(Blocked,FALSE);
- L1592 [conditional_branch] IF LotNo <> '' THEN
- L1593 [conditional_branch] IF LotNoInfo.GET(ItemNo,VariantCode,LotNo) THEN
- L1594 [validation] LotNoInfo.TESTFIELD(Blocked,FALSE);

### Codeunit 7307 / UpdateWindow
Source: codeunit/Codeunit7307.txt
- L1599 [conditional_branch] IF NOT HideDialog THEN
- L1600 [conditional_branch] CASE ControlNo OF

### Codeunit 7307 / CheckLines
Source: codeunit/Codeunit7307.txt
- L1620 [conditional_branch] IF WhseActivLine.FIND('-') THEN
- L1625 [validation] WhseActivLine.TESTFIELD("Item No.");
- L1629 [validation] WhseActivLine.TESTFIELD("Destination No.");
- L1633 [conditional_branch] IF Location."Bin Mandatory" THEN BEGIN
- L1634 [validation] WhseActivLine.TESTFIELD("Unit of Measure Code");
- L1635 [validation] WhseActivLine.TESTFIELD("Bin Code");
- L1649 [conditional_branch] IF Location."Bin Mandatory" THEN BEGIN
- L1654 [conditional_branch] IF "Registering No." = '' THEN BEGIN
- L1655 [validation] TESTFIELD("Registering No. Series");
- L1658 [transaction_boundary] COMMIT;

### Codeunit 7307 / UpdateSourceDocForInvtMovement
Source: codeunit/Codeunit7307.txt
- L1671 [conditional_branch] CASE "Source Document" OF
- L1686 [conditional_branch] ELSE

### Codeunit 7307 / GetNextTempEntryNo
Source: codeunit/Codeunit7307.txt
- L1693 [conditional_branch] IF TempTrackingSpecification.FINDLAST THEN

### Codeunit 7307 / PickFinished
Source: codeunit/Codeunit7307.txt
- L1710 [conditional_branch] IF lRec_WhseActHeader.FINDFIRST THEN BEGIN
- L1716 [conditional_branch] IF par_fromHH THEN
- L1737 [record_update] MODIFY(TRUE);
- L1744 [conditional_branch] IF lRec_WhseActLine.FIND('-') THEN REPEAT
- L1750 [conditional_branch] IF lRec_WhseShipmHeader.FIND('-') THEN BEGIN
- L1753 [conditional_branch] IF par_fromHH THEN
- L1755 [conditional_branch] ELSE

### Codeunit 7307 / PickFinishedFromRegisteredPick
Source: codeunit/Codeunit7307.txt
- L1769 [conditional_branch] IF NOT par_RegisteredPick.Finished THEN BEGIN //T19.02
- L1774 [conditional_branch] IF par_RegisteredPick."Assigned User ID" = '' THEN BEGIN
- L1789 [conditional_branch] IF lRec_RegWhseActLine.FIND('-') THEN REPEAT
- L1795 [conditional_branch] IF lRec_WhseShipmHeader.FIND('-') THEN BEGIN

### Codeunit 7307 / UndoPickFinished
Source: codeunit/Codeunit7307.txt
- L1827 [conditional_branch] IF lRec_RegWhseActLine.FIND('-') THEN REPEAT
- L1833 [conditional_branch] IF lRec_WhseShipmHeader.FIND('-') THEN BEGIN

### Codeunit 7307 / SetAssigned
Source: codeunit/Codeunit7307.txt
- L1849 [conditional_branch] IF par_FromHH THEN
- L1852 [conditional_branch] IF par_WhseActHeader."Assigned User ID" = '' THEN
- L1854 [conditional_branch] IF par_WhseActHeader."Assignment Date" = 0D THEN
- L1856 [conditional_branch] IF par_WhseActHeader."Assignment Time" = 0T THEN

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

### Codeunit 416 / Reopen
Source: codeunit/Codeunit416.txt
- L63 [conditional_branch] IF "Release Status" = "Release Status"::Open THEN
- L65 [record_update] VALIDATE("Release Status","Release Status"::Open);
- L71 [conditional_branch] IF ServLine.FINDSET THEN
- L80 [record_update] MODIFY(TRUE);
- L81 [conditional_branch] IF "Document Type" IN ["Document Type"::Order] THEN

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

### Codeunit 5705 / PostItemJnlLine
Source: codeunit/Codeunit5705.txt
- L468 [conditional_branch] IF Rec_Loc.GET(TransRcptHeader2."Transfer-to Code") AND Rec_Loc.Ownership THEN
- L469 [conditional_branch] IF (TransRcptLine2.Owner <> '') THEN
- L471 [conditional_branch] ELSE
- L496 [state_transition] ItemJnlLine.Quantity := TransRcptLine2.Quantity;
- L516 [conditional_branch] IF TransHeader."In-Transit Code" <> '' THEN BEGIN
- L517 [conditional_branch] IF NewLocation.Code <> TransHeader."In-Transit Code" THEN
- L537 [conditional_branch] IF (TransRcptHeader2."Transfer Type" = TransRcptHeader2."Transfer Type"::Loan) THEN BEGIN
- L548 [conditional_branch] IF ItemLedgerEntry.FIND('-')THEN

### Codeunit 5705 / CopyCommentLines
Source: codeunit/Codeunit5705.txt
- L565 [conditional_branch] IF InvtCommentLine.FIND('-') THEN

### Codeunit 5705 / CheckDim
Source: codeunit/Codeunit5705.txt
- L581 [conditional_branch] IF TransLine.FINDFIRST THEN BEGIN

### Codeunit 5705 / CheckDimComb
Source: codeunit/Codeunit5705.txt
- L589 [conditional_branch] IF TransferLine."Line No." = 0 THEN
- L590 [conditional_branch] IF NOT DimMgt.CheckDimIDComb(TransferHeader."Dimension Set ID") THEN
- L591 [validation] ERROR(
- L594 [conditional_branch] IF TransferLine."Line No." <> 0 THEN
- L595 [conditional_branch] IF NOT DimMgt.CheckDimIDComb(TransferLine."Dimension Set ID") THEN
- L596 [validation] ERROR(

### Codeunit 5705 / CheckDimValuePosting
Source: codeunit/Codeunit5705.txt
- L608 [conditional_branch] IF TransferLine."Line No." = 0 THEN
- L609 [conditional_branch] IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferHeader."Dimension Set ID") THEN
- L610 [validation] ERROR(
- L614 [conditional_branch] IF TransferLine."Line No." <> 0 THEN
- L615 [conditional_branch] IF NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,TransferLine."Dimension Set ID") THEN
- L616 [validation] ERROR(

### Codeunit 5705 / WriteDownDerivedLines
Source: codeunit/Codeunit5705.txt
- L638 [conditional_branch] IF TransLine4.FIND('-') THEN BEGIN
- L657 [conditional_branch] IF TrackingSpecificationExists THEN BEGIN
- L659 [conditional_branch] IF TempDerivedSpecification.FINDFIRST THEN BEGIN
- L662 [conditional_branch] END ELSE BEGIN
- L667 [conditional_branch] IF TransLine4."Qty. to Receive (Base)" <= BaseQtyToReceive THEN BEGIN
- L672 [state_transition] TransLine4.Quantity :=
- L676 [conditional_branch] END ELSE BEGIN
- L679 [state_transition] TransLine4.Quantity := TransLine4.Quantity - QtyToReceive;
- L684 [conditional_branch] IF TransLine4."Quantity (Base)" = 0 THEN
- L686 [conditional_branch] ELSE BEGIN
- L704 [conditional_branch] IF BaseQtyToReceive <> 0 THEN
- L705 [validation] ERROR(Text008);

### Codeunit 5705 / InsertRcptEntryRelation
Source: codeunit/Codeunit5705.txt
- L716 [conditional_branch] IF ItemJnlPostLine.CollectItemEntryRelation(TempItemEntryRelation) THEN BEGIN
- L717 [conditional_branch] IF TempItemEntryRelation.FIND('-') THEN BEGIN
- L727 [conditional_branch] END ELSE

### Codeunit 5705 / CheckWarehouse
Source: codeunit/Codeunit5705.txt
- L738 [conditional_branch] IF TransLine2.FIND('-') THEN
- L741 [conditional_branch] IF Location."Require Receive" OR Location."Require Put-away" THEN BEGIN
- L742 [conditional_branch] IF Location."Bin Mandatory" THEN
- L744 [conditional_branch] ELSE
- L755 [conditional_branch] IF ShowError THEN
- L756 [validation] ERROR(

### Codeunit 5705 / SaveTempWhseSplitSpec
Source: codeunit/Codeunit5705.txt
- L771 [conditional_branch] IF ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification) THEN
- L772 [conditional_branch] IF TempHandlingSpecification.FIND('-') THEN

### Codeunit 5705 / GetLocation
Source: codeunit/Codeunit5705.txt
- L786 [conditional_branch] IF LocationCode = '' THEN
- L788 [conditional_branch] ELSE
- L789 [conditional_branch] IF Location.Code <> LocationCode THEN

### Codeunit 5705 / PostWhseJnlLine
Source: codeunit/Codeunit5705.txt
- L802 [state_transition] Quantity := OriginalQuantity;
- L805 [conditional_branch] IF Location."Bin Mandatory" THEN
- L806 [conditional_branch] IF WMSMgmt.CreateWhseJnlLine(ItemJnlLine,1,WhseJnlLine,TRUE) THEN BEGIN
- L809 [conditional_branch] IF TempWhseJnlLine2.FIND('-') THEN

### Codeunit 5705 / PostItemJnlLineNegative
Source: codeunit/Codeunit5705.txt
- L857 [conditional_branch] IF lRec_ItemJnl."P2B Document No." <> '' THEN BEGIN
- L859 [conditional_branch] IF (lRec_Loc."Use in P2B") OR (lRec_Loc."Use as Loan") THEN
- L870 [state_transition] lRec_ItemJnl.Quantity := TransRcptLine2.Quantity;
- L891 [record_update] lRec_ItemJnl.VALIDATE("Unit Amount",AverageCostLCY);
- L892 [record_update] lRec_ItemJnl.VALIDATE("Unit Cost",AverageCostLCY);
- L895 [conditional_branch] IF TransHeader."In-Transit Code" <> '' THEN BEGIN
- L896 [conditional_branch] IF NewLocation.Code <> TransHeader."In-Transit Code" THEN
- L915 [conditional_branch] IF TransLine3."Quantity Shipped" > 0 THEN
- L917 [conditional_branch] ELSE
- L919 [conditional_branch] IF tRE.FIND('-') THEN
- L929 [conditional_branch] IF ItemLedgerEntry.FINDSET THEN BEGIN
- L934 [conditional_branch] IF tReservEntry.FIND('+') THEN
- L936 [conditional_branch] ELSE
- L968 [state_transition] tReservEntry.Quantity := -ItemLedgerEntry.Quantity; //T21.02

### Codeunit 5705 / GetNewLineNo
Source: codeunit/Codeunit5705.txt
- L1019 [conditional_branch] IF ItemJrnlLine.FINDLAST THEN

### Codeunit 5705 / GetDocNo
Source: codeunit/Codeunit5705.txt
- L1038 [conditional_branch] IF ItemJnlBatch.FIND('-') THEN
- L1040 [conditional_branch] IF ItemJnlBatch."No. Series" <> '' THEN
- L1047 [conditional_branch] IF ItemJnlLine.FIND('+') THEN
- L1049 [conditional_branch] IF ItemJnlLine."Order No." <> TransRcptHeader."Transfer Order No." THEN
- L1051 [conditional_branch] IF NoSeriesLine."Increment-by No." <= 1 THEN
- L1053 [conditional_branch] ELSE
- L1056 [conditional_branch] ELSE
- L1059 [conditional_branch] ELSE

### Codeunit 5705 / GetIntegerPos
Source: codeunit/Codeunit5705.txt
- L1090 [conditional_branch] IF No <> '' THEN BEGIN
- L1094 [conditional_branch] IF IsDigit THEN BEGIN
- L1095 [conditional_branch] IF EndPos = 0 THEN

### Codeunit 5705 / ReplaceNoText
Source: codeunit/Codeunit5705.txt
- L1114 [conditional_branch] IF StartPos > 1 THEN
- L1116 [conditional_branch] IF EndPos < STRLEN(DocNo) THEN
- L1120 [conditional_branch] IF FixedLength > OldLength THEN
- L1122 [conditional_branch] IF OldLength > NewLength THEN
- L1124 [conditional_branch] IF STRLEN(StartNo) + STRLEN(ZeroNo) + STRLEN(NewNo) + STRLEN(EndNo)  > 20 THEN
- L1125 [validation] ERROR(

### Codeunit 5705 / GenerateItemJnl
Source: codeunit/Codeunit5705.txt
- L1144 [conditional_branch] IF lRec_Location.Ownership THEN
- L1149 [conditional_branch] IF lRec_Location."Auto Post Item Journal" THEN
- L1152 [conditional_branch] IF (lVar_Condition1) AND (lVar_Condition2) THEN
- L1154 [conditional_branch] ELSE

### Codeunit 5705 / InsertItemJnlLine
Source: codeunit/Codeunit5705.txt
- L1172 [record_update] ItemJnlLine.VALIDATE("Journal Template Name",TransRcptHeader2."Journal Template Name");
- L1173 [record_update] ItemJnlLine.VALIDATE("Journal Batch Name",TransRcptHeader2."Journal Batch Name");
- L1174 [record_update] ItemJnlLine.VALIDATE("Gen. Bus. Posting Group",TransRcptHeader2."Gen. Bus. Posting Group");
- L1175 [record_update] ItemJnlLine.VALIDATE("Posting Date",TransRcptHeader2."Posting Date");
- L1193 [conditional_branch] IF ItemJnlLine."P2B Document No." <> '' THEN BEGIN
- L1195 [conditional_branch] IF (Rec_Loc."Use in P2B") OR (Rec_Loc."Use as Loan") THEN
- L1200 [record_update] ItemJnlLine.VALIDATE("Item No.",TransRcptLine2."Item No.");
- L1201 [record_update] ItemJnlLine.VALIDATE("Salespers./Purch. Code",TransRcptHeader2."Salesperson Code");
- L1202 [record_update] ItemJnlLine.VALIDATE("Shortcut Dimension 1 Code",TransRcptLine2."Shortcut Dimension 1 Code");
- L1203 [record_update] ItemJnlLine.VALIDATE("Shortcut Dimension 2 Code",TransRcptLine2."Shortcut Dimension 2 Code");
- L1204 [record_update] ItemJnlLine.VALIDATE("Location Code",TransRcptHeader2."Transfer-to Code");
- L1205 [record_update] ItemJnlLine.VALIDATE(Quantity,TransRcptLine2."Quantity Received");
- L1211 [record_update] ItemJnlLine.VALIDATE("Unit Cost",AverageCostLCY);
- L1212 [record_update] ItemJnlLine.VALIDATE("Unit Amount",AverageCostLCY);     FDR tutup 17 jun 2014   }
- L1239 [conditional_branch] IF TransHeader."In-Transit Code" <> '' THEN BEGIN
- L1240 [conditional_branch] IF NewLocation.Code <> TransHeader."In-Transit Code" THEN
- L1263 [conditional_branch] IF TransLine3."Quantity Shipped" > 0 THEN
- L1265 [conditional_branch] ELSE
- L1267 [conditional_branch] IF tRE.FIND('-') THEN
- L1271 [conditional_branch] IF tReservEntry.FIND('+') THEN
- L1273 [conditional_branch] ELSE
- L1299 [state_transition] tReservEntry.Quantity := -ItemJnlLine.Quantity; {}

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

### Codeunit 241 / Code
Source: codeunit/Codeunit241.txt
- L50 [validation] ItemJnlTemplate.TESTFIELD("Force Posting Report",FALSE);
- L51 [conditional_branch] IF ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '') THEN
- L54 [conditional_branch] IF NOT gVar_SkipConfirm THEN //T21.01
- L55 [validation, conditional_branch] IF NOT CONFIRM(Text001,FALSE) THEN
- L62 [conditional_branch] IF "Line No." = 0 THEN
- L64 [conditional_branch] ELSE BEGIN
- L65 [conditional_branch] IF NOT gVar_SkipConfirm THEN BEGIN //T21.01
- L66 [conditional_branch] IF TempJnlBatchName = "Journal Batch Name" THEN
- L68 [conditional_branch] ELSE
- L75 [conditional_branch] IF NOT FIND('=><') OR (TempJnlBatchName <> "Journal Batch Name") THEN BEGIN

### Codeunit 23 / Code
Source: codeunit/Codeunit23.txt
- L86 [conditional_branch] IF STRLEN(INCSTR(ItemJnlBatch.Name)) > MAXSTRLEN(ItemJnlBatch.Name) THEN
- L93 [conditional_branch] IF ItemJnlTemplate.Recurring THEN BEGIN
- L98 [conditional_branch] IF NOT FIND('=><') THEN BEGIN
- L100 [transaction_boundary] COMMIT;
- L106 [conditional_branch] IF ItemJnlTemplate.Recurring THEN
- L112 [conditional_branch] ELSE
- L124 [conditional_branch] IF ItemLedgEntry.FINDLAST THEN;
- L125 [conditional_branch] IF WhseTransaction THEN BEGIN
- L127 [conditional_branch] IF WhseEntry.FINDLAST THEN;
- L131 [conditional_branch] IF ItemReg.FINDLAST THEN
- L133 [conditional_branch] ELSE
- L137 [conditional_branch] IF WhseReg.FINDLAST THEN
- L139 [conditional_branch] ELSE
- L151 [conditional_branch] IF NOT ItemReg.FINDLAST OR (ItemReg."No." <> ItemRegNo) THEN
- L153 [conditional_branch] IF NOT WhseReg.FINDLAST OR (WhseReg."No." <> WhseRegNo) THEN
- L159 [conditional_branch] IF "Line No." = 0 THEN
- L171 [conditional_branch] IF "Line No." <> 0 THEN BEGIN
- L172 [conditional_branch] IF ItemJnlTemplate.Recurring THEN BEGIN
- L174 [conditional_branch] END ELSE
- L176 [conditional_branch] IF ItemJnlBatch."No. Series" <> '' THEN
- L178 [conditional_branch] IF NoSeries.FINDSET THEN
- L185 [conditional_branch] IF PhysInvtCount THEN
- L189 [transaction_boundary] COMMIT;
- L197 [transaction_boundary] COMMIT;

### Codeunit 23 / CheckLines
Source: codeunit/Codeunit23.txt
- L228 [conditional_branch] IF NEXT = 0 THEN

### Codeunit 23 / PostLines
Source: codeunit/Codeunit23.txt
- L251 [validation] TESTFIELD("Document No.",NoSeriesMgt.GetNextNo(ItemJnlBatch."No. Series","Posting Date",FALSE));
- L252 [conditional_branch] IF NOT EmptyLine THEN
- L257 [conditional_branch] IF "Inventory Value Per" <> "Inventory Value Per"::" " THEN
- L259 [conditional_branch] ELSE
- L269 [conditional_branch] IF NOT ItemJnlPostLine.GetPostItemJnlLine THEN
- L271 [conditional_branch, ledger_reference] IF "Value Entry Type" <> "Value Entry Type"::Revaluation THEN BEGIN
- L277 [conditional_branch] IF IsPhysInvtCount(ItemJnlTemplate,"Phys Invt Counting Period Code","Phys Invt Counting Period Type") THEN BEGIN
- L278 [conditional_branch] IF NOT PhysInvtCount THEN BEGIN

### Codeunit 23 / HandleRecurringLine
Source: codeunit/Codeunit23.txt
- L299 [conditional_branch] IF ItemJnlLine2."Posting Date" <> 0D THEN
- L300 [record_update] ItemJnlLine2.VALIDATE("Posting Date",CALCDATE(ItemJnlLine2."Recurring Frequency",ItemJnlLine2."Posting Date"));
- L304 [state_transition] ItemJnlLine2.Quantity := 0;

### Codeunit 23 / HandleNonRecurringLine
Source: codeunit/Codeunit23.txt
- L320 [conditional_branch] IF ItemJnlLine2.FINDLAST THEN; // Remember the last line
- L328 [conditional_branch] IF NOT ItemJnlLine3.FINDLAST THEN
- L329 [conditional_branch] IF INCSTR("Journal Batch Name") <> '' THEN BEGIN
- L332 [conditional_branch] IF ItemJnlBatch.INSERT THEN;

### Codeunit 23 / ConstructPostingNumber
Source: codeunit/Codeunit23.txt
- L354 [conditional_branch] IF "Posting No. Series" = '' THEN
- L356 [conditional_branch] ELSE
- L357 [conditional_branch] IF NOT EmptyLine THEN
- L358 [conditional_branch] IF "Document No." = LastDocNo THEN
- L360 [conditional_branch] ELSE BEGIN
- L361 [conditional_branch] IF NOT NoSeries.GET("Posting No. Series") THEN BEGIN
- L363 [conditional_branch] IF NoOfPostingNoSeries > ARRAYLEN(NoSeriesMgt2) THEN
- L364 [validation] ERROR(

### Codeunit 23 / CheckRecurringLine
Source: codeunit/Codeunit23.txt
- L384 [conditional_branch] IF "Item No." <> '' THEN
- L385 [conditional_branch] IF ItemJnlTemplate.Recurring THEN BEGIN
- L386 [validation] TESTFIELD("Recurring Method");
- L387 [validation] TESTFIELD("Recurring Frequency");
- L388 [conditional_branch] IF "Recurring Method" = "Recurring Method"::Variable THEN
- L389 [validation] TESTFIELD(Quantity);
- L390 [conditional_branch] END ELSE BEGIN
- L392 [validation] TESTFIELD("Recurring Method",0);
- L393 [validation] TESTFIELD("Recurring Frequency",NULDF);

### Codeunit 23 / MakeRecurringTexts
Source: codeunit/Codeunit23.txt
- L401 [conditional_branch] IF ("Item No." <> '') AND ("Recurring Method" <> 0) THEN BEGIN // Not recurring
- L407 [conditional_branch] IF NOT AccountingPeriod.FINDLAST THEN

### Codeunit 23 / ItemJnlPostSumLine
Source: codeunit/Codeunit23.txt
- L441 [conditional_branch] IF ItemJnlLine.Amount <> 0 THEN BEGIN
- L467 [conditional_branch] IF FINDSET THEN
- L469 [conditional_branch] IF IncludeEntryInCalc(ItemLedgEntry4,PostingDate,IncludeExpectedCost) THEN BEGIN
- L473 [conditional_branch] IF "Remaining Quantity" <> Quantity THEN
- L474 [state_transition] ItemJnlLine4.Quantity :=
- L476 [conditional_branch] ELSE
- L477 [state_transition] ItemJnlLine4.Quantity := Quantity;
- L490 [conditional_branch] IF ItemJnlLine4.Quantity <> 0 THEN BEGIN
- L500 [conditional_branch] ELSE
- L512 [conditional_branch] IF RemQuantity = 0 THEN BEGIN
- L513 [conditional_branch] IF NEXT > 0 THEN
- L515 [conditional_branch] IF IncludeEntryInCalc(ItemLedgEntry4,PostingDate,IncludeExpectedCost) THEN BEGIN
- L517 [conditional_branch] IF RemQuantity > 0 THEN
- L518 [validation] ERROR(Text008 + Text009,ItemJnlLine4."Item No.");
- L524 [conditional_branch] END ELSE BEGIN
- L528 [conditional_branch] IF IsLastEntry OR (RemQuantity < 0) THEN
- L529 [validation] ERROR(Text008 + Text009,ItemJnlLine4."Item No.");
- L536 [conditional_branch] IF ItemJnlLine4.Amount <> 0 THEN BEGIN
- L537 [conditional_branch] IF IncludeExpectedCost AND NOT ItemLedgEntry5."Completely Invoiced" THEN BEGIN
- L542 [conditional_branch] END ELSE
- L546 [conditional_branch] END ELSE BEGIN
- L550 [conditional_branch] IF IsLastEntry THEN
- L551 [validation] ERROR(Text008 + Text009,ItemJnlLine4."Item No.");
- L553 [conditional_branch] END ELSE
- L558 [conditional_branch] IF ItemJnlLine."Update Standard Cost" THEN

### Codeunit 23 / IncludeEntryInCalc
Source: codeunit/Codeunit23.txt
- L566 [conditional_branch] IF IncludeExpectedCost THEN

### Codeunit 23 / UpdateStdCost
Source: codeunit/Codeunit23.txt
- L578 [conditional_branch] IF SKU.GET("Location Code","Item No.","Variant Code") THEN BEGIN
- L579 [record_update] SKU.VALIDATE("Standard Cost","Unit Cost (Revalued)");
- L581 [conditional_branch] END ELSE BEGIN
- L583 [record_update] Item.VALIDATE("Standard Cost","Unit Cost (Revalued)");

### Codeunit 23 / CheckRemainingQty
Source: codeunit/Codeunit23.txt
- L608 [conditional_branch] IF RemainingQty <> ItemJnlLine.Quantity THEN
- L609 [validation] ERROR(Text008 + Text009,ItemJnlLine."Item No.");

### Codeunit 23 / PostWhseJnlLine
Source: codeunit/Codeunit23.txt
- L619 [state_transition] Quantity := OriginalQuantity;
- L622 [conditional_branch] IF NOT ("Entry Type" IN ["Entry Type"::Consumption,"Entry Type"::Output]) THEN
- L623 [conditional_branch] IF Location."Bin Mandatory" THEN
- L624 [conditional_branch] IF WMSMgmt.CreateWhseJnlLine(ItemJnlLine,ItemJnlTemplate.Type,WhseJnlLine,FALSE) THEN BEGIN
- L626 [conditional_branch] IF TempWhseJnlLine2.FINDSET THEN
- L633 [conditional_branch] IF "Entry Type" = "Entry Type"::Transfer THEN BEGIN
- L635 [conditional_branch] IF Location."Bin Mandatory" THEN
- L636 [conditional_branch] IF WMSMgmt.CreateWhseJnlLine(ItemJnlLine,ItemJnlTemplate.Type,WhseJnlLine,TRUE) THEN BEGIN
- L638 [conditional_branch] IF TempWhseJnlLine2.FINDSET THEN

### Codeunit 23 / CheckWMSBin
Source: codeunit/Codeunit23.txt
- L652 [conditional_branch] IF Location."Bin Mandatory" THEN
- L654 [conditional_branch] CASE "Entry Type" OF
- L658 [conditional_branch] IF Location."Directed Put-away and Pick" THEN
- L667 [conditional_branch] IF Location."Directed Put-away and Pick" THEN
- L670 [conditional_branch] IF Location."Directed Put-away and Pick" THEN
- L672 [conditional_branch] IF Location."Bin Mandatory" THEN

### Codeunit 23 / GetLocation
Source: codeunit/Codeunit23.txt
- L681 [conditional_branch] IF LocationCode = '' THEN
- L683 [conditional_branch] ELSE
- L684 [conditional_branch] IF Location.Code <> LocationCode THEN

### Codeunit 23 / CheckItemAvailability
Source: codeunit/Codeunit23.txt
- L715 [conditional_branch] IF ItemJnlLine2.FINDSET THEN
- L717 [conditional_branch] IF NOT TempSKU.GET(ItemJnlLine2."Location Code",ItemJnlLine2."Item No.",ItemJnlLine2."Variant Code") THEN
- L721 [conditional_branch] IF TempSKU.FINDSET THEN
- L724 [conditional_branch] IF QtyinItemJnlLine < 0 THEN BEGIN
- L731 [conditional_branch] IF (Item."Reserved Qty. on Inventory" > 0) AND (AvailableQty < ABS(QtyinItemJnlLine)) THEN
- L736 [validation] ERROR('');

### Codeunit 23 / CalcRequiredQty
Source: codeunit/Codeunit23.txt
- L770 [conditional_branch] ELSE

### Codeunit 23 / SelfReservedQty
Source: codeunit/Codeunit23.txt
- L781 [conditional_branch] IF ItemJnlLine."Order Type" <> ItemJnlLine."Order Type"::Production THEN
- L790 [conditional_branch] IF ISEMPTY THEN

## Semantic evidence summary (static observations, not execution order)
### Conditional Branch (3647)
- codeunit/Codeunit7307.txt:84 IF NOT WhseActivLine.FIND('-') THEN
- codeunit/Codeunit7307.txt:102 IF WhseActivLine.FIND('-') THEN BEGIN
- codeunit/Codeunit7307.txt:108 IF Location."Bin Mandatory" THEN
- codeunit/Codeunit7307.txt:116 IF WhseActivLine.FIND('-') THEN
- codeunit/Codeunit7307.txt:118 IF Type <> Type::Movement THEN
- codeunit/Codeunit7307.txt:120 IF WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle" THEN
- codeunit/Codeunit7307.txt:122 ELSE BEGIN
- codeunit/Codeunit7307.txt:126 IF WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff THEN // round off error- qty same, not base qty
- codeunit/Codeunit7307.txt:129 IF WhseActivLine."Qty. to Handle (Base)" > QtyBaseDiff THEN // round off error- qty same, not base qty
- codeunit/Codeunit7307.txt:131 IF HideDialog THEN
- codeunit/Codeunit7307.txt:149 IF OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take THEN
- codeunit/Codeunit7307.txt:155 IF Location."Bin Mandatory" THEN BEGIN
- codeunit/Codeunit7307.txt:163 IF WhseActivLine.FIND('-') THEN
- codeunit/Codeunit7307.txt:175 IF LineCount = 1 THEN
- codeunit/Codeunit7307.txt:182 IF NOT WhseActivLine.FIND('-') THEN
- codeunit/Codeunit7307.txt:184 ELSE BEGIN
- codeunit/Codeunit7307.txt:188 IF NOT HideDialog THEN
- codeunit/Codeunit7307.txt:191 IF NOT HideDialog THEN
- codeunit/Codeunit7307.txt:211 IF "Action Type" = "Action Type"::Take THEN BEGIN
- codeunit/Codeunit7307.txt:214 END ELSE BEGIN
- codeunit/Codeunit7307.txt:221 IF Location."Directed Put-away and Pick" THEN BEGIN
- codeunit/Codeunit7307.txt:230 END ELSE BEGIN
- codeunit/Codeunit7307.txt:246 CASE "Activity Type" OF
- codeunit/Codeunit7307.txt:274 IF "Serial No." <> '' THEN
- codeunit/Codeunit7307.txt:298 IF isFromHH THEN
- Further observations appear in source-level reconstruction above.
### Ledger Reference (3)
- codeunit/Codeunit90.txt:2797 ItemApplnEntry.SETFILTER("Item Ledger Entry No.",'<>%1',TransRcptLine."Item Rcpt. Entry No.");
- codeunit/Codeunit23.txt:271 IF "Value Entry Type" <> "Value Entry Type"::Revaluation THEN BEGIN
- codeunit/Codeunit23.txt:271 IF "Value Entry Type" <> "Value Entry Type"::Revaluation THEN BEGIN
### Record Delete (7)
- codeunit/Codeunit7307.txt:183 DELETE(TRUE)
- codeunit/Codeunit7307.txt:183 DELETE(TRUE)
- codeunit/Codeunit60.txt:144 SalesLine2.DELETE(TRUE);
- codeunit/Codeunit90.txt:6292 DELETEALL(TRUE);
- codeunit/Codeunit70.txt:146 PurchLine2.DELETE(TRUE);
- codeunit/Codeunit60.txt:144 SalesLine2.DELETE(TRUE);
- codeunit/Codeunit70.txt:146 PurchLine2.DELETE(TRUE);
### Record Insert (5)
- codeunit/Codeunit80.txt:756 ReturnRcptHeader.INSERT(TRUE);
- codeunit/Codeunit90.txt:709 PurchCrMemoHeader.INSERT(TRUE);
- codeunit/Codeunit7313.txt:397 WhseActivHeader.INSERT(TRUE);
- codeunit/Codeunit90.txt:3988 PurchCrMemoHeader.INSERT(TRUE);
- codeunit/Codeunit7313.txt:397 WhseActivHeader.INSERT(TRUE);
### Record Update (265)
- codeunit/Codeunit7307.txt:125 WhseActivLine.VALIDATE("Qty. Outstanding",QtyDiff);
- codeunit/Codeunit7307.txt:128 WhseActivLine.VALIDATE("Qty. to Handle",QtyDiff);
- codeunit/Codeunit7307.txt:132 WhseActivLine.VALIDATE("Qty. to Handle",0);
- codeunit/Codeunit7307.txt:133 WhseActivLine.VALIDATE(
- codeunit/Codeunit7307.txt:374 RegisteredInvtMovementLine.VALIDATE(Quantity,WhseActivLine."Qty. to Handle");
- codeunit/Codeunit7307.txt:458 WhseShptHeader.VALIDATE(
- codeunit/Codeunit7307.txt:528 WhsePickRqst.MODIFYALL("Completely Picked",TRUE);
- codeunit/Codeunit7307.txt:539 WhsePickRqst.MODIFYALL("Completely Picked",TRUE);
- codeunit/Codeunit7307.txt:565 WhseShptLine.VALIDATE("Qty. to Ship",WhseShptLine."Qty. Picked" - WhseShptLine."Qty. Shipped");
- codeunit/Codeunit7307.txt:608 WhseInternalPickLine.VALIDATE(
- codeunit/Codeunit7307.txt:633 WhseInternalPutAwayLine.VALIDATE(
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
- Further observations appear in source-level reconstruction above.
### State Transition (110)
- codeunit/Codeunit7307.txt:222 WhseJnlLine.Quantity := "Qty. to Handle";
- codeunit/Codeunit7307.txt:231 WhseJnlLine.Quantity := "Qty. to Handle (Base)";
- codeunit/Codeunit7307.txt:381 RegisteredWhseActivLine.Quantity := WhseActivLine."Qty. to Handle";
- codeunit/Codeunit7307.txt:567 WhseShptLine.Status := WhseShptLine.CalcStatusShptLine;
- codeunit/Codeunit7307.txt:587 PostedWhseRcptLine.Status := PostedWhseRcptLine.GetLineStatus;
- codeunit/Codeunit7307.txt:610 WhseInternalPickLine.Status := WhseInternalPickLine.CalcStatusPickLine;
- codeunit/Codeunit7307.txt:635 WhseInternalPutAwayLine.Status := WhseInternalPutAwayLine.CalcStatusPutAwayLine;
- codeunit/Codeunit5763.txt:544 WhseShptLine2.Status := WhseShptLine2.CalcStatusShptLine;
- codeunit/Codeunit5763.txt:677 Quantity := WhseShptLine."Qty. to Ship";
- codeunit/Codeunit5760.txt:444 WhseRcptLine2.Status := WhseRcptLine2.GetLineStatus;
- codeunit/Codeunit5760.txt:522 Quantity := WhseRcptLine."Qty. to Receive";
- codeunit/Codeunit5760.txt:541 Status := Status::"Completely Put Away";
- codeunit/Codeunit50051.txt:107 Rec_OLE.Quantity := -"Quantity (Base)";
- codeunit/Codeunit50051.txt:126 Rec_OLE.Quantity := "Quantity (Base)";
- codeunit/Codeunit7307.txt:222 WhseJnlLine.Quantity := "Qty. to Handle";
- codeunit/Codeunit7307.txt:231 WhseJnlLine.Quantity := "Qty. to Handle (Base)";
- codeunit/Codeunit7307.txt:381 RegisteredWhseActivLine.Quantity := WhseActivLine."Qty. to Handle";
- codeunit/Codeunit7307.txt:567 WhseShptLine.Status := WhseShptLine.CalcStatusShptLine;
- codeunit/Codeunit7307.txt:587 PostedWhseRcptLine.Status := PostedWhseRcptLine.GetLineStatus;
- codeunit/Codeunit7307.txt:610 WhseInternalPickLine.Status := WhseInternalPickLine.CalcStatusPickLine;
- codeunit/Codeunit7307.txt:635 WhseInternalPutAwayLine.Status := WhseInternalPutAwayLine.CalcStatusPutAwayLine;
- codeunit/Codeunit7301.txt:100 WhseEntry.Quantity := "Qty. (Absolute)" * Sign;
- codeunit/Codeunit7301.txt:104 WhseEntry.Quantity := "Qty. (Absolute, Base)" * Sign;
- codeunit/Codeunit7301.txt:228 WhseJnlLine2.Quantity := 0;
- codeunit/Codeunit5763.txt:544 WhseShptLine2.Status := WhseShptLine2.CalcStatusShptLine;
- Further observations appear in source-level reconstruction above.
### Transaction Boundary (39)
- codeunit/Codeunit7307.txt:193 COMMIT;
- codeunit/Codeunit5763.txt:114 COMMIT;
- codeunit/Codeunit5763.txt:129 COMMIT;
- codeunit/Codeunit5760.txt:96 COMMIT;
- codeunit/Codeunit5760.txt:108 COMMIT;
- codeunit/Codeunit7307.txt:193 COMMIT;
- codeunit/Codeunit7307.txt:1658 COMMIT;
- codeunit/Codeunit5763.txt:114 COMMIT;
- codeunit/Codeunit5763.txt:129 COMMIT;
- codeunit/Codeunit414.txt:255 COMMIT;
- codeunit/Codeunit415.txt:256 COMMIT;
- codeunit/Codeunit80.txt:440 COMMIT;
- codeunit/Codeunit80.txt:459 COMMIT;
- codeunit/Codeunit80.txt:464 ArchiveUnpostedOrder; // has a COMMIT;
- codeunit/Codeunit90.txt:411 COMMIT;
- codeunit/Codeunit90.txt:430 COMMIT;
- codeunit/Codeunit90.txt:445 COMMIT;
- codeunit/Codeunit90.txt:450 ArchiveUnpostedOrder; // has a COMMIT;
- codeunit/Codeunit5704.txt:35 COMMIT;
- codeunit/Codeunit5704.txt:358 COMMIT;
- codeunit/Codeunit5980.txt:161 COMMIT;
- codeunit/Codeunit5760.txt:96 COMMIT;
- codeunit/Codeunit5760.txt:108 COMMIT;
- codeunit/Codeunit5705.txt:40 COMMIT;
- codeunit/Codeunit5705.txt:365 COMMIT;
- Further observations appear in source-level reconstruction above.
### Validation (583)
- codeunit/Codeunit7307.txt:85 ERROR(Text003);
- codeunit/Codeunit7307.txt:275 TESTFIELD("Qty. per Unit of Measure",1);
- codeunit/Codeunit7307.txt:865 TempWhseActivLine.TESTFIELD("Serial No.");
- codeunit/Codeunit7307.txt:866 TempWhseActivLine.TESTFIELD("Qty. (Base)",1);
- codeunit/Codeunit7307.txt:869 TempWhseActivLine.TESTFIELD("Lot No.");
- codeunit/Codeunit7307.txt:906 ERROR(Text004);
- codeunit/Codeunit7307.txt:910 ERROR(Text005,TempWhseActivLine.FIELDCAPTION("Serial No."),TempWhseActivLine."Serial No.");
- codeunit/Codeunit7307.txt:913 ERROR(Text005,TempWhseActivLine.FIELDCAPTION("Lot No."),TempWhseActivLine."Lot No.");
- codeunit/Codeunit5763.txt:77 TESTFIELD("Unit of Measure Code");
- codeunit/Codeunit5763.txt:79 TESTFIELD("Qty. (Base)","Qty. to Ship (Base)" + "Qty. Shipped (Base)");
- codeunit/Codeunit5763.txt:88 TESTFIELD("Bin Code");
- codeunit/Codeunit5763.txt:91 TESTFIELD(Ownership);
- codeunit/Codeunit5763.txt:95 ERROR(FullATONotPostedErr,"No.","Line No.");
- codeunit/Codeunit5763.txt:98 ERROR(Text001);
- codeunit/Codeunit5763.txt:105 WhseShptHeader.TESTFIELD("Posting Date");
- codeunit/Codeunit5763.txt:107 WhseShptHeader.TESTFIELD("Shipping No. Series");
- codeunit/Codeunit5763.txt:504 ReportSelection.TESTFIELD("Report ID");
- codeunit/Codeunit5763.txt:885 ERROR(Text006,
- codeunit/Codeunit5760.txt:66 TESTFIELD("Unit of Measure Code");
- codeunit/Codeunit5760.txt:70 ERROR(Text000,"Source Document","Source No.");
- codeunit/Codeunit5760.txt:74 TESTFIELD(Owner);
- codeunit/Codeunit5760.txt:78 ERROR(Text001);
- codeunit/Codeunit5760.txt:86 WhseRcptHeader.TESTFIELD("Posting Date");
- codeunit/Codeunit5760.txt:89 WhseRcptHeader.TESTFIELD("Receiving No. Series");
- codeunit/Codeunit5760.txt:717 TESTFIELD("Qty. per Unit of Measure",1);
- Further observations appear in source-level reconstruction above.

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
- Codeunit 7307:281 → Codeunit 7301 (typed_variable)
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
- Codeunit 5763:735 → Codeunit 7301 (typed_variable)
- Codeunit 5763:767 → Codeunit 5763.GetItemUnitOfMeasure2 (local)
- Codeunit 5760:106 → Codeunit 5760.InitSourceDocumentLines (local)
- Codeunit 5760:111 → Codeunit 5760.PostSourceDocument (local)
- Codeunit 5760:119 → Codeunit 5760.GetLocation (local)
- Codeunit 5760:122 → Codeunit 5760.CreatePutAwayDoc (local)
- Codeunit 5760:169 → Codeunit 415 (typed_variable)
- Codeunit 5760:187 → Codeunit 414 (typed_variable)
- Codeunit 5760:358 → Codeunit 90 (typed_variable)
- Codeunit 5760:363 → Codeunit 90 (typed_variable)
- Codeunit 5760:381 → Codeunit 80 (typed_variable)
- Codeunit 5760:386 → Codeunit 80 (typed_variable)
- Codeunit 5760:400 → Codeunit 5705 (typed_variable)
- Codeunit 5760:405 → Codeunit 5705 (typed_variable)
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
- Codeunit 7307:281 → Codeunit 7301 (typed_variable)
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
- Codeunit 7301:243 → Codeunit 7301 (typed_variable)
- Codeunit 7301:257 → Codeunit 7301.GetItem (local)
- Codeunit 7301:277 → Codeunit 7301.InsertWhseReg (local)
- Codeunit 7301:309 → Codeunit 7301.GetBin (local)
- Codeunit 7301:332 → Codeunit 7301.DeleteDefaultBinContent (local)
- Codeunit 7301:435 → Codeunit 7301.GetItem (local)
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
- Codeunit 5763:735 → Codeunit 7301 (typed_variable)
- Codeunit 5763:767 → Codeunit 5763.GetItemUnitOfMeasure2 (local)
- Codeunit 5763:1235 → Codeunit 5763.code (local)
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
- Codeunit 5980:244 → Codeunit 5980.TestMandatoryFields (local)
- Codeunit 5980:347 → Codeunit 5980.TestDeleteHeader (local)
- Codeunit 5980:403 → Codeunit 5980.SaveItemTrackingInformationForWhseShptLine (local)
- Codeunit 5760:106 → Codeunit 5760.InitSourceDocumentLines (local)
- Codeunit 5760:111 → Codeunit 5760.PostSourceDocument (local)
- Codeunit 5760:119 → Codeunit 5760.GetLocation (local)
- Codeunit 5760:122 → Codeunit 5760.CreatePutAwayDoc (local)
- Codeunit 5760:169 → Codeunit 415 (typed_variable)
- Codeunit 5760:187 → Codeunit 414 (typed_variable)
- Codeunit 5760:358 → Codeunit 90 (typed_variable)
- Codeunit 5760:363 → Codeunit 90 (typed_variable)
- Codeunit 5760:381 → Codeunit 80 (typed_variable)
- Codeunit 5760:386 → Codeunit 80 (typed_variable)
- Codeunit 5760:400 → Codeunit 5705 (typed_variable)
- Codeunit 5760:405 → Codeunit 5705 (typed_variable)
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
- Codeunit 5705:37 → "Release Transfer Document" (symbolic_unresolved)
- Codeunit 5705:74 → Codeunit 5705.CheckWarehouse (local)
- Codeunit 5705:76 → Codeunit 5705.GetLocation (local)
- Codeunit 5705:103 → Codeunit 5705.GenerateItemJnl (local)
- Codeunit 5705:213 → Codeunit 5705.CopyCommentLines (local)
- Codeunit 5705:288 → Codeunit 5705.PostItemJnlLine (local)
- Codeunit 5705:293 → Codeunit 5705.PostItemJnlLineNegative (local)
- Codeunit 5705:296 → Codeunit 5705.InsertRcptEntryRelation (local)
- Codeunit 5705:298 → Codeunit 5705.SaveTempWhseSplitSpec (local)
- Codeunit 5705:313 → Codeunit 5705.PostWhseJnlLine (local)
- Codeunit 5705:378 → Codeunit 241 (typed_variable)
- Codeunit 5705:526 → Codeunit 5705.WriteDownDerivedLines (local)
- Codeunit 5705:577 → Codeunit 5705.CheckDimComb (local)
- Codeunit 5705:578 → Codeunit 5705.CheckDimValuePosting (local)
- Codeunit 5705:582 → Codeunit 5705.CheckDimComb (local)
- Codeunit 5705:583 → Codeunit 5705.CheckDimValuePosting (local)
- Codeunit 5705:740 → Codeunit 5705.GetLocation (local)
- Codeunit 5705:804 → Codeunit 5705.GetLocation (local)
- Codeunit 5705:812 → Codeunit 7301 (typed_variable)
- Codeunit 5705:839 → Codeunit 5705.GetNewLineNo (local)
- Codeunit 5705:844 → Codeunit 5705.GetDocNo (local)
- Codeunit 5705:1054 → Codeunit 5705.IncrementNoText (local)
- Codeunit 5705:1075 → Codeunit 5705.GetIntegerPos (local)
- Codeunit 5705:1078 → Codeunit 5705.ReplaceNoText (local)
- Codeunit 5705:1171 → Codeunit 5705.GetNewLineNo (local)
- Codeunit 5705:1179 → Codeunit 5705.GetDocNo (local)
- Codeunit 7313:80 → Codeunit 7313.GetLocation (local)
- Codeunit 7313:83 → Codeunit 7313.CalcQtyToPutAway (local)
- Codeunit 7313:88 → Codeunit 7313.GetItemAndSKU (local)
- Codeunit 7313:104 → Codeunit 7313.CreateBreakPackageLines (local)
- Codeunit 7313:125 → Codeunit 7313.FindBinContent (local)
- Codeunit 7313:153 → Codeunit 7313.GetBin (local)
- Codeunit 7313:154 → Codeunit 7313.CalcQtyToPutAway (local)
- Codeunit 7313:160 → Codeunit 7313.FindBin (local)
- Codeunit 7313:178 → Codeunit 7313.CalcQtyToPutAway (local)
- Codeunit 7313:187 → Codeunit 7313.CalcQtyToPutAway (local)
- Codeunit 7313:197 → Codeunit 7313.CalcQtyToPutAway (local)
- Codeunit 7313:202 → Codeunit 7313.CalcQtyToPutAway (local)
- Codeunit 7313:216 → Codeunit 7313.CreateNewWhseActivity (local)
- Codeunit 7313:234 → Codeunit 7313.CreateNewWhseActivity (local)
- Codeunit 7313:238 → Codeunit 7313.CreateNewWhseActivity (local)
- Codeunit 7313:267 → Codeunit 7313.InsertWhseActivHeader (local)
- Codeunit 7313:302 → Codeunit 7313.AssignPlaceBinZone (local)
- Codeunit 7313:312 → Codeunit 7313.GetSpecEquipmentCode (local)
- Codeunit 7313:313 → Codeunit 7313.GetBin (local)
- Codeunit 7313:399 → Codeunit 7313.InsertTempWhseActivHeader (local)
- Codeunit 7313:488 → Codeunit 7313.CreateBinContent (local)
- Codeunit 7313:489 → Codeunit 7313.CreateNewWhseActivity (local)
- Codeunit 7313:556 → Codeunit 7313.GetBin (local)
- Codeunit 7313:573 → Codeunit 7313.GetBin (local)
- Codeunit 7313:801 → Codeunit 7313.CalcQtyToPutAway (local)
- Codeunit 50051:69 → Codeunit 50051.CekPostOwnTransfer (local)
- Codeunit 50051:596 → Codeunit 50051.ValidateOwnerField (local)
- Codeunit 50051:673 → Codeunit 50051.InitCode39 (local)
- Codeunit 50051:729 → Codeunit 50051.CreateBMPHeader (local)
- Codeunit 50051:732 → Codeunit 50051.CreateBarcodeDetail (local)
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
- Codeunit 7301:243 → Codeunit 7301 (typed_variable)
- Codeunit 7301:257 → Codeunit 7301.GetItem (local)
- Codeunit 7301:277 → Codeunit 7301.InsertWhseReg (local)
- Codeunit 7301:309 → Codeunit 7301.GetBin (local)
- Codeunit 7301:332 → Codeunit 7301.DeleteDefaultBinContent (local)
- Codeunit 7301:435 → Codeunit 7301.GetItem (local)
- Codeunit 414:215 → Codeunit 414.ReopenATOs (local)
- Codeunit 414:265 → "Release Sales Document" (symbolic_unresolved)
- Codeunit 414:280 → Codeunit 414.TestApprovalLimit (local)
- Codeunit 414:283 → "Release Sales Document" (symbolic_unresolved)
- Codeunit 414:294 → Codeunit 414.CheckSO (local)
- Codeunit 414:295 → "Release Sales Document" (symbolic_unresolved)
- Codeunit 414:310 → Codeunit 414.Reopen (local)
- Codeunit 414:313 → Codeunit 414.Reopen (local)
- Codeunit 414:359 → "Release Assembly Document" (symbolic_unresolved)
- Codeunit 415:266 → "Release Purchase Document" (symbolic_unresolved)
- Codeunit 415:281 → Codeunit 415.TestApprovalLimit (local)
- Codeunit 415:282 → "Release Purchase Document" (symbolic_unresolved)
- Codeunit 415:290 → "Release Purchase Document" (symbolic_unresolved)
- Codeunit 415:304 → Codeunit 415.Reopen (local)
- Codeunit 415:307 → Codeunit 415.Reopen (local)
- Codeunit 416:88 → "Release Service Document" (symbolic_unresolved)
- Codeunit 416:93 → Codeunit 416.Reopen (local)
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
- Codeunit 60:148 → Codeunit 60.CustInvDiscRecExists (local)
- Codeunit 60:185 → Codeunit 60.CalculateInvoiceDiscount (local)
- Codeunit 60:200 → Codeunit 60.CalculateInvoiceDiscount (local)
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
- Codeunit 5704:514 → Codeunit 5704.CheckDimComb (local)
- Codeunit 5704:515 → Codeunit 5704.CheckDimValuePosting (local)
- Codeunit 5704:519 → Codeunit 5704.CheckDimComb (local)
- Codeunit 5704:520 → Codeunit 5704.CheckDimValuePosting (local)
- Codeunit 5704:640 → Codeunit 5704.GetLocation (local)
- Codeunit 5704:684 → Codeunit 5704.GetLocation (local)
- Codeunit 5704:693 → Codeunit 7301 (typed_variable)
- Codeunit 5704:742 → Codeunit 5704.CheckItemInInventory (local)
- Codeunit 5704:744 → Codeunit 5704.CheckWarehouse (local)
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
- Codeunit 5705:526 → Codeunit 5705.WriteDownDerivedLines (local)
- Codeunit 5705:577 → Codeunit 5705.CheckDimComb (local)
- Codeunit 5705:578 → Codeunit 5705.CheckDimValuePosting (local)
- Codeunit 5705:582 → Codeunit 5705.CheckDimComb (local)
- Codeunit 5705:583 → Codeunit 5705.CheckDimValuePosting (local)
- Codeunit 5705:740 → Codeunit 5705.GetLocation (local)
- Codeunit 5705:804 → Codeunit 5705.GetLocation (local)
- Codeunit 5705:812 → Codeunit 7301 (typed_variable)
- Codeunit 5705:839 → Codeunit 5705.GetNewLineNo (local)
- Codeunit 5705:844 → Codeunit 5705.GetDocNo (local)
- Codeunit 5705:1054 → Codeunit 5705.IncrementNoText (local)
- Codeunit 5705:1075 → Codeunit 5705.GetIntegerPos (local)
- Codeunit 5705:1078 → Codeunit 5705.ReplaceNoText (local)
- Codeunit 5705:1171 → Codeunit 5705.GetNewLineNo (local)
- Codeunit 5705:1179 → Codeunit 5705.GetDocNo (local)
- Codeunit 241:60 → Codeunit 23 (typed_variable)
- Codeunit 7313:80 → Codeunit 7313.GetLocation (local)
- Codeunit 7313:83 → Codeunit 7313.CalcQtyToPutAway (local)
- Codeunit 7313:88 → Codeunit 7313.GetItemAndSKU (local)
- Codeunit 7313:104 → Codeunit 7313.CreateBreakPackageLines (local)
- Codeunit 7313:125 → Codeunit 7313.FindBinContent (local)
- Codeunit 7313:153 → Codeunit 7313.GetBin (local)
- Codeunit 7313:154 → Codeunit 7313.CalcQtyToPutAway (local)
- Codeunit 7313:160 → Codeunit 7313.FindBin (local)
- Codeunit 7313:178 → Codeunit 7313.CalcQtyToPutAway (local)
- Codeunit 7313:187 → Codeunit 7313.CalcQtyToPutAway (local)
- Codeunit 7313:197 → Codeunit 7313.CalcQtyToPutAway (local)
- Codeunit 7313:202 → Codeunit 7313.CalcQtyToPutAway (local)
- Codeunit 7313:216 → Codeunit 7313.CreateNewWhseActivity (local)
- Codeunit 7313:234 → Codeunit 7313.CreateNewWhseActivity (local)
- Codeunit 7313:238 → Codeunit 7313.CreateNewWhseActivity (local)
- Codeunit 7313:267 → Codeunit 7313.InsertWhseActivHeader (local)
- Codeunit 7313:302 → Codeunit 7313.AssignPlaceBinZone (local)
- Codeunit 7313:312 → Codeunit 7313.GetSpecEquipmentCode (local)
- Codeunit 7313:313 → Codeunit 7313.GetBin (local)
- Codeunit 7313:399 → Codeunit 7313.InsertTempWhseActivHeader (local)
- Codeunit 7313:488 → Codeunit 7313.CreateBinContent (local)
- Codeunit 7313:489 → Codeunit 7313.CreateNewWhseActivity (local)
- Codeunit 7313:556 → Codeunit 7313.GetBin (local)
- Codeunit 7313:573 → Codeunit 7313.GetBin (local)
- Codeunit 7313:801 → Codeunit 7313.CalcQtyToPutAway (local)
- Codeunit 241:60 → Codeunit 23 (typed_variable)
- Codeunit 23:629 → Codeunit 7301 (typed_variable)
- Codeunit 23:641 → Codeunit 7301 (typed_variable)
- Codeunit 23:629 → Codeunit 7301 (typed_variable)
- Codeunit 23:641 → Codeunit 7301 (typed_variable)

## Source-order evidence links
- Adjacent source observations (not CFG or runtime reachability): 6434

## Source traversal limitations
- Traversal truncated: false
- Unresolved targets: 0
- Discovered procedures in loaded objects: 529
- Visited procedures: 529
- Pending nodes at cap: 0
- Source statements line-verified: 6898
- Invalid source evidence: 0
- Variable-typed and event-based dispatch may not resolve statically.

## Coverage metrics
- Source nodes visited: 547
- Source call edges: 7216
- Source statements: 6898
- Unresolved source nodes: 0
- Discovered procedures: 529
- Visited procedures: 529
- Pending at cap: 0
- Source lines verified: 6898

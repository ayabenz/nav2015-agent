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

## Typed record operations (explicit receivers only)
- codeunit/Codeunit7307.txt:125 WhseActivLine.VALIDATE => Table 5767 (typed_record)
- codeunit/Codeunit7307.txt:128 WhseActivLine.VALIDATE => Table 5767 (typed_record)
- codeunit/Codeunit7307.txt:132 WhseActivLine.VALIDATE => Table 5767 (typed_record)
- codeunit/Codeunit7307.txt:133 WhseActivLine.VALIDATE => Table 5767 (typed_record)
- codeunit/Codeunit7307.txt:374 RegisteredInvtMovementLine.VALIDATE => Table 7345 (typed_record)
- codeunit/Codeunit7307.txt:458 WhseShptHeader.VALIDATE => Table 7320 (typed_record)
- codeunit/Codeunit7307.txt:528 WhsePickRqst.MODIFYALL => None (unresolved_record_receiver)
- codeunit/Codeunit7307.txt:539 WhsePickRqst.MODIFYALL => None (unresolved_record_receiver)
- codeunit/Codeunit7307.txt:565 WhseShptLine.VALIDATE => Table 7321 (typed_record)
- codeunit/Codeunit7307.txt:608 WhseInternalPickLine.VALIDATE => Table 7334 (typed_record)
- codeunit/Codeunit7307.txt:633 WhseInternalPutAwayLine.VALIDATE => Table 7332 (typed_record)
- codeunit/Codeunit7307.txt:865 TempWhseActivLine.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit7307.txt:866 TempWhseActivLine.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit7307.txt:869 TempWhseActivLine.TESTFIELD => None (unresolved_record_receiver)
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
- codeunit/Codeunit5760.txt:86 WhseRcptHeader.TESTFIELD => Table 7316 (typed_record)
- codeunit/Codeunit5760.txt:89 WhseRcptHeader.TESTFIELD => Table 7316 (typed_record)
- codeunit/Codeunit5760.txt:167 PurchHeader.VALIDATE => Table 38 (typed_record)
- codeunit/Codeunit5760.txt:186 SalesHeader.VALIDATE => Table 36 (typed_record)
- codeunit/Codeunit5760.txt:203 TransHeader.VALIDATE => Table 5740 (typed_record)
- codeunit/Codeunit5760.txt:238 PurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5760.txt:242 PurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5760.txt:252 PurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5760.txt:256 PurchLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5760.txt:273 SalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5760.txt:277 SalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5760.txt:287 SalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5760.txt:291 SalesLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5760.txt:307 TransLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5760.txt:315 TransLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5760.txt:440 WhseRcptLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5760.txt:441 WhseRcptLine2.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5760.txt:826 PenerimaanBrgLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit5760.txt:827 PenerimaanBrgLine.VALIDATE => None (unresolved_record_receiver)
- codeunit/Codeunit50051.txt:168 Rec_Location.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit50051.txt:234 tLoc.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit7307.txt:125 WhseActivLine.VALIDATE => Table 5767 (typed_record)
- codeunit/Codeunit7307.txt:128 WhseActivLine.VALIDATE => Table 5767 (typed_record)
- codeunit/Codeunit7307.txt:132 WhseActivLine.VALIDATE => Table 5767 (typed_record)
- codeunit/Codeunit7307.txt:133 WhseActivLine.VALIDATE => Table 5767 (typed_record)
- codeunit/Codeunit7307.txt:374 RegisteredInvtMovementLine.VALIDATE => Table 7345 (typed_record)
- codeunit/Codeunit7307.txt:458 WhseShptHeader.VALIDATE => Table 7320 (typed_record)
- codeunit/Codeunit7307.txt:528 WhsePickRqst.MODIFYALL => Table 7325 (typed_record)
- codeunit/Codeunit7307.txt:539 WhsePickRqst.MODIFYALL => Table 7325 (typed_record)
- codeunit/Codeunit7307.txt:565 WhseShptLine.VALIDATE => Table 7321 (typed_record)
- codeunit/Codeunit7307.txt:608 WhseInternalPickLine.VALIDATE => Table 7334 (typed_record)
- codeunit/Codeunit7307.txt:633 WhseInternalPutAwayLine.VALIDATE => Table 7332 (typed_record)
- codeunit/Codeunit7307.txt:865 TempWhseActivLine.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit7307.txt:866 TempWhseActivLine.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit7307.txt:869 TempWhseActivLine.TESTFIELD => None (unresolved_record_receiver)
- codeunit/Codeunit7307.txt:1590 SerialNoInfo.TESTFIELD => Table 6504 (typed_record)
- codeunit/Codeunit7307.txt:1594 LotNoInfo.TESTFIELD => Table 6505 (typed_record)
- codeunit/Codeunit7307.txt:1625 WhseActivLine.TESTFIELD => Table 5767 (typed_record)
- codeunit/Codeunit7307.txt:1629 WhseActivLine.TESTFIELD => Table 5767 (typed_record)
- codeunit/Codeunit7307.txt:1634 WhseActivLine.TESTFIELD => Table 5767 (typed_record)
- codeunit/Codeunit7307.txt:1635 WhseActivLine.TESTFIELD => Table 5767 (typed_record)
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
- codeunit/Codeunit7313.txt:332 WhseActivLine.VALIDATE => Table 5767 (typed_record)
- codeunit/Codeunit7313.txt:345 WhseActivLine.TESTFIELD => Table 5767 (typed_record)
- codeunit/Codeunit7313.txt:390 WhseActivHeader.VALIDATE => Table 5766 (typed_record)
- codeunit/Codeunit7313.txt:397 WhseActivHeader.INSERT => Table 5766 (typed_record)
- codeunit/Codeunit50051.txt:168 Rec_Location.TESTFIELD => Table 14 (typed_record)
- codeunit/Codeunit50051.txt:234 tLoc.TESTFIELD => Table 14 (typed_record)
- codeunit/Codeunit7313.txt:332 WhseActivLine.VALIDATE => Table 5767 (typed_record)
- codeunit/Codeunit7313.txt:345 WhseActivLine.TESTFIELD => Table 5767 (typed_record)
- codeunit/Codeunit7313.txt:390 WhseActivHeader.VALIDATE => Table 5766 (typed_record)
- codeunit/Codeunit7313.txt:397 WhseActivHeader.INSERT => Table 5766 (typed_record)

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
- codeunit/Codeunit7313.txt:345 [if_true @344] "Serial No." <> '' => WhseActivLine.TESTFIELD("Qty. per Unit of Measure",1);
- codeunit/Codeunit7313.txt:782 [if_true @781] Location."Directed Put-away and Pick" => Quantity := "Qty. Cross-Docked (Base)" / PutAwayItemUOM."Qty. per Unit of Measure"
- codeunit/Codeunit7313.txt:784 [if_false @781] Location."Directed Put-away and Pick" => Quantity := "Qty. Cross-Docked";
- codeunit/Codeunit7313.txt:805 [if_true @804] Location."Directed Put-away and Pick" => Quantity := ("Qty. (Base)" - "Qty. Cross-Docked (Base)") / PutAwayItemUOM."Qty. per Unit of Measure"
- codeunit/Codeunit7313.txt:807 [if_false @804] Location."Directed Put-away and Pick" => Quantity := Quantity - "Qty. Cross-Docked";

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
### Conditional Branch (1302)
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
### Record Delete (2)
- codeunit/Codeunit7307.txt:183 DELETE(TRUE)
- codeunit/Codeunit7307.txt:183 DELETE(TRUE)
### Record Insert (2)
- codeunit/Codeunit7313.txt:397 WhseActivHeader.INSERT(TRUE);
- codeunit/Codeunit7313.txt:397 WhseActivHeader.INSERT(TRUE);
### Record Update (123)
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
### State Transition (42)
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
### Transaction Boundary (13)
- codeunit/Codeunit7307.txt:193 COMMIT;
- codeunit/Codeunit5763.txt:114 COMMIT;
- codeunit/Codeunit5763.txt:129 COMMIT;
- codeunit/Codeunit5760.txt:96 COMMIT;
- codeunit/Codeunit5760.txt:108 COMMIT;
- codeunit/Codeunit7307.txt:193 COMMIT;
- codeunit/Codeunit7307.txt:1658 COMMIT;
- codeunit/Codeunit5763.txt:114 COMMIT;
- codeunit/Codeunit5763.txt:129 COMMIT;
- codeunit/Codeunit5760.txt:96 COMMIT;
- codeunit/Codeunit5760.txt:108 COMMIT;
- codeunit/Codeunit7313.txt:398 COMMIT;
- codeunit/Codeunit7313.txt:398 COMMIT;
### Validation (109)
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
- Codeunit 7301:257 → Codeunit 7301.GetItem (local)
- Codeunit 7301:277 → Codeunit 7301.InsertWhseReg (local)
- Codeunit 7301:309 → Codeunit 7301.GetBin (local)
- Codeunit 7301:332 → Codeunit 7301.DeleteDefaultBinContent (local)
- Codeunit 7301:435 → Codeunit 7301.GetItem (local)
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

## Source-order evidence links
- Adjacent source observations (not CFG or runtime reachability): 2300

## Source traversal limitations
- Traversal truncated: false
- Unresolved targets: 0
- Discovered procedures in loaded objects: 159
- Visited procedures: 159
- Pending nodes at cap: 0
- Source statements line-verified: 2440
- Invalid source evidence: 0
- Variable-typed and event-based dispatch may not resolve statically.

## Coverage metrics
- Source nodes visited: 165
- Source call edges: 2581
- Source statements: 2440
- Unresolved source nodes: 0
- Discovered procedures: 159
- Visited procedures: 159
- Pending at cap: 0
- Source lines verified: 2440

# General Journal

Status: PARTIAL STATIC RECONSTRUCTION; source-line verification required.

## Provenance
Source commit: 5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d
Source ZIP SHA256: d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86
Global fingerprint: 9fe850b617324e1c45a9a997f1acaff553c0acfee077e0494468344452582607
Candidate fingerprint: dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f

## Candidate evidence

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

## Cross-object and local dispatch edges

## Source traversal limitations
- Traversal truncated: false
- Unresolved targets: 0
- Variable-typed and event-based dispatch may not resolve statically.

## Coverage metrics
- Source nodes visited: 2
- Source call edges: 0
- Source statements: 298
- Unresolved source nodes: 0

# General Journal

Status: PARTIAL SOURCE-LEVEL RECONSTRUCTION; full control-flow coverage and runtime verification pending.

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

### Codeunit 22 / object scope
Source: codeunit/Codeunit22.txt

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
- Codeunit 12:135 -> Codeunit 12.InitAmounts -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 211, static_callee_source_effect_not_execution)
- Codeunit 12:185 -> Codeunit 12.PostGLAcc -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 753, static_callee_source_effect_not_execution)
- Codeunit 12:187 -> Codeunit 12.PostCust -> Table 18.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 796, static_callee_source_effect_not_execution)
- Codeunit 12:189 -> Codeunit 12.PostVend -> Table 23.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 876, static_callee_source_effect_not_execution)
- Codeunit 12:191 -> Codeunit 12.PostBankAcc -> Table 270.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 946, static_callee_source_effect_not_execution)
- Codeunit 12:191 -> Codeunit 12.PostBankAcc -> Table 270.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 948, static_callee_source_effect_not_execution)
- Codeunit 12:191 -> Codeunit 12.PostBankAcc -> Table 270.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 953, static_callee_source_effect_not_execution)
- Codeunit 12:191 -> Codeunit 12.PostBankAcc -> Table 277.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1041, static_callee_source_effect_not_execution)
- Codeunit 12:195 -> Codeunit 12.PostICPartner -> Table 413.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1135, static_callee_source_effect_not_execution)
- Codeunit 12:195 -> Codeunit 12.PostICPartner -> Table 413.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1138, static_callee_source_effect_not_execution)
- Codeunit 12:748 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1351, static_callee_source_effect_not_execution)
- Codeunit 12:748 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1352, static_callee_source_effect_not_execution)
- Codeunit 12:1065 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1351, static_callee_source_effect_not_execution)
- Codeunit 12:1065 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1352, static_callee_source_effect_not_execution)
- Codeunit 12:1088 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: "Original General Journal Line")] (target source line 1351, static_callee_source_effect_not_execution)
- Codeunit 12:1088 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: "Original General Journal Line")] (target source line 1352, static_callee_source_effect_not_execution)
- Codeunit 12:1091 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_false: "Original General Journal Line")] (target source line 1351, static_callee_source_effect_not_execution)
- Codeunit 12:1091 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_false: "Original General Journal Line")] (target source line 1352, static_callee_source_effect_not_execution)
- Codeunit 12:1208 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4372, static_callee_source_effect_not_execution)
- Codeunit 12:1208 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4373, static_callee_source_effect_not_execution)
- Codeunit 12:1208 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4374, static_callee_source_effect_not_execution)
- Codeunit 12:1227 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4372, static_callee_source_effect_not_execution)
- Codeunit 12:1227 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4373, static_callee_source_effect_not_execution)
- Codeunit 12:1227 -> Codeunit 12.GetCurrencyExchRate -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4374, static_callee_source_effect_not_execution)
- Codeunit 12:1381 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: UseAmtAddCurr)] (target source line 1351, static_callee_source_effect_not_execution)
- Codeunit 12:1381 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: UseAmtAddCurr)] (target source line 1352, static_callee_source_effect_not_execution)
- Codeunit 12:1383 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_false: UseAmtAddCurr)] (target source line 1351, static_callee_source_effect_not_execution)
- Codeunit 12:1383 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_false: UseAmtAddCurr)] (target source line 1352, static_callee_source_effect_not_execution)
- Codeunit 12:1394 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1351, static_callee_source_effect_not_execution)
- Codeunit 12:1394 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1352, static_callee_source_effect_not_execution)
- Codeunit 12:1424 -> Codeunit 12.HandleAddCurrResidualGLEntry -> Table 15.TESTFIELD [guards: (if_true: CalcAddCurrResiduals)] (target source line 4346, static_callee_source_effect_not_execution)
- Codeunit 12:1424 -> Codeunit 12.HandleAddCurrResidualGLEntry -> Table 15.TESTFIELD [guards: (if_true: CalcAddCurrResiduals)] (target source line 4347, static_callee_source_effect_not_execution)
- Codeunit 12:1432 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: UseAmountAddCurr)] (target source line 1351, static_callee_source_effect_not_execution)
- Codeunit 12:1432 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: UseAmountAddCurr)] (target source line 1352, static_callee_source_effect_not_execution)
- Codeunit 12:1434 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_false: UseAmountAddCurr)] (target source line 1351, static_callee_source_effect_not_execution)
- Codeunit 12:1434 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_false: UseAmountAddCurr)] (target source line 1352, static_callee_source_effect_not_execution)
- Codeunit 12:1444 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1351, static_callee_source_effect_not_execution)
- Codeunit 12:1444 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1352, static_callee_source_effect_not_execution)
- Codeunit 12:1454 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1351, static_callee_source_effect_not_execution)
- Codeunit 12:1454 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1352, static_callee_source_effect_not_execution)
- Codeunit 12:1462 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1351, static_callee_source_effect_not_execution)
- Codeunit 12:1462 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1352, static_callee_source_effect_not_execution)
- Codeunit 12:1474 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1351, static_callee_source_effect_not_execution)
- Codeunit 12:1474 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1352, static_callee_source_effect_not_execution)
- Codeunit 12:1487 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1351, static_callee_source_effect_not_execution)
- Codeunit 12:1487 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1352, static_callee_source_effect_not_execution)
- Codeunit 12:2356 -> Codeunit 12.PrepareTempCustLedgEntry -> Table 21.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 2528, static_callee_source_effect_not_execution)
- Codeunit 12:2738 -> Codeunit 12.PostDtldCustVATAdjustment -> Table 325.TESTFIELD [guards: (case_arm: "Entry Type" = "Entry Type"::"Payment Discount (VAT Adjustment)",
          "Entry Type"::"Payment Tolerance (VAT Adjustment)",
          "Entry Type"::"Payment Discount Tolerance (VAT Adjustment)") AND (if_true: Unapply)] (target source line 3329, static_callee_source_effect_not_execution)
- Codeunit 12:2874 -> Codeunit 12.PrepareTempVendLedgEntry -> Table 25.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3039, static_callee_source_effect_not_execution)
- Codeunit 12:3246 -> Codeunit 12.PostDtldVendVATAdjustment -> Table 325.TESTFIELD [guards: (case_arm: "Entry Type" = "Entry Type"::"Payment Discount (VAT Adjustment)",
          "Entry Type"::"Payment Tolerance (VAT Adjustment)",
          "Entry Type"::"Payment Discount Tolerance (VAT Adjustment)") AND (if_true: Unapply)] (target source line 3364, static_callee_source_effect_not_execution)
- Codeunit 12:3246 -> Codeunit 12.PostDtldVendVATAdjustment -> Table 325.TESTFIELD [guards: (case_arm: "Entry Type" = "Entry Type"::"Payment Discount (VAT Adjustment)",
          "Entry Type"::"Payment Tolerance (VAT Adjustment)",
          "Entry Type"::"Payment Discount Tolerance (VAT Adjustment)") AND (if_true: Unapply)] (target source line 3371, static_callee_source_effect_not_execution)
- Codeunit 12:3682 -> Codeunit 12.PostUnapply -> Table 254.TESTFIELD [guards: (if_true: DtldCustLedgEntry."Transaction No." <> 0)] (target source line 4001, static_callee_source_effect_not_execution)
- Codeunit 12:3829 -> Codeunit 12.PostUnapply -> Table 254.TESTFIELD [guards: (if_true: DtldVendLedgEntry."Transaction No." <> 0)] (target source line 4001, static_callee_source_effect_not_execution)
- Codeunit 12:3934 -> Codeunit 12.CalcAddCurrForUnapplication -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4041, static_callee_source_effect_not_execution)
- Codeunit 12:3956 -> Codeunit 12.CalcAddCurrForUnapplication -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4041, static_callee_source_effect_not_execution)
- Codeunit 12:3996 -> Codeunit 12.CalcAddCurrForUnapplication -> Table 4.TESTFIELD [guards: (if_true: VATEntry.FINDSET) AND (if_true: VATEntry."Unrealized VAT Entry No." <> 0) AND (if_false: VATPostingSetup."VAT Calculation Type" IN
                 [VATPostingSetup."VAT Calculation Type"::"Normal VAT",
                  VATPostingSetup."VAT Calculation Type"::"Full VAT"]) AND (if_true: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT")] (target source line 4041, static_callee_source_effect_not_execution)
- Codeunit 12:3999 -> Codeunit 12.CalcAddCurrForUnapplication -> Table 4.TESTFIELD [guards: (if_true: VATEntry.FINDSET) AND (if_true: VATEntry."Unrealized VAT Entry No." <> 0) AND (if_false: VATPostingSetup."VAT Calculation Type" IN
                 [VATPostingSetup."VAT Calculation Type"::"Normal VAT",
                  VATPostingSetup."VAT Calculation Type"::"Full VAT"]) AND (if_true: VATPostingSetup."VAT Calculation Type" = VATPostingSetup."VAT Calculation Type"::"Reverse Charge VAT")] (target source line 4041, static_callee_source_effect_not_execution)
- Codeunit 12:4688 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: NOT PostDtldAdjustment(
           GenJnlLine,GLEntry,AdjAmount,
           TotalAmountLCY,TotalAmountAddCurr,GLAccNo,
           GetAdjAmountOffset(TotalAmountLCY,TotalAmountAddCurr)))] (target source line 1351, static_callee_source_effect_not_execution)
- Codeunit 12:4688 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: NOT PostDtldAdjustment(
           GenJnlLine,GLEntry,AdjAmount,
           TotalAmountLCY,TotalAmountAddCurr,GLAccNo,
           GetAdjAmountOffset(TotalAmountLCY,TotalAmountAddCurr)))] (target source line 1352, static_callee_source_effect_not_execution)
- Codeunit 12:4700 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: (GenJnlLine."Bal. Account No." <> '') AND
         ((AdjAmount[ArrayIndex] <> 0) OR (AdjAmount[ArrayIndex + 1] <> 0)) AND
         ((TotalAmountLCY + AdjAmount[ArrayIndex] <> 0) OR (TotalAmountAddCurr + AdjAmount[ArrayIndex + 1] <> 0)))] (target source line 1351, static_callee_source_effect_not_execution)
- Codeunit 12:4700 -> Codeunit 12.InitGLEntry -> Table 15.TESTFIELD [guards: (if_true: (GenJnlLine."Bal. Account No." <> '') AND
         ((AdjAmount[ArrayIndex] <> 0) OR (AdjAmount[ArrayIndex + 1] <> 0)) AND
         ((TotalAmountLCY + AdjAmount[ArrayIndex] <> 0) OR (TotalAmountAddCurr + AdjAmount[ArrayIndex + 1] <> 0)))] (target source line 1352, static_callee_source_effect_not_execution)
- Codeunit 12:4860 -> Codeunit 12.CalcAddCurrForUnapplication -> Table 4.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 4041, static_callee_source_effect_not_execution)
- Codeunit 22:136 -> Codeunit 22.SetupSplitJnlLine -> Table 27.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3393, static_callee_source_effect_not_execution)
- Codeunit 22:136 -> Codeunit 22.SetupSplitJnlLine -> Table 27.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3405, static_callee_source_effect_not_execution)
- Codeunit 22:136 -> Codeunit 22.SetupSplitJnlLine -> Table 6502.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3406, static_callee_source_effect_not_execution)
- Codeunit 22:349 -> Codeunit 22.CheckItemTrackingOfComp -> Table 83.TESTFIELD [guards: (if_true: FINDSET) AND (if_true: LastLoop) AND (if_true: TempHandlingSpecification.FINDSET)] (target source line 4561, static_callee_source_effect_not_execution)
- Codeunit 22:349 -> Codeunit 22.CheckItemTrackingOfComp -> Table 83.TESTFIELD [guards: (if_true: FINDSET) AND (if_true: LastLoop) AND (if_true: TempHandlingSpecification.FINDSET)] (target source line 4563, static_callee_source_effect_not_execution)
- Codeunit 22:362 -> Codeunit 22.CheckItemTrackingOfComp -> Table 83.TESTFIELD [guards: (if_true: FINDSET) AND (if_false: LastLoop) AND (if_false: TempHandlingSpecification.FINDFIRST)] (target source line 4561, static_callee_source_effect_not_execution)
- Codeunit 22:362 -> Codeunit 22.CheckItemTrackingOfComp -> Table 83.TESTFIELD [guards: (if_true: FINDSET) AND (if_false: LastLoop) AND (if_false: TempHandlingSpecification.FINDFIRST)] (target source line 4563, static_callee_source_effect_not_execution)
- Codeunit 22:482 -> Codeunit 22.ApplyCapNeed -> Table 5410.MODIFYALL [guards: (if_false: "Item Shpt. Entry No." <> 0) AND (if_true: ProdOrderRtngLine.FINDFIRST)] (target source line 699, static_callee_source_effect_not_execution)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1474, static_callee_source_effect_not_execution)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1475, static_callee_source_effect_not_execution)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1485, static_callee_source_effect_not_execution)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1520, static_callee_source_effect_not_execution)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1521, static_callee_source_effect_not_execution)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1522, static_callee_source_effect_not_execution)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1537, static_callee_source_effect_not_execution)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1538, static_callee_source_effect_not_execution)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1540, static_callee_source_effect_not_execution)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1541, static_callee_source_effect_not_execution)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1544, static_callee_source_effect_not_execution)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1545, static_callee_source_effect_not_execution)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1549, static_callee_source_effect_not_execution)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1551, static_callee_source_effect_not_execution)
- Codeunit 22:956 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1564, static_callee_source_effect_not_execution)
- Codeunit 22:1089 -> Codeunit 22.PostFlushedConsump -> Table 27.TESTFIELD [guards: (if_true: FINDSET)] (target source line 1122, static_callee_source_effect_not_execution)
- Codeunit 22:1169 -> Codeunit 22.SetupSplitJnlLine -> Table 27.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3393, static_callee_source_effect_not_execution)
- Codeunit 22:1169 -> Codeunit 22.SetupSplitJnlLine -> Table 27.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3405, static_callee_source_effect_not_execution)
- Codeunit 22:1169 -> Codeunit 22.SetupSplitJnlLine -> Table 6502.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 3406, static_callee_source_effect_not_execution)
- Codeunit 22:1312 -> Codeunit 22.UpdateValuedByAverageCost -> Table 5802.MODIFYALL [guards: (if_true: Item."Costing Method" = Item."Costing Method"::Average) AND (if_true: Application.Fixed)] (target source line 4396, static_callee_source_effect_not_execution)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1474, static_callee_source_effect_not_execution)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1475, static_callee_source_effect_not_execution)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1485, static_callee_source_effect_not_execution)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1520, static_callee_source_effect_not_execution)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1521, static_callee_source_effect_not_execution)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1522, static_callee_source_effect_not_execution)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1537, static_callee_source_effect_not_execution)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1538, static_callee_source_effect_not_execution)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1540, static_callee_source_effect_not_execution)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1541, static_callee_source_effect_not_execution)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1544, static_callee_source_effect_not_execution)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1545, static_callee_source_effect_not_execution)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1549, static_callee_source_effect_not_execution)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1551, static_callee_source_effect_not_execution)
- Codeunit 22:1380 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 1564, static_callee_source_effect_not_execution)
- Codeunit 22:1384 -> Codeunit 22.GetValuationDate -> Table 5802.MODIFYALL [guards: (if_true: ApplyWith <> 0) AND (if_false: CostApplication)] (target source line 2966, static_callee_source_effect_not_execution)
- Codeunit 22:1391 -> Codeunit 22.UpdateValuedByAverageCost -> Table 5802.MODIFYALL [guards: (if_true: ApplyWith <> 0) AND (if_true: ItemApplnEntry.Fixed AND (ItemApplnEntry.CostReceiver <> 0)) AND (if_true: Item.GET(ItemLedgEntry."Item No.")) AND (if_true: Item."Costing Method" = Item."Costing Method"::Average)] (target source line 4396, static_callee_source_effect_not_execution)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1474, static_callee_source_effect_not_execution)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1475, static_callee_source_effect_not_execution)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1485, static_callee_source_effect_not_execution)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1520, static_callee_source_effect_not_execution)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1521, static_callee_source_effect_not_execution)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1522, static_callee_source_effect_not_execution)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1537, static_callee_source_effect_not_execution)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1538, static_callee_source_effect_not_execution)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1540, static_callee_source_effect_not_execution)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1541, static_callee_source_effect_not_execution)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1544, static_callee_source_effect_not_execution)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1545, static_callee_source_effect_not_execution)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1549, static_callee_source_effect_not_execution)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1551, static_callee_source_effect_not_execution)
- Codeunit 22:1397 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_false: ApplyWith <> 0)] (target source line 1564, static_callee_source_effect_not_execution)
- Codeunit 22:1401 -> Codeunit 22.GetValuationDate -> Table 5802.MODIFYALL [guards: (if_false: ApplyWith <> 0)] (target source line 2966, static_callee_source_effect_not_execution)
- Codeunit 22:1560 -> Codeunit 22.MoveApplication -> Table 32.TESTFIELD [guards: (if_true: StartApplication) AND (if_true: ItemLedgEntry."Applies-to Entry" <> 0) AND (if_true: FirstApplication) AND (if_true: NOT (OldItemLedgEntry.Open AND
                       (ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") >=
                        ABS(ItemLedgEntry."Remaining Quantity" - ItemLedgEntry."Reserved Quantity")))) AND (if_true: (ABS(OldItemLedgEntry."Remaining Quantity" - OldItemLedgEntry."Reserved Quantity") <=
                     ABS(ItemLedgEntry."Remaining Quantity" - ItemLedgEntry."Reserved Quantity")))] (target source line 4287, static_callee_source_effect_not_execution)
- Codeunit 22:1717 -> Codeunit 22.GetValuationDate -> Table 5802.MODIFYALL [guards: no_enclosing_branch_identified] (target source line 2966, static_callee_source_effect_not_execution)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1474, static_callee_source_effect_not_execution)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1475, static_callee_source_effect_not_execution)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1485, static_callee_source_effect_not_execution)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1520, static_callee_source_effect_not_execution)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1521, static_callee_source_effect_not_execution)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1522, static_callee_source_effect_not_execution)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1537, static_callee_source_effect_not_execution)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1538, static_callee_source_effect_not_execution)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1540, static_callee_source_effect_not_execution)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1541, static_callee_source_effect_not_execution)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1544, static_callee_source_effect_not_execution)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1545, static_callee_source_effect_not_execution)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1549, static_callee_source_effect_not_execution)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1551, static_callee_source_effect_not_execution)
- Codeunit 22:1807 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: no_enclosing_branch_identified] (target source line 1564, static_callee_source_effect_not_execution)
- Codeunit 22:2771 -> Codeunit 22.UpdateValuationDate -> Table 5802.MODIFYALL [guards: no_enclosing_branch_identified] (target source line 3044, static_callee_source_effect_not_execution)
- Codeunit 22:2991 -> Codeunit 22.UpdateValuationDate -> Table 5802.MODIFYALL [guards: (if_true: DirCostValueEntry."Valuation Date" < FromValuationDate)] (target source line 3044, static_callee_source_effect_not_execution)
- Codeunit 22:3019 -> Codeunit 22.UpdateValuationDate -> Table 5802.MODIFYALL [guards: (if_true: DirCostValueEntry."Valuation Date" < FromValuationDate)] (target source line 3044, static_callee_source_effect_not_execution)
- Codeunit 22:3026 -> Codeunit 22.UpdateValuationDate -> Table 5802.MODIFYALL [guards: (if_false: DirCostValueEntry."Valuation Date" < FromValuationDate) AND (if_true: FromValuationDate < DirCostValueEntry."Valuation Date")] (target source line 3044, static_callee_source_effect_not_execution)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6504.TESTFIELD [guards: (if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (target source line 3947, static_callee_source_effect_not_execution)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6504.TESTFIELD [guards: (if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (target source line 3951, static_callee_source_effect_not_execution)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6504.TESTFIELD [guards: (if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (target source line 3957, static_callee_source_effect_not_execution)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6504.TESTFIELD [guards: (if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (target source line 3962, static_callee_source_effect_not_execution)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6505.TESTFIELD [guards: (if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (target source line 3969, static_callee_source_effect_not_execution)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6505.TESTFIELD [guards: (if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (target source line 3973, static_callee_source_effect_not_execution)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6505.TESTFIELD [guards: (if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (target source line 3979, static_callee_source_effect_not_execution)
- Codeunit 22:3462 -> Codeunit 22.CheckItemTrackingInfo -> Table 6505.TESTFIELD [guards: (if_true: NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) AND (if_false: DisableItemTracking)] (target source line 3984, static_callee_source_effect_not_execution)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1474, static_callee_source_effect_not_execution)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1475, static_callee_source_effect_not_execution)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 83.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1485, static_callee_source_effect_not_execution)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1520, static_callee_source_effect_not_execution)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1521, static_callee_source_effect_not_execution)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1522, static_callee_source_effect_not_execution)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1537, static_callee_source_effect_not_execution)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1538, static_callee_source_effect_not_execution)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1540, static_callee_source_effect_not_execution)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1541, static_callee_source_effect_not_execution)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1544, static_callee_source_effect_not_execution)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1545, static_callee_source_effect_not_execution)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1549, static_callee_source_effect_not_execution)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1551, static_callee_source_effect_not_execution)
- Codeunit 22:3778 -> Codeunit 22.ApplyItemLedgEntry -> Table 32.TESTFIELD [guards: (if_true: NOT ItemJnlLine.IsATOCorrection)] (target source line 1564, static_callee_source_effect_not_execution)

## Callsite path conditions (static branch containment only)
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
- Codeunit 7301:52 -> Codeunit 7301.InitWhseEntry [(if_true: "From Bin Code" <> '')] (static containment, satisfiability unknown)
- Codeunit 7301:54 -> Codeunit 7301.InsertWhseEntry [(if_true: "From Bin Code" <> '') AND (if_true: "To Bin Code" <> '')] (static containment, satisfiability unknown)
- Codeunit 7301:56 -> Codeunit 7301.InitWhseEntry [(if_true: "From Bin Code" <> '') AND (if_true: "To Bin Code" <> '')] (static containment, satisfiability unknown)
- Codeunit 7301:59 -> Codeunit 7301.InitWhseEntry [(if_false: "From Bin Code" <> '')] (static containment, satisfiability unknown)
- Codeunit 7301:147 -> Codeunit 7301.InsertToBinContent [(if_true: Sign > 0) AND (if_true: BinCode <> Location."Adjustment Bin Code") AND (if_true: NOT ToBinContent.GET(
                 "Location Code",BinCode,"Item No.","Variant Code","Unit of Measure Code"))] (static containment, satisfiability unknown)
- Codeunit 7301:150 -> Codeunit 7301.UpdateDefaultBinContent [(if_true: Sign > 0) AND (if_true: BinCode <> Location."Adjustment Bin Code") AND (if_false: NOT ToBinContent.GET(
                 "Location Code",BinCode,"Item No.","Variant Code","Unit of Measure Code")) AND (if_true: Location."Default Bin Selection" = Location."Default Bin Selection"::"Last-Used Bin")] (static containment, satisfiability unknown)
- Codeunit 7301:154 -> Codeunit 7301.DeleteFromBinContent [(if_false: Sign > 0) AND (if_true: BinCode <> Location."Adjustment Bin Code")] (static containment, satisfiability unknown)
- Codeunit 7301:193 -> Codeunit 7301.RegisterRoundResidual [(if_true: FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) AND (if_true: WhseEntry2."Qty. (Base)" + "Qty. (Base)" <> 0)] (static containment, satisfiability unknown)
- Codeunit 7301:332 -> Codeunit 7301.DeleteDefaultBinContent [(if_true: NOT Location."Directed Put-away and Pick") AND (if_true: WMSMgt.CheckDefaultBin("Item No.","Variant Code","Location Code","Bin Code")) AND (if_true: Location."Default Bin Selection" = Location."Default Bin Selection"::"Last-Used Bin")] (static containment, satisfiability unknown)

## Cross-object OnRun entrypoint source (static, not transitive reachability)
- Codeunit 22:552 -> Codeunit 7301 [OnRun: not_found_or_unverified]
- Codeunit 22:654 -> Codeunit 7301 [OnRun: not_found_or_unverified]
- Codeunit 7301:243 -> Codeunit 7301 [OnRun: not_found_or_unverified]

## OnRun bounded local-call effects (static reachability only)
- Codeunit 22:552 -> Codeunit 7301 [coverage: entrypoint_not_verified, gaps: []]
- Codeunit 22:654 -> Codeunit 7301 [coverage: entrypoint_not_verified, gaps: []]
- Codeunit 7301:243 -> Codeunit 7301 [coverage: entrypoint_not_verified, gaps: []]

## Cross-object dispatch to target record inventory (not proven execution)

## Local callsite to callee record effects (static evidence only)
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

## Typed record operations (explicit receivers only)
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

## Branch-associated source effects (static containment, not executed paths)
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
- codeunit/Codeunit7301.txt:100 [if_true @99] Location."Directed Put-away and Pick" => WhseEntry.Quantity := "Qty. (Absolute)" * Sign;
- codeunit/Codeunit7301.txt:104 [if_false @99] Location."Directed Put-away and Pick" => WhseEntry.Quantity := "Qty. (Absolute, Base)" * Sign;
- codeunit/Codeunit7301.txt:265 [if_true @264] WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.") => ERROR(Text001,"Serial No.");
- codeunit/Codeunit7301.txt:270 [if_true @267] ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt.") => TESTFIELD("Expiration Date");
- codeunit/Codeunit7301.txt:273 [if_true @272] (ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate) => TESTFIELD("Expiration Date",ExistingExpDate)

## Procedure-local source order (not runtime execution order)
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
### Conditional Branch (1218)
- codeunit/Codeunit12.txt:124 IF EmptyLine THEN BEGIN
- codeunit/Codeunit12.txt:129 IF CheckLine THEN BEGIN
- codeunit/Codeunit12.txt:130 IF OverrideDimErr THEN
- codeunit/Codeunit12.txt:137 IF "Bill-to/Pay-to No." = '' THEN
- codeunit/Codeunit12.txt:138 CASE TRUE OF
- codeunit/Codeunit12.txt:144 IF "Document Date" = 0D THEN
- codeunit/Codeunit12.txt:146 IF "Due Date" = 0D THEN
- codeunit/Codeunit12.txt:153 IF NextEntryNo = 0 THEN
- codeunit/Codeunit12.txt:155 ELSE
- codeunit/Codeunit12.txt:158 IF "Account No." <> '' THEN BEGIN
- codeunit/Codeunit12.txt:170 IF "Bal. Account No." <> '' THEN BEGIN
- codeunit/Codeunit12.txt:183 CASE "Account Type" OF
- codeunit/Codeunit12.txt:204 IF "Currency Code" = '' THEN BEGIN
- codeunit/Codeunit12.txt:209 END ELSE BEGIN
- codeunit/Codeunit12.txt:212 IF NOT "System-Created Entry" THEN BEGIN
- codeunit/Codeunit12.txt:219 IF "Additional-Currency Posting" = "Additional-Currency Posting"::None THEN BEGIN
- codeunit/Codeunit12.txt:220 IF Amount <> ROUND(Amount,Currency."Amount Rounding Precision") THEN
- codeunit/Codeunit12.txt:224 IF "Amount (LCY)" <> ROUND("Amount (LCY)") THEN
- codeunit/Codeunit12.txt:249 IF "Gen. Posting Type" <> 0 THEN BEGIN // None
- codeunit/Codeunit12.txt:252 CASE "VAT Posting" OF
- codeunit/Codeunit12.txt:256 CASE "VAT Calculation Type" OF
- codeunit/Codeunit12.txt:258 IF "VAT Difference" <> 0 THEN BEGIN
- codeunit/Codeunit12.txt:262 IF "Source Currency Code" = AddCurrencyCode THEN
- codeunit/Codeunit12.txt:264 ELSE
- codeunit/Codeunit12.txt:266 END ELSE BEGIN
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
### Record Insert (2)
- codeunit/Codeunit12.txt:2306 INSERT(TRUE);
- codeunit/Codeunit12.txt:2321 INSERT(TRUE);
### Record Update (13)
- codeunit/Codeunit12.txt:3008 VendLedgEntry.MODIFY(TRUE);
- codeunit/Codeunit22.txt:699 ProdOrderCapNeed.MODIFYALL("Allocated Time",0)
- codeunit/Codeunit22.txt:1140 VALIDATE("Posting Date",PostingDate);
- codeunit/Codeunit22.txt:1145 VALIDATE("Order Line No.",ProdOrderLine."Line No.");
- codeunit/Codeunit22.txt:1146 VALIDATE("Item No.",ProdOrderComp."Item No.");
- codeunit/Codeunit22.txt:1147 VALIDATE("Prod. Order Comp. Line No.",ProdOrderComp."Line No.");
- codeunit/Codeunit22.txt:1148 VALIDATE("Unit of Measure Code",ProdOrderComp."Unit of Measure Code");
- codeunit/Codeunit22.txt:1150 VALIDATE(Quantity,QtyToPost);
- codeunit/Codeunit22.txt:1151 VALIDATE("Unit Cost",ProdOrderComp."Unit Cost");
- codeunit/Codeunit22.txt:2215 MODIFYALL("Output Completely Invd. Date",PostingDate);
- codeunit/Codeunit22.txt:2966 OldValueEntry.MODIFYALL("Valuation Date",ValueEntry."Valuation Date");
- codeunit/Codeunit22.txt:3044 ToValueEntry2.MODIFYALL("Valuation Date",FromValuationDate);
- codeunit/Codeunit22.txt:4396 ValueEntry.MODIFYALL("Valued By Average Cost",ValuedByAverage);
### State Transition (21)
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
- codeunit/Codeunit22.txt:4885 Ownership.Quantity := -"Quantity (Base)";
- codeunit/Codeunit22.txt:4887 Ownership.Quantity := "Quantity (Base)";
- codeunit/Codeunit22.txt:4898 Ownership.Quantity := -"Quantity (Base)";
- codeunit/Codeunit22.txt:4900 Ownership.Quantity := "Quantity (Base)";
- codeunit/Codeunit7301.txt:100 WhseEntry.Quantity := "Qty. (Absolute)" * Sign;
- codeunit/Codeunit7301.txt:104 WhseEntry.Quantity := "Qty. (Absolute, Base)" * Sign;
- codeunit/Codeunit7301.txt:228 WhseJnlLine2.Quantity := 0;
### Validation (161)
- codeunit/Codeunit12.txt:211 Currency.TESTFIELD("Amount Rounding Precision");
- codeunit/Codeunit12.txt:251 TESTFIELD("VAT Calculation Type",VATPostingSetup."VAT Calculation Type");
- codeunit/Codeunit12.txt:314 VATPostingSetup.TESTFIELD("Sales VAT Account");
- codeunit/Codeunit12.txt:315 TESTFIELD("Account No.",VATPostingSetup."Sales VAT Account");
- codeunit/Codeunit12.txt:319 VATPostingSetup.TESTFIELD("Purchase VAT Account");
- codeunit/Codeunit12.txt:320 TESTFIELD("Account No.",VATPostingSetup."Purchase VAT Account");
- codeunit/Codeunit12.txt:753 GLAcc.TESTFIELD("Direct Posting",TRUE);
- codeunit/Codeunit12.txt:756 ERROR(
- codeunit/Codeunit12.txt:796 Cust.TESTFIELD("Customer Posting Group");
- codeunit/Codeunit12.txt:824 TESTFIELD("Currency Factor");
- codeunit/Codeunit12.txt:876 Vend.TESTFIELD("Vendor Posting Group");
- codeunit/Codeunit12.txt:904 TESTFIELD("Currency Factor");
- codeunit/Codeunit12.txt:946 BankAcc.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit12.txt:948 BankAcc.TESTFIELD("Currency Code",'')
- codeunit/Codeunit12.txt:951 TESTFIELD("Currency Code",BankAcc."Currency Code");
- codeunit/Codeunit12.txt:953 BankAcc.TESTFIELD("Bank Acc. Posting Group");
- codeunit/Codeunit12.txt:983 ERROR(BankPaymentTypeMustNotBeFilledErr);
- codeunit/Codeunit12.txt:987 TESTFIELD("Check Printed",TRUE);
- codeunit/Codeunit12.txt:1007 ERROR(DocNoMustBeEnteredErr,"Bank Payment Type");
- codeunit/Codeunit12.txt:1026 ERROR(CheckAlreadyExistsErr,"Document No.");
- codeunit/Codeunit12.txt:1041 BankAccPostingGr.TESTFIELD("G/L Bank Account No.");
- codeunit/Codeunit12.txt:1135 ICPartner.TESTFIELD("Receivables Account");
- codeunit/Codeunit12.txt:1138 ICPartner.TESTFIELD("Payables Account");
- codeunit/Codeunit12.txt:1351 GLAcc.TESTFIELD(Blocked,FALSE);
- codeunit/Codeunit12.txt:1352 GLAcc.TESTFIELD("Account Type",GLAcc."Account Type"::Posting);
- Further observations appear in source-level reconstruction above.

## Cross-object and local dispatch edges
- Codeunit 12:29 → Codeunit 12.RunWithCheck (local)
- Codeunit 22:28 → Codeunit 22.RunWithCheck (local)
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

## Source-order evidence links
- Adjacent source observations (not CFG or runtime reachability): 1663

## Source traversal limitations
- Traversal truncated: false
- Unresolved targets: 0
- Discovered procedures in loaded objects: 284
- Visited procedures: 284
- Pending nodes at cap: 0
- Source statements line-verified: 1882
- Invalid source evidence: 0
- Variable-typed and event-based dispatch may not resolve statically.

## Coverage metrics
- Source nodes visited: 287
- Source call edges: 2225
- Source statements: 1882
- Unresolved source nodes: 0
- Discovered procedures: 284
- Visited procedures: 284
- Pending at cap: 0
- Source lines verified: 1882

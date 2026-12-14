# NAV Business Process: Report 50310

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50310`
- Maximum call depth: `5`
- Procedures discovered: `28`
- CALL edges: `31`
- Procedures with condition analysis: `28`
- Table metadata loaded: `160`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 28 |
| Call edges | 31 |
| Tables referenced | 159 |
| Unresolved call targets | 0 |
| Table usage DELETE | 2 |
| Table usage DELETEALL | 37 |
| Table usage INSERT | 35 |
| Table usage MODIFY | 32 |
| Table usage MODIFYALL | 3 |
| Table usage READ | 835 |
| Table usage REF | 33 |
| Table usage RELATION | 229 |
| Table usage VALIDATE | 157 |
| Table usage VAR | 747 |
| Table usage WRITE | 109 |
| Source effect commit | 1 |
| Source effect error | 4 |
| Source effect exit | 18 |
| Source effect message | 3 |
| Source effect record_calculation | 1 |
| Source effect record_filter | 12 |
| Source effect record_lookup | 10 |
| Source effect record_validation | 34 |
| Source effect record_write | 9 |

## 3. Procedure call paths

### Report 50310.InitializeRequest

- Depth: 0
- Call path: Report 50310.InitializeRequest
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50310.LookupDocNo

- Depth: 0
- Call path: Report 50310.LookupDocNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50310.txt:164` — `FromSalesHeader.SETRANGE("Document Type",CopyDocMgt.SalesHeaderDocType(DocType));`
- **record_filter** — IF (ProformaInvHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50310.txt:166` — `FromSalesHeader.SETFILTER("No.",'<>%1',ProformaInvHeader."No.");`

---

### Report 50310.SetProformaInvHeader

- Depth: 0
- Call path: Report 50310.SetProformaInvHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50310.txt:132` — `NewProformaInvHeader.TESTFIELD("No.");`

---

### Report 50310.ValidateDocNo

- Depth: 0
- Call path: Report 50310.ValidateDocNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (DocNo = '') ELSE → IF (FromSalesHeader."No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50310.txt:143` — `FromSalesHeader.GET(CopyDocMgt.SalesHeaderDocType(DocType),DocNo);`

---

### Report 50310.ValidateIncludeHeader

- Depth: 0
- Call path: Report 50310.ValidateIncludeHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.CopySalesDocToProforma

- Depth: 1
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50004 | DELETEALL | 1 |
| Table 50003 | MODIFY | 2 |
| Table 18 | READ | 2 |
| Table 36 | READ | 2 |
| Table 37 | READ | 5 |
| Table 50004 | READ | 6 |
| Table 50003 | WRITE | 2 |
| Table 50004 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (FromDocNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5322` — `ERROR(Text000);`
- **record_lookup** — CASE (FromDocType) = SalesDocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5329` — `FromSalesHeader.GET(SalesHeaderDocType(FromDocType),FromDocNo);`
- **error** — CASE (FromDocType) = SalesDocType::Order → IF ((FromSalesHeader."Document Type" = "Document Type") AND
                 (FromSalesHeader."No." = "No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5338` — `ERROR(Text001,"Document Type","No.");`
- **record_calculation** — CASE (FromDocType) = SalesDocType::Order → IF ("Document Type" <= "Document Type"::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5341` — `FromSalesHeader.CALCFIELDS("Amount Including VAT");`
- **record_filter** — IF (CreateToHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5355` — `ToProformaInvLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (CreateToHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5356` — `ToProformaInvLine.SETRANGE("Document No.","No.");`
- **record_filter** — IF (CreateToHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5358` — `ToProformaInvLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (CreateToHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5359` — `ToProformaInvLine.SETRANGE("Document No.","No.");`
- **commit** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (NOT ToProformaInvLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5362` — `COMMIT;`
- **exit** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (NOT ToProformaInvLine.ISEMPTY) THEN → IF (NOT
                 CONFIRM(
                   Text002 +
                   Text003,TRUE,
                   "Document Type","No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5369` — `EXIT;`
- **record_write** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (NOT ToProformaInvLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5370` — `ToProformaInvLine.DELETEALL(TRUE);`
- **record_filter** — CASE (FromDocType) = SalesDocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5429` — `FromSalesLine.RESET;`
- **record_filter** — CASE (FromDocType) = SalesDocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5430` — `FromSalesLine.SETRANGE("Document Type",FromSalesHeader."Document Type");`
- **record_filter** — CASE (FromDocType) = SalesDocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5431` — `FromSalesLine.SETRANGE("Document No.",FromSalesHeader."No.");`
- **record_filter** — CASE (FromDocType) = SalesDocType::Order → IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5433` — `FromSalesLine.SETFILTER(Quantity,'<=0');`
- **record_write** — IF (ReleaseDocument) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5466` — `ToProformaInvHeader.MODIFY;`
- **record_write** — IF (ReleaseDocument) ELSE → IF ((FromDocType = SalesDocType::Order) AND (NOT IncludeHeader) AND (NOT RecalculateLines)) THEN → IF (FromSalesHeader.Status = FromSalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5472` — `ToProformaInvHeader.MODIFY;`
- **message** — CASE (TRUE) = MissingExCostRevLink AND (LinesNotCopied <> 0) (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5476` — `MESSAGE(Text019 + Text020 + Text004);`
- **message** — CASE (TRUE) = MissingExCostRevLink (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5478` — `MESSAGE(Text019);`
- **message** — CASE (TRUE) = LinesNotCopied <> 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5480` — `MESSAGE(Text004);`

---

### Codeunit 6620.SalesHeaderDocType

- Depth: 1
- Call path: Report 50310.LookupDocNo → Codeunit 6620.SalesHeaderDocType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — CASE (DocType) = SalesDocType::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:122` — `EXIT(SalesHeader."Document Type"::Quote);`
- **exit** — CASE (DocType) = SalesDocType::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:124` — `EXIT(SalesHeader."Document Type"::"Blanket Order");`
- **exit** — CASE (DocType) = SalesDocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:126` — `EXIT(SalesHeader."Document Type"::Order);`
- **exit** — CASE (DocType) = SalesDocType::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:128` — `EXIT(SalesHeader."Document Type"::Invoice);`
- **exit** — CASE (DocType) = SalesDocType::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:130` — `EXIT(SalesHeader."Document Type"::"Return Order");`
- **exit** — CASE (DocType) = SalesDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:132` — `EXIT(SalesHeader."Document Type"::"Credit Memo");`

---

### Codeunit 6620.SetProperties

- Depth: 1
- Call path: Report 50310 → Codeunit 6620.SetProperties
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.SkipCopyLine

- Depth: 1
- Call path: Report 50310 → Codeunit 6620.SkipCopyLine
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 379.ClearLineNumbers

- Depth: 2
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Codeunit 379.ClearLineNumbers
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit379.txt:37` — `LineNoBuffer.DELETEALL;`

---

### Codeunit 6620.CopyFieldsFromOldProformaInvHeader

- Depth: 2
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Codeunit 6620.CopyFieldsFromOldProformaInvHeader
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.CopyProformaInvLine

- Depth: 2
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Codeunit 6620.CopyProformaInvLine
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50004 | INSERT | 1 |
| Table 18 | READ | 1 |
| Table 311 | READ | 1 |
| Table 92 | READ | 1 |
| Table 50004 | VALIDATE | 9 |
| Table 50004 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProformaInvHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5516` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5519` — `SalesSetup.GET;`
- **record_lookup** — IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5521` — `CustPostingGroup.GET(Cust."Customer Posting Group");`
- **record_validation** — IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5522` — `CustPostingGroup.TESTFIELD("Invoice Rounding Account");`
- **exit** — IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND
         (FromSalesLine."Attached to Line No." <> 0) OR
         FromSalesLine."Prepayment Line" OR RoundingLineInserted) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5529` — `EXIT(FALSE);`
- **record_validation** — IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND
         (ToProformaInvLine."Document Type" IN [ToProformaInvLine."Document Type"::"Return Order",ToProformaInvLine."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5544` — `ToProformaInvLine.VALIDATE("Line Discount %");`
- **record_validation** — IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND
         (ToProformaInvLine."Document Type" IN [ToProformaInvLine."Document Type"::"Return Order",ToProformaInvLine."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5545` — `ToProformaInvLine.VALIDATE("Inv. Discount Amount",InvDiscountAmount);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5547` — `ToProformaInvLine.VALIDATE("Currency Code",FromSalesHeader."Currency Code");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5557` — `ToProformaInvLine.VALIDATE("Unit Price",FromSalesLine."Unit Price");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5558` — `ToProformaInvLine.VALIDATE("Line Discount %",FromSalesLine."Line Discount %");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5559-5561` — `ToProformaInvLine.VALIDATE(
            "Line Discount Amount",
            ROUND(FromSalesLine."Line Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5562-5564` — `ToProformaInvLine.VALIDATE(
            "Inv. Discount Amount",
            ROUND(FromSalesLine."Inv. Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5566` — `ToProformaInvLine.VALIDATE("Appl.-from Item Entry",FromSalesLine."Appl.-from Item Entry");`
- **record_validation** — IF (MoveNegLines AND (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5577` — `ToProformaInvLine.VALIDATE(Quantity,-FromSalesLine.Quantity);`
- **record_write** — IF (CopyThisLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5604` — `ToProformaInvLine.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5610` — `EXIT(TRUE);`

---

### Codeunit 6620.DeleteSalesLinesWithNegQty

- Depth: 2
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Codeunit 6620.DeleteSalesLinesWithNegQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (OnlyTest) THEN → IF (NOT FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:986` — `ERROR(Text008);`

---

### Codeunit 6620.GenerateAsmDataFromNonPosted

- Depth: 2
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Codeunit 6620.GenerateAsmDataFromNonPosted
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | READ | 4 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4358` — `TempAsmHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4359` — `AsmLine.SETRANGE("Document Type",AsmHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4360` — `AsmLine.SETRANGE("Document No.",AsmHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4364` — `TempAsmLine.INSERT;`

---

### Codeunit 6620.InitAsmCopyHandling

- Depth: 2
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Codeunit 6620.InitAsmCopyHandling
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4434` — `TempAsmHeader.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4435` — `TempAsmLine.DELETEALL;`

---

### Table 18.CheckBlockedCustOnDocs

- Depth: 2
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Table 18.CheckBlockedCustOnDocs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.AsmToOrderExists

- Depth: 2
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Table 37.AsmToOrderExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT ATOLink.AsmExistsForSalesLine(Rec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4902` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4903` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4903` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`

---

### Codeunit 6620.UpdateProformaInvLine

- Depth: 3
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Codeunit 6620.CopyProformaInvLine → Codeunit 6620.UpdateProformaInvLine
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 325 | READ | 1 |
| Table 50004 | VALIDATE | 19 |

**Source-level effects by branch**

- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5619` — `ToProformaInvLine.VALIDATE(Type,FromSalesLine.Type);`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5620` — `ToProformaInvLine.VALIDATE(Description,FromSalesLine.Description);`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5621` — `ToProformaInvLine.VALIDATE("Description 2",FromSalesLine."Description 2");`
- **record_lookup** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") THEN → IF (GLAcc."No." <> FromSalesLine."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5626` — `GLAcc.GET(FromSalesLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") THEN → IF (CopyThisLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5629` — `ToProformaInvLine.VALIDATE("No.",FromSalesLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5631` — `ToProformaInvLine.VALIDATE("No.",FromSalesLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5632` — `ToProformaInvLine.VALIDATE("Variant Code",FromSalesLine."Variant Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5633` — `ToProformaInvLine.VALIDATE("Location Code",FromSalesLine."Location Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5634` — `ToProformaInvLine.VALIDATE("Unit of Measure",FromSalesLine."Unit of Measure");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5635` — `ToProformaInvLine.VALIDATE("Unit of Measure Code",FromSalesLine."Unit of Measure Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5636` — `ToProformaInvLine.VALIDATE(Quantity,FromSalesLine.Quantity);`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) THEN → IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR
               (FromSalesHeader."Prices Including VAT" <> ToProformaInvHeader."Prices Including VAT")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5645` — `ToProformaInvLine.VALIDATE("Unit Price",FromSalesLine."Unit Price");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) THEN → IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR
               (FromSalesHeader."Prices Including VAT" <> ToProformaInvHeader."Prices Including VAT")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5646` — `ToProformaInvLine.VALIDATE("Line Discount %",FromSalesLine."Line Discount %");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) THEN → IF (ToProformaInvLine.Quantity <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5649` — `ToProformaInvLine.VALIDATE("Line Discount Amount",FromSalesLine."Line Discount Amount");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5651` — `ToProformaInvLine.VALIDATE("Work Type Code",FromSalesLine."Work Type Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF ((ToProformaInvLine."Document Type" = ToProformaInvLine."Document Type"::Order) AND
             (FromSalesLine."Purchasing Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5655` — `ToProformaInvLine.VALIDATE("Purchasing Code",FromSalesLine."Purchasing Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type = FromSalesLine.Type::" ") AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5658` — `ToProformaInvLine.VALIDATE("No.",FromSalesLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") ELSE → IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) THEN → IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5667` — `ToProformaInvLine.VALIDATE("Line Discount %",FromSalesLine."Line Discount %");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") ELSE → IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) THEN → IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5668-5669` — `ToProformaInvLine.VALIDATE(
              "Inv. Discount Amount",ROUND(FromSalesLine."Inv. Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") ELSE → IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5671` — `ToProformaInvLine.VALIDATE("Unit Cost (LCY)",FromSalesLine."Unit Cost (LCY)");`

---

### Table 18.CustBlockedErrorMessage

- Depth: 3
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Table 18.CheckBlockedCustOnDocs → Table 18.CustBlockedErrorMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table18.txt:1489` — `ERROR(Text006,Action,Cust2."No.",Cust2.Blocked);`

---

### Table 50004.SetProformaInvHeader

- Depth: 3
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Codeunit 6620.CopyProformaInvLine → Table 50004.SetProformaInvHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (ProformaInvHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50004.txt:1106` — `ProformaInvHeader.TESTFIELD("Currency Factor");`
- **record_lookup** — IF (ProformaInvHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50004.txt:1107` — `Currency.GET(ProformaInvHeader."Currency Code");`
- **record_validation** — IF (ProformaInvHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50004.txt:1108` — `Currency.TESTFIELD("Amount Rounding Precision");`

---

### Table 904.AsmExistsForSalesLine

- Depth: 3
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Table 37.AsmToOrderExists → Table 904.AsmExistsForSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:958` — `EXIT(FINDFIRST);`

---

### Codeunit 6620.GetItem

- Depth: 4
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Codeunit 6620.CopyProformaInvLine → Codeunit 6620.UpdateProformaInvLine → Codeunit 6620.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

---

### Codeunit 6620.SetDefaultValuesToProformaInvLine

- Depth: 4
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Codeunit 6620.CopyProformaInvLine → Codeunit 6620.UpdateProformaInvLine → Codeunit 6620.SetDefaultValuesToProformaInvLine
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 4.InitRoundingPrecision

- Depth: 4
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Codeunit 6620.CopyProformaInvLine → Table 50004.SetProformaInvHeader → Table 4.InitRoundingPrecision
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table4.txt:324` — `GLSetup.GET;`

---

### Table 50004.GetUnitCost

- Depth: 4
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Codeunit 6620.CopyProformaInvLine → Codeunit 6620.UpdateProformaInvLine → Table 50004.GetUnitCost
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5402.GetQtyPerUnitOfMeasure

- Depth: 5
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Codeunit 6620.CopyProformaInvLine → Codeunit 6620.UpdateProformaInvLine → Table 50004.GetUnitCost → Codeunit 5402.GetQtyPerUnitOfMeasure
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:24` — `Item.TESTFIELD("No.");`
- **exit** — IF (UnitOfMeasureCode IN [Item."Base Unit of Measure",'']) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:26` — `EXIT(1);`
- **record_lookup** — IF ((Item."No." <> ItemUnitOfMeasure."Item No.") OR
         (UnitOfMeasureCode <> ItemUnitOfMeasure.Code)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:30` — `ItemUnitOfMeasure.GET(Item."No.",UnitOfMeasureCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:31` — `ItemUnitOfMeasure.TESTFIELD("Qty. per Unit of Measure");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:32` — `EXIT(ItemUnitOfMeasure."Qty. per Unit of Measure");`

---

### Table 50004.GetItem

- Depth: 5
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Codeunit 6620.CopyProformaInvLine → Codeunit 6620.UpdateProformaInvLine → Table 50004.GetUnitCost → Table 50004.GetItem
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ("No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50004.txt:1174` — `Item.GET("No.");`

---

### Table 50004.GetSKU

- Depth: 5
- Call path: Report 50310 → Codeunit 6620.CopySalesDocToProforma → Codeunit 6620.CopyProformaInvLine → Codeunit 6620.UpdateProformaInvLine → Table 50004.GetUnitCost → Table 50004.GetSKU
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5700 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ((SKU."Location Code" = "Location Code") AND
         (SKU."Item No." = "No.") AND
         (SKU."Variant Code" = "Variant Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50004.txt:1195` — `EXIT(TRUE);`
- **exit** — IF (SKU.GET("Location Code","No.","Variant Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table50004.txt:1197` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table50004.txt:1199` — `EXIT(FALSE);`

---

## 4. Condition-to-data lineage

### Report 50310.LookupDocNo

IF condition: ProformaInvHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)
- Source: Report50310.txt:165
- Table field references:
  - ProformaInvHeader -> Table 50003 (Proforma Inv. Header).Document Type [Field 1, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProformaInvHeader."Document Type", DocType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DocNo = '') AND (ProformaInvHeader."Sell-to Customer No." <> '')
- Source: Report50310.txt:170
- Table field references:
  - ProformaInvHeader -> Table 50003 (Proforma Inv. Header).Sell-to Customer No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProformaInvHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = True
    - Unresolved incoming values: DocNo, ProformaInvHeader."Sell-to Customer No."
  - Incoming path 2: IF (ProformaInvHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = False
    - Unresolved incoming values: DocNo, ProformaInvHeader."Sell-to Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesHeader.SETCURRENTKEY("Document Type","Sell-to Customer No.")
- Source: Report50310.txt:171
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProformaInvHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = True -> IF ((DocNo = '') AND (ProformaInvHeader."Sell-to Customer No." <> '')) = True
  - Incoming path 2: IF (ProformaInvHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = False -> IF ((DocNo = '') AND (ProformaInvHeader."Sell-to Customer No." <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesHeader.FIND('=><')
- Source: Report50310.txt:173
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProformaInvHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = True -> IF ((DocNo = '') AND (ProformaInvHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesHeader.SETCURRENTKEY("Document Type","Sell-to Customer No.")) = True
  - Incoming path 2: IF (ProformaInvHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = False -> IF ((DocNo = '') AND (ProformaInvHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesHeader.SETCURRENTKEY("Document Type","Sell-to Customer No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,FromSalesHeader) = ACTION::LookupOK
- Source: Report50310.txt:175
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProformaInvHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = True -> IF ((DocNo = '') AND (ProformaInvHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesHeader.SETCURRENTKEY("Document Type","Sell-to Customer No.")) = True -> IF (FromSalesHeader.FIND('=><')) = True
    - Unresolved incoming values: FromSalesHeader, ACTION
  - Incoming path 2: IF (ProformaInvHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = False -> IF ((DocNo = '') AND (ProformaInvHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesHeader.SETCURRENTKEY("Document Type","Sell-to Customer No.")) = True -> IF (FromSalesHeader.FIND('=><')) = True
    - Unresolved incoming values: FromSalesHeader, ACTION
  - Incoming path 3: IF (ProformaInvHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = True -> IF ((DocNo = '') AND (ProformaInvHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesHeader.SETCURRENTKEY("Document Type","Sell-to Customer No.")) = True -> IF (FromSalesHeader.FIND('=><')) = False
    - Unresolved incoming values: FromSalesHeader, ACTION
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50310.ValidateDocNo

IF condition: DocNo = ''
- Source: Report50310.txt:138
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesHeader."No." = ''
- Source: Report50310.txt:141
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo = '') = False
    - Unresolved incoming values: FromSalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesDocToProforma

IF condition: FromDocNo = ''
- Source: Codeunit6620.txt:5321
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromDocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromDocType
- Source: Codeunit6620.txt:5326
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: Codeunit6620.txt:5333
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Order)
    - Unresolved incoming values: MoveNegLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "No.")
- Source: Codeunit6620.txt:5335
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - FromSalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True
    - Unresolved incoming values: FromSalesHeader."Document Type", FromSalesHeader."No."
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False
    - Unresolved incoming values: FromSalesHeader."Document Type", FromSalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <= "Document Type"::Invoice
- Source: Codeunit6620.txt:5340
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateToHeader
- Source: Codeunit6620.txt:5353
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True
    - Unresolved incoming values: CreateToHeader
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: Codeunit6620.txt:5360
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ToProformaInvLine.ISEMPTY
- Source: Codeunit6620.txt:5361
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToProformaInvLine.ISEMPTY
  - Incoming path 2: CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToProformaInvLine.ISEMPTY
  - Incoming path 3: CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToProformaInvLine.ISEMPTY
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                  CONFIRM(                    Text002 +                    Text003,TRUE,                    "Document Type","No.")
- Source: Codeunit6620.txt:5363
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (NOT ToProformaInvLine.ISEMPTY) = True
    - Unresolved incoming values: Text002, Text003
  - Incoming path 2: IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (NOT ToProformaInvLine.ISEMPTY) = True
    - Unresolved incoming values: Text002, Text003
  - Incoming path 3: IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (NOT ToProformaInvLine.ISEMPTY) = True
    - Unresolved incoming values: Text002, Text003
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToProformaInvLine.FINDLAST
- Source: Codeunit6620.txt:5374
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = True
    - Unresolved incoming values: ToProformaInvLine.FINDLAST
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = True
    - Unresolved incoming values: ToProformaInvLine.FINDLAST
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = True
    - Unresolved incoming values: ToProformaInvLine.FINDLAST
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: Codeunit6620.txt:5379
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> CASE 
    - Unresolved incoming values: IncludeHeader
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> CASE 
    - Unresolved incoming values: IncludeHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> CASE 
    - Unresolved incoming values: IncludeHeader
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(FromSalesHeader."Sell-to Customer No.")
- Source: Codeunit6620.txt:5380
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Sell-to Customer No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromSalesHeader."Sell-to Customer No."
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromSalesHeader."Sell-to Customer No."
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromSalesHeader."Sell-to Customer No."
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(FromSalesHeader."Bill-to Customer No.")
- Source: Codeunit6620.txt:5382
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Bill-to Customer No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> CASE  -> IF (IncludeHeader) = True -> IF (Cust.GET(FromSalesHeader."Sell-to Customer No.")) = True -> CASE 
    - Unresolved incoming values: FromSalesHeader."Bill-to Customer No."
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> CASE  -> IF (IncludeHeader) = True -> IF (Cust.GET(FromSalesHeader."Sell-to Customer No.")) = True -> CASE 
    - Unresolved incoming values: FromSalesHeader."Bill-to Customer No."
  - Incoming path 3: CASE 
    - Unresolved incoming values: FromSalesHeader."Bill-to Customer No."
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromDocType
- Source: Codeunit6620.txt:5385
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status = Status::Released
- Source: Codeunit6620.txt:5393
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IncludeHeader) = True -> IF (Cust.GET(FromSalesHeader."Sell-to Customer No.")) = True -> CASE  -> IF (Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> CASE  -> CASE 
    - Unresolved incoming values: Status
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Status
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Status
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR IncludeHeader
- Source: Codeunit6620.txt:5397
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - Incoming path 2: CASE  -> CASE  -> IF (Status = Status::Released) = True -> CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - Incoming path 3: CASE  -> CASE  -> IF (Status = Status::Released) = True -> CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateToHeader
- Source: Codeunit6620.txt:5417
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: CASE  -> CASE  -> IF (Status = Status::Released) = True -> CASE  -> IF (MoveNegLines OR IncludeHeader) = True -> CASE 
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: CASE 
    - Unresolved incoming values: CreateToHeader
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromDocType
- Source: Codeunit6620.txt:5425
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: Codeunit6620.txt:5432
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Order)
    - Unresolved incoming values: MoveNegLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesLine.FIND('-')
- Source: Codeunit6620.txt:5434
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmHdrExistsForFromDocLine
- Source: Codeunit6620.txt:5439
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF (FromSalesLine.FIND('-')) = True
    - AsmHdrExistsForFromDocLine := FromSalesLine.AsmToOrderExists(AsmHeader) (source line 5438)
      - Upstream AsmHeader has no tracked assignment on this path
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False -> IF (FromSalesLine.FIND('-')) = True
    - AsmHdrExistsForFromDocLine := FromSalesLine.AsmToOrderExists(AsmHeader) (source line 5438)
      - Upstream AsmHeader has no tracked assignment on this path
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF (FromSalesLine.FIND('-')) = False
    - AsmHdrExistsForFromDocLine := FromSalesLine.AsmToOrderExists(AsmHeader) (source line 5438)
      - Upstream AsmHeader has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ToProformaInvLine."Document Type"
- Source: Codeunit6620.txt:5440
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyProformaInvLine(ToProformaInvHeader,ToProformaInvLine,FromSalesHeader,FromSalesLine,NextLineNo,LinesNotCopied,FALSE)
- Source: Codeunit6620.txt:5449
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF (FromSalesLine.FIND('-')) = True -> IF (AsmHdrExistsForFromDocLine) = True -> CASE ToProformaInvLine."Document Type" IN (ToProformaInvLine."Document Type"::Order)
    - Unresolved incoming values: ToProformaInvHeader, ToProformaInvLine, FromSalesHeader, FromSalesLine, NextLineNo, LinesNotCopied
  - Incoming path 2: CASE  -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF (FromSalesLine.FIND('-')) = True -> IF (AsmHdrExistsForFromDocLine) = True -> CASE ToProformaInvLine."Document Type" unmatched
    - Unresolved incoming values: ToProformaInvHeader, ToProformaInvLine, FromSalesHeader, FromSalesLine, NextLineNo, LinesNotCopied
  - Incoming path 3: CASE  -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False -> IF (FromSalesLine.FIND('-')) = True -> IF (AsmHdrExistsForFromDocLine) = True -> CASE ToProformaInvLine."Document Type" IN (ToProformaInvLine."Document Type"::Order)
    - Unresolved incoming values: ToProformaInvHeader, ToProformaInvLine, FromSalesHeader, FromSalesLine, NextLineNo, LinesNotCopied
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: Codeunit6620.txt:5458
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE FromDocType IN (SalesDocType::Order) -> CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 2: CASE  -> CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 3: CASE 
    - Unresolved incoming values: MoveNegLines
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReleaseDocument
- Source: Codeunit6620.txt:5463
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ReleaseDocument
  - Incoming path 2: CASE 
    - Unresolved incoming values: ReleaseDocument
  - Incoming path 3: CASE 
    - Unresolved incoming values: ReleaseDocument
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromDocType = SalesDocType::Order) AND (NOT IncludeHeader) AND (NOT RecalculateLines)
- Source: Codeunit6620.txt:5468
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> IF (ReleaseDocument) = False
    - Unresolved incoming values: FromDocType, SalesDocType, IncludeHeader, RecalculateLines
  - Incoming path 2: CASE  -> IF (ReleaseDocument) = False
    - Unresolved incoming values: FromDocType, SalesDocType, IncludeHeader, RecalculateLines
  - Incoming path 3: CASE  -> IF (ReleaseDocument) = False
    - Unresolved incoming values: FromDocType, SalesDocType, IncludeHeader, RecalculateLines
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesHeader.Status = FromSalesHeader.Status::Released
- Source: Codeunit6620.txt:5470
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> IF (ReleaseDocument) = False -> IF ((FromDocType = SalesDocType::Order) AND (NOT IncludeHeader) AND (NOT RecalculateLines)) = True
    - Unresolved incoming values: FromSalesHeader.Status
  - Incoming path 2: CASE  -> IF (ReleaseDocument) = False -> IF ((FromDocType = SalesDocType::Order) AND (NOT IncludeHeader) AND (NOT RecalculateLines)) = True
    - Unresolved incoming values: FromSalesHeader.Status
  - Incoming path 3: CASE  -> IF (ReleaseDocument) = False -> IF ((FromDocType = SalesDocType::Order) AND (NOT IncludeHeader) AND (NOT RecalculateLines)) = True
    - Unresolved incoming values: FromSalesHeader.Status
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit6620.txt:5474
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.SalesHeaderDocType

CASE condition: DocType
- Source: Codeunit6620.txt:120
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyProformaInvLine

IF condition: (ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProformaInvHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)
- Source: Codeunit6620.txt:5515
- Table field references:
  - ToProformaInvHeader -> Table 50003 (Proforma Inv. Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToProformaInvHeader."Document Type", gVar_SkipCopyLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")
- Source: Codeunit6620.txt:5520
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
  - FromSalesHeader -> Table 36 (Sales Header).Bill-to Customer No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True
    - Unresolved incoming values: SalesSetup."Invoice Rounding", FromSalesHeader."Bill-to Customer No."
  - Incoming path 2: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = False
    - Unresolved incoming values: SalesSetup."Invoice Rounding", FromSalesHeader."Bill-to Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND          (FromSalesLine."Attached to Line No." <> 0) OR          FromSalesLine."Prepayment Line" OR RoundingLineInserted
- Source: Codeunit6620.txt:5525
- Table field references:
  - ToProformaInvHeader -> Table 50003 (Proforma Inv. Header).Language Code [Field 41, Code10]
  - FromSalesHeader -> Table 36 (Sales Header).Language Code [Field 41, Code10]
  - FromSalesLine -> Table 37 (Sales Line).Attached to Line No. [Field 80, Integer]
  - FromSalesLine -> Table 37 (Sales Line).Prepayment Line [Field 123, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True
    - RoundingLineInserted := FromSalesLine."No." = CustPostingGroup."Invoice Rounding Account" (source line 5523)
      - Upstream FromSalesLine."No." has no tracked assignment on this path
      - Upstream CustPostingGroup."Invoice Rounding Account" has no tracked assignment on this path
    - Unresolved incoming values: ToProformaInvHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines, FromSalesLine."Attached to Line No.", FromSalesLine."Prepayment Line"
  - Incoming path 2: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True
    - RoundingLineInserted := FromSalesLine."No." = CustPostingGroup."Invoice Rounding Account" (source line 5523)
      - Upstream FromSalesLine."No." has no tracked assignment on this path
      - Upstream CustPostingGroup."Invoice Rounding Account" has no tracked assignment on this path
    - Unresolved incoming values: ToProformaInvHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines, FromSalesLine."Attached to Line No.", FromSalesLine."Prepayment Line"
  - Incoming path 3: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False
    - Unresolved incoming values: ToProformaInvHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines, FromSalesLine."Attached to Line No.", FromSalesLine."Prepayment Line", RoundingLineInserted
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateLines AND NOT FromSalesLine."System-Created Entry"
- Source: Codeunit6620.txt:5531
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).System-Created Entry [Field 101, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True
    - Unresolved incoming values: RecalculateLines, FromSalesLine."System-Created Entry"
  - Incoming path 2: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True
    - Unresolved incoming values: RecalculateLines, FromSalesLine."System-Created Entry"
  - Incoming path 3: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True
    - Unresolved incoming values: RecalculateLines, FromSalesLine."System-Created Entry"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document Type" IN [ToProformaInvLine."Document Type"::"Return Order",ToProformaInvLine."Document Type"::"Credit Memo"])
- Source: Codeunit6620.txt:5539
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Type [Field 5, Option]
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Document Type [Field 1, Option]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Option member: Document Type::Return Order - resolved; allowed values: Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True
    - ToProformaInvLine."Document Type" := ToProformaInvHeader."Document Type" (source line 5536)
      - Upstream ToProformaInvHeader."Document Type" has no tracked assignment on this path
    - Unresolved incoming values: ToProformaInvLine.Type
  - Incoming path 2: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True
    - ToProformaInvLine."Document Type" := ToProformaInvHeader."Document Type" (source line 5536)
      - Upstream ToProformaInvHeader."Document Type" has no tracked assignment on this path
    - Unresolved incoming values: ToProformaInvLine.Type
  - Incoming path 3: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True
    - ToProformaInvLine."Document Type" := ToProformaInvHeader."Document Type" (source line 5536)
      - Upstream ToProformaInvHeader."Document Type" has no tracked assignment on this path
    - Unresolved incoming values: ToProformaInvLine.Type
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (FromSalesLine."Appl.-from Item Entry" <> 0) AND          NOT MoveNegLines
- Source: Codeunit6620.txt:5551
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLine -> Table 37 (Sales Line).Appl.-from Item Entry [Field 5811, Integer]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True
    - Unresolved incoming values: ExactCostRevMandatory, FromSalesLine.Type, FromSalesLine."Appl.-from Item Entry", MoveNegLines
  - Incoming path 2: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True
    - Unresolved incoming values: ExactCostRevMandatory, FromSalesLine.Type, FromSalesLine."Appl.-from Item Entry", MoveNegLines
  - Incoming path 3: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True
    - Unresolved incoming values: ExactCostRevMandatory, FromSalesLine.Type, FromSalesLine."Appl.-from Item Entry", MoveNegLines
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateAmount
- Source: Codeunit6620.txt:5556
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - Incoming path 2: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - Incoming path 3: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CreateToHeader
- Source: Codeunit6620.txt:5567
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToProformaInvLine."Shipment Date" = 0D
- Source: Codeunit6620.txt:5568
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Shipment Date [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToProformaInvLine."Shipment Date"
  - Incoming path 2: IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToProformaInvLine."Shipment Date"
  - Incoming path 3: IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToProformaInvLine."Shipment Date"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToProformaInvHeader."Shipment Date" <> 0D
- Source: Codeunit6620.txt:5569
- Table field references:
  - ToProformaInvHeader -> Table 50003 (Proforma Inv. Header).Shipment Date [Field 21, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToProformaInvLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToProformaInvHeader."Shipment Date"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToProformaInvLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToProformaInvHeader."Shipment Date"
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToProformaInvLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToProformaInvHeader."Shipment Date"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines AND (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ")
- Source: Codeunit6620.txt:5576
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Type [Field 5, Option]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines, ToProformaInvLine.Type
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines, ToProformaInvLine.Type
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines, ToProformaInvLine.Type
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RecalculateLines
- Source: Codeunit6620.txt:5597
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (MoveNegLines AND (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 2: CASE  -> CASE  -> IF (MoveNegLines AND (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 3: CASE  -> CASE  -> IF (MoveNegLines AND (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: RecalculateLines
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyThisLine
- Source: Codeunit6620.txt:5603
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (MoveNegLines AND (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ")) = True -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - Incoming path 2: CASE  -> CASE  -> IF (MoveNegLines AND (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ")) = True -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - Incoming path 3: CASE  -> CASE  -> IF (MoveNegLines AND (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ")) = True -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.DeleteSalesLinesWithNegQty

IF condition: OnlyTest
- Source: Codeunit6620.txt:984
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OnlyTest
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FIND('-')
- Source: Codeunit6620.txt:985
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OnlyTest) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.GenerateAsmDataFromNonPosted

IF condition: AsmLine.FINDSET
- Source: Codeunit6620.txt:4361
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.InitAsmCopyHandling

IF condition: ResetQuantities
- Source: Codeunit6620.txt:4430
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ResetQuantities
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.AsmToOrderExists

IF condition: NOT ATOLink.AsmExistsForSalesLine(Rec)
- Source: Table37.txt:4901
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.UpdateProformaInvLine

IF condition: RecalculateLines AND NOT FromSalesLine."System-Created Entry"
- Source: Codeunit6620.txt:5618
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).System-Created Entry [Field 101, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecalculateLines, FromSalesLine."System-Created Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')
- Source: Codeunit6620.txt:5622
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account"
- Source: Codeunit6620.txt:5623
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Type [Field 5, Option]
- Option member: Type::G/L Account - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True
    - Unresolved incoming values: ToProformaInvLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc."No." <> FromSalesLine."No."
- Source: Codeunit6620.txt:5625
- Table field references:
  - GLAcc -> Table 15 (G/L Account).No. [Field 1, Code20]
  - FromSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True
    - Unresolved incoming values: GLAcc."No.", FromSalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyThisLine
- Source: Codeunit6620.txt:5628
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True
    - CopyThisLine := GLAcc."Direct Posting" (source line 5627)
      - Upstream GLAcc."Direct Posting" has no tracked assignment on this path
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False
    - CopyThisLine := GLAcc."Direct Posting" (source line 5627)
      - Upstream GLAcc."Direct Posting" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])
- Source: Codeunit6620.txt:5638
- Table field references:
  - FromSalesLine.Type IN: unresolved (field_not_found)
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Option member: Type::Resource - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True
    - Unresolved incoming values: FromSalesLine.Type IN, FromSalesLine.Type
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True
    - Unresolved incoming values: FromSalesLine.Type IN, FromSalesLine.Type
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False
    - Unresolved incoming values: FromSalesLine.Type IN, FromSalesLine.Type
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSalesHeader."Prices Including VAT" <> ToProformaInvHeader."Prices Including VAT")
- Source: Codeunit6620.txt:5639
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
  - ToProformaInvHeader -> Table 50003 (Proforma Inv. Header).Currency Code [Field 32, Code10]
  - FromSalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
  - ToProformaInvHeader -> Table 50003 (Proforma Inv. Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToProformaInvHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToProformaInvHeader."Prices Including VAT"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToProformaInvHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToProformaInvHeader."Prices Including VAT"
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToProformaInvHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToProformaInvHeader."Prices Including VAT"
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToProformaInvLine.Quantity <> 0
- Source: Codeunit6620.txt:5648
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True
    - Unresolved incoming values: ToProformaInvLine.Quantity
  - Incoming path 2: IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True
    - Unresolved incoming values: ToProformaInvLine.Quantity
  - Incoming path 3: IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True
    - Unresolved incoming values: ToProformaInvLine.Quantity
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToProformaInvLine."Document Type" = ToProformaInvLine."Document Type"::Order) AND              (FromSalesLine."Purchasing Code" <> '')
- Source: Codeunit6620.txt:5652
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Document Type [Field 1, Option]
  - FromSalesLine -> Table 37 (Sales Line).Purchasing Code [Field 5711, Code10]
- Option member: Document Type::Order - resolved; allowed values: Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True -> IF (ToProformaInvLine.Quantity <> 0) = True
    - Unresolved incoming values: ToProformaInvLine."Document Type", FromSalesLine."Purchasing Code"
  - Incoming path 2: IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True -> IF (ToProformaInvLine.Quantity <> 0) = True
    - Unresolved incoming values: ToProformaInvLine."Document Type", FromSalesLine."Purchasing Code"
  - Incoming path 3: IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True -> IF (ToProformaInvLine.Quantity <> 0) = True
    - Unresolved incoming values: ToProformaInvLine."Document Type", FromSalesLine."Purchasing Code"
  - 22 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLine.Type = FromSalesLine.Type::" ") AND (FromSalesLine."No." <> '')
- Source: Codeunit6620.txt:5657
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True -> IF (ToProformaInvLine.Quantity <> 0) = True -> IF ((ToProformaInvLine."Document Type" = ToProformaInvLine."Document Type"::Order) AND              (Fr…) = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine."No."
  - Incoming path 2: IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True -> IF (ToProformaInvLine.Quantity <> 0) = True -> IF ((ToProformaInvLine."Document Type" = ToProformaInvLine."Document Type"::Order) AND              (Fr…) = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine."No."
  - Incoming path 3: IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True -> IF (ToProformaInvLine.Quantity <> 0) = True -> IF ((ToProformaInvLine."Document Type" = ToProformaInvLine."Document Type"::Order) AND              (Fr…) = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine."No."
  - 48 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order
- Source: Codeunit6620.txt:5661
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False
    - Unresolved incoming values: ToProformaInvLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)
- Source: Codeunit6620.txt:5665
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Appl.-from Item Entry [Field 5811, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = True
    - Unresolved incoming values: RecalculateAmount, FromSalesLine."Appl.-from Item Entry"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = False
    - Unresolved incoming values: RecalculateAmount, FromSalesLine."Appl.-from Item Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')
- Source: Codeunit6620.txt:5666
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Type [Field 5, Option]
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).No. [Field 6, Code20]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True
    - Unresolved incoming values: ToProformaInvLine.Type, ToProformaInvLine."No."
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True
    - Unresolved incoming values: ToProformaInvLine.Type, ToProformaInvLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup.GET(ToProformaInvLine."VAT Bus. Posting Group",ToProformaInvLine."VAT Prod. Posting Group")
- Source: Codeunit6620.txt:5673
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).VAT Bus. Posting Group [Field 89, Code10]
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).VAT Prod. Posting Group [Field 90, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = True
    - Unresolved incoming values: ToProformaInvLine."VAT Bus. Posting Group", ToProformaInvLine."VAT Prod. Posting Group"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = True
    - Unresolved incoming values: ToProformaInvLine."VAT Bus. Posting Group", ToProformaInvLine."VAT Prod. Posting Group"
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = False
    - Unresolved incoming values: ToProformaInvLine."VAT Bus. Posting Group", ToProformaInvLine."VAT Prod. Posting Group"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToProformaInvLine.Type = ToProformaInvLine.Type::Item) AND (ToProformaInvLine."No." <> '')
- Source: Codeunit6620.txt:5677
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Type [Field 5, Option]
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).No. [Field 6, Code20]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToProformaInvLine."VAT Bus. Posting Group",ToProformaInvLine."VAT Prod. Posting…) = True
    - Unresolved incoming values: ToProformaInvLine.Type, ToProformaInvLine."No."
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToProformaInvLine."VAT Bus. Posting Group",ToProformaInvLine."VAT Prod. Posting…) = True
    - Unresolved incoming values: ToProformaInvLine.Type, ToProformaInvLine."No."
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = False -> IF (VATPostingSetup.GET(ToProformaInvLine."VAT Bus. Posting Group",ToProformaInvLine."VAT Prod. Posting…) = True
    - Unresolved incoming values: ToProformaInvLine.Type, ToProformaInvLine."No."
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Costing Method" = Item."Costing Method"::Standard)
- Source: Codeunit6620.txt:5679
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Standard - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToProformaInvLine."VAT Bus. Posting Group",ToProformaInvLine."VAT Prod. Posting…) = True -> IF ((ToProformaInvLine.Type = ToProformaInvLine.Type::Item) AND (ToProformaInvLine."No." <> '')) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToProformaInvLine."VAT Bus. Posting Group",ToProformaInvLine."VAT Prod. Posting…) = True -> IF ((ToProformaInvLine.Type = ToProformaInvLine.Type::Item) AND (ToProformaInvLine."No." <> '')) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = False -> IF (VATPostingSetup.GET(ToProformaInvLine."VAT Bus. Posting Group",ToProformaInvLine."VAT Prod. Posting…) = True -> IF ((ToProformaInvLine.Type = ToProformaInvLine.Type::Item) AND (ToProformaInvLine."No." <> '')) = True
    - Unresolved incoming values: Item."Costing Method"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 18.CustBlockedErrorMessage

IF condition: Transaction
- Source: Table18.txt:1485
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Transaction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 50004.SetProformaInvHeader

IF condition: ProformaInvHeader."Currency Code" = ''
- Source: Table50004.txt:1103
- Table field references:
  - ProformaInvHeader -> Table 50003 (Proforma Inv. Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProformaInvHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.GetItem

IF condition: ItemNo <> Item."No."
- Source: Codeunit6620.txt:3900
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Item.GET(ItemNo)
- Source: Codeunit6620.txt:3901
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo <> Item."No.") = True
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.SetDefaultValuesToProformaInvLine

IF condition: "Document Type" = "Document Type"::"Blanket Order"
- Source: Codeunit6620.txt:5735
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN            ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Codeunit6620.txt:5740
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::"Blanket Order") = True
  - Incoming path 2: IF ("Document Type" = "Document Type"::"Blanket Order") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CreateToHeader AND RecalculateLines
- Source: Codeunit6620.txt:5747
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::"Blanket Order") = True -> IF ("Document Type" IN            ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: CreateToHeader, RecalculateLines
  - Incoming path 2: IF ("Document Type" = "Document Type"::"Blanket Order") = False -> IF ("Document Type" IN            ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: CreateToHeader, RecalculateLines
  - Incoming path 3: IF ("Document Type" = "Document Type"::"Blanket Order") = True -> IF ("Document Type" IN            ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False
    - Unresolved incoming values: CreateToHeader, RecalculateLines
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.InitRoundingPrecision

IF condition: GLSetup."Amount Rounding Precision" <> 0
- Source: Table4.txt:325
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup."Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Unit-Amount Rounding Precision" <> 0
- Source: Table4.txt:329
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Unit-Amount Rounding Precision [Field 74, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetup."Amount Rounding Precision" <> 0) = True
    - Unresolved incoming values: GLSetup."Unit-Amount Rounding Precision"
  - Incoming path 2: IF (GLSetup."Amount Rounding Precision" <> 0) = False
    - Unresolved incoming values: GLSetup."Unit-Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 50004.GetUnitCost

IF condition: GetSKU
- Source: Table50004.txt:1183
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GetSKU
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5402.GetQtyPerUnitOfMeasure

IF condition: UnitOfMeasureCode IN [Item."Base Unit of Measure",'']
- Source: Codeunit5402.txt:25
- Table field references:
  - Item -> Table 27 (Item).Base Unit of Measure [Field 8, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UnitOfMeasureCode, Item."Base Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."No." <> ItemUnitOfMeasure."Item No.") OR          (UnitOfMeasureCode <> ItemUnitOfMeasure.Code)
- Source: Codeunit5402.txt:27
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Item No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UnitOfMeasureCode IN [Item."Base Unit of Measure",'']) = True
    - Unresolved incoming values: Item."No.", ItemUnitOfMeasure."Item No.", UnitOfMeasureCode, ItemUnitOfMeasure.Code
  - Incoming path 2: IF (UnitOfMeasureCode IN [Item."Base Unit of Measure",'']) = False
    - Unresolved incoming values: Item."No.", ItemUnitOfMeasure."Item No.", UnitOfMeasureCode, ItemUnitOfMeasure.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 50004.GetItem

IF condition: "No." <> Item."No."
- Source: Table50004.txt:1173
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 50004.GetSKU

IF condition: (SKU."Location Code" = "Location Code") AND          (SKU."Item No." = "No.") AND          (SKU."Variant Code" = "Variant Code")
- Source: Table50004.txt:1191
- Table field references:
  - SKU -> Table 5700 (Stockkeeping Unit).Location Code [Field 3, Code10]
  - SKU -> Table 5700 (Stockkeeping Unit).Item No. [Field 1, Code20]
  - SKU -> Table 5700 (Stockkeeping Unit).Variant Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SKU."Location Code", SKU."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SKU.GET("Location Code","No.","Variant Code")
- Source: Table50004.txt:1196
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SKU."Location Code" = "Location Code") AND          (SKU."Item No." = "No.") AND          (SKU."Va…) = True
  - Incoming path 2: IF ((SKU."Location Code" = "Location Code") AND          (SKU."Item No." = "No.") AND          (SKU."Va…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 900 — Assembly Header | DELETE | 1 | 0 |
| Table 97 — Comment Line | DELETE | 1 | 1 |
| Table 172 — Standard Customer Sales Code | DELETEALL | 1 | 0 |
| Table 222 — Ship-to Address | DELETEALL | 1 | 0 |
| Table 287 — Customer Bank Account | DELETEALL | 1 | 0 |
| Table 290 — VAT Amount Line | DELETEALL | 2 | 1 |
| Table 330 — Currency Exchange Rate | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 2 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 6 | 0 |
| Table 37 — Sales Line | DELETEALL | 6 | 0 |
| Table 39 — Purchase Line | DELETEALL | 5 | 0 |
| Table 44 — Sales Comment Line | DELETEALL | 2 | 1 |
| Table 459 — Sales Prepayment % | DELETEALL | 1 | 0 |
| Table 50004 — Proforma Inv. Line | DELETEALL | 1 | 1 |
| Table 5717 — Item Cross Reference | DELETEALL | 1 | 0 |
| Table 5741 — Transfer Line | DELETEALL | 1 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | DELETEALL | 2 | 0 |
| Table 7002 — Sales Price | DELETEALL | 1 | 0 |
| Table 7004 — Sales Line Discount | DELETEALL | 1 | 0 |
| Table 871 — Social Listening Search Topic | DELETEALL | 1 | 0 |
| Table 97 — Comment Line | DELETEALL | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | INSERT | 1 | 0 |
| Table 290 — VAT Amount Line | INSERT | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 1 | 0 |
| Table 337 — Reservation Entry | INSERT | 1 | 0 |
| Table 36 — Sales Header | INSERT | 3 | 0 |
| Table 37 — Sales Line | INSERT | 8 | 0 |
| Table 38 — Purchase Header | INSERT | 1 | 0 |
| Table 39 — Purchase Line | INSERT | 8 | 0 |
| Table 50004 — Proforma Inv. Line | INSERT | 1 | 1 |
| Table 5741 — Transfer Line | INSERT | 1 | 1 |
| Table 5964 — Service Contract Line | INSERT | 1 | 0 |
| Table 900 — Assembly Header | INSERT | 2 | 0 |
| Table 901 — Assembly Line | INSERT | 5 | 0 |
| Table 906 — Assembly Comment Line | INSERT | 1 | 0 |
| Table 1003 — Job Planning Line | MODIFY | 1 | 0 |
| Table 18 — Customer | MODIFY | 5 | 1 |
| Table 290 — VAT Amount Line | MODIFY | 4 | 0 |
| Table 37 — Sales Line | MODIFY | 6 | 0 |
| Table 38 — Purchase Header | MODIFY | 1 | 0 |
| Table 413 — IC Partner | MODIFY | 2 | 0 |
| Table 50003 — Proforma Inv. Header | MODIFY | 2 | 1 |
| Table 5740 — Transfer Header | MODIFY | 3 | 1 |
| Table 5741 — Transfer Line | MODIFY | 1 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | MODIFY | 1 | 0 |
| Table 900 — Assembly Header | MODIFY | 5 | 0 |
| Table 901 — Assembly Line | MODIFY | 1 | 0 |
| Table 5940 — Service Item | MODIFYALL | 1 | 0 |
| Table 5965 — Service Contract Header | MODIFYALL | 2 | 0 |
| Table 1003 — Job Planning Line | READ | 6 | 0 |
| Table 110 — Sales Shipment Header | READ | 2 | 0 |
| Table 111 — Sales Shipment Line | READ | 11 | 1 |
| Table 112 — Sales Invoice Header | READ | 3 | 0 |
| Table 113 — Sales Invoice Line | READ | 9 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 3 | 0 |
| Table 115 — Sales Cr.Memo Line | READ | 9 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 2 | 0 |
| Table 122 — Purch. Inv. Header | READ | 2 | 0 |
| Table 123 — Purch. Inv. Line | READ | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | READ | 3 | 0 |
| Table 14 — Location | READ | 9 | 1 |
| Table 15 — G/L Account | READ | 9 | 1 |
| Table 156 — Resource | READ | 5 | 1 |
| Table 167 — Job | READ | 2 | 0 |
| Table 172 — Standard Customer Sales Code | READ | 1 | 0 |
| Table 18 — Customer | READ | 42 | 1 |
| Table 200 — Work Type | READ | 1 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 2 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 28 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 225 — Post Code | READ | 3 | 1 |
| Table 23 — Vendor | READ | 3 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 19 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 13 | 1 |
| Table 287 — Customer Bank Account | READ | 4 | 0 |
| Table 289 — Payment Method | READ | 1 | 0 |
| Table 290 — VAT Amount Line | READ | 4 | 1 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 30 — Item Translation | READ | 2 | 1 |
| Table 311 — Sales & Receivables Setup | READ | 11 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 313 — Inventory Setup | READ | 2 | 0 |
| Table 32 — Item Ledger Entry | READ | 47 | 1 |
| Table 325 — VAT Posting Setup | READ | 9 | 1 |
| Table 330 — Currency Exchange Rate | READ | 1 | 0 |
| Table 336 — Tracking Specification | READ | 2 | 0 |
| Table 337 — Reservation Entry | READ | 35 | 0 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 36 — Sales Header | READ | 29 | 1 |
| Table 37 — Sales Line | READ | 113 | 1 |
| Table 38 — Purchase Header | READ | 1 | 0 |
| Table 39 — Purchase Line | READ | 30 | 0 |
| Table 4 — Currency | READ | 10 | 1 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 4 | 0 |
| Table 44 — Sales Comment Line | READ | 11 | 1 |
| Table 459 — Sales Prepayment % | READ | 3 | 0 |
| Table 50 — Accounting Period | READ | 2 | 0 |
| Table 50003 — Proforma Inv. Header | READ | 9 | 1 |
| Table 50004 — Proforma Inv. Line | READ | 17 | 1 |
| Table 5050 — Contact | READ | 6 | 0 |
| Table 5054 — Contact Business Relation | READ | 16 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 0 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 2 | 0 |
| Table 5600 — Fixed Asset | READ | 2 | 1 |
| Table 5603 — FA Setup | READ | 2 | 1 |
| Table 5606 — FA Posting Group | READ | 2 | 1 |
| Table 5612 — FA Depreciation Book | READ | 4 | 1 |
| Table 5700 — Stockkeeping Unit | READ | 2 | 1 |
| Table 5717 — Item Cross Reference | READ | 15 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 2 | 1 |
| Table 5741 — Transfer Line | READ | 7 | 1 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 1 |
| Table 5747 — Transfer Receipt Line | READ | 7 | 1 |
| Table 5767 — Warehouse Activity Line | READ | 8 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 0 |
| Table 5790 — Shipping Agent Services | READ | 3 | 0 |
| Table 5800 — Item Charge | READ | 2 | 1 |
| Table 5802 — Value Entry | READ | 13 | 1 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 6 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 37 | 0 |
| Table 5900 — Service Header | READ | 5 | 0 |
| Table 5904 — Service Item Group | READ | 1 | 0 |
| Table 5940 — Service Item | READ | 3 | 0 |
| Table 5964 — Service Contract Line | READ | 12 | 0 |
| Table 5965 — Service Contract Header | READ | 8 | 0 |
| Table 6502 — Item Tracking Code | READ | 1 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 6650 — Return Shipment Header | READ | 2 | 0 |
| Table 6651 — Return Shipment Line | READ | 2 | 0 |
| Table 6660 — Return Receipt Header | READ | 2 | 0 |
| Table 6661 — Return Receipt Line | READ | 8 | 0 |
| Table 7 — Standard Text | READ | 2 | 1 |
| Table 7002 — Sales Price | READ | 2 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7030 — Campaign Target Group | READ | 4 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 4 | 1 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 827 — DO Payment Credit Card | READ | 1 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 90 — BOM Component | READ | 4 | 0 |
| Table 900 — Assembly Header | READ | 7 | 0 |
| Table 901 — Assembly Line | READ | 34 | 0 |
| Table 906 — Assembly Comment Line | READ | 4 | 0 |
| Table 911 — Posted Assembly Line | READ | 7 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 4 | 1 |
| Table 93 — Vendor Posting Group | READ | 1 | 0 |
| Table 97 — Comment Line | READ | 9 | 0 |
| Table 98 — General Ledger Setup | READ | 3 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 2 | 0 |
| Table 167 — Job | REF | 3 | 0 |
| Table 18 — Customer | REF | 7 | 0 |
| Table 23 — Vendor | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 9 | 0 |
| Table 50004 — Proforma Inv. Line | REF | 2 | 1 |
| Table 5071 — Campaign | REF | 2 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 5 | 0 |
| Table 900 — Assembly Header | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 1 | 0 |
| Table 1001 — Job Task | RELATION | 2 | 1 |
| Table 14 — Location | RELATION | 11 | 1 |
| Table 15 — G/L Account | RELATION | 14 | 1 |
| Table 156 — Resource | RELATION | 6 | 1 |
| Table 167 — Job | RELATION | 8 | 1 |
| Table 18 — Customer | RELATION | 10 | 1 |
| Table 200 — Work Type | RELATION | 2 | 1 |
| Table 204 — Unit of Measure | RELATION | 1 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 5 | 0 |
| Table 23 — Vendor | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 3 | 1 |
| Table 251 — Gen. Product Posting Group | RELATION | 2 | 1 |
| Table 258 — Transaction Type | RELATION | 2 | 1 |
| Table 259 — Transport Method | RELATION | 2 | 1 |
| Table 27 — Item | RELATION | 31 | 1 |
| Table 282 — Entry/Exit Point | RELATION | 2 | 1 |
| Table 284 — Area | RELATION | 2 | 1 |
| Table 285 — Transaction Specification | RELATION | 2 | 1 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 287 — Customer Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 2 | 0 |
| Table 292 — Reminder Terms | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 1 | 0 |
| Table 318 — Tax Area | RELATION | 4 | 1 |
| Table 321 — Tax Group | RELATION | 3 | 1 |
| Table 323 — VAT Business Posting Group | RELATION | 3 | 1 |
| Table 324 — VAT Product Posting Group | RELATION | 2 | 1 |
| Table 340 — Customer Discount Group | RELATION | 3 | 1 |
| Table 348 — Dimension | RELATION | 12 | 1 |
| Table 349 — Dimension Value | RELATION | 12 | 1 |
| Table 36 — Sales Header | RELATION | 3 | 1 |
| Table 37 — Sales Line | RELATION | 4 | 1 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 4 | 1 |
| Table 413 — IC Partner | RELATION | 3 | 1 |
| Table 480 — Dimension Set Entry | RELATION | 2 | 1 |
| Table 5 — Finance Charge Terms | RELATION | 1 | 0 |
| Table 50003 — Proforma Inv. Header | RELATION | 1 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | RELATION | 1 | 1 |
| Table 5050 — Contact | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 3 | 1 |
| Table 5404 — Item Unit of Measure | RELATION | 3 | 1 |
| Table 560 — VAT Clause | RELATION | 2 | 1 |
| Table 5600 — Fixed Asset | RELATION | 2 | 1 |
| Table 5606 — FA Posting Group | RELATION | 2 | 1 |
| Table 5611 — Depreciation Book | RELATION | 4 | 1 |
| Table 5714 — Responsibility Center | RELATION | 3 | 1 |
| Table 5721 — Purchasing | RELATION | 2 | 1 |
| Table 5722 — Item Category | RELATION | 2 | 1 |
| Table 5723 — Product Group | RELATION | 3 | 1 |
| Table 5790 — Shipping Agent Services | RELATION | 2 | 0 |
| Table 5800 — Item Charge | RELATION | 2 | 1 |
| Table 5957 — Service Zone | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 3 | 1 |
| Table 6635 — Return Reason | RELATION | 2 | 1 |
| Table 7 — Standard Text | RELATION | 2 | 1 |
| Table 7302 — Bin Content | RELATION | 2 | 0 |
| Table 7354 — Bin | RELATION | 2 | 1 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 900 — Assembly Header | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 2 | 1 |
| Table 37 — Sales Line | VALIDATE | 41 | 0 |
| Table 38 — Purchase Header | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 33 | 0 |
| Table 50004 — Proforma Inv. Line | VALIDATE | 28 | 1 |
| Table 5740 — Transfer Header | VALIDATE | 28 | 1 |
| Table 5741 — Transfer Line | VALIDATE | 2 | 1 |
| Table 900 — Assembly Header | VALIDATE | 13 | 0 |
| Table 901 — Assembly Line | VALIDATE | 11 | 0 |
| Table 1003 — Job Planning Line | VAR | 2 | 0 |
| Table 1022 — Job Planning Line Invoice | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 4 | 0 |
| Table 111 — Sales Shipment Line | VAR | 9 | 1 |
| Table 112 — Sales Invoice Header | VAR | 4 | 0 |
| Table 113 — Sales Invoice Line | VAR | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 4 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 3 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 3 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 3 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 3 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 3 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 2 | 0 |
| Table 14 — Location | VAR | 8 | 1 |
| Table 15 — G/L Account | VAR | 9 | 1 |
| Table 156 — Resource | VAR | 5 | 1 |
| Table 167 — Job | VAR | 2 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 16 | 0 |
| Table 200 — Work Type | VAR | 1 | 0 |
| Table 202 — Resource Cost | VAR | 2 | 1 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 2 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 5 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 3 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 2 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 14 | 1 |
| Table 287 — Customer Bank Account | VAR | 2 | 0 |
| Table 289 — Payment Method | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | VAR | 5 | 1 |
| Table 3 — Payment Terms | VAR | 3 | 0 |
| Table 30 — Item Translation | VAR | 2 | 1 |
| Table 311 — Sales & Receivables Setup | VAR | 10 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 31 | 1 |
| Table 325 — VAT Posting Setup | VAR | 5 | 1 |
| Table 330 — Currency Exchange Rate | VAR | 4 | 0 |
| Table 336 — Tracking Specification | VAR | 6 | 0 |
| Table 337 — Reservation Entry | VAR | 7 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 75 | 1 |
| Table 37 — Sales Line | VAR | 115 | 0 |
| Table 38 — Purchase Header | VAR | 43 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 46 | 0 |
| Table 4 — Currency | VAR | 10 | 1 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 2 | 0 |
| Table 44 — Sales Comment Line | VAR | 4 | 1 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 2 | 1 |
| Table 50 — Accounting Period | VAR | 2 | 0 |
| Table 50003 — Proforma Inv. Header | VAR | 17 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 9 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 3 | 0 |
| Table 5054 — Contact Business Relation | VAR | 4 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 2 | 0 |
| Table 5600 — Fixed Asset | VAR | 2 | 1 |
| Table 5603 — FA Setup | VAR | 2 | 1 |
| Table 5606 — FA Posting Group | VAR | 2 | 1 |
| Table 5612 — FA Depreciation Book | VAR | 2 | 1 |
| Table 5700 — Stockkeeping Unit | VAR | 2 | 1 |
| Table 5717 — Item Cross Reference | VAR | 5 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5740 — Transfer Header | VAR | 5 | 1 |
| Table 5741 — Transfer Line | VAR | 3 | 1 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 1 |
| Table 5747 — Transfer Receipt Line | VAR | 1 | 1 |
| Table 5767 — Warehouse Activity Line | VAR | 7 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 2 | 0 |
| Table 5800 — Item Charge | VAR | 2 | 1 |
| Table 5802 — Value Entry | VAR | 6 | 1 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 2 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 4 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 1 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 2 | 0 |
| Table 5964 — Service Contract Line | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 4 | 0 |
| Table 6502 — Item Tracking Code | VAR | 1 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 3 | 0 |
| Table 6651 — Return Shipment Line | VAR | 3 | 0 |
| Table 6660 — Return Receipt Header | VAR | 4 | 0 |
| Table 6661 — Return Receipt Line | VAR | 5 | 0 |
| Table 7 — Standard Text | VAR | 2 | 1 |
| Table 7002 — Sales Price | VAR | 1 | 0 |
| Table 7004 — Sales Line Discount | VAR | 1 | 0 |
| Table 7030 — Campaign Target Group | VAR | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 1 |
| Table 7321 — Warehouse Shipment Line | VAR | 6 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 1 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 90 — BOM Component | VAR | 2 | 0 |
| Table 900 — Assembly Header | VAR | 41 | 1 |
| Table 901 — Assembly Line | VAR | 20 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 8 | 0 |
| Table 906 — Assembly Comment Line | VAR | 2 | 0 |
| Table 910 — Posted Assembly Header | VAR | 7 | 0 |
| Table 911 — Posted Assembly Line | VAR | 2 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 1 | 0 |
| Table 92 — Customer Posting Group | VAR | 3 | 0 |
| Table 93 — Vendor Posting Group | VAR | 1 | 0 |
| Table 97 — Comment Line | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 4 | 0 |
| Table 1003 — Job Planning Line | WRITE | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | WRITE | 1 | 0 |
| Table 172 — Standard Customer Sales Code | WRITE | 1 | 0 |
| Table 18 — Customer | WRITE | 5 | 1 |
| Table 222 — Ship-to Address | WRITE | 1 | 0 |
| Table 287 — Customer Bank Account | WRITE | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 7 | 1 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 3 | 0 |
| Table 337 — Reservation Entry | WRITE | 7 | 0 |
| Table 36 — Sales Header | WRITE | 3 | 0 |
| Table 37 — Sales Line | WRITE | 20 | 0 |
| Table 38 — Purchase Header | WRITE | 2 | 0 |
| Table 39 — Purchase Line | WRITE | 13 | 0 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
| Table 44 — Sales Comment Line | WRITE | 2 | 1 |
| Table 459 — Sales Prepayment % | WRITE | 1 | 0 |
| Table 50003 — Proforma Inv. Header | WRITE | 2 | 1 |
| Table 50004 — Proforma Inv. Line | WRITE | 2 | 1 |
| Table 5717 — Item Cross Reference | WRITE | 1 | 0 |
| Table 5740 — Transfer Header | WRITE | 3 | 1 |
| Table 5741 — Transfer Line | WRITE | 3 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 3 | 0 |
| Table 5940 — Service Item | WRITE | 1 | 0 |
| Table 5964 — Service Contract Line | WRITE | 1 | 0 |
| Table 5965 — Service Contract Header | WRITE | 2 | 0 |
| Table 7002 — Sales Price | WRITE | 1 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 1 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 1 | 0 |
| Table 900 — Assembly Header | WRITE | 8 | 0 |
| Table 901 — Assembly Line | WRITE | 6 | 0 |
| Table 906 — Assembly Comment Line | WRITE | 1 | 0 |
| Table 97 — Comment Line | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 6620.CopyProformaInvLine | ADDED | Table 50004.SetProformaInvHeader | CUSTOM |
| Codeunit 6620.CopySalesDocToProforma | ADDED | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesDocToProforma | ADDED | Codeunit 6620.DeleteSalesLinesWithNegQty | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDocToProforma | ADDED | Codeunit 6620.GenerateAsmDataFromNonPosted | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDocToProforma | ADDED | Codeunit 6620.InitAsmCopyHandling | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDocToProforma | ADDED | Codeunit 6620.SalesHeaderDocType | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDocToProforma | ADDED | Table 18.CheckBlockedCustOnDocs | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDocToProforma | ADDED | Table 37.AsmToOrderExists | MODIFIED_STANDARD |
| Codeunit 6620.UpdateProformaInvLine | ADDED | Codeunit 6620.GetItem | MODIFIED_STANDARD |
| Codeunit 6620.UpdateProformaInvLine | ADDED | Table 50004.GetUnitCost | CUSTOM |
| Report 50310.LookupDocNo | CUSTOM | Codeunit 6620.SalesHeaderDocType | MODIFIED_STANDARD |
| Report 50310.ValidateDocNo | CUSTOM | Codeunit 6620.SalesHeaderDocType | MODIFIED_STANDARD |
| Table 37.AsmToOrderExists | MODIFIED_STANDARD | Table 904.AsmExistsForSalesLine | STANDARD_UNCHANGED |
| Table 50004.GetUnitCost | CUSTOM | Codeunit 5402.GetQtyPerUnitOfMeasure | STANDARD_UNCHANGED |
| Table 50004.SetProformaInvHeader | CUSTOM | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |

These are dependency-graph CALL edges crossing object-origin classifications, not proof that the call executed.

## 8. Evidence limitations

- Only CALL edges already present in the dependency graph are traversed.
- CALL edges targeting indexed object nodes (for example Var.RUN) are reported as object_dispatch_targets and are not expanded into guessed procedures.
- Only CALL targets absent from both the procedure and object indexes are classified as unresolved.
- Calls absent from the graph, dynamic dispatch, triggers and implicit side effects are not discovered.
- Missing or ambiguous source exports are reported rather than inferred.
- Depth is measured in procedure-call edges; starting all procedures of an object begins at depth zero.
- Each procedure has one shortest first-discovered call_path; alternate paths are retained in call_edges, not collapsed into a single asserted execution path.
- Branch-effect counts are syntactic source occurrences, not execution counts.
- A source-level MODIFY/INSERT/DELETE is not proof that the database change committed.
- Record filter and snapshot conclusions require explicit supported input values; absent values remain unknown.
- Assignment provenance reports visible symbolic assignments only; unknown calls, VAR side effects, and implicit NAV behavior may make values unresolved.

## 9. Reproducibility

The companion JSON file contains the full trace payload, including source-resolution status,
condition trees, assignment/filter analysis, graph edges, and branch-effect evidence.

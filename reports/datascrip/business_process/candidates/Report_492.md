# NAV Business Process: Report 492

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 492`
- Maximum call depth: `5`
- Procedures discovered: `111`
- CALL edges: `183`
- Procedures with condition analysis: `111`
- Table metadata loaded: `206`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 111 |
| Call edges | 183 |
| Tables referenced | 204 |
| Unresolved call targets | 0 |
| Table usage DELETE | 16 |
| Table usage DELETEALL | 63 |
| Table usage INSERT | 65 |
| Table usage MODIFY | 64 |
| Table usage MODIFYALL | 3 |
| Table usage READ | 2345 |
| Table usage REF | 422 |
| Table usage RELATION | 321 |
| Table usage SOURCE | 1 |
| Table usage VALIDATE | 174 |
| Table usage VAR | 1326 |
| Table usage WRITE | 211 |
| Source effect commit | 2 |
| Source effect error | 10 |
| Source effect exit | 130 |
| Source effect message | 8 |
| Source effect object_run | 1 |
| Source effect record_calculation | 4 |
| Source effect record_filter | 184 |
| Source effect record_lookup | 43 |
| Source effect record_validation | 75 |
| Source effect record_write | 42 |

## 3. Procedure call paths

### Report 492.InitializeRequest

- Depth: 0
- Call path: Report 492.InitializeRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 492.LookupDocNo

- Depth: 0
- Call path: Report 492.LookupDocNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 120 | READ | 2 |
| Table 122 | READ | 2 |
| Table 124 | READ | 2 |
| Table 38 | READ | 4 |
| Table 6650 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — CASE (DocType) = DocType::Quote,
        DocType::"Blanket Order",
        DocType::Order,
        DocType::Invoice,
        DocType::"Return Order",
        DocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report492.txt:237` — `FromPurchHeader.SETRANGE("Document Type",CopyDocMgt.PurchHeaderDocType(DocType));`
- **record_filter** — CASE (DocType) = DocType::Quote,
        DocType::"Blanket Order",
        DocType::Order,
        DocType::Invoice,
        DocType::"Return Order",
        DocType::"Credit Memo" → IF (PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report492.txt:239` — `FromPurchHeader.SETFILTER("No.",'<>%1',PurchHeader."No.");`

---

### Report 492.SetPurchHeader

- Depth: 0
- Call path: Report 492.SetPurchHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report492.txt:161` — `NewPurchHeader.TESTFIELD("No.");`

---

### Report 492.ValidateDocNo

- Depth: 0
- Call path: Report 492.ValidateDocNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 120 | READ | 1 |
| Table 122 | READ | 1 |
| Table 124 | READ | 1 |
| Table 38 | READ | 1 |
| Table 6650 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (DocNo = '') ELSE → IF (DocNo <> FromPurchHeader."No.") THEN → CASE (DocType) = DocType::Quote,
            DocType::"Blanket Order",
            DocType::Order,
            DocType::Invoice,
            DocType::"Return Order",
            DocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report492.txt:181` — `FromPurchHeader.GET(CopyDocMgt.PurchHeaderDocType(DocType),DocNo);`
- **record_lookup** — IF (DocNo = '') ELSE → IF (DocNo <> FromPurchHeader."No.") THEN → CASE (DocType) = DocType::"Posted Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report492.txt:184` — `FromPurchRcptHeader.GET(DocNo);`
- **message** — IF (DocNo = '') ELSE → IF (DocNo <> FromPurchHeader."No.") THEN → CASE (DocType) = DocType::"Posted Receipt" → IF (PurchHeader."Document Type" IN
                   [PurchHeader."Document Type"::"Return Order",PurchHeader."Document Type"::"Credit Memo"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report492.txt:190` — `MESSAGE(Text000,SELECTSTR(1 + DocType,Text003),SELECTSTR(1 + DocType2,Text003),Text001);`
- **record_lookup** — IF (DocNo = '') ELSE → IF (DocNo <> FromPurchHeader."No.") THEN → CASE (DocType) = DocType::"Posted Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report492.txt:195` — `FromPurchInvHeader.GET(DocNo);`
- **record_lookup** — IF (DocNo = '') ELSE → IF (DocNo <> FromPurchHeader."No.") THEN → CASE (DocType) = DocType::"Posted Return Shipment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report492.txt:200` — `FromReturnShptHeader.GET(DocNo);`
- **message** — IF (DocNo = '') ELSE → IF (DocNo <> FromPurchHeader."No.") THEN → CASE (DocType) = DocType::"Posted Return Shipment" → IF (PurchHeader."Document Type" IN
                   [PurchHeader."Document Type"::Order,PurchHeader."Document Type"::Invoice]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report492.txt:206` — `MESSAGE(Text000,SELECTSTR(1 + DocType,Text003),SELECTSTR(1 + DocType2,Text003),Text002);`
- **record_lookup** — IF (DocNo = '') ELSE → IF (DocNo <> FromPurchHeader."No.") THEN → CASE (DocType) = DocType::"Posted Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report492.txt:211` — `FromPurchCrMemoHeader.GET(DocNo);`

---

### Report 492.ValidateIncludeHeader

- Depth: 0
- Call path: Report 492.ValidateIncludeHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.CopyPurchDoc

- Depth: 1
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 44

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | DELETEALL | 1 |
| Table 120 | READ | 1 |
| Table 121 | READ | 2 |
| Table 122 | READ | 1 |
| Table 123 | READ | 2 |
| Table 124 | READ | 1 |
| Table 125 | READ | 2 |
| Table 23 | READ | 2 |
| Table 25 | READ | 8 |
| Table 3 | READ | 1 |
| Table 38 | READ | 1 |
| Table 39 | READ | 11 |
| Table 6650 | READ | 1 |
| Table 6651 | READ | 2 |
| Table 98 | READ | 1 |
| Table 13 | REF | 1 |
| Table 23 | REF | 1 |
| Table 5071 | REF | 1 |
| Table 5714 | REF | 1 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (FromDocNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:583` — `ERROR(Text000);`
- **record_lookup** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:595` — `FromPurchHeader.GET(PurchHeaderDocType(FromDocType),FromDocNo);`
- **error** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" → IF ((FromPurchHeader."Document Type" = "Document Type") AND
                 (FromPurchHeader."No." = "No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:601` — `ERROR(Text001,"Document Type","No.");`
- **record_lookup** — CASE (FromDocType) = PurchDocType::"Posted Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:607` — `FromPurchRcptHeader.GET(FromDocNo);`
- **record_lookup** — CASE (FromDocType) = PurchDocType::"Posted Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:613` — `FromPurchInvHeader.GET(FromDocNo);`
- **record_validation** — CASE (FromDocType) = PurchDocType::"Posted Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:614` — `FromPurchInvHeader.TESTFIELD("Prepayment Invoice",FALSE);`
- **record_lookup** — CASE (FromDocType) = PurchDocType::"Posted Return Shipment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:621` — `FromReturnShptHeader.GET(FromDocNo);`
- **record_lookup** — CASE (FromDocType) = PurchDocType::"Posted Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:627` — `FromPurchCrMemoHeader.GET(FromDocNo);`
- **record_filter** — IF (CreateToHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:638` — `ToPurchLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (CreateToHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:639` — `ToPurchLine.SETRANGE("Document No.","No.");`
- **record_filter** — IF (CreateToHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:641` — `ToPurchLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (CreateToHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:642` — `ToPurchLine.SETRANGE("Document No.","No.");`
- **commit** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (ToPurchLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:645` — `COMMIT;`
- **exit** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (ToPurchLine.FINDFIRST) THEN → IF (NOT
                 CONFIRM(
                   Text002 +
                   Text003,TRUE,
                   "Document Type","No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:652` — `EXIT;`
- **record_write** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (ToPurchLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:653` — `ToPurchLine.DELETEALL(TRUE);`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:736` — `VendLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (FromDocType = PurchDocType::"Posted Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:738` — `VendLedgEntry.SETRANGE("Document Type",VendLedgEntry."Document Type"::Invoice)`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (FromDocType = PurchDocType::"Posted Invoice") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:740` — `VendLedgEntry.SETRANGE("Document Type",VendLedgEntry."Document Type"::"Credit Memo");`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:741` — `VendLedgEntry.SETRANGE("Document No.",FromDocNo);`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:742` — `VendLedgEntry.SETRANGE("Vendor No.","Pay-to Vendor No.");`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:743` — `VendLedgEntry.SETRANGE(Open,TRUE);`
- **record_calculation** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (VendLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:752` — `VendLedgEntry.CALCFIELDS("Remaining Amount");`
- **object_run** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (VendLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:756` — `CODEUNIT.RUN(CODEUNIT::"Vend. Entry-Edit",VendLedgEntry);`
- **record_lookup** — IF (IncludeHeader) THEN → IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:766` — `GLSetup.GET;`
- **record_lookup** — IF (IncludeHeader) THEN → IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN → IF (("Payment Terms Code" <> '') AND ("Document Date" <> 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:769` — `PaymentTerms.GET("Payment Terms Code")`
- **record_filter** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:796` — `FromPurchLine.RESET;`
- **record_filter** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:797` — `FromPurchLine.SETRANGE("Document Type",FromPurchHeader."Document Type");`
- **record_filter** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:798` — `FromPurchLine.SETRANGE("Document No.",FromPurchHeader."No.");`
- **record_filter** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" → IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:800` — `FromPurchLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:815` — `FromPurchRcptLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:816` — `FromPurchRcptLine.SETRANGE("Document No.",FromPurchRcptHeader."No.");`
- **record_filter** — IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:818` — `FromPurchRcptLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:824` — `FromPurchInvLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:825` — `FromPurchInvLine.SETRANGE("Document No.",FromPurchInvHeader."No.");`
- **record_filter** — IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:827` — `FromPurchInvLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:833` — `FromReturnShptLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:834` — `FromReturnShptLine.SETRANGE("Document No.",FromReturnShptHeader."No.");`
- **record_filter** — IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:836` — `FromReturnShptLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:842` — `FromPurchCrMemoLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:843` — `FromPurchCrMemoLine.SETRANGE("Document No.",FromPurchCrMemoHeader."No.");`
- **record_filter** — IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:845` — `FromPurchCrMemoLine.SETFILTER(Quantity,'<=0');`
- **message** — CASE (TRUE) = MissingExCostRevLink AND (LinesNotCopied <> 0) (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:874` — `MESSAGE(Text019 + Text020 + Text004);`
- **message** — CASE (TRUE) = MissingExCostRevLink (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:876` — `MESSAGE(Text019);`
- **message** — CASE (TRUE) = LinesNotCopied <> 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:878` — `MESSAGE(Text004);`

---

### Codeunit 6620.PurchHeaderDocType

- Depth: 1
- Call path: Report 492.LookupDocNo → Codeunit 6620.PurchHeaderDocType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — CASE (DocType) = PurchDocType::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:142` — `EXIT(FromPurchHeader."Document Type"::Quote);`
- **exit** — CASE (DocType) = PurchDocType::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:144` — `EXIT(FromPurchHeader."Document Type"::"Blanket Order");`
- **exit** — CASE (DocType) = PurchDocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:146` — `EXIT(FromPurchHeader."Document Type"::Order);`
- **exit** — CASE (DocType) = PurchDocType::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:148` — `EXIT(FromPurchHeader."Document Type"::Invoice);`
- **exit** — CASE (DocType) = PurchDocType::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:150` — `EXIT(FromPurchHeader."Document Type"::"Return Order");`
- **exit** — CASE (DocType) = PurchDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:152` — `EXIT(FromPurchHeader."Document Type"::"Credit Memo");`

---

### Codeunit 6620.SetProperties

- Depth: 1
- Call path: Report 492 → Codeunit 6620.SetProperties
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 379.ClearLineNumbers

- Depth: 2
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 379.ClearLineNumbers
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit379.txt:37` — `LineNoBuffer.DELETEALL;`

---

### Codeunit 415.Reopen

- Depth: 2
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 415.Reopen
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:198-200` — `WITH PurchHeader DO BEGIN
        IF Status = Status::Open THEN
          EXIT;`
- **error** — IF ((PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:204` — `ERROR('Untuk reopen PO ini silakan terlebih dahulu minta reject kepada %1',PurchHeader."Approval Now" );`

---

### Codeunit 6620.CheckFromPurchaseCrMemoHeader

- Depth: 2
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CheckFromPurchaseCrMemoHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4983-4984` — `WITH PurchaseHeaderTo DO BEGIN
        PurchCrMemoHdrFrom.TESTFIELD("Buy-from Vendor No.","Buy-from Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4985` — `PurchCrMemoHdrFrom.TESTFIELD("Pay-to Vendor No.","Pay-to Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4986` — `PurchCrMemoHdrFrom.TESTFIELD("Vendor Posting Group","Vendor Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4987` — `PurchCrMemoHdrFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4988` — `PurchCrMemoHdrFrom.TESTFIELD("Currency Code","Currency Code");`

---

### Codeunit 6620.CheckFromPurchaseHeader

- Depth: 2
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CheckFromPurchaseHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4939-4940` — `WITH PurchaseHeaderTo DO BEGIN
        PurchaseHeaderFrom.TESTFIELD("Buy-from Vendor No.","Buy-from Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4941` — `PurchaseHeaderFrom.TESTFIELD("Pay-to Vendor No.","Pay-to Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4942` — `PurchaseHeaderFrom.TESTFIELD("Vendor Posting Group","Vendor Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4943` — `PurchaseHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4944` — `PurchaseHeaderFrom.TESTFIELD("Currency Code","Currency Code");`

---

### Codeunit 6620.CheckFromPurchaseInvHeader

- Depth: 2
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CheckFromPurchaseInvHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4961-4962` — `WITH PurchaseHeaderTo DO BEGIN
        PurchInvHeaderFrom.TESTFIELD("Buy-from Vendor No.","Buy-from Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4963` — `PurchInvHeaderFrom.TESTFIELD("Pay-to Vendor No.","Pay-to Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4964` — `PurchInvHeaderFrom.TESTFIELD("Vendor Posting Group","Vendor Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4965` — `PurchInvHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4966` — `PurchInvHeaderFrom.TESTFIELD("Currency Code","Currency Code");`

---

### Codeunit 6620.CheckFromPurchaseRcptHeader

- Depth: 2
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CheckFromPurchaseRcptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4950-4951` — `WITH PurchaseHeaderTo DO BEGIN
        PurchRcptHeaderFrom.TESTFIELD("Buy-from Vendor No.","Buy-from Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4952` — `PurchRcptHeaderFrom.TESTFIELD("Pay-to Vendor No.","Pay-to Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4953` — `PurchRcptHeaderFrom.TESTFIELD("Vendor Posting Group","Vendor Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4954` — `PurchRcptHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4955` — `PurchRcptHeaderFrom.TESTFIELD("Currency Code","Currency Code");`

---

### Codeunit 6620.CheckFromPurchaseReturnShptHeader

- Depth: 2
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CheckFromPurchaseReturnShptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4972-4973` — `WITH PurchaseHeaderTo DO BEGIN
        ReturnShipmentHeaderFrom.TESTFIELD("Buy-from Vendor No.","Buy-from Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4974` — `ReturnShipmentHeaderFrom.TESTFIELD("Pay-to Vendor No.","Pay-to Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4975` — `ReturnShipmentHeaderFrom.TESTFIELD("Vendor Posting Group","Vendor Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4976` — `ReturnShipmentHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4977` — `ReturnShipmentHeaderFrom.TESTFIELD("Currency Code","Currency Code");`

---

### Codeunit 6620.CopyFieldsFromOldPurchHeader

- Depth: 2
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyFieldsFromOldPurchHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.CopyFromPurchDocAssgntToLine

- Depth: 2
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyFromPurchDocAssgntToLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5805 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1444-1445` — `WITH FromPurchLine DO BEGIN
        FromItemChargeAssgntPurch.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1446` — `FromItemChargeAssgntPurch.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1447` — `FromItemChargeAssgntPurch.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1448` — `FromItemChargeAssgntPurch.SETRANGE("Document Line No.","Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1449-1450` — `FromItemChargeAssgntPurch.SETFILTER(
          "Applies-to Doc. Type",'<>%1',"Document Type");`

---

### Codeunit 6620.CopyPurchCrMemoLinesToDoc

- Depth: 2
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | DELETEALL | 1 |
| Table 39 | DELETEALL | 1 |
| Table 39 | INSERT | 1 |
| Table 124 | READ | 1 |
| Table 125 | READ | 1 |
| Table 337 | READ | 3 |
| Table 337 | WRITE | 1 |
| Table 39 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3097` — `FromPurchLineBuf.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3098` — `FromPurchLineBuf.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3099` — `TempItemTrkgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3100` — `TempItemTrkgEntry.DELETEALL;`
- **record_lookup** — IF (FromPurchCrMemoHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3111` — `FromPurchCrMemoHeader.GET("Document No.");`
- **record_write** — IF (NOT SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3152` — `FromPurchLineBuf.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3159-3161` — `WITH FromPurchLineBuf DO BEGIN
        // Sorting according to Purchase Line Document No.,Line No.
        SETCURRENTKEY("Document Type","Document No.","Line No.");`
- **record_lookup** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3190` — `FromPurchCrMemoLine.GET("Receipt No.","Return Shipment Line No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF ("Job No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3199` — `ItemLedgEntryBuf.SETFILTER("Entry Type",'<> %1',ItemLedgEntryBuf."Entry Type"::"Negative Adjmt.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3203` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3204` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3205` — `TempItemTrkgEntry.SETRANGE("Source ID","Document No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3206` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.","Line No.");`

---

### Codeunit 6620.CopyPurchInvLinesToDoc

- Depth: 2
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchInvLinesToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | DELETEALL | 1 |
| Table 39 | DELETEALL | 1 |
| Table 39 | INSERT | 1 |
| Table 122 | READ | 1 |
| Table 123 | READ | 1 |
| Table 337 | READ | 3 |
| Table 337 | WRITE | 1 |
| Table 39 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2910` — `FromPurchLineBuf.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2911` — `FromPurchLineBuf.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2912` — `TempItemTrkgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2913` — `TempItemTrkgEntry.DELETEALL;`
- **record_lookup** — IF (FromPurchInvHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2924` — `FromPurchInvHeader.GET("Document No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2927` — `FromPurchInvHeader.TESTFIELD("Prices Including VAT",ToPurchHeader."Prices Including VAT");`
- **record_write** — IF (NOT SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2966` — `FromPurchLineBuf.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2972-2974` — `WITH FromPurchLineBuf DO BEGIN
        // Sorting according to Purchase Line Document No.,Line No.
        SETCURRENTKEY("Document Type","Document No.","Line No.");`
- **record_lookup** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3003` — `FromPurchInvLine.GET("Receipt No.","Return Shipment Line No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF ("Job No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3012` — `ItemLedgEntryBuf.SETFILTER("Entry Type",'<> %1',ItemLedgEntryBuf."Entry Type"::"Negative Adjmt.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3016` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3017` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3018` — `TempItemTrkgEntry.SETRANGE("Source ID","Document No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3019` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.","Line No.");`

---

### Codeunit 6620.CopyPurchLine

- Depth: 2
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | INSERT | 1 |
| Table 39 | READ | 3 |
| Table 39 | VALIDATE | 13 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND
         (FromPurchLine."Attached to Line No." <> 0) OR
         FromPurchLine."Prepayment Line" OR RoundingLineInserted) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1253` — `EXIT(FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1263` — `ToPurchLine.VALIDATE("Currency Code",FromPurchHeader."Currency Code");`
- **record_validation** — IF (ToPurchLine.Type = ToPurchLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1267` — `ToPurchLine.VALIDATE(Quantity);`
- **record_validation** — IF (ToPurchLine.Type <> ToPurchLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1272` — `ToPurchLine.VALIDATE("Line Discount %");`
- **record_validation** — IF (ToPurchLine.Type <> ToPurchLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1273` — `ToPurchLine.VALIDATE("Inv. Discount Amount",InvDiscountAmount);`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromPurchLine.Type = FromPurchLine.Type::Item) AND
         (FromPurchLine."Appl.-to Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1285` — `ToPurchLine.VALIDATE("Direct Unit Cost",FromPurchLine."Direct Unit Cost");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromPurchLine.Type = FromPurchLine.Type::Item) AND
         (FromPurchLine."Appl.-to Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1286` — `ToPurchLine.VALIDATE("Line Discount %",FromPurchLine."Line Discount %");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromPurchLine.Type = FromPurchLine.Type::Item) AND
         (FromPurchLine."Appl.-to Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1287-1289` — `ToPurchLine.VALIDATE(
            "Line Discount Amount",
            ROUND(FromPurchLine."Line Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromPurchLine.Type = FromPurchLine.Type::Item) AND
         (FromPurchLine."Appl.-to Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1290-1292` — `ToPurchLine.VALIDATE(
            "Inv. Discount Amount",
            ROUND(FromPurchLine."Inv. Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromPurchLine.Type = FromPurchLine.Type::Item) AND
         (FromPurchLine."Appl.-to Item Entry" <> 0) AND
         NOT MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1294` — `ToPurchLine.VALIDATE("Appl.-to Item Entry",FromPurchLine."Appl.-to Item Entry");`
- **record_validation** — IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1305` — `ToPurchLine.VALIDATE(Quantity,-FromPurchLine.Quantity);`
- **record_filter** — IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) THEN → IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1312` — `ToPurchLine2.SETRANGE("Document Type",ToPurchLine."Document Type");`
- **record_filter** — IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) THEN → IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1313` — `ToPurchLine2.SETRANGE("Document No.",ToPurchLine."Document No.");`
- **record_lookup** — IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) THEN → IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1314` — `ToPurchLine2.FINDLAST;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1324` — `ToPurchLine.VALIDATE("Job No.",FromPurchLine."Job No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1325` — `ToPurchLine.VALIDATE("Job Task No.",FromPurchLine."Job Task No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1326` — `ToPurchLine.VALIDATE("Job Line Type",FromPurchLine."Job Line Type");`
- **record_write** — IF (CopyThisLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1335` — `ToPurchLine.INSERT`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1338` — `EXIT(TRUE);`

---

### Codeunit 6620.CopyPurchRcptLinesToDoc

- Depth: 2
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchRcptLinesToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 120 | READ | 1 |
| Table 337 | READ | 3 |
| Table 39 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (FromPurchRcptHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2776` — `FromPurchRcptHeader.GET("Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2831` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2832` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2833` — `TempItemTrkgEntry.SETRANGE("Source ID",FromPurchLineBuf."Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2834` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.",FromPurchLineBuf."Line No.");`

---

### Codeunit 6620.CopyPurchReturnShptLinesToDoc

- Depth: 2
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchReturnShptLinesToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 3 |
| Table 39 | READ | 2 |
| Table 6650 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (FromReturnShptHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3262` — `FromReturnShptHeader.GET("Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3315` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3316` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3317` — `TempItemTrkgEntry.SETRANGE("Source ID",FromPurchLineBuf."Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3318` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.",FromPurchLineBuf."Line No.");`

---

### Codeunit 6620.DeletePurchLinesWithNegQty

- Depth: 2
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.DeletePurchLinesWithNegQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (OnlyTest) THEN → IF (NOT FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1008` — `ERROR(Text010);`

---

### Codeunit 6620.WarnPurchInvoicePmtDisc

- Depth: 2
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.WarnPurchInvoicePmtDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 25 | READ | 8 |

**Source-level effects by branch**

- **exit** — IF (HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1510` — `EXIT;`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::"Return Order",ToPurchHeader."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1516` — `VendLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::"Return Order",ToPurchHeader."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1517` — `VendLedgEntry.SETRANGE("Document Type",FromPurchHeader."Document Type"::Invoice);`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::"Return Order",ToPurchHeader."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1518` — `VendLedgEntry.SETRANGE("Document No.",FromDocNo);`
- **message** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::"Return Order",ToPurchHeader."Document Type"::"Credit Memo"])) THEN → IF (VendLedgEntry.FINDFIRST) THEN → IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND
             (VendLedgEntry."Journal Batch Name" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1523` — `MESSAGE(Text009,SELECTSTR(FromDocType,Text007),FromDocNo);`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::Invoice,ToPurchHeader."Document Type"::Order,
           ToPurchHeader."Document Type"::Quote,ToPurchHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1533` — `VendLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::Invoice,ToPurchHeader."Document Type"::Order,
           ToPurchHeader."Document Type"::Quote,ToPurchHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1534` — `VendLedgEntry.SETRANGE("Document Type",FromPurchHeader."Document Type"::"Credit Memo");`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::Invoice,ToPurchHeader."Document Type"::Order,
           ToPurchHeader."Document Type"::Quote,ToPurchHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1535` — `VendLedgEntry.SETRANGE("Document No.",FromDocNo);`
- **message** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::Invoice,ToPurchHeader."Document Type"::Order,
           ToPurchHeader."Document Type"::Quote,ToPurchHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN → IF (VendLedgEntry.FINDFIRST) THEN → IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND
             (VendLedgEntry."Journal Batch Name" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1540` — `MESSAGE(Text006,SELECTSTR(FromDocType - 1,Text007),FromDocNo);`

---

### Table 23.CheckBlockedVendOnDocs

- Depth: 2
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Table 23.CheckBlockedVendOnDocs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 378.InsertPurchExtText

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 378.InsertPurchExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | INSERT | 1 |
| Table 39 | READ | 3 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:340` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:341` — `ToPurchLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:342` — `ToPurchLine.SETRANGE("Document Type",PurchLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:343` — `ToPurchLine.SETRANGE("Document No.",PurchLine."Document No.");`
- **error** — IF (ToPurchLine.FIND('>')) THEN → IF (LineSpacing = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:350` — `ERROR(Text000);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:356` — `TmpExtTextLine.RESET;`
- **record_write** — IF (TmpExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:366` — `ToPurchLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:370` — `TmpExtTextLine.DELETEALL;`

---

### Codeunit 378.PurchCheckIfAnyExtText

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 378.PurchCheckIfAnyExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 27 | READ | 1 |
| Table 279 | READ | 8 |
| Table 38 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:175` — `PurchLine.TESTFIELD("Document No.");`
- **record_lookup** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:176` — `PurchHeader.GET(PurchLine."Document Type",PurchLine."Document No.");`
- **record_filter** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:177` — `ExtTextHeader.SETRANGE("Table Name",PurchLine.Type);`
- **record_filter** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:178` — `ExtTextHeader.SETRANGE("No.",PurchLine."No.");`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:181` — `ExtTextHeader.SETRANGE("Purchase Quote",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:183` — `ExtTextHeader.SETRANGE("Purchase Blanket Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:185` — `ExtTextHeader.SETRANGE("Purchase Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:187` — `ExtTextHeader.SETRANGE("Purchase Invoice",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:189` — `ExtTextHeader.SETRANGE("Purchase Return Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:191` — `ExtTextHeader.SETRANGE("Purchase Credit Memo",TRUE);`
- **exit** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:193` — `EXIT(ReadLines(ExtTextHeader,PurchHeader."Document Date",PurchHeader."Language Code"));`

---

### Codeunit 379.TransferExtendedText

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 379.TransferExtendedText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (AttachedLineNo <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit379.txt:44` — `EXIT(GetNewLineNumber(AttachedLineNo));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit379.txt:46` — `EXIT(0);`

---

### Codeunit 5772.Reopen

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 415.Reopen → Codeunit 5772.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | MODIFY | 1 |
| Table 5765 | READ | 8 |
| Table 39 | REF | 1 |
| Table 5765 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5772.txt:89` — `WhseRqst.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5772.txt:90` — `WhseRqst.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5772.txt:91` — `WhseRqst.SETRANGE(Type,WhseRqst.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5772.txt:92` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Purchase Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5772.txt:93` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5772.txt:94` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5772.txt:95` — `WhseRqst.SETRANGE("Document Status",Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5772.txt:99` — `WhseRqst.MODIFY;`

---

### Codeunit 5805.InsertItemChargeAssgnt

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyFromPurchDocAssgntToLine → Codeunit 5805.InsertItemChargeAssgnt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5805 | INSERT | 1 |
| Table 5805 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5805.txt:43` — `ItemChargeAssgntPurch2.INSERT;`

---

### Codeunit 6500.CollectItemTrkgPerPstdDocLine

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CollectItemTrkgPerPstdDocLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3215` — `TempItemLedgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3216` — `TempItemLedgEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3224` — `TempItemLedgEntry.RESET;`

---

### Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | INSERT | 1 |
| Table 39 | MODIFY | 1 |
| Table 32 | READ | 1 |
| Table 39 | REF | 1 |
| Table 337 | VALIDATE | 2 |
| Table 39 | VALIDATE | 1 |
| Table 337 | WRITE | 1 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR
         (ToPurchLine.Quantity = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3109` — `EXIT;`
- **record_validation** — IF (ToPurchLine."Job No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3162` — `ReservEntry.VALIDATE("Quantity (Base)","Remaining Quantity" * SignFactor)`
- **record_lookup** — IF (ToPurchLine."Job No." = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3164` — `ItemLedgEntry.GET("Entry No.");`
- **record_validation** — IF (ToPurchLine."Job No." = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3165` — `ReservEntry.VALIDATE("Quantity (Base)",ABS(ItemLedgEntry.Quantity) * SignFactor);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3194` — `ReservEntry.INSERT;`
- **record_validation** — IF (FillExactCostRevLink AND NOT MissingExCostRevLink) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3201-3203` — `ToPurchLine.VALIDATE(
              "Unit Cost (LCY)",
              ABS(TotalCostLCY / ItemLedgEntryQty) * ToPurchLine."Qty. per Unit of Measure");`
- **record_write** — IF (FillExactCostRevLink AND NOT MissingExCostRevLink) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3208` — `ToPurchLine.MODIFY;`

---

### Codeunit 6620.CheckRounding

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 6620.CheckRounding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 23 | READ | 1 |
| Table 312 | READ | 1 |
| Table 93 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1402` — `PurchSetup.GET;`
- **record_lookup** — IF (PurchSetup."Invoice Rounding") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1404` — `Vendor.GET(FromPurchHeader."Pay-to Vendor No.");`
- **record_lookup** — IF (PurchSetup."Invoice Rounding") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1405` — `VendorPostingGroup.GET(Vendor."Vendor Posting Group");`
- **record_validation** — IF (PurchSetup."Invoice Rounding") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1406` — `VendorPostingGroup.TESTFIELD("Invoice Rounding Account");`

---

### Codeunit 6620.CollectItemTrkgPerPstDocLine

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.CollectItemTrkgPerPstDocLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3674` — `TempTrkgItemLedgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3675` — `TempTrkgItemLedgEntry.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3677-3680` — `WITH TempItemTrkgEntry DO
        IF FINDSET THEN
          REPEAT
            ItemLedgEntry.GET("Item Ledger Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3690` — `TempTrkgItemLedgEntry.INSERT;`

---

### Codeunit 6620.CopyPurchInvExtTextToDoc

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.CopyPurchInvExtTextToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3048` — `ToPurchLine2.SETRANGE("Document No.",ToPurchLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3049` — `ToPurchLine2.SETRANGE("Attached to Line No.",ToPurchLine."Line No.");`

---

### Codeunit 6620.CopyPurchRcptExtTextToDoc

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchRcptLinesToDoc → Codeunit 6620.CopyPurchRcptExtTextToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2860` — `ToPurchLine2.SETRANGE("Document No.",ToPurchLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2861` — `ToPurchLine2.SETRANGE("Attached to Line No.",ToPurchLine."Line No.");`

---

### Codeunit 6620.CopyPurchReturnShptExtTxtToDoc

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchReturnShptLinesToDoc → Codeunit 6620.CopyPurchReturnShptExtTxtToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3344` — `ToPurchLine2.SETRANGE("Document No.",ToPurchLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3345` — `ToPurchLine2.SETRANGE("Attached to Line No.",ToPurchLine."Line No.");`

---

### Codeunit 6620.GetLastToPurchLineNo

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.GetLastToPurchLineNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3711` — `ToPurchLine.SETRANGE("Document Type",ToPurchHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3712` — `ToPurchLine.SETRANGE("Document No.",ToPurchHeader."No.");`
- **exit** — IF (ToPurchLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3714` — `EXIT(ToPurchLine."Line No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3715` — `EXIT(0);`

---

### Codeunit 6620.InitCurrency

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.InitCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (CurrencyCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4138` — `Currency.GET(CurrencyCode)`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4142` — `Currency.TESTFIELD("Unit-Amount Rounding Precision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4143` — `Currency.TESTFIELD("Amount Rounding Precision");`

---

### Codeunit 6620.InsertOldPurchCombDocNoLine

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.InsertOldPurchCombDocNoLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | INSERT | 1 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3821` — `ToPurchLine2.INSERT;`

---

### Codeunit 6620.InsertOldPurchDocNoLine

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.InsertOldPurchDocNoLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | INSERT | 1 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (SkipCopyFromDescription) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3789` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3797` — `ToPurchLine2.INSERT;`

---

### Codeunit 6620.IsCopyItemTrkg

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.IsCopyItemTrkg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3630-3632` — `WITH ItemLedgEntry DO BEGIN
        IF ISEMPTY THEN
          EXIT(TRUE);`
- **exit** — IF (NOT ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3637` — `EXIT(TRUE);`
- **exit** — IF (NOT ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3644` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3648` — `EXIT(FALSE);`

---

### Codeunit 6620.IsPurchFillExactCostRevLink

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.IsPurchFillExactCostRevLink
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3846-3849` — `WITH ToPurchHeader DO
        CASE FromDocType OF
          FromDocType::"Purchase Receipt":
            EXIT("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3850-3853` — `FromDocType::"Purchase Invoice":
            EXIT(
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND
              ("Currency Code" = CurrencyCode));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3854-3855` — `FromDocType::"Purchase Return Shipment":
            EXIT("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3856-3859` — `FromDocType::"Purchase Credit Memo":
            EXIT(
              ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND
              ("Currency Code" = CurrencyCode));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3861` — `EXIT(FALSE);`

---

### Codeunit 6620.IsRecalculateAmount

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.IsRecalculateAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4050-4052` — `EXIT(
        (FromCurrencyCode <> ToCurrencyCode) OR
        (FromPricesInclVAT <> ToPricesInclVAT));`

---

### Codeunit 6620.IsTimeForUpdate

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.IsTimeForUpdate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CURRENTDATETIME - WindowUpdateDateTime >= 1000) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4159` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4161` — `EXIT(FALSE);`

---

### Codeunit 6620.OpenWindow

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.OpenWindow
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.ReCalcPurchLine

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.ReCalcPurchLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3987-3992` — `WITH ToPurchHeader DO BEGIN
        IF NOT IsRecalculateAmount(
             FromPurchHeader."Currency Code","Currency Code",
             FromPurchHeader."Prices Including VAT","Prices Including VAT")
        THEN
          EXIT;`

---

### Codeunit 6620.SplitPstdPurchLinesPerILE

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPstdPurchLinesPerILE
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | DELETEALL | 1 |
| Table 39 | INSERT | 1 |
| Table 27 | READ | 1 |
| Table 339 | READ | 4 |
| Table 39 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3377` — `FromPurchLineBuf.RESET;`
- **record_write** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3378` — `FromPurchLineBuf.DELETEALL;`
- **exit** — IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine."Prod. Order No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3386` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3388` — `Item.GET(FromPurchLine."No.");`
- **exit** — IF (Item.Type = Item.Type::Service) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3390` — `EXIT(FALSE);`
- **exit** — IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR
         NOT FillExactCostRevLink OR MoveNegLines OR
         NOT ExactCostRevMandatory) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3396` — `EXIT(FALSE);`
- **exit** — IF (FromPurchLine."Job No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3399` — `EXIT(FALSE);`
- **exit** — IF (Quantity <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3409` — `EXIT(FALSE);`
- **record_lookup** — IF (ApplyRec.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3416` — `SkippedLine := SkippedLine OR ApplyRec.FIND('-');`
- **record_write** — IF (("Remaining Quantity" > 0) OR ApplyFully) THEN → IF (FromPurchLineBuf.Quantity <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3469` — `FromPurchLineBuf.INSERT`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3483` — `EXIT(TRUE);`

---

### Codeunit 6620.SplitPurchDocLinesPerItemTrkg

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPurchDocLinesPerItemTrkg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | DELETEALL | 1 |
| Table 39 | DELETEALL | 1 |
| Table 39 | INSERT | 1 |
| Table 337 | READ | 1 |
| Table 337 | WRITE | 1 |
| Table 39 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3495` — `FromPurchLineBuf.RESET;`
- **record_write** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3496` — `FromPurchLineBuf.DELETEALL;`
- **record_filter** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3497` — `TempItemTrkgEntry.RESET;`
- **record_write** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3498` — `TempItemTrkgEntry.DELETEALL;`
- **exit** — IF (MoveNegLines OR NOT ExactCostRevMandatory) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3503` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3581` — `FromPurchLineBuf.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3595` — `EXIT(TRUE);`

---

### Codeunit 6620.UpdatePurchLine

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 6620.UpdatePurchLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 325 | READ | 1 |
| Table 39 | VALIDATE | 15 |

**Source-level effects by branch**

- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1347` — `ToPurchLine.VALIDATE(Type,FromPurchLine.Type);`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1348` — `ToPurchLine.VALIDATE(Description,FromPurchLine.Description);`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1349` — `ToPurchLine.VALIDATE("Description 2",FromPurchLine."Description 2");`
- **record_lookup** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN → IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") THEN → IF (GLAcc."No." <> FromPurchLine."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1354` — `GLAcc.GET(FromPurchLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN → IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") THEN → IF (CopyThisLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1357` — `ToPurchLine.VALIDATE("No.",FromPurchLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN → IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1359` — `ToPurchLine.VALIDATE("No.",FromPurchLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1360` — `ToPurchLine.VALIDATE("Variant Code",FromPurchLine."Variant Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1361` — `ToPurchLine.VALIDATE("Location Code",FromPurchLine."Location Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1362` — `ToPurchLine.VALIDATE("Unit of Measure",FromPurchLine."Unit of Measure");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1363` — `ToPurchLine.VALIDATE("Unit of Measure Code",FromPurchLine."Unit of Measure Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1364` — `ToPurchLine.VALIDATE(Quantity,FromPurchLine.Quantity);`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN → IF (FromPurchLine.Type <> FromPurchLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1366` — `ToPurchHeader.TESTFIELD("Currency Code",FromPurchHeader."Currency Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN → IF (FromPurchLine.Type <> FromPurchLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1367` — `ToPurchLine.VALIDATE("Direct Unit Cost",FromPurchLine."Direct Unit Cost");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN → IF (FromPurchLine.Type <> FromPurchLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1368` — `ToPurchLine.VALIDATE("Line Discount %",FromPurchLine."Line Discount %");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN → IF (FromPurchLine.Type <> FromPurchLine.Type::Item) THEN → IF (ToPurchLine.Quantity <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1370` — `ToPurchLine.VALIDATE("Line Discount Amount",FromPurchLine."Line Discount Amount");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN → IF ((ToPurchLine."Document Type" = ToPurchLine."Document Type"::Order) AND
             (FromPurchLine."Purchasing Code" <> '') AND NOT FromPurchLine."Drop Shipment" AND
             NOT FromPurchLine."Special Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1376` — `ToPurchLine.VALIDATE("Purchasing Code",FromPurchLine."Purchasing Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type = FromPurchLine.Type::" ") AND (FromPurchLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1379` — `ToPurchLine.VALIDATE("No.",FromPurchLine."No.");`

---

### Table 123.GetItemLedgEntries

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchInvLinesToDoc → Table 123.GetItemLedgEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 5802 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — IF (SetQuantity) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table123.txt:477` — `TempItemLedgEntry.RESET;`
- **record_write** — IF (SetQuantity) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table123.txt:478` — `TempItemLedgEntry.DELETEALL;`
- **exit** — IF (SetQuantity) THEN → IF (Type <> Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table123.txt:481` — `EXIT;`
- **exit** — IF (SetQuantity) THEN → IF ("Work Center No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table123.txt:483` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table123.txt:487` — `ValueEntry.SETFILTER("Invoiced Quantity",'<>0');`
- **record_lookup** — IF (ValueEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table123.txt:489-490` — `REPEAT
          ItemLedgEntry.GET(ValueEntry."Item Ledger Entry No.");`

---

### Table 125.GetItemLedgEntries

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Table 125.GetItemLedgEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | DELETEALL | 1 |
| Table 32 | INSERT | 1 |
| Table 32 | READ | 1 |
| Table 5802 | READ | 3 |
| Table 32 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (SetQuantity) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table125.txt:405` — `TempItemLedgEntry.RESET;`
- **record_write** — IF (SetQuantity) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table125.txt:406` — `TempItemLedgEntry.DELETEALL;`
- **exit** — IF (SetQuantity) THEN → IF (Type <> Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table125.txt:409` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table125.txt:413` — `ValueEntry.SETFILTER("Invoiced Quantity",'<>0');`
- **record_lookup** — IF (ValueEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table125.txt:415-416` — `REPEAT
          ItemLedgEntry.GET(ValueEntry."Item Ledger Entry No.");`

---

### Table 23.VendBlockedErrorMessage

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Table 23.CheckBlockedVendOnDocs → Table 23.VendBlockedErrorMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table23.txt:1120` — `ERROR(Text007,Action,Vend2."No.",Vend2.Blocked);`

---

### Table 39.CheckLocationOnWMS

- Depth: 3
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Table 39.CheckLocationOnWMS
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 2 |

**Source-level effects by branch**

- **error** — IF (Type = Type::Item) THEN → IF ("Quantity (Base)" <> 0) THEN → CASE ("Document Type") = "Document Type"::Invoice → IF ("Receipt No." = '') THEN → IF (Location.GET("Location Code") AND Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4845` — `ERROR(Text016,DialogText,FIELDCAPTION("Line No."),"Line No.");`
- **error** — IF (Type = Type::Item) THEN → IF ("Quantity (Base)" <> 0) THEN → CASE ("Document Type") = "Document Type"::"Credit Memo" → IF ("Return Shipment No." = '') THEN → IF (Location.GET("Location Code") AND Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4851` — `ERROR(Text016,DialogText,FIELDCAPTION("Line No."),"Line No.");`

---

### Codeunit 378.DeletePurchLines

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 378.PurchCheckIfAnyExtText → Codeunit 378.DeletePurchLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | DELETE | 1 |
| Table 39 | READ | 5 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:423` — `PurchLine2.SETRANGE("Document Type",PurchLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:424` — `PurchLine2.SETRANGE("Document No.",PurchLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:425` — `PurchLine2.SETRANGE("Attached to Line No.",PurchLine."Line No.");`
- **record_write** — IF (PurchLine2.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:428-429` — `REPEAT
          PurchLine2.DELETE(TRUE);`
- **exit** — IF (PurchLine2.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:431` — `EXIT(TRUE);`

---

### Codeunit 378.ReadLines

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 378.PurchCheckIfAnyExtText → Codeunit 378.ReadLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 279 | READ | 10 |
| Table 280 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:444-445` — `ExtTextHeader.SETCURRENTKEY(
        "Table Name","No.","Language Code","All Language Codes","Starting Date","Ending Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:446` — `ExtTextHeader.SETRANGE("Starting Date",0D,DocDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:447` — `ExtTextHeader.SETFILTER("Ending Date",'%1..|%2',DocDate,0D);`
- **record_filter** — IF (LanguageCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:449` — `ExtTextHeader.SETRANGE("Language Code",'');`
- **exit** — IF (LanguageCode = '') THEN → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:451` — `EXIT;`
- **record_filter** — IF (LanguageCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:453` — `ExtTextHeader.SETRANGE("Language Code",LanguageCode);`
- **record_filter** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:455` — `ExtTextHeader.SETRANGE("All Language Codes",TRUE);`
- **record_filter** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:456` — `ExtTextHeader.SETRANGE("Language Code",'');`
- **exit** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:458` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:462` — `ExtTextLine.SETRANGE("Table Name",ExtTextHeader."Table Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:463` — `ExtTextLine.SETRANGE("No.",ExtTextHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:464` — `ExtTextLine.SETRANGE("Language Code",ExtTextHeader."Language Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:465` — `ExtTextLine.SETRANGE("Text No.",ExtTextHeader."Text No.");`
- **record_write** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:467` — `TmpExtTextLine.DELETEALL;`
- **record_write** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:470` — `TmpExtTextLine.INSERT;`
- **exit** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:472` — `EXIT(TRUE);`

---

### Codeunit 379.GetNewLineNumber

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 379.TransferExtendedText → Codeunit 379.GetNewLineNumber
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (LineNoBuffer.GET(OldLineNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit379.txt:30` — `EXIT(LineNoBuffer."New Line Number");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit379.txt:32` — `EXIT(0);`

---

### Codeunit 379.InsertLineNumbers

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 379.TransferExtendedText → Codeunit 379.InsertLineNumbers
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit379.txt:24` — `LineNoBuffer.INSERT;`

---

### Codeunit 6500.AddTempRecordToSet

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CollectItemTrkgPerPstdDocLine → Codeunit 6500.AddTempRecordToSet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:969` — `TempItemLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:970` — `TempItemLedgEntry.SETRANGE("Serial No.",TempItemLedgEntry2."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:971` — `TempItemLedgEntry.SETRANGE("Lot No.",TempItemLedgEntry2."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:972` — `TempItemLedgEntry.SETRANGE("Warranty Date",TempItemLedgEntry2."Warranty Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:973` — `TempItemLedgEntry.SETRANGE("Expiration Date",TempItemLedgEntry2."Expiration Date");`
- **record_write** — IF (TempItemLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:978` — `TempItemLedgEntry.MODIFY;`
- **record_write** — IF (TempItemLedgEntry.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:980` — `TempItemLedgEntry.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:982` — `TempItemLedgEntry.RESET;`

---

### Codeunit 6500.ExistingExpirationDate

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 6500.ExistingExpirationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2369` — `EXIT;`
- **record_filter** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2376` — `ItemLedgEntry.SETFILTER("Expiration Date",'<>%1',ItemLedgEntry."Expiration Date");`
- **record_filter** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2377` — `ItemLedgEntry.SETRANGE(Open,TRUE);`
- **error** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN → IF (NOT ItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2379` — `ERROR(Text007,LotNo);`

---

### Codeunit 6620.CalcDistributedQty

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPurchDocLinesPerItemTrkg → Codeunit 6620.CalcDistributedQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3600-3601` — `WITH ItemLedgEntry DO BEGIN
        TempItemTrkgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3602` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3603` — `TempItemTrkgEntry.SETRANGE("Source ID","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3604` — `TempItemTrkgEntry.SETFILTER("Source Ref. No.",'<%1',NextLineNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3605` — `TempItemTrkgEntry.SETRANGE("Item Ledger Entry No.","Entry No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3606` — `TempItemTrkgEntry.CALCSUMS("Quantity (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3607` — `TempItemTrkgEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3608` — `EXIT(TempItemTrkgEntry."Quantity (Base)");`

---

### Codeunit 6620.CalculateRevPurchLineAmount

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 6620.CalculateRevPurchLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | VALIDATE | 3 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4130` — `PurchLine.VALIDATE("Direct Unit Cost",DirectUnitCost);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4131` — `PurchLine.VALIDATE("Line Discount Amount",LineDiscAmt);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4132` — `PurchLine.VALIDATE("Inv. Discount Amount",InvDiscAmt);`

---

### Codeunit 6620.CalcVAT

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.ReCalcPurchLine → Codeunit 6620.CalcVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF ((ToPricesInclVAT = FromPricesInclVAT) OR (Value = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3908` — `EXIT;`

---

### Codeunit 6620.CheckUnappliedLines

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPstdPurchLinesPerILE → Codeunit 6620.CheckUnappliedLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **message** — IF (SkippedLine AND MissingExCostRevLink) THEN → IF (NOT WarningDone) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4642` — `MESSAGE(Text030);`

---

### Codeunit 6620.ConfirmApply

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPstdPurchLinesPerILE → Codeunit 6620.ConfirmApply
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.ConvertFromBase

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPstdPurchLinesPerILE → Codeunit 6620.ConvertFromBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.CopyDocLines

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 6620.UpdatePurchLine → Codeunit 6620.CopyDocLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | VALIDATE | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4618` — `EXIT;`
- **record_validation** — IF ((ToPurchLine.Type <> ToPurchLine.Type::" ") AND (ToPurchLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4620` — `ToPurchLine.VALIDATE("Line Discount %",FromPurchLine."Line Discount %");`
- **record_validation** — IF ((ToPurchLine.Type <> ToPurchLine.Type::" ") AND (ToPurchLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4621-4623` — `ToPurchLine.VALIDATE(
          "Inv. Discount Amount",
          ROUND(FromPurchLine."Inv. Discount Amount",Currency."Amount Rounding Precision"));`

---

### Codeunit 6620.CopyPurchExtTextLines

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.CopyPurchInvExtTextToDoc → Codeunit 6620.CopyPurchExtTextLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | INSERT | 1 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3741` — `ToPurchLine2.INSERT;`

---

### Codeunit 6620.GetPurchDocType

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPstdPurchLinesPerILE → Codeunit 6620.GetPurchDocType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3885-3888` — `WITH ItemLedgEntry DO
        CASE "Document Type" OF
          "Document Type"::"Purchase Receipt":
            EXIT(PurchLine."Document Type"::Order);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3889-3890` — `"Document Type"::"Purchase Invoice":
            EXIT(PurchLine."Document Type"::Invoice);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3891-3892` — `"Document Type"::"Purchase Credit Memo":
            EXIT(PurchLine."Document Type"::"Credit Memo");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3893-3894` — `"Document Type"::"Purchase Return Shipment":
            EXIT(PurchLine."Document Type"::"Return Order");`

---

### Codeunit 6620.GetQtyOfPurchILENotShipped

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPurchDocLinesPerItemTrkg → Codeunit 6620.GetQtyOfPurchILENotShipped
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4255` — `EXIT(QtyNotShipped);`
- **exit** — IF (NOT FINDSET(FALSE,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4259` — `EXIT(QtyNotShipped);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4260-4261` — `REPEAT
          ItemLedgerEntryLocal.GET("Outbound Item Entry No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4272` — `EXIT(QtyNotShipped);`

---

### Codeunit 6620.InsertTempItemTrkgEntry

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPurchDocLinesPerItemTrkg → Codeunit 6620.InsertTempItemTrkgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | INSERT | 1 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (QtyBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3654` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3666` — `TempItemTrkgEntry.INSERT;`

---

### Codeunit 6620.IsSplitItemLedgEntry

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPurchDocLinesPerItemTrkg → Codeunit 6620.IsSplitItemLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3616-3617` — `WITH OrgItemLedgEntry DO BEGIN
        ItemLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3618` — `ItemLedgEntry.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3619` — `ItemLedgEntry.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3620` — `ItemLedgEntry.SETRANGE("Document Line No.","Document Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3621` — `ItemLedgEntry.SETRANGE("Lot No.","Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3622` — `ItemLedgEntry.SETRANGE("Serial No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3623` — `ItemLedgEntry.SETFILTER("Entry No.",'<%1',"Entry No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3624` — `EXIT(NOT ItemLedgEntry.ISEMPTY);`

---

### Codeunit 6620.SetDefaultValuesToPurchLine

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 6620.UpdatePurchLine → Codeunit 6620.SetDefaultValuesToPurchLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.Sign

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPstdPurchLinesPerILE → Codeunit 6620.Sign
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Quantity < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4182` — `EXIT(-1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4183` — `EXIT(1);`

---

### Codeunit 6620.UpdateRevPurchLineAmount

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPstdPurchLinesPerILE → Codeunit 6620.UpdateRevPurchLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF ((OrgQtyBase = 0) OR (PurchLine.Quantity = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4100` — `EXIT;`

---

### Codeunit 99000845.DeleteReservEntries

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.DeleteReservEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 8 |
| Table 246 | REF | 2 |
| Table 99000829 | REF | 2 |

**Source-level effects by branch**

- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1870` — `CalcReservEntry4.RESET;`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1874` — `CalcReservEntry4.SETRANGE("Reservation Status",CalcReservEntry4."Reservation Status"::Reservation);`
- **record_calculation** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN → IF (NOT CalcReservEntry4.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1876` — `CalcReservEntry4.CALCSUMS("Quantity (Base)");`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1879` — `CalcReservEntry4.SETFILTER("Reservation Status",'<>%1',CalcReservEntry4."Reservation Status"::Reservation);`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1880` — `CalcReservEntry4.SETFILTER("Item Tracking",'<>%1',CalcReservEntry4."Item Tracking"::None);`
- **record_calculation** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN → IF (NOT CalcReservEntry4.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1882` — `CalcReservEntry4.CALCSUMS("Quantity (Base)");`

---

### Codeunit 99000845.SetPurchLine

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.SetPurchLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:194` — `TempTrackingSpecification.DELETEALL;`

---

### Table 123.FilterPstdDocLineValueEntries

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchInvLinesToDoc → Table 123.GetItemLedgEntries → Table 123.FilterPstdDocLineValueEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table123.txt:503` — `ValueEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table123.txt:504` — `ValueEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table123.txt:505` — `ValueEntry.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table123.txt:506` — `ValueEntry.SETRANGE("Document Type",ValueEntry."Document Type"::"Purchase Invoice");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table123.txt:507` — `ValueEntry.SETRANGE("Document Line No.","Line No.");`

---

### Table 125.FilterPstdDocLineValueEntries

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Table 125.GetItemLedgEntries → Table 125.FilterPstdDocLineValueEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table125.txt:429` — `ValueEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table125.txt:430` — `ValueEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table125.txt:431` — `ValueEntry.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table125.txt:432` — `ValueEntry.SETRANGE("Document Type",ValueEntry."Document Type"::"Purchase Credit Memo");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table125.txt:433` — `ValueEntry.SETRANGE("Document Line No.","Line No.");`

---

### Table 14.GetRequirementText

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Table 39.CheckLocationOnWMS → Table 14.GetRequirementText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — CASE (FieldNumber) = FIELDNO("Require Shipment") (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:637` — `EXIT(SELECTSTR(1,Text000));`
- **exit** — CASE (FieldNumber) = FIELDNO("Require Receive") (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:639` — `EXIT(SELECTSTR(2,Text000));`
- **exit** — CASE (FieldNumber) = FIELDNO("Require Pick") (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:641` — `EXIT(SELECTSTR(3,Text000));`
- **exit** — CASE (FieldNumber) = FIELDNO("Require Put-away") (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:643` — `EXIT(SELECTSTR(4,Text000));`

---

### Table 330.ExchangeAmtFCYToLCY

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.ReCalcPurchLine → Table 330.ExchangeAmtFCYToLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:184` — `EXIT(Amount);`
- **exit** — IF ("Relational Currency Code" = '') ELSE → CASE (FixExchangeRateAmt) = "Fix Exchange Rate Amount"::Both → CASE ("Fix Exchange Rate Amount") = "Fix Exchange Rate Amount"::Both (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:238` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:245` — `EXIT(Amount);`

---

### Table 330.ExchangeAmtLCYToFCY

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.ReCalcPurchLine → Table 330.ExchangeAmtLCYToFCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:137` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:178` — `EXIT(Amount);`

---

### Table 337.UpdateItemTracking

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Table 337.UpdateItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 339.AppliedOutbndEntryExists

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPstdPurchLinesPerILE → Table 339.AppliedOutbndEntryExists
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table339.txt:91` — `EXIT(FINDSET);`

---

### Table 339.Fixed

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPstdPurchLinesPerILE → Table 339.Fixed
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF ("Outbound Item Entry No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table339.txt:159` — `EXIT(FALSE);`
- **exit** — IF (NOT InboundItemLedgerEntry.GET("Inbound Item Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table339.txt:161` — `EXIT(TRUE);`
- **exit** — IF (InboundItemLedgerEntry."Applies-to Entry" = "Outbound Item Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table339.txt:163` — `EXIT(TRUE);`
- **exit** — IF (NOT OutboundItemLedgerEntry.GET("Outbound Item Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table339.txt:165` — `EXIT(TRUE);`
- **exit** — IF (OutboundItemLedgerEntry."Applies-to Entry" = "Inbound Item Entry No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table339.txt:167` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table339.txt:168` — `EXIT(FALSE);`

---

### Table 339.Returned

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPstdPurchLinesPerILE → Table 339.Returned
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table339.txt:488` — `EXIT(-OutboundApplied(EntryNo,TRUE) - InboundApplied(EntryNo,TRUE));`

---

### Table 39.Signed

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Table 39.Signed
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — CASE ("Document Type") = "Document Type"::Quote,
        "Document Type"::Order,
        "Document Type"::Invoice,
        "Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3368` — `EXIT(Value);`
- **exit** — CASE ("Document Type") = "Document Type"::"Return Order",
        "Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3371` — `EXIT(-Value);`

---

### Table 39.UpdateWithWarehouseReceive

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 6620.UpdatePurchLine → Table 39.UpdateWithWarehouseReceive
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 4.InitRoundingPrecision

- Depth: 4
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.InitCurrency → Table 4.InitRoundingPrecision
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

### Codeunit 6500.GetLotSNDataSet

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 6500.ExistingExpirationDate → Codeunit 6500.GetLotSNDataSet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2342` — `ItemLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2343` — `ItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code",Positive,"Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2345` — `ItemLedgEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2346` — `ItemLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2347` — `ItemLedgEntry.SETRANGE("Variant Code",Variant);`
- **record_filter** — IF (LotNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2349` — `ItemLedgEntry.SETRANGE("Lot No.",LotNo)`
- **record_filter** — IF (LotNo <> '') ELSE → IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2352` — `ItemLedgEntry.SETRANGE("Serial No.",SerialNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2353` — `ItemLedgEntry.SETRANGE(Positive,TRUE);`
- **exit** — IF (NOT ItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2356` — `EXIT(ItemLedgEntry.FINDLAST);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2358` — `ItemLedgEntry.SETRANGE(Open);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2359` — `EXIT(ItemLedgEntry.FINDLAST);`

---

### Codeunit 6500.ItemTrackingOption

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Table 337.UpdateItemTracking → Codeunit 6500.ItemTrackingOption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.RetrieveAppliedExpirationDate

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CollectItemTrkgPerPstdDocLine → Codeunit 6500.AddTempRecordToSet → Codeunit 6500.RetrieveAppliedExpirationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 339 | READ | 4 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3380-3382` — `WITH TempItemLedgEntry DO BEGIN
        IF Positive THEN
          EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3384` — `ItemApplnEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3385` — `ItemApplnEntry.SETCURRENTKEY("Outbound Item Entry No.","Item Ledger Entry No.","Cost Application");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3386` — `ItemApplnEntry.SETRANGE("Outbound Item Entry No.","Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3387` — `ItemApplnEntry.SETRANGE("Item Ledger Entry No.","Entry No.");`
- **record_lookup** — IF (ItemApplnEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3389` — `ItemLedgEntry.GET(ItemApplnEntry."Inbound Item Entry No.");`

---

### Codeunit 6520.SpecificTracking

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 6500.ExistingExpirationDate → Codeunit 6520.SpecificTracking
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (((SerialNo <> '') AND ItemTrackingCode."SN Specific Tracking") OR
         ((LotNo <> '') AND ItemTrackingCode."Lot Specific Tracking")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6520.txt:815` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6520.txt:817` — `EXIT(FALSE);`

---

### Codeunit 99000778.DerivePlanningFilter

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.DeleteReservEntries → Codeunit 99000778.DerivePlanningFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 246 | READ | 1 |
| Table 99000829 | READ | 1 |
| Table 246 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) THEN → IF (NOT FilterPlanningComponent.GET(FromReservEntry.GETFILTER("Source ID"),FromReservEntry.GETFILTER("Source Batch Name"),
               FilterPlanningComponent."Worksheet Line No.",FilterPlanningComponent."Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000778.txt:875` — `EXIT(FALSE);`
- **exit** — IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) ELSE → IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) THEN → IF (NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),
                 FromReservEntry.GETFILTER("Source Batch Name"),FilterReqLine."Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000778.txt:899` — `EXIT(FALSE);`

---

### Codeunit 99000830.SignFactor

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.SetPurchLine → Codeunit 99000830.SignFactor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | REF | 1 |
| Table 210 | REF | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Sales Line" → IF (ReservEntry."Source Subtype" IN [3,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:428` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Sales Line" → IF (ReservEntry."Source Subtype" IN [3,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:430` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" → IF (ReservEntry."Source Subtype" = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:433` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" → IF (ReservEntry."Source Subtype" = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:435` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" → IF (ReservEntry."Source Subtype" IN [3,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:438` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" → IF (ReservEntry."Source Subtype" IN [3,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:440` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:443` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) ELSE → IF (ReservEntry."Source Subtype" IN [1,3,4,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:446` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) ELSE → IF (ReservEntry."Source Subtype" IN [1,3,4,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:448` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:450` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Ledger Entry" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:452` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:454` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:456` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:458` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:460` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Planning Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:462` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:465` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:467` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" → IF (ReservEntry."Source Subtype" IN [3]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:470` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" → IF (ReservEntry."Source Subtype" IN [3]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:472` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Job Planning Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:474` — `EXIT(-1);`

---

### Codeunit 99000845.AutoTrack

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2591` — `CalcReservEntry.TESTFIELD("Source Type");`
- **exit** — IF (CalcReservEntry."Item No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2593` — `EXIT;`
- **exit** — IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2597` — `EXIT;`
- **exit** — IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Service Line"]) THEN → IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2601` — `EXIT;`
- **exit** — IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) THEN → IF (CalcReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2606` — `EXIT;`
- **exit** — IF (QtyToTrack = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2614` — `EXIT;`

---

### Codeunit 99000845.CallCalcReservedQtyOnPick

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.SetPurchLine → Codeunit 99000845.CallCalcReservedQtyOnPick
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

---

### Codeunit 99000845.DeleteReservEntries2

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 22

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | DELETE | 1 |
| Table 99000849 | DELETE | 1 |
| Table 337 | INSERT | 1 |
| Table 337 | MODIFY | 4 |
| Table 246 | READ | 1 |
| Table 337 | READ | 15 |
| Table 99000849 | READ | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
| Table 337 | VALIDATE | 4 |
| Table 337 | WRITE | 6 |
| Table 99000849 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1913` — `ReservEntry.SETRANGE("Reservation Status");`
- **exit** — IF (ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1915` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1921` — `ReservEntry.TESTFIELD("Source Type");`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::None (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1938` — `ReservEntry.SETRANGE("Serial No.",'');`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::None (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1939` — `ReservEntry.SETRANGE("Lot No.",'');`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::Match → IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1948` — `ReservEntry.SETRANGE("Serial No.",CurrentSerialNo);`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::Match → IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1949` — `ReservEntry.SETRANGE("Lot No.",CurrentLotNo);`
- **exit** — IF (SignFactor * QtyTracked * DownToQuantity < 0) ELSE → IF (ABS(QtyTracked) < ABS(DownToQuantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1960` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1964-1965` — `FOR Status := Status::Prospect DOWNTO Status::Reservation DO BEGIN
        ReservEntry.SETRANGE("Reservation Status",Status);`
- **record_write** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) THEN → CASE (Status) = Status::Prospect (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1969-1971` — `REPEAT
                IF (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll THEN BEGIN
                  ReservEntry.DELETE;`
- **record_validation** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1975` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1976` — `ReservEntry.MODIFY;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1981-1984` — `Status::Surplus:
              REPEAT
                IF CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive) THEN // Find related entry
                  ERROR(Text007);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1981-1984` — `Status::Surplus:
              REPEAT
                IF CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive) THEN // Find related entry
                  ERROR(Text007);`
- **record_write** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) THEN → IF (NOT DeleteAll AND
                     ((CalcReservEntry4."Lot No." <> '') OR (CalcReservEntry4."Serial No." <> ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1993` — `CalcReservEntry4.INSERT;`
- **record_validation** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1997` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1998` — `ReservEntry.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2004-2008` — `Status::Tracking,Status::Reservation:
              FOR Release := Release::"Non-Inventory" TO Release::Inventory DO BEGIN
                // Release non-inventory reservations in first cycle
                REPEAT
                  CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive);`
- **record_validation** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2015` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2016` — `ReservEntry.MODIFY;`
- **record_validation** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE → IF (NOT QuantityIsValidated) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2043` — `CalcReservEntry4.VALIDATE("Quantity (Base)",-ReservEntry."Quantity (Base)");`
- **record_write** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2045` — `CalcReservEntry4.MODIFY;`

---

### Codeunit 99000845.GetItemSetup

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.SetPurchLine → Codeunit 99000845.GetItemSetup
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 6502 | READ | 1 |
| Table 99000765 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3044` — `Item.GET(ReservEntry."Item No.");`
- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN → IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3046` — `ItemTrackingCode.GET(Item."Item Tracking Code")`
- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3051` — `MfgSetup.GET;`

---

### Codeunit 99000845.SetPointerFilter

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SetPointerFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2499-2502` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status",
        "Shipment Date","Expected Receipt Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2503` — `ReservEntry.SETRANGE("Source ID",ReservEntry."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2504` — `ReservEntry.SETRANGE("Source Ref. No.",ReservEntry."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2505` — `ReservEntry.SETRANGE("Source Type",ReservEntry."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2506` — `ReservEntry.SETRANGE("Source Subtype",ReservEntry."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2507` — `ReservEntry.SETRANGE("Source Batch Name",ReservEntry."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2508` — `ReservEntry.SETRANGE("Source Prod. Order Line",ReservEntry."Source Prod. Order Line");`

---

### Codeunit 99000845.SourceQuantity

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2785` — `EXIT(GetSourceRecordValue(ReservEntry,SetAsCurrent,0));`

---

### Table 14.RequireReceive

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 6620.UpdatePurchLine → Table 39.UpdateWithWarehouseReceive → Table 14.RequireReceive
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:504` — `EXIT(Location."Require Receive");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:505` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:506` — `EXIT(WhseSetup."Require Receive");`

---

### Table 14.RequireShipment

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 6620.UpdatePurchLine → Table 39.UpdateWithWarehouseReceive → Table 14.RequireShipment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:488` — `EXIT(Location."Require Shipment");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:489` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:490` — `EXIT(WhseSetup."Require Shipment");`

---

### Table 330.FindCurrency

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.ReCalcPurchLine → Table 330.ExchangeAmtFCYToLCY → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 339.CostApplication

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPstdPurchLinesPerILE → Table 339.AppliedOutbndEntryExists → Table 339.CostApplication
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table339.txt:190` — `EXIT((Quantity > 0) AND ("Item Ledger Entry No." = "Inbound Item Entry No."))`

---

### Table 339.InboundApplied

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPstdPurchLinesPerILE → Table 339.Returned → Table 339.InboundApplied
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |
| Table 339 | READ | 6 |

**Source-level effects by branch**

- **exit** — IF (NOT OriginalEntry.GET(EntryNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table339.txt:463` — `EXIT(0);`
- **exit** — IF (OriginalEntry."Entry Type" = OriginalEntry."Entry Type"::Transfer) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table339.txt:465` — `EXIT(0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table339.txt:466` — `Applications.SETCURRENTKEY("Inbound Item Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table339.txt:467` — `Applications.SETFILTER("Outbound Item Entry No.",'<>%1',0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table339.txt:468` — `Applications.SETRANGE("Inbound Item Entry No.",EntryNo);`
- **record_filter** — IF (OriginalEntry.Quantity < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table339.txt:470` — `Applications.SETRANGE("Item Ledger Entry No.",EntryNo);`
- **record_lookup** — IF (Applications.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table339.txt:473-479` — `REPEAT
          IF ItemEntry.GET(Applications."Outbound Item Entry No.") THEN
            IF SameType THEN BEGIN
              IF (ItemEntry."Entry Type" = OriginalEntry."Entry Type") OR
                 (ItemEntry."Applies-to Entry" <> 0)
              THEN
                Quantity := Quantity + Applications.Quantity`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table339.txt:483` — `EXIT(Quantity);`

---

### Table 339.OutboundApplied

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchCrMemoLinesToDoc → Codeunit 6620.SplitPstdPurchLinesPerILE → Table 339.Returned → Table 339.OutboundApplied
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |
| Table 339 | READ | 5 |

**Source-level effects by branch**

- **exit** — IF (NOT OriginalEntry.GET(EntryNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table339.txt:436` — `EXIT(0);`
- **exit** — IF (OriginalEntry."Entry Type" = OriginalEntry."Entry Type"::Transfer) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table339.txt:438` — `EXIT(0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table339.txt:439` — `Applications.SETCURRENTKEY("Outbound Item Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table339.txt:440` — `Applications.SETRANGE("Outbound Item Entry No.",EntryNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table339.txt:441` — `Applications.SETRANGE("Item Ledger Entry No.",EntryNo);`
- **record_lookup** — IF (Applications.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table339.txt:444-448` — `REPEAT
          IF ItemEntry.GET(Applications."Inbound Item Entry No.") THEN
            IF SameType THEN BEGIN
              IF ItemEntry."Entry Type" = OriginalEntry."Entry Type" THEN
                Quantity := Quantity + Applications.Quantity`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table339.txt:452` — `EXIT(Quantity);`

---

### Table 39.InitOutstanding

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 6620.UpdatePurchLine → Codeunit 6620.SetDefaultValuesToPurchLine → Table 39.InitOutstanding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 39.InitQtyToReceive

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 6620.UpdatePurchLine → Codeunit 6620.SetDefaultValuesToPurchLine → Table 39.InitQtyToReceive
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 39.InitQtyToShip

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 6620.UpdatePurchLine → Codeunit 6620.SetDefaultValuesToPurchLine → Table 39.InitQtyToShip
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 39.SetDefaultQuantity

- Depth: 5
- Call path: Report 492 → Codeunit 6620.CopyPurchDoc → Codeunit 6620.CopyPurchLine → Codeunit 6620.UpdatePurchLine → Table 39.UpdateWithWarehouseReceive → Table 39.SetDefaultQuantity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Report 492.LookupDocNo

CASE condition: DocType
- Source: Report492.txt:228
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)
- Source: Report492.txt:238
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy…
    - Unresolved incoming values: PurchHeader."Document Type", DocType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')
- Source: Report492.txt:243
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Buy-from Vendor No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)) = True
    - Unresolved incoming values: DocNo, PurchHeader."Buy-from Vendor No."
  - Incoming path 2: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)) = False
    - Unresolved incoming values: DocNo, PurchHeader."Buy-from Vendor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchHeader.SETCURRENTKEY("Document Type","Buy-from Vendor No.")
- Source: Report492.txt:244
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)) = True -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True
  - Incoming path 2: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)) = False -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchHeader.FIND('=><')
- Source: Report492.txt:246
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)) = True -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchHeader.SETCURRENTKEY("Document Type","Buy-from Vendor No.")) = True
  - Incoming path 2: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)) = False -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchHeader.SETCURRENTKEY("Document Type","Buy-from Vendor No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,FromPurchHeader) = ACTION::LookupOK
- Source: Report492.txt:248
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)) = True -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchHeader.SETCURRENTKEY("Document Type","Buy-from Vendor No.")) = True -> IF (FromPurchHeader.FIND('=><')) = True
    - Unresolved incoming values: FromPurchHeader, ACTION
  - Incoming path 2: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)) = False -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchHeader.SETCURRENTKEY("Document Type","Buy-from Vendor No.")) = True -> IF (FromPurchHeader.FIND('=><')) = True
    - Unresolved incoming values: FromPurchHeader, ACTION
  - Incoming path 3: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)) = True -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchHeader.SETCURRENTKEY("Document Type","Buy-from Vendor No.")) = True -> IF (FromPurchHeader.FIND('=><')) = False
    - Unresolved incoming values: FromPurchHeader, ACTION
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')
- Source: Report492.txt:254
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Buy-from Vendor No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Receipt")
    - Unresolved incoming values: DocNo, PurchHeader."Buy-from Vendor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchRcptHeader.SETCURRENTKEY("Buy-from Vendor No.")
- Source: Report492.txt:255
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Receipt") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchRcptHeader.FIND('=><')
- Source: Report492.txt:257
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Receipt") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchRcptHeader.SETCURRENTKEY("Buy-from Vendor No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,FromPurchRcptHeader) = ACTION::LookupOK
- Source: Report492.txt:259
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Receipt") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchRcptHeader.SETCURRENTKEY("Buy-from Vendor No.")) = True -> IF (FromPurchRcptHeader.FIND('=><')) = True
    - Unresolved incoming values: FromPurchRcptHeader, ACTION
  - Incoming path 2: CASE DocType IN (DocType::"Posted Receipt") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchRcptHeader.SETCURRENTKEY("Buy-from Vendor No.")) = True -> IF (FromPurchRcptHeader.FIND('=><')) = False
    - Unresolved incoming values: FromPurchRcptHeader, ACTION
  - Incoming path 3: CASE DocType IN (DocType::"Posted Receipt") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchRcptHeader.SETCURRENTKEY("Buy-from Vendor No.")) = False
    - Unresolved incoming values: FromPurchRcptHeader, ACTION
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')
- Source: Report492.txt:265
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Buy-from Vendor No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Invoice")
    - Unresolved incoming values: DocNo, PurchHeader."Buy-from Vendor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchInvHeader.SETCURRENTKEY("Buy-from Vendor No.")
- Source: Report492.txt:266
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Invoice") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchInvHeader.FIND('=><')
- Source: Report492.txt:268
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Invoice") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchInvHeader.SETCURRENTKEY("Buy-from Vendor No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,FromPurchInvHeader) = ACTION::LookupOK
- Source: Report492.txt:270
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Invoice") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchInvHeader.SETCURRENTKEY("Buy-from Vendor No.")) = True -> IF (FromPurchInvHeader.FIND('=><')) = True
    - Unresolved incoming values: FromPurchInvHeader, ACTION
  - Incoming path 2: CASE DocType IN (DocType::"Posted Invoice") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchInvHeader.SETCURRENTKEY("Buy-from Vendor No.")) = True -> IF (FromPurchInvHeader.FIND('=><')) = False
    - Unresolved incoming values: FromPurchInvHeader, ACTION
  - Incoming path 3: CASE DocType IN (DocType::"Posted Invoice") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchInvHeader.SETCURRENTKEY("Buy-from Vendor No.")) = False
    - Unresolved incoming values: FromPurchInvHeader, ACTION
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')
- Source: Report492.txt:276
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Buy-from Vendor No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Return Shipment")
    - Unresolved incoming values: DocNo, PurchHeader."Buy-from Vendor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReturnShptHeader.SETCURRENTKEY("Buy-from Vendor No.")
- Source: Report492.txt:277
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Return Shipment") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReturnShptHeader.FIND('=><')
- Source: Report492.txt:279
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Return Shipment") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromReturnShptHeader.SETCURRENTKEY("Buy-from Vendor No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,FromReturnShptHeader) = ACTION::LookupOK
- Source: Report492.txt:281
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Return Shipment") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromReturnShptHeader.SETCURRENTKEY("Buy-from Vendor No.")) = True -> IF (FromReturnShptHeader.FIND('=><')) = True
    - Unresolved incoming values: FromReturnShptHeader, ACTION
  - Incoming path 2: CASE DocType IN (DocType::"Posted Return Shipment") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromReturnShptHeader.SETCURRENTKEY("Buy-from Vendor No.")) = True -> IF (FromReturnShptHeader.FIND('=><')) = False
    - Unresolved incoming values: FromReturnShptHeader, ACTION
  - Incoming path 3: CASE DocType IN (DocType::"Posted Return Shipment") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromReturnShptHeader.SETCURRENTKEY("Buy-from Vendor No.")) = False
    - Unresolved incoming values: FromReturnShptHeader, ACTION
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')
- Source: Report492.txt:287
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Buy-from Vendor No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Credit Memo")
    - Unresolved incoming values: DocNo, PurchHeader."Buy-from Vendor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchCrMemoHeader.SETCURRENTKEY("Buy-from Vendor No.")
- Source: Report492.txt:288
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Credit Memo") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchCrMemoHeader.FIND('=><')
- Source: Report492.txt:290
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Credit Memo") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchCrMemoHeader.SETCURRENTKEY("Buy-from Vendor No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,FromPurchCrMemoHeader) = ACTION::LookupOK
- Source: Report492.txt:292
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Credit Memo") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchCrMemoHeader.SETCURRENTKEY("Buy-from Vendor No.")) = True -> IF (FromPurchCrMemoHeader.FIND('=><')) = True
    - Unresolved incoming values: FromPurchCrMemoHeader, ACTION
  - Incoming path 2: CASE DocType IN (DocType::"Posted Credit Memo") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchCrMemoHeader.SETCURRENTKEY("Buy-from Vendor No.")) = True -> IF (FromPurchCrMemoHeader.FIND('=><')) = False
    - Unresolved incoming values: FromPurchCrMemoHeader, ACTION
  - Incoming path 3: CASE DocType IN (DocType::"Posted Credit Memo") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchCrMemoHeader.SETCURRENTKEY("Buy-from Vendor No.")) = False
    - Unresolved incoming values: FromPurchCrMemoHeader, ACTION
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 492.ValidateDocNo

IF condition: DocNo = ''
- Source: Report492.txt:169
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocNo <> FromPurchHeader."No."
- Source: Report492.txt:172
- Table field references:
  - FromPurchHeader -> Table 38 (Purchase Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo = '') = False
    - Unresolved incoming values: DocNo, FromPurchHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DocType
- Source: Report492.txt:174
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Document Type" IN                    [PurchHeader."Document Type"::"Return Order",PurchHeader."Document Type"::"Credit Memo"]
- Source: Report492.txt:186
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo = '') = False -> IF (DocNo <> FromPurchHeader."No.") = True -> CASE DocType IN (DocType::"Posted Receipt")
    - Unresolved incoming values: PurchHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Document Type" IN                    [PurchHeader."Document Type"::Order,PurchHeader."Document Type"::Invoice]
- Source: Report492.txt:202
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo = '') = False -> IF (DocNo <> FromPurchHeader."No.") = True -> CASE DocType IN (DocType::"Posted Return Shipment")
    - Unresolved incoming values: PurchHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchDoc

IF condition: FromDocNo = ''
- Source: Codeunit6620.txt:582
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromDocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromDocType
- Source: Codeunit6620.txt:587
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: Codeunit6620.txt:596
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp…
    - Unresolved incoming values: MoveNegLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "No.")
- Source: Codeunit6620.txt:598
- Table field references:
  - FromPurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
  - FromPurchHeader -> Table 38 (Purchase Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True
    - Unresolved incoming values: FromPurchHeader."Document Type", FromPurchHeader."No."
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = False
    - Unresolved incoming values: FromPurchHeader."Document Type", FromPurchHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: Codeunit6620.txt:602
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = False -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = False
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: Codeunit6620.txt:608
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::"Posted Receipt")
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: Codeunit6620.txt:616
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::"Posted Invoice")
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: Codeunit6620.txt:622
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::"Posted Return Shipment")
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: Codeunit6620.txt:629
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::"Posted Credit Memo")
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateToHeader
- Source: Codeunit6620.txt:636
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = False -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = False -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True
    - Unresolved incoming values: CreateToHeader
  - 31 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: Codeunit6620.txt:643
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = False -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = False -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - 31 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine.FINDFIRST
- Source: Codeunit6620.txt:644
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToPurchLine.FINDFIRST
  - Incoming path 2: CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = False -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToPurchLine.FINDFIRST
  - Incoming path 3: CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = False -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToPurchLine.FINDFIRST
  - 31 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                  CONFIRM(                    Text002 +                    Text003,TRUE,                    "Document Type","No.")
- Source: Codeunit6620.txt:646
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (ToPurchLine.FINDFIRST) = True
    - Unresolved incoming values: Text002, Text003
  - Incoming path 2: IF (MoveNegLines) = False -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (ToPurchLine.FINDFIRST) = True
    - Unresolved incoming values: Text002, Text003
  - Incoming path 3: IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = False -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (ToPurchLine.FINDFIRST) = True
    - Unresolved incoming values: Text002, Text003
  - 31 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine.FINDLAST
- Source: Codeunit6620.txt:657
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = True
    - Unresolved incoming values: ToPurchLine.FINDLAST
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = False -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = True
    - Unresolved incoming values: ToPurchLine.FINDLAST
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = False -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = True
    - Unresolved incoming values: ToPurchLine.FINDLAST
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: Codeunit6620.txt:662
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> CASE 
    - Unresolved incoming values: IncludeHeader
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> CASE 
    - Unresolved incoming values: IncludeHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> CASE 
    - Unresolved incoming values: IncludeHeader
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend.GET(FromPurchHeader."Buy-from Vendor No.")
- Source: Codeunit6620.txt:663
- Table field references:
  - FromPurchHeader -> Table 38 (Purchase Header).Buy-from Vendor No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromPurchHeader."Buy-from Vendor No."
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromPurchHeader."Buy-from Vendor No."
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromPurchHeader."Buy-from Vendor No."
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend.GET(FromPurchHeader."Pay-to Vendor No.")
- Source: Codeunit6620.txt:665
- Table field references:
  - FromPurchHeader -> Table 38 (Purchase Header).Pay-to Vendor No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> CASE  -> IF (IncludeHeader) = True -> IF (Vend.GET(FromPurchHeader."Buy-from Vendor No.")) = True -> CASE 
    - Unresolved incoming values: FromPurchHeader."Pay-to Vendor No."
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> CASE  -> IF (IncludeHeader) = True -> IF (Vend.GET(FromPurchHeader."Buy-from Vendor No.")) = True -> CASE 
    - Unresolved incoming values: FromPurchHeader."Pay-to Vendor No."
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE 
    - Unresolved incoming values: FromPurchHeader."Pay-to Vendor No."
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromDocType
- Source: Codeunit6620.txt:668
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <> "Document Type"::Order
- Source: Codeunit6620.txt:679
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,             PurchDocType::"Blanket Order",             PurchDo…
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromDocType IN [PurchDocType::Quote,PurchDocType::"Blanket Order"]
- Source: Codeunit6620.txt:681
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,             PurchDocType::"Blanket Order",             PurchDo… -> IF ("Document Type" <> "Document Type"::Order) = True
    - Unresolved incoming values: FromDocType, PurchDocType
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,             PurchDocType::"Blanket Order",             PurchDo… -> IF ("Document Type" <> "Document Type"::Order) = False
    - Unresolved incoming values: FromDocType, PurchDocType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldPurchHeader."Posting Date" = 0D
- Source: Codeunit6620.txt:682
- Table field references:
  - OldPurchHeader -> Table 38 (Purchase Header).Posting Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,             PurchDocType::"Blanket Order",             PurchDo… -> IF ("Document Type" <> "Document Type"::Order) = True -> IF (FromDocType IN [PurchDocType::Quote,PurchDocType::"Blanket Order"]) = True
    - Unresolved incoming values: OldPurchHeader."Posting Date"
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,             PurchDocType::"Blanket Order",             PurchDo… -> IF ("Document Type" <> "Document Type"::Order) = False -> IF (FromDocType IN [PurchDocType::Quote,PurchDocType::"Blanket Order"]) = True
    - Unresolved incoming values: OldPurchHeader."Posting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status = Status::Released
- Source: Codeunit6620.txt:710
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IncludeHeader) = True -> IF (Vend.GET(FromPurchHeader."Buy-from Vendor No.")) = True -> CASE  -> IF (Vend.GET(FromPurchHeader."Pay-to Vendor No.")) = True -> CASE  -> CASE 
    - Unresolved incoming values: Status
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE 
    - Unresolved incoming values: Status
  - Incoming path 3: CASE 
    - Unresolved incoming values: Status
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR IncludeHeader
- Source: Codeunit6620.txt:714
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - Incoming path 2: CASE  -> IF (Status = Status::Released) = True -> CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - Incoming path 3: CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: Codeunit6620.txt:716
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 2: CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 3: CASE  -> CASE  -> IF (Status = Status::Released) = True -> CASE  -> IF (MoveNegLines OR IncludeHeader) = True -> CASE 
    - Unresolved incoming values: MoveNegLines
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateLines
- Source: Codeunit6620.txt:720
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 2: CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 3: CASE 
    - Unresolved incoming values: RecalculateLines
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR              ((FromDocType = PurchDocType::"Posted Credit Memo") AND               …
- Source: Codeunit6620.txt:731
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: FromDocType, PurchDocType
  - Incoming path 2: CASE 
    - Unresolved incoming values: FromDocType, PurchDocType
  - Incoming path 3: CASE 
    - Unresolved incoming values: FromDocType, PurchDocType
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromDocType = PurchDocType::"Posted Invoice"
- Source: Codeunit6620.txt:737
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True
    - Unresolved incoming values: FromDocType, PurchDocType
  - Incoming path 2: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True
    - Unresolved incoming values: FromDocType, PurchDocType
  - Incoming path 3: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True
    - Unresolved incoming values: FromDocType, PurchDocType
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgEntry.FINDFIRST
- Source: Codeunit6620.txt:744
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True -> IF (FromDocType = PurchDocType::"Posted Invoice") = True -> CASE 
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - Incoming path 2: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True -> IF (FromDocType = PurchDocType::"Posted Invoice") = True -> CASE 
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - Incoming path 3: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True -> IF (FromDocType = PurchDocType::"Posted Invoice") = True -> CASE 
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromDocType = PurchDocType::"Posted Invoice"
- Source: Codeunit6620.txt:745
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True -> IF (FromDocType = PurchDocType::"Posted Invoice") = True -> CASE  -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: FromDocType, PurchDocType
  - Incoming path 2: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True -> IF (FromDocType = PurchDocType::"Posted Invoice") = True -> CASE  -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: FromDocType, PurchDocType
  - Incoming path 3: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True -> IF (FromDocType = PurchDocType::"Posted Invoice") = True -> CASE  -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: FromDocType, PurchDocType
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Blanket Order","Document Type"::Quote]
- Source: Codeunit6620.txt:760
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Codeunit6620.txt:764
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Payment Terms Code" <> '') AND ("Document Date" <> 0D)
- Source: Codeunit6620.txt:768
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
  - Incoming path 2: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
  - Incoming path 3: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PaymentTerms."Calc. Pmt. Disc. on Cr. Memos"
- Source: Codeunit6620.txt:772
- Table field references:
  - PaymentTerms -> Table 3 (Payment Terms).Calc. Pmt. Disc. on Cr. Memos [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (("Payment Terms Code" <> '') AND ("Document Date" <> 0D)) = True -> CASE 
    - Unresolved incoming values: PaymentTerms."Calc. Pmt. Disc. on Cr. Memos"
  - Incoming path 2: CASE 
    - Unresolved incoming values: PaymentTerms."Calc. Pmt. Disc. on Cr. Memos"
  - Incoming path 3: CASE 
    - Unresolved incoming values: PaymentTerms."Calc. Pmt. Disc. on Cr. Memos"
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateToHeader
- Source: Codeunit6620.txt:779
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: CASE 
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: CASE 
    - Unresolved incoming values: CreateToHeader
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromDocType
- Source: Codeunit6620.txt:787
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: Codeunit6620.txt:799
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToPurchLine.FINDLAST) = False -> CASE  -> IF (IncludeHeader) = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp…
    - Unresolved incoming values: MoveNegLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchLine.FIND('-')
- Source: Codeunit6620.txt:801
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.FINDLAST) = False -> CASE  -> IF (IncludeHeader) = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True
  - Incoming path 2: IF (ToPurchLine.FINDLAST) = False -> CASE  -> IF (IncludeHeader) = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: Codeunit6620.txt:817
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines
  - 111 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: Codeunit6620.txt:826
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 2: CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 3: CASE 
    - Unresolved incoming values: MoveNegLines
  - 111 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: Codeunit6620.txt:835
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 2: CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 3: CASE  -> IF (MoveNegLines) = True -> CASE 
    - Unresolved incoming values: MoveNegLines
  - 111 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

- 6 additional IF/CASE nodes omitted for report size.

### Codeunit 6620.PurchHeaderDocType

CASE condition: DocType
- Source: Codeunit6620.txt:140
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 415.Reopen

IF condition: (PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')
- Source: Codeunit415.txt:203
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Approval Now [Field 50056, Code50]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Approval Now"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]
- Source: Codeunit415.txt:207
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')) = True
  - Incoming path 2: IF ((PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyFromPurchDocAssgntToLine

IF condition: FromItemChargeAssgntPurch.FIND('-')
- Source: Codeunit6620.txt:1451
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchCrMemoLinesToDoc

IF condition: IsTimeForUpdate
- Source: Codeunit6620.txt:3108
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchCrMemoHeader."No." <> "Document No."
- Source: Codeunit6620.txt:3110
- Table field references:
  - FromPurchCrMemoHeader -> Table 124 (Purch. Cr. Memo Hdr.).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromPurchCrMemoHeader."No."
  - Incoming path 2: IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromPurchCrMemoHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,FromPurchLineBuf,                  FromPurchLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,FALSE)
- Source: Codeunit6620.txt:3127
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntryBuf, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntryBuf, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = False
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntryBuf, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: Codeunit6620.txt:3131
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitLine
- Source: Codeunit6620.txt:3139
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 3132)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 3132)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 3132)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency Code",                    FromPurchHeader."Prices Including VAT",ToPurchHeader."Prices Including VAT")
- Source: Codeunit6620.txt:3146
- Table field references:
  - FromPurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
  - ToPurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
  - FromPurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
  - ToPurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromPurchHeader."Currency Code", ToPurchHeader."Currency Code", FromPurchHeader."Prices Including VAT", ToPurchHeader."Prices Including VAT"
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromPurchHeader."Currency Code", ToPurchHeader."Currency Code", FromPurchHeader."Prices Including VAT", ToPurchHeader."Prices Including VAT"
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromPurchHeader."Currency Code", ToPurchHeader."Currency Code", FromPurchHeader."Prices Including VAT", ToPurchHeader."Prices Including VAT"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6620.txt:3162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: Codeunit6620.txt:3166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 3: IF (FromPurchCrMemoHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Receipt No." <> OldCrMemoDocNo
- Source: Codeunit6620.txt:3168
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: OldCrMemoDocNo
  - Incoming path 2: IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: OldCrMemoDocNo
  - Incoming path 3: IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: OldCrMemoDocNo
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document No." <> OldReturnShptDocNo
- Source: Codeunit6620.txt:3173
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: OldReturnShptDocNo
  - Incoming path 2: CASE 
    - Unresolved incoming values: OldReturnShptDocNo
  - Incoming path 3: CASE 
    - Unresolved incoming values: OldReturnShptDocNo
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type <> Type::" ") OR ("Attached to Line No." = 0)
- Source: Codeunit6620.txt:3178
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 2: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 3: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE 
    - Unresolved incoming values: Type
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')
- Source: Codeunit6620.txt:3186
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 3180)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 3175)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 3175
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, LinesNotCopied
  - Incoming path 2: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 3180)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 3175)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 3175
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, LinesNotCopied
  - Incoming path 3: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 3180)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 3175)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 3175
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, LinesNotCopied
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')
- Source: Codeunit6620.txt:3193
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - Incoming path 2: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - Incoming path 3: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)
- Source: Codeunit6620.txt:3197
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - Incoming path 2: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - Incoming path 3: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." <> ''
- Source: Codeunit6620.txt:3198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - Incoming path 2: IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - Incoming path 3: IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR NOT ExactCostRevMandatory
- Source: Codeunit6620.txt:3200
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True -> IF ("Job No." <> '') = True -> CASE 
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 2: IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True -> IF ("Job No." <> '') = True -> CASE 
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 3: IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True -> IF ("Job No." <> '') = True -> CASE 
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchInvLinesToDoc

IF condition: IsTimeForUpdate
- Source: Codeunit6620.txt:2921
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchInvHeader."No." <> "Document No."
- Source: Codeunit6620.txt:2923
- Table field references:
  - FromPurchInvHeader -> Table 122 (Purch. Inv. Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromPurchInvHeader."No."
  - Incoming path 2: IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromPurchInvHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,FromPurchLineBuf,                  FromPurchLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,FALSE)
- Source: Codeunit6620.txt:2941
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntryBuf, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchInvHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntryBuf, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = False
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntryBuf, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: Codeunit6620.txt:2945
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitLine
- Source: Codeunit6620.txt:2953
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2946)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2946)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2946)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency Code",                    FromPurchHeader."Prices Including VAT",ToPurchHeader."Prices Including VAT")
- Source: Codeunit6620.txt:2960
- Table field references:
  - FromPurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
  - ToPurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
  - FromPurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
  - ToPurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromPurchHeader."Currency Code", ToPurchHeader."Currency Code", FromPurchHeader."Prices Including VAT", ToPurchHeader."Prices Including VAT"
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromPurchHeader."Currency Code", ToPurchHeader."Currency Code", FromPurchHeader."Prices Including VAT", ToPurchHeader."Prices Including VAT"
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromPurchHeader."Currency Code", ToPurchHeader."Currency Code", FromPurchHeader."Prices Including VAT", ToPurchHeader."Prices Including VAT"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6620.txt:2975
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: Codeunit6620.txt:2979
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 3: IF (FromPurchInvHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Receipt No." <> OldInvDocNo
- Source: Codeunit6620.txt:2981
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: OldInvDocNo
  - Incoming path 2: IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: OldInvDocNo
  - Incoming path 3: IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: OldInvDocNo
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document No." <> OldRcptDocNo
- Source: Codeunit6620.txt:2986
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: OldRcptDocNo
  - Incoming path 2: CASE 
    - Unresolved incoming values: OldRcptDocNo
  - Incoming path 3: CASE 
    - Unresolved incoming values: OldRcptDocNo
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type <> Type::" ") OR ("Attached to Line No." = 0)
- Source: Codeunit6620.txt:2991
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 2: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 3: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE 
    - Unresolved incoming values: Type
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')
- Source: Codeunit6620.txt:2999
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 2993)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 2988)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 2988
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, LinesNotCopied
  - Incoming path 2: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 2993)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 2988)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 2988
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, LinesNotCopied
  - Incoming path 3: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 2993)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 2988)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 2988
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, LinesNotCopied
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')
- Source: Codeunit6620.txt:3006
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - Incoming path 2: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - Incoming path 3: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)
- Source: Codeunit6620.txt:3010
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - Incoming path 2: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - Incoming path 3: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." <> ''
- Source: Codeunit6620.txt:3011
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - Incoming path 2: IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - Incoming path 3: IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR NOT ExactCostRevMandatory
- Source: Codeunit6620.txt:3013
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True -> IF ("Job No." <> '') = True -> CASE 
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 2: IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True -> IF ("Job No." <> '') = True -> CASE 
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 3: IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True -> IF ("Job No." <> '') = True -> CASE 
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchLine

IF condition: ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND          (FromPurchLine."Attached to Line No." <> 0) OR          FromPurchLine."Prepayment Line" OR RoundingLineInserted
- Source: Codeunit6620.txt:1249
- Table field references:
  - ToPurchHeader -> Table 38 (Purchase Header).Language Code [Field 41, Code10]
  - FromPurchHeader -> Table 38 (Purchase Header).Language Code [Field 41, Code10]
  - FromPurchLine -> Table 39 (Purchase Line).Attached to Line No. [Field 80, Integer]
  - FromPurchLine -> Table 39 (Purchase Line).Prepayment Line [Field 123, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchHeader."Language Code", FromPurchHeader."Language Code", RecalculateLines, FromPurchLine."Attached to Line No.", FromPurchLine."Prepayment Line", RoundingLineInserted
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateLines AND NOT FromPurchLine."System-Created Entry"
- Source: Codeunit6620.txt:1255
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).System-Created Entry [Field 101, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True
    - Unresolved incoming values: RecalculateLines, FromPurchLine."System-Created Entry"
  - Incoming path 2: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = False
    - Unresolved incoming values: RecalculateLines, FromPurchLine."System-Created Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine.Type = ToPurchLine.Type::Item
- Source: Codeunit6620.txt:1266
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True
    - Unresolved incoming values: ToPurchLine.Type
  - Incoming path 2: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = False -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True
    - Unresolved incoming values: ToPurchLine.Type
  - Incoming path 3: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False
    - Unresolved incoming values: ToPurchLine.Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine.Type <> ToPurchLine.Type::" "
- Source: Codeunit6620.txt:1270
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type:: - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True
    - Unresolved incoming values: ToPurchLine.Type
  - Incoming path 2: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = False -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True
    - Unresolved incoming values: ToPurchLine.Type
  - Incoming path 3: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True
    - Unresolved incoming values: ToPurchLine.Type
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (FromPurchLine."Appl.-to Item Entry" <> 0) AND          NOT MoveNegLines
- Source: Codeunit6620.txt:1279
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
  - FromPurchLine -> Table 39 (Purchase Line).Appl.-to Item Entry [Field 38, Integer]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True
    - Unresolved incoming values: ExactCostRevMandatory, FromPurchLine.Type, FromPurchLine."Appl.-to Item Entry", MoveNegLines
  - Incoming path 2: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = False -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True
    - Unresolved incoming values: ExactCostRevMandatory, FromPurchLine.Type, FromPurchLine."Appl.-to Item Entry", MoveNegLines
  - Incoming path 3: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True
    - Unresolved incoming values: ExactCostRevMandatory, FromPurchLine.Type, FromPurchLine."Appl.-to Item Entry", MoveNegLines
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateAmount
- Source: Codeunit6620.txt:1284
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - Incoming path 2: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = False -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - Incoming path 3: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CreateToHeader
- Source: Codeunit6620.txt:1295
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = False -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine."Expected Receipt Date" = 0D
- Source: Codeunit6620.txt:1296
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Expected Receipt Date [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToPurchLine."Expected Receipt Date"
  - Incoming path 2: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToPurchLine."Expected Receipt Date"
  - Incoming path 3: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToPurchLine."Expected Receipt Date"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchHeader."Expected Receipt Date" <> 0D
- Source: Codeunit6620.txt:1297
- Table field references:
  - ToPurchHeader -> Table 38 (Purchase Header).Expected Receipt Date [Field 21, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True
    - Unresolved incoming values: ToPurchHeader."Expected Receipt Date"
  - Incoming path 2: IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True
    - Unresolved incoming values: ToPurchHeader."Expected Receipt Date"
  - Incoming path 3: IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True
    - Unresolved incoming values: ToPurchHeader."Expected Receipt Date"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")
- Source: Codeunit6620.txt:1304
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type:: - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: MoveNegLines, ToPurchLine.Type
  - Incoming path 2: CASE 
    - Unresolved incoming values: MoveNegLines, ToPurchLine.Type
  - Incoming path 3: CASE 
    - Unresolved incoming values: MoveNegLines, ToPurchLine.Type
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines
- Source: Codeunit6620.txt:1309
- Table field references:
  - ToPurchHeader -> Table 38 (Purchase Header).Language Code [Field 41, Code10]
  - FromPurchHeader -> Table 38 (Purchase Header).Language Code [Field 41, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: ToPurchHeader."Language Code", FromPurchHeader."Language Code", RecalculateLines
  - Incoming path 2: CASE  -> IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: ToPurchHeader."Language Code", FromPurchHeader."Language Code", RecalculateLines
  - Incoming path 3: CASE  -> IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: ToPurchHeader."Language Code", FromPurchHeader."Language Code", RecalculateLines
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)
- Source: Codeunit6620.txt:1310
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE  -> IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True
    - Unresolved incoming values: ToPurchLine
  - Incoming path 2: CASE  -> IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE  -> IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True
    - Unresolved incoming values: ToPurchLine
  - Incoming path 3: CASE  -> IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE  -> IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True
    - Unresolved incoming values: ToPurchLine
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RecalculateLines
- Source: Codeunit6620.txt:1328
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE  -> IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) = True -> CASE  -> CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 2: IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE  -> IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) = True -> CASE  -> CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 3: IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE  -> IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) = True -> CASE  -> CASE 
    - Unresolved incoming values: RecalculateLines
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyThisLine
- Source: Codeunit6620.txt:1334
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - Incoming path 2: IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - Incoming path 3: IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchRcptLinesToDoc

IF condition: IsTimeForUpdate
- Source: Codeunit6620.txt:2773
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchRcptHeader."No." <> "Document No."
- Source: Codeunit6620.txt:2775
- Table field references:
  - FromPurchRcptHeader -> Table 120 (Purch. Rcpt. Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromPurchRcptHeader."No."
  - Incoming path 2: IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromPurchRcptHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document No." <> OldDocNo
- Source: Codeunit6620.txt:2785
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchRcptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = False
    - Unresolved incoming values: OldDocNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPurchLineBuf,                  FromPurchLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,TRUE)
- Source: Codeunit6620.txt:2792
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntry, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntry, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntry, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: Codeunit6620.txt:2796
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitLine
- Source: Codeunit6620.txt:2804
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2797)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2797)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2797)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyLine
- Source: Codeunit6620.txt:2811
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertDocNoLine
- Source: Codeunit6620.txt:2813
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - Incoming path 2: IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - Incoming path 3: IF (FromPurchRcptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromPurchLineBuf.Type <> FromPurchLineBuf.Type::" ") OR                  (FromPurchLineBuf."Attached to Line No." = 0)
- Source: Codeunit6620.txt:2817
- Table field references:
  - FromPurchLineBuf -> Table 39 (Purchase Line).Type [Field 5, Option]
  - FromPurchLineBuf -> Table 39 (Purchase Line).Attached to Line No. [Field 80, Integer]
- Option member: Type:: - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True -> IF (InsertDocNoLine) = True
    - Unresolved incoming values: FromPurchLineBuf.Type, FromPurchLineBuf."Attached to Line No."
  - Incoming path 2: IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True -> IF (InsertDocNoLine) = True
    - Unresolved incoming values: FromPurchLineBuf.Type, FromPurchLineBuf."Attached to Line No."
  - Incoming path 3: IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True -> IF (InsertDocNoLine) = True
    - Unresolved incoming values: FromPurchLineBuf.Type, FromPurchLineBuf."Attached to Line No."
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: Codeunit6620.txt:2822
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 3: CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchLine."Prod. Order No." <> ''
- Source: Codeunit6620.txt:2824
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Prod. Order No. [Field 5401, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: FromPurchLine."Prod. Order No."
  - Incoming path 2: CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: FromPurchLine."Prod. Order No."
  - Incoming path 3: CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: FromPurchLine."Prod. Order No."
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)
- Source: Codeunit6620.txt:2826
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE 
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, FromPurchLineBuf, NextLineNo, LinesNotCopied
  - Incoming path 2: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE 
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, FromPurchLineBuf, NextLineNo, LinesNotCopied
  - Incoming path 3: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE 
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, FromPurchLineBuf, NextLineNo, LinesNotCopied
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: Codeunit6620.txt:2829
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SplitLine
- Source: Codeunit6620.txt:2830
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - Incoming path 2: IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - Incoming path 3: IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchReturnShptLinesToDoc

IF condition: IsTimeForUpdate
- Source: Codeunit6620.txt:3259
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReturnShptHeader."No." <> "Document No."
- Source: Codeunit6620.txt:3261
- Table field references:
  - FromReturnShptHeader -> Table 6650 (Return Shipment Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromReturnShptHeader."No."
  - Incoming path 2: IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromReturnShptHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document No." <> OldDocNo
- Source: Codeunit6620.txt:3271
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromReturnShptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = False
    - Unresolved incoming values: OldDocNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPurchLineBuf,                  FromPurchLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,TRUE)
- Source: Codeunit6620.txt:3278
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntry, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntry, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntry, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: Codeunit6620.txt:3282
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitLine
- Source: Codeunit6620.txt:3290
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 3283)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 3283)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 3283)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyLine
- Source: Codeunit6620.txt:3297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertDocNoLine
- Source: Codeunit6620.txt:3299
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - Incoming path 2: IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - Incoming path 3: IF (FromReturnShptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromPurchLineBuf.Type <> FromPurchLineBuf.Type::" ") OR                  (FromPurchLineBuf."Attached to Line No." = 0)
- Source: Codeunit6620.txt:3303
- Table field references:
  - FromPurchLineBuf -> Table 39 (Purchase Line).Type [Field 5, Option]
  - FromPurchLineBuf -> Table 39 (Purchase Line).Attached to Line No. [Field 80, Integer]
- Option member: Type:: - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True -> IF (InsertDocNoLine) = True
    - Unresolved incoming values: FromPurchLineBuf.Type, FromPurchLineBuf."Attached to Line No."
  - Incoming path 2: IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True -> IF (InsertDocNoLine) = True
    - Unresolved incoming values: FromPurchLineBuf.Type, FromPurchLineBuf."Attached to Line No."
  - Incoming path 3: IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True -> IF (InsertDocNoLine) = True
    - Unresolved incoming values: FromPurchLineBuf.Type, FromPurchLineBuf."Attached to Line No."
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: Codeunit6620.txt:3308
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 3: CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)
- Source: Codeunit6620.txt:3310
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, FromPurchLineBuf, NextLineNo, LinesNotCopied
  - Incoming path 2: CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, FromPurchLineBuf, NextLineNo, LinesNotCopied
  - Incoming path 3: CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, FromPurchLineBuf, NextLineNo, LinesNotCopied
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: Codeunit6620.txt:3313
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SplitLine
- Source: Codeunit6620.txt:3314
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - Incoming path 2: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - Incoming path 3: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.DeletePurchLinesWithNegQty

IF condition: OnlyTest
- Source: Codeunit6620.txt:1006
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OnlyTest
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FIND('-')
- Source: Codeunit6620.txt:1007
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OnlyTest) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.WarnPurchInvoicePmtDisc

IF condition: HideDialog
- Source: Codeunit6620.txt:1509
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Type"::"Return Order",ToPurchHeader."Document Type"::"Credit Memo"])
- Source: Codeunit6620.txt:1512
- Table field references:
  - ToPurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True
    - Unresolved incoming values: IncludeHeader, ToPurchHeader."Document Type"
  - Incoming path 2: IF (HideDialog) = False
    - Unresolved incoming values: IncludeHeader, ToPurchHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgEntry.FINDFIRST
- Source: Codeunit6620.txt:1519
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = '')
- Source: Codeunit6620.txt:1520
- Table field references:
  - VendLedgEntry.Pmt. Disc. Rcd.(LCY) Journal Batch Name: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: VendLedgEntry."Pmt. Disc. Rcd.(LCY)", VendLedgEntry."Journal Batch Name"
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: VendLedgEntry."Pmt. Disc. Rcd.(LCY)", VendLedgEntry."Journal Batch Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Type"::Invoice,ToPurchHeader."Document Type"::Order,            ToPurchHeader."Document Type"::Quote,ToPurchHeader."Document Type"::"Blanket Or…
- Source: Codeunit6620.txt:1527
- Table field references:
  - ToPurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Quote - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Blanket Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = True
    - Unresolved incoming values: IncludeHeader, ToPurchHeader."Document Type", FromDocType
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = True
    - Unresolved incoming values: IncludeHeader, ToPurchHeader."Document Type", FromDocType
  - Incoming path 3: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = False
    - Unresolved incoming values: IncludeHeader, ToPurchHeader."Document Type", FromDocType
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgEntry.FINDFIRST
- Source: Codeunit6620.txt:1536
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - Incoming path 3: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = False -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = '')
- Source: Codeunit6620.txt:1537
- Table field references:
  - VendLedgEntry.Pmt. Disc. Rcd.(LCY) Journal Batch Name: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: VendLedgEntry."Pmt. Disc. Rcd.(LCY)", VendLedgEntry."Journal Batch Name"
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: VendLedgEntry."Pmt. Disc. Rcd.(LCY)", VendLedgEntry."Journal Batch Name"
  - Incoming path 3: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = False -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: VendLedgEntry."Pmt. Disc. Rcd.(LCY)", VendLedgEntry."Journal Batch Name"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 23.CheckBlockedVendOnDocs

IF condition: Vend2.Blocked = Vend2.Blocked::All
- Source: Table23.txt:1076
- Table field references:
  - Vend2 -> Table 23 (Vendor).Blocked [Field 39, Option]
- Option member: Blocked::All - unverified; allowed values: [, Payment, All]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Vend2.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.InsertPurchExtText

IF condition: ToPurchLine.FIND('>')
- Source: Codeunit378.txt:345
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineSpacing = 0
- Source: Codeunit378.txt:349
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.FIND('>')) = True
    - LineSpacing := (ToPurchLine."Line No." - PurchLine."Line No.") DIV           (1 + TmpExtTextLine.COUNT) (source line 346)
      - Upstream ToPurchLine."Line No." has no tracked assignment on this path
      - Upstream PurchLine."Line No." has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TmpExtTextLine.FIND('-')
- Source: Codeunit378.txt:357
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True
  - Incoming path 2: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = False
  - Incoming path 3: IF (ToPurchLine.FIND('>')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.PurchCheckIfAnyExtText

IF condition: PurchLine."Line No." <> 0
- Source: Codeunit378.txt:151
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Unconditionally
- Source: Codeunit378.txt:156
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." <> 0) = True
    - Unresolved incoming values: Unconditionally
  - Incoming path 2: IF (PurchLine."Line No." <> 0) = False
    - Unresolved incoming values: Unconditionally
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PurchLine.Type
- Source: Codeunit378.txt:159
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.GET(PurchLine."No.")
- Source: Codeunit378.txt:164
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE PurchLine.Type IN (PurchLine.Type::"G/L Account")
    - Unresolved incoming values: PurchLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET(PurchLine."No.")
- Source: Codeunit378.txt:169
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE PurchLine.Type IN (PurchLine.Type::Item)
    - Unresolved incoming values: PurchLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AutoText
- Source: Codeunit378.txt:174
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." <> 0) = True -> IF (Unconditionally) = True
    - AutoText := TRUE (source line 157)
  - Incoming path 2: IF (PurchLine."Line No." <> 0) = False -> IF (Unconditionally) = True
    - AutoText := TRUE (source line 157)
  - Incoming path 3: IF (PurchLine."Line No." <> 0) = True -> IF (Unconditionally) = False -> CASE PurchLine.Type IN (PurchLine.Type::" ")
    - AutoText := TRUE (source line 161)
  - 11 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PurchLine."Document Type"
- Source: Codeunit378.txt:179
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 379.TransferExtendedText

IF condition: AttachedLineNo <> 0
- Source: Codeunit379.txt:43
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AttachedLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5772.Reopen

IF condition: WhseRqst.FIND('-')
- Source: Codeunit5772.txt:96
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CollectItemTrkgPerPstdDocLine

IF condition: ItemLedgEntry.FINDSET
- Source: Codeunit6500.txt:3218
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn

IF condition: (ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)
- Source: Codeunit6500.txt:3106
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
  - ToPurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchLine.Type, ToPurchLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: Codeunit6500.txt:3111
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = False
    - Unresolved incoming values: FillExactCostRevLink
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: Codeunit6500.txt:3114
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True
    - FillExactCostRevLink := ToPurchLine.Signed(ToPurchLine."Quantity (Base)") < 0 (source line 3112)
      - Upstream ToPurchLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 2: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True
    - FillExactCostRevLink := ToPurchLine.Signed(ToPurchLine."Quantity (Base)") < 0 (source line 3112)
      - Upstream ToPurchLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 3: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False
    - Unresolved incoming values: FillExactCostRevLink
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::"Credit Memo"]) AND            (ToPurchLine."Job No." <> '')
- Source: Codeunit6500.txt:3115
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
  - ToPurchLine -> Table 39 (Purchase Line).Job No. [Field 45, Code20]
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: ToPurchLine."Document Type", ToPurchLine."Job No."
  - Incoming path 2: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: ToPurchLine."Document Type", ToPurchLine."Job No."
  - Incoming path 3: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: ToPurchLine."Document Type", ToPurchLine."Job No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLine."Document Type"::"Credit Memo"]
- Source: Codeunit6500.txt:3126
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - Incoming path 2: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - Incoming path 3: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine."Expected Receipt Date" = 0D
- Source: Codeunit6500.txt:3131
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Expected Receipt Date [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True
    - Unresolved incoming values: ToPurchLine."Expected Receipt Date"
  - Incoming path 2: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True
    - Unresolved incoming values: ToPurchLine."Expected Receipt Date"
  - Incoming path 3: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True
    - Unresolved incoming values: ToPurchLine."Expected Receipt Date"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine."Document Type" IN                [ToPurchLine."Document Type"::Order,ToPurchLine."Document Type"::"Return Order"]
- Source: Codeunit6500.txt:3150
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - Incoming path 2: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - Incoming path 3: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LinkThisEntry AND ("Lot No." = '')
- Source: Codeunit6500.txt:3157
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True -> IF (ToPurchLine."Document Type" IN                [ToPurchLine."Document Type"::Order,ToPurchLine."Docu…) = True
    - Unresolved incoming values: LinkThisEntry
  - Incoming path 2: IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True -> IF (ToPurchLine."Document Type" IN                [ToPurchLine."Document Type"::Order,ToPurchLine."Docu…) = True
    - Unresolved incoming values: LinkThisEntry
  - Incoming path 3: IF (FillExactCostRevLink) = False -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True -> IF (ToPurchLine."Document Type" IN                [ToPurchLine."Document Type"::Order,ToPurchLine."Docu…) = True
    - Unresolved incoming values: LinkThisEntry
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine."Job No." = ''
- Source: Codeunit6500.txt:3161
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Job No. [Field 45, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ToPurchLine."Job No."
  - Incoming path 2: CASE 
    - Unresolved incoming values: ToPurchLine."Job No."
  - Incoming path 3: CASE 
    - Unresolved incoming values: ToPurchLine."Job No."
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.Positive
- Source: Codeunit6500.txt:3169
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE 
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 3167)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE 
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 3167)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE 
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 3167)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: Codeunit6500.txt:3177
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE 
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE 
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 3: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE 
    - Unresolved incoming values: FillExactCostRevLink
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LinkThisEntry
- Source: Codeunit6500.txt:3178
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE  -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: LinkThisEntry
  - Incoming path 2: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE  -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: LinkThisEntry
  - Incoming path 3: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE  -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: LinkThisEntry
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT MissingExCostRevLink
- Source: Codeunit6500.txt:3180
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE  -> IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True
    - Unresolved incoming values: MissingExCostRevLink
  - Incoming path 2: IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE  -> IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True
    - Unresolved incoming values: MissingExCostRevLink
  - Incoming path 3: IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE  -> IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True
    - Unresolved incoming values: MissingExCostRevLink
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink AND NOT LinkThisEntry
- Source: Codeunit6500.txt:3196
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True -> IF (NOT MissingExCostRevLink) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: FillExactCostRevLink, LinkThisEntry
  - Incoming path 2: IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True -> IF (NOT MissingExCostRevLink) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: FillExactCostRevLink, LinkThisEntry
  - Incoming path 3: IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True -> IF (NOT MissingExCostRevLink) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: FillExactCostRevLink, LinkThisEntry
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink AND NOT MissingExCostRevLink
- Source: Codeunit6500.txt:3200
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT MissingExCostRevLink) = True -> CASE  -> CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT LinkThisEntry) = True -> CASE 
    - MissingExCostRevLink := TRUE (source line 3197)
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: CASE  -> CASE 
    - MissingExCostRevLink := TRUE (source line 3197)
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 3: IF (NOT MissingExCostRevLink) = True -> CASE  -> CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT LinkThisEntry) = True -> CASE 
    - MissingExCostRevLink := TRUE (source line 3197)
    - Unresolved incoming values: FillExactCostRevLink
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromShptOrRcpt
- Source: Codeunit6500.txt:3204
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT LinkThisEntry) = True -> CASE  -> IF (FillExactCostRevLink AND NOT MissingExCostRevLink) = True
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 2: CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT MissingExCostRevLink) = True
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 3: CASE  -> CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT LinkThisEntry) = True -> CASE  -> IF (FillExactCostRevLink AND NOT MissingExCostRevLink) = True
    - Unresolved incoming values: FromShptOrRcpt
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckRounding

IF condition: PurchSetup."Invoice Rounding"
- Source: Codeunit6620.txt:1403
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CollectItemTrkgPerPstDocLine

IF condition: "Reservation Status" = "Reservation Status"::Prospect
- Source: Codeunit6620.txt:3682
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchase
- Source: Codeunit6620.txt:3684
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Reservation Status" = "Reservation Status"::Prospect) = True
    - Unresolved incoming values: FromPurchase
  - Incoming path 2: IF ("Reservation Status" = "Reservation Status"::Prospect) = False
    - Unresolved incoming values: FromPurchase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchInvExtTextToDoc

IF condition: ToPurchLine2.ISEMPTY
- Source: Codeunit6620.txt:3050
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6620.txt:3054
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine2.ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (ToPurchLine2.ISEMPTY) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchRcptExtTextToDoc

IF condition: ToPurchLine2.ISEMPTY
- Source: Codeunit6620.txt:2862
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6620.txt:2866
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine2.ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (ToPurchLine2.ISEMPTY) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchReturnShptExtTxtToDoc

IF condition: ToPurchLine2.ISEMPTY
- Source: Codeunit6620.txt:3346
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6620.txt:3350
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine2.ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (ToPurchLine2.ISEMPTY) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.GetLastToPurchLineNo

IF condition: ToPurchLine.FINDLAST
- Source: Codeunit6620.txt:3713
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.InitCurrency

IF condition: CurrencyCode <> ''
- Source: Codeunit6620.txt:4137
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.InsertOldPurchCombDocNoLine

IF condition: CopyFromInvoice
- Source: Codeunit6620.txt:3809
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CopyFromInvoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.InsertOldPurchDocNoLine

IF condition: SkipCopyFromDescription
- Source: Codeunit6620.txt:3788
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SkipCopyFromDescription
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.IsCopyItemTrkg

IF condition: NOT ISEMPTY
- Source: Codeunit6620.txt:3634
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: Codeunit6620.txt:3635
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ISEMPTY) = True
    - Unresolved incoming values: FillExactCostRevLink
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISEMPTY
- Source: Codeunit6620.txt:3641
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ISEMPTY) = True -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 2: IF (NOT ISEMPTY) = True -> IF (FillExactCostRevLink) = False
    - Unresolved incoming values: ISEMPTY
  - Incoming path 3: IF (NOT ISEMPTY) = False
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: Codeunit6620.txt:3642
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ISEMPTY) = True -> IF (FillExactCostRevLink) = True -> IF (NOT ISEMPTY) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: IF (NOT ISEMPTY) = True -> IF (FillExactCostRevLink) = False -> IF (NOT ISEMPTY) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 3: IF (NOT ISEMPTY) = False -> IF (NOT ISEMPTY) = True
    - Unresolved incoming values: FillExactCostRevLink
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.IsTimeForUpdate

IF condition: CURRENTDATETIME - WindowUpdateDateTime >= 1000
- Source: Codeunit6620.txt:4157
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CURRENTDATETIME, WindowUpdateDateTime
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.ReCalcPurchLine

IF condition: FromPurchHeader."Currency Code" <> "Currency Code"
- Source: Codeunit6620.txt:3994
- Table field references:
  - FromPurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromPurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine.Quantity <> 0
- Source: Codeunit6620.txt:3995
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True
    - Unresolved incoming values: PurchLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchHeader."Currency Code" <> ''
- Source: Codeunit6620.txt:3999
- Table field references:
  - FromPurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True -> IF (PurchLine.Quantity <> 0) = True
    - Unresolved incoming values: FromPurchHeader."Currency Code"
  - Incoming path 2: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True -> IF (PurchLine.Quantity <> 0) = False
    - Unresolved incoming values: FromPurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: Codeunit6620.txt:4014
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True -> IF (PurchLine.Quantity <> 0) = True -> IF (FromPurchHeader."Currency Code" <> '') = True
  - Incoming path 2: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True -> IF (PurchLine.Quantity <> 0) = False -> IF (FromPurchHeader."Currency Code" <> '') = True
  - Incoming path 3: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True -> IF (PurchLine.Quantity <> 0) = True -> IF (FromPurchHeader."Currency Code" <> '') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine.Quantity <> 0
- Source: Codeunit6620.txt:4028
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True -> IF (PurchLine.Quantity <> 0) = True -> IF (FromPurchHeader."Currency Code" <> '') = True -> IF ("Currency Code" <> '') = True
    - Unresolved incoming values: PurchLine.Quantity
  - Incoming path 2: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True -> IF (PurchLine.Quantity <> 0) = False -> IF (FromPurchHeader."Currency Code" <> '') = True -> IF ("Currency Code" <> '') = True
    - Unresolved incoming values: PurchLine.Quantity
  - Incoming path 3: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True -> IF (PurchLine.Quantity <> 0) = True -> IF (FromPurchHeader."Currency Code" <> '') = False -> IF ("Currency Code" <> '') = True
    - Unresolved incoming values: PurchLine.Quantity
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.SplitPstdPurchLinesPerILE

IF condition: FromShptOrRcpt
- Source: Codeunit6620.txt:3376
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromShptOrRcpt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine."Prod. Order No." <> '')
- Source: Codeunit6620.txt:3384
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
  - FromPurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
  - FromPurchLine -> Table 39 (Purchase Line).Prod. Order No. [Field 5401, Code20]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True
    - Unresolved incoming values: FromPurchLine.Type, FromPurchLine.Quantity, FromPurchLine."Prod. Order No."
  - Incoming path 2: IF (FromShptOrRcpt) = False
    - Unresolved incoming values: FromPurchLine.Type, FromPurchLine.Quantity, FromPurchLine."Prod. Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.Type = Item.Type::Service
- Source: Codeunit6620.txt:3389
- Table field references:
  - Item -> Table 27 (Item).Type [Field 10, Option]
- Option member: Type::Service - resolved; allowed values: Inventory, Service
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True
    - Unresolved incoming values: Item.Type
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True
    - Unresolved incoming values: Item.Type
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = False
    - Unresolved incoming values: Item.Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLink OR MoveNegLines OR          NOT ExactCostRevMandatory
- Source: Codeunit6620.txt:3392
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True
    - Unresolved incoming values: ItemLedgEntry, CopyItemTrkg, FillExactCostRevLink, MoveNegLines, ExactCostRevMandatory
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True
    - Unresolved incoming values: ItemLedgEntry, CopyItemTrkg, FillExactCostRevLink, MoveNegLines, ExactCostRevMandatory
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = False -> IF (Item.Type = Item.Type::Service) = True
    - Unresolved incoming values: ItemLedgEntry, CopyItemTrkg, FillExactCostRevLink, MoveNegLines, ExactCostRevMandatory
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchLine."Job No." <> ''
- Source: Codeunit6620.txt:3398
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Job No. [Field 45, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True
    - Unresolved incoming values: FromPurchLine."Job No."
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True
    - Unresolved incoming values: FromPurchLine."Job No."
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = False -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True
    - Unresolved incoming values: FromPurchLine."Job No."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity <= 0
- Source: Codeunit6620.txt:3403
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True
    - Unresolved incoming values: Quantity
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = False -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True
    - Unresolved incoming values: Quantity
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetPurchDocType(ItemLedgEntry) IN              [FromPurchLineBuf."Document Type"::Order,FromPurchLineBuf."Document Type"::"Return Order"]
- Source: Codeunit6620.txt:3405
- Table field references:
  - FromPurchLineBuf -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True -> IF (Quantity <= 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromPurchLineBuf."Document Type"
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True -> IF (Quantity <= 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromPurchLineBuf."Document Type"
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = False -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True -> IF (Quantity <= 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromPurchLineBuf."Document Type"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplyRec.FIND('-')
- Source: Codeunit6620.txt:3415
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True -> IF (Quantity <= 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [FromPurchLineBuf."Document Type"::Order,FromPurchLi…) = True
  - Incoming path 2: IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True -> IF (Quantity <= 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [FromPurchLineBuf."Document Type"::Order,FromPurchLi…) = True
  - Incoming path 3: IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = False -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True -> IF (Quantity <= 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [FromPurchLineBuf."Document Type"::Order,FromPurchLi…) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplyFully
- Source: Codeunit6620.txt:3418
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ApplyFully
  - Incoming path 2: CASE 
    - Unresolved incoming values: ApplyFully
  - Incoming path 3: CASE 
    - Unresolved incoming values: ApplyFully
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplyRec.FIND('-')
- Source: Codeunit6620.txt:3420
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ApplyFully) = True
  - Incoming path 2: CASE  -> IF (ApplyFully) = True
  - Incoming path 3: CASE  -> IF (ApplyFully) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AskApply AND ("Item Tracking" = "Item Tracking"::None)
- Source: Codeunit6620.txt:3426
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ApplyFully) = True -> IF (ApplyRec.FIND('-')) = True -> CASE  -> CASE 
    - Unresolved incoming values: AskApply
  - Incoming path 2: CASE  -> IF (ApplyFully) = True -> IF (ApplyRec.FIND('-')) = True -> CASE  -> CASE 
    - Unresolved incoming values: AskApply
  - Incoming path 3: CASE  -> IF (ApplyFully) = True -> IF (ApplyRec.FIND('-')) = True -> CASE  -> CASE 
    - Unresolved incoming values: AskApply
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ("Remaining Quantity" > 0) OR ("Item Tracking" <> "Item Tracking"::None)
- Source: Codeunit6620.txt:3427
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ApplyFully) = True -> IF (ApplyRec.FIND('-')) = True -> CASE  -> CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True
  - Incoming path 2: CASE  -> IF (ApplyFully) = True -> IF (ApplyRec.FIND('-')) = True -> CASE  -> CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True
  - Incoming path 3: CASE  -> IF (ApplyFully) = True -> IF (ApplyRec.FIND('-')) = True -> CASE  -> CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AskApply
- Source: Codeunit6620.txt:3429
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True -> IF (NOT ("Remaining Quantity" > 0) OR ("Item Tracking" <> "Item Tracking"::None)) = True -> CASE  -> CASE 
    - Unresolved incoming values: AskApply
  - Incoming path 2: CASE  -> CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True -> IF (NOT ("Remaining Quantity" > 0) OR ("Item Tracking" <> "Item Tracking"::None)) = True -> CASE  -> CASE 
    - Unresolved incoming values: AskApply
  - Incoming path 3: CASE  -> CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True -> IF (NOT ("Remaining Quantity" > 0) OR ("Item Tracking" <> "Item Tracking"::None)) = True -> CASE  -> CASE 
    - Unresolved incoming values: AskApply
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")
- Source: Codeunit6620.txt:3430
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True -> IF (NOT ("Remaining Quantity" > 0) OR ("Item Tracking" <> "Item Tracking"::None)) = True -> CASE  -> CASE  -> IF (AskApply) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - Incoming path 2: CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True -> IF (NOT ("Remaining Quantity" > 0) OR ("Item Tracking" <> "Item Tracking"::None)) = True -> CASE  -> CASE  -> IF (AskApply) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - Incoming path 3: CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True -> IF (NOT ("Remaining Quantity" > 0) OR ("Item Tracking" <> "Item Tracking"::None)) = True -> CASE  -> CASE  -> IF (AskApply) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Remaining Quantity" > 0) OR ApplyFully
- Source: Codeunit6620.txt:3432
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (AskApply) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE 
    - Unresolved incoming values: ApplyFully
  - Incoming path 2: CASE  -> IF (ApplyFully) = True -> CASE 
    - Unresolved incoming values: ApplyFully
  - Incoming path 3: CASE  -> CASE  -> IF (AskApply) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE 
    - Unresolved incoming values: ApplyFully
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")
- Source: Codeunit6620.txt:3434
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (AskApply) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - Incoming path 2: CASE  -> IF (ApplyFully) = True -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - Incoming path 3: CASE  -> IF (AskApply) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApplyFully
- Source: Codeunit6620.txt:3435
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AskApply) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True
    - Unresolved incoming values: ApplyFully
  - Incoming path 2: CASE  -> IF (ApplyFully) = True -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True
    - Unresolved incoming values: ApplyFully
  - Incoming path 3: IF (AskApply) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True
    - Unresolved incoming values: ApplyFully
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchLine."Quantity (Base)" > 0
- Source: Codeunit6620.txt:3436
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> IF (NOT ApplyFully) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - Incoming path 2: CASE  -> IF (ApplyFully) = True -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> IF (NOT ApplyFully) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - Incoming path 3: IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> IF (NOT ApplyFully) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetPurchDocType(ItemLedgEntry) IN                [FromPurchLineBuf."Document Type"::Order,FromPurchLineBuf."Document Type"::"Return Order"]
- Source: Codeunit6620.txt:3459
- Table field references:
  - FromPurchLineBuf -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: ItemLedgEntry, FromPurchLineBuf."Document Type"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: ItemLedgEntry, FromPurchLineBuf."Document Type"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: ItemLedgEntry, FromPurchLineBuf."Document Type"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromShptOrRcpt
- Source: Codeunit6620.txt:3464
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchLineBuf.Quantity <> 0
- Source: Codeunit6620.txt:3468
- Table field references:
  - FromPurchLineBuf -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: FromPurchLineBuf.Quantity
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: FromPurchLineBuf.Quantity
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: FromPurchLineBuf.Quantity
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Remaining Quantity" = 0
- Source: Codeunit6620.txt:3474
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (AskApply) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = False
  - Incoming path 2: CASE  -> IF (ApplyFully) = True -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = False
  - Incoming path 3: CASE  -> IF (AskApply) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = False
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromPurchLine."Quantity (Base)" <> 0) AND FillExactCostRevLink
- Source: Codeunit6620.txt:3478
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", FillExactCostRevLink
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", FillExactCostRevLink
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", FillExactCostRevLink
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.SplitPurchDocLinesPerItemTrkg

IF condition: FromShptOrRcpt
- Source: Codeunit6620.txt:3494
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromShptOrRcpt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR NOT ExactCostRevMandatory
- Source: Codeunit6620.txt:3502
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 2: IF (FromShptOrRcpt) = False
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchLine."Quantity (Base)" < 0
- Source: Codeunit6620.txt:3505
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf[1]."Document Type"::"Return Order"]
- Source: Codeunit6620.txt:3519
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True
    - Unresolved incoming values: ItemLedgEntry, PurchLineBuf
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True
    - Unresolved incoming values: ItemLedgEntry, PurchLineBuf
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromPurchLine."Quantity (Base)" < 0) = True
    - Unresolved incoming values: ItemLedgEntry, PurchLineBuf
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromShptOrRcpt
- Source: Codeunit6620.txt:3526
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True
    - Unresolved incoming values: FromShptOrRcpt
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit6620.txt:3533
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True
    - Unresolved incoming values: Positive
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True
    - Unresolved incoming values: Positive
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit Memo"]
- Source: Codeunit6620.txt:3538
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: -"Shipped Qty. Not Returned" < FromPurchLine."Quantity (Base)" * SignFactor
- Source: Codeunit6620.txt:3539
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", SignFactor
  - Incoming path 2: IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", SignFactor
  - Incoming path 3: IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", SignFactor
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Remaining Quantity" < FromPurchLine."Quantity (Base)" * SignFactor
- Source: Codeunit6620.txt:3544
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", SignFactor
  - Incoming path 2: IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", SignFactor
  - Incoming path 3: IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", SignFactor
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Item Tracking" = "Item Tracking"::None) AND AskApply
- Source: Codeunit6620.txt:3545
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False -> IF ("Remaining Quantity" < FromPurchLine."Quantity (Base)" * SignFactor) = True
    - Unresolved incoming values: AskApply
  - Incoming path 2: IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False -> IF ("Remaining Quantity" < FromPurchLine."Quantity (Base)" * SignFactor) = True
    - Unresolved incoming values: AskApply
  - Incoming path 3: IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False -> IF ("Remaining Quantity" < FromPurchLine."Quantity (Base)" * SignFactor) = True
    - Unresolved incoming values: AskApply
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT ApplyFully) OR ("Item Tracking" <> "Item Tracking"::None)
- Source: Codeunit6620.txt:3547
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False -> IF ("Remaining Quantity" < FromPurchLine."Quantity (Base)" * SignFactor) = True -> IF (("Item Tracking" = "Item Tracking"::None) AND AskApply) = True
    - Unresolved incoming values: ApplyFully
  - Incoming path 2: IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False -> IF ("Remaining Quantity" < FromPurchLine."Quantity (Base)" * SignFactor) = True -> IF (("Item Tracking" = "Item Tracking"::None) AND AskApply) = True
    - Unresolved incoming values: ApplyFully
  - Incoming path 3: IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False -> IF ("Remaining Quantity" < FromPurchLine."Quantity (Base)" * SignFactor) = True -> IF (("Item Tracking" = "Item Tracking"::None) AND AskApply) = True
    - Unresolved incoming values: ApplyFully
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainingQtyBase <> 0
- Source: Codeunit6620.txt:3554
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - RemainingQtyBase := -"Shipped Qty. Not Returned" * SignFactor (source line 3540)
      - Upstream SignFactor has no tracked assignment on this path
  - Incoming path 2: CASE 
    - RemainingQtyBase := -"Shipped Qty. Not Returned" * SignFactor (source line 3540)
      - Upstream SignFactor has no tracked assignment on this path
  - Incoming path 3: CASE 
    - RemainingQtyBase := -"Shipped Qty. Not Returned" * SignFactor (source line 3540)
      - Upstream SignFactor has no tracked assignment on this path
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit6620.txt:3555
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (RemainingQtyBase <> 0) = True
    - Unresolved incoming values: Positive
  - Incoming path 2: CASE  -> IF (RemainingQtyBase <> 0) = True
    - Unresolved incoming values: Positive
  - Incoming path 3: CASE  -> IF (RemainingQtyBase <> 0) = True
    - Unresolved incoming values: Positive
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsSplitItemLedgEntry(ItemLedgEntry)
- Source: Codeunit6620.txt:3556
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (RemainingQtyBase <> 0) = True -> IF (Positive) = True
    - Unresolved incoming values: ItemLedgEntry
  - Incoming path 2: CASE  -> IF (RemainingQtyBase <> 0) = True -> IF (Positive) = True
    - Unresolved incoming values: ItemLedgEntry
  - Incoming path 3: CASE  -> IF (RemainingQtyBase <> 0) = True -> IF (Positive) = True
    - Unresolved incoming values: ItemLedgEntry
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLineBuf[i]."Qty. per Unit of Measure" = 0
- Source: Codeunit6620.txt:3560
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (RemainingQtyBase <> 0) = True -> IF (Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE 
    - Unresolved incoming values: PurchLineBuf, i
  - Incoming path 2: CASE  -> IF (RemainingQtyBase <> 0) = True -> IF (Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE 
    - Unresolved incoming values: PurchLineBuf, i
  - Incoming path 3: CASE  -> IF (RemainingQtyBase <> 0) = True -> IF (Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE 
    - Unresolved incoming values: PurchLineBuf, i
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit Memo"]
- Source: Codeunit6620.txt:3567
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE  -> IF (PurchLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE 
  - Incoming path 2: IF (Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE  -> IF (PurchLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE 
  - Incoming path 3: IF (Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE  -> IF (PurchLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE 
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromShptOrRcpt
- Source: Codeunit6620.txt:3585
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PurchLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 2: CASE  -> IF (PurchLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 3: CASE  -> IF (PurchLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromPurchLine."Quantity (Base)" <> 0) AND Positive AND TempItemTrkgEntry.ISEMPTY
- Source: Codeunit6620.txt:3591
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = True -> CASE  -> CASE  -> IF (NOT FromShptOrRcpt) = True -> CASE 
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", Positive, TempItemTrkgEntry.ISEMPTY
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", Positive, TempItemTrkgEntry.ISEMPTY
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", Positive, TempItemTrkgEntry.ISEMPTY
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.UpdatePurchLine

IF condition: RecalculateLines AND NOT FromPurchLine."System-Created Entry"
- Source: Codeunit6620.txt:1346
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).System-Created Entry [Field 101, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecalculateLines, FromPurchLine."System-Created Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')
- Source: Codeunit6620.txt:1350
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
  - FromPurchLine -> Table 39 (Purchase Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True
    - Unresolved incoming values: FromPurchLine.Type, FromPurchLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine.Type = ToPurchLine.Type::"G/L Account"
- Source: Codeunit6620.txt:1351
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type::G/L Account - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True
    - Unresolved incoming values: ToPurchLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc."No." <> FromPurchLine."No."
- Source: Codeunit6620.txt:1353
- Table field references:
  - GLAcc -> Table 15 (G/L Account).No. [Field 1, Code20]
  - FromPurchLine -> Table 39 (Purchase Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True
    - Unresolved incoming values: GLAcc."No.", FromPurchLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyThisLine
- Source: Codeunit6620.txt:1356
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True
    - CopyThisLine := GLAcc."Direct Posting" (source line 1355)
      - Upstream GLAcc."Direct Posting" has no tracked assignment on this path
  - Incoming path 2: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = False
    - CopyThisLine := GLAcc."Direct Posting" (source line 1355)
      - Upstream GLAcc."Direct Posting" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchLine.Type <> FromPurchLine.Type::Item
- Source: Codeunit6620.txt:1365
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True -> IF (CopyThisLine) = True
    - Unresolved incoming values: FromPurchLine.Type
  - Incoming path 2: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = False -> IF (CopyThisLine) = True
    - Unresolved incoming values: FromPurchLine.Type
  - Incoming path 3: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True -> IF (CopyThisLine) = False
    - Unresolved incoming values: FromPurchLine.Type
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine.Quantity <> 0
- Source: Codeunit6620.txt:1369
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True -> IF (CopyThisLine) = True -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True
    - Unresolved incoming values: ToPurchLine.Quantity
  - Incoming path 2: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = False -> IF (CopyThisLine) = True -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True
    - Unresolved incoming values: ToPurchLine.Quantity
  - Incoming path 3: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True -> IF (CopyThisLine) = False -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True
    - Unresolved incoming values: ToPurchLine.Quantity
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToPurchLine."Document Type" = ToPurchLine."Document Type"::Order) AND              (FromPurchLine."Purchasing Code" <> '') AND NOT FromPurchLine."Drop Shipment" AND              NOT FromPurchLine."Special Order"
- Source: Codeunit6620.txt:1372
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
  - FromPurchLine -> Table 39 (Purchase Line).Purchasing Code [Field 5711, Code10]
  - FromPurchLine -> Table 39 (Purchase Line).Drop Shipment [Field 73, Boolean]
  - FromPurchLine -> Table 39 (Purchase Line).Special Order [Field 5713, Boolean]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True -> IF (CopyThisLine) = True -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> IF (ToPurchLine.Quantity <> 0) = True
    - Unresolved incoming values: ToPurchLine."Document Type", FromPurchLine."Purchasing Code", FromPurchLine."Drop Shipment", FromPurchLine."Special Order"
  - Incoming path 2: IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = False -> IF (CopyThisLine) = True -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> IF (ToPurchLine.Quantity <> 0) = True
    - Unresolved incoming values: ToPurchLine."Document Type", FromPurchLine."Purchasing Code", FromPurchLine."Drop Shipment", FromPurchLine."Special Order"
  - Incoming path 3: IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True -> IF (CopyThisLine) = False -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> IF (ToPurchLine.Quantity <> 0) = True
    - Unresolved incoming values: ToPurchLine."Document Type", FromPurchLine."Purchasing Code", FromPurchLine."Drop Shipment", FromPurchLine."Special Order"
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromPurchLine.Type = FromPurchLine.Type::" ") AND (FromPurchLine."No." <> '')
- Source: Codeunit6620.txt:1378
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
  - FromPurchLine -> Table 39 (Purchase Line).No. [Field 6, Code20]
- Option member: Type:: - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True -> IF (CopyThisLine) = True -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> IF (ToPurchLine.Quantity <> 0) = True -> IF ((ToPurchLine."Document Type" = ToPurchLine."Document Type"::Order) AND              (FromPurchLine.…) = True
    - Unresolved incoming values: FromPurchLine.Type, FromPurchLine."No."
  - Incoming path 2: IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = False -> IF (CopyThisLine) = True -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> IF (ToPurchLine.Quantity <> 0) = True -> IF ((ToPurchLine."Document Type" = ToPurchLine."Document Type"::Order) AND              (FromPurchLine.…) = True
    - Unresolved incoming values: FromPurchLine.Type, FromPurchLine."No."
  - Incoming path 3: IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True -> IF (CopyThisLine) = False -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> IF (ToPurchLine.Quantity <> 0) = True -> IF ((ToPurchLine."Document Type" = ToPurchLine."Document Type"::Order) AND              (FromPurchLine.…) = True
    - Unresolved incoming values: FromPurchLine.Type, FromPurchLine."No."
  - 28 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchLine."Drop Shipment" OR FromPurchLine."Special Order"
- Source: Codeunit6620.txt:1382
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Drop Shipment [Field 73, Boolean]
  - FromPurchLine -> Table 39 (Purchase Line).Special Order [Field 5713, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False
    - Unresolved incoming values: FromPurchLine."Drop Shipment", FromPurchLine."Special Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup.GET(ToPurchLine."VAT Bus. Posting Group",ToPurchLine."VAT Prod. Posting Group")
- Source: Codeunit6620.txt:1386
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).VAT Bus. Posting Group [Field 89, Code10]
  - ToPurchLine -> Table 39 (Purchase Line).VAT Prod. Posting Group [Field 90, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False -> IF (FromPurchLine."Drop Shipment" OR FromPurchLine."Special Order") = True
    - Unresolved incoming values: ToPurchLine."VAT Bus. Posting Group", ToPurchLine."VAT Prod. Posting Group"
  - Incoming path 2: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False -> IF (FromPurchLine."Drop Shipment" OR FromPurchLine."Special Order") = False
    - Unresolved incoming values: ToPurchLine."VAT Bus. Posting Group", ToPurchLine."VAT Prod. Posting Group"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 123.GetItemLedgEntries

IF condition: SetQuantity
- Source: Table123.txt:476
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetQuantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type <> Type::Item
- Source: Table123.txt:480
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Work Center No." <> ''
- Source: Table123.txt:482
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True
  - Incoming path 2: IF (SetQuantity) = True -> IF (Type <> Type::Item) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry.FINDSET
- Source: Table123.txt:488
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True -> IF ("Work Center No." <> '') = True
    - Unresolved incoming values: ValueEntry.FINDSET
  - Incoming path 2: IF (SetQuantity) = True -> IF (Type <> Type::Item) = False -> IF ("Work Center No." <> '') = True
    - Unresolved incoming values: ValueEntry.FINDSET
  - Incoming path 3: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True -> IF ("Work Center No." <> '') = False
    - Unresolved incoming values: ValueEntry.FINDSET
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SetQuantity
- Source: Table123.txt:492
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True -> IF ("Work Center No." <> '') = True -> IF (ValueEntry.FINDSET) = True
    - Unresolved incoming values: SetQuantity
  - Incoming path 2: IF (SetQuantity) = True -> IF (Type <> Type::Item) = False -> IF ("Work Center No." <> '') = True -> IF (ValueEntry.FINDSET) = True
    - Unresolved incoming values: SetQuantity
  - Incoming path 3: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True -> IF ("Work Center No." <> '') = False -> IF (ValueEntry.FINDSET) = True
    - Unresolved incoming values: SetQuantity
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TempItemLedgEntry."Remaining Quantity") > ABS(TempItemLedgEntry.Quantity)
- Source: Table123.txt:494
- Table field references:
  - TempItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
  - TempItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True -> IF ("Work Center No." <> '') = True -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True
    - TempItemLedgEntry.Quantity := ValueEntry."Invoiced Quantity" (source line 493)
      - Upstream ValueEntry."Invoiced Quantity" has no tracked assignment on this path
    - Unresolved incoming values: TempItemLedgEntry."Remaining Quantity"
  - Incoming path 2: IF (SetQuantity) = True -> IF (Type <> Type::Item) = False -> IF ("Work Center No." <> '') = True -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True
    - TempItemLedgEntry.Quantity := ValueEntry."Invoiced Quantity" (source line 493)
      - Upstream ValueEntry."Invoiced Quantity" has no tracked assignment on this path
    - Unresolved incoming values: TempItemLedgEntry."Remaining Quantity"
  - Incoming path 3: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True -> IF ("Work Center No." <> '') = False -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True
    - TempItemLedgEntry.Quantity := ValueEntry."Invoiced Quantity" (source line 493)
      - Upstream ValueEntry."Invoiced Quantity" has no tracked assignment on this path
    - Unresolved incoming values: TempItemLedgEntry."Remaining Quantity"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry.INSERT
- Source: Table123.txt:497
- Table field references:
  - TempItemLedgEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True -> IF ("Work Center No." <> '') = True -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True -> IF (ABS(TempItemLedgEntry."Remaining Quantity") > ABS(TempItemLedgEntry.Quantity)) = True
    - Unresolved incoming values: TempItemLedgEntry.INSERT
  - Incoming path 2: IF (SetQuantity) = True -> IF (Type <> Type::Item) = False -> IF ("Work Center No." <> '') = True -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True -> IF (ABS(TempItemLedgEntry."Remaining Quantity") > ABS(TempItemLedgEntry.Quantity)) = True
    - Unresolved incoming values: TempItemLedgEntry.INSERT
  - Incoming path 3: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True -> IF ("Work Center No." <> '') = False -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True -> IF (ABS(TempItemLedgEntry."Remaining Quantity") > ABS(TempItemLedgEntry.Quantity)) = True
    - Unresolved incoming values: TempItemLedgEntry.INSERT
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 125.GetItemLedgEntries

IF condition: SetQuantity
- Source: Table125.txt:404
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetQuantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type <> Type::Item
- Source: Table125.txt:408
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry.FINDSET
- Source: Table125.txt:414
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True
    - Unresolved incoming values: ValueEntry.FINDSET
  - Incoming path 2: IF (SetQuantity) = True -> IF (Type <> Type::Item) = False
    - Unresolved incoming values: ValueEntry.FINDSET
  - Incoming path 3: IF (SetQuantity) = False
    - Unresolved incoming values: ValueEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SetQuantity
- Source: Table125.txt:418
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True -> IF (ValueEntry.FINDSET) = True
    - Unresolved incoming values: SetQuantity
  - Incoming path 2: IF (SetQuantity) = True -> IF (Type <> Type::Item) = False -> IF (ValueEntry.FINDSET) = True
    - Unresolved incoming values: SetQuantity
  - Incoming path 3: IF (SetQuantity) = False -> IF (ValueEntry.FINDSET) = True
    - Unresolved incoming values: SetQuantity
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TempItemLedgEntry."Remaining Quantity") > ABS(TempItemLedgEntry.Quantity)
- Source: Table125.txt:420
- Table field references:
  - TempItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
  - TempItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True
    - TempItemLedgEntry.Quantity := ValueEntry."Invoiced Quantity" (source line 419)
      - Upstream ValueEntry."Invoiced Quantity" has no tracked assignment on this path
    - Unresolved incoming values: TempItemLedgEntry."Remaining Quantity"
  - Incoming path 2: IF (SetQuantity) = True -> IF (Type <> Type::Item) = False -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True
    - TempItemLedgEntry.Quantity := ValueEntry."Invoiced Quantity" (source line 419)
      - Upstream ValueEntry."Invoiced Quantity" has no tracked assignment on this path
    - Unresolved incoming values: TempItemLedgEntry."Remaining Quantity"
  - Incoming path 3: IF (SetQuantity) = False -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True
    - TempItemLedgEntry.Quantity := ValueEntry."Invoiced Quantity" (source line 419)
      - Upstream ValueEntry."Invoiced Quantity" has no tracked assignment on this path
    - Unresolved incoming values: TempItemLedgEntry."Remaining Quantity"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry.INSERT
- Source: Table125.txt:423
- Table field references:
  - TempItemLedgEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True -> IF (ABS(TempItemLedgEntry."Remaining Quantity") > ABS(TempItemLedgEntry.Quantity)) = True
    - Unresolved incoming values: TempItemLedgEntry.INSERT
  - Incoming path 2: IF (SetQuantity) = True -> IF (Type <> Type::Item) = False -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True -> IF (ABS(TempItemLedgEntry."Remaining Quantity") > ABS(TempItemLedgEntry.Quantity)) = True
    - Unresolved incoming values: TempItemLedgEntry.INSERT
  - Incoming path 3: IF (SetQuantity) = False -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True -> IF (ABS(TempItemLedgEntry."Remaining Quantity") > ABS(TempItemLedgEntry.Quantity)) = True
    - Unresolved incoming values: TempItemLedgEntry.INSERT
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 23.VendBlockedErrorMessage

IF condition: Transaction
- Source: Table23.txt:1116
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Transaction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.CheckLocationOnWMS

IF condition: Type = Type::Item
- Source: Table39.txt:4837
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Quantity (Base)" <> 0
- Source: Table39.txt:4839
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Document Type"
- Source: Table39.txt:4840
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Receipt No." = ''
- Source: Table39.txt:4842
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> IF ("Quantity (Base)" <> 0) = True -> CASE "Document Type" IN ("Document Type"::Invoice)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.GET("Location Code") AND Location."Directed Put-away and Pick"
- Source: Table39.txt:4843
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> IF ("Quantity (Base)" <> 0) = True -> CASE "Document Type" IN ("Document Type"::Invoice) -> IF ("Receipt No." = '') = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Return Shipment No." = ''
- Source: Table39.txt:4848
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> IF ("Quantity (Base)" <> 0) = True -> CASE "Document Type" IN ("Document Type"::"Credit Memo")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.GET("Location Code") AND Location."Directed Put-away and Pick"
- Source: Table39.txt:4849
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> IF ("Quantity (Base)" <> 0) = True -> CASE "Document Type" IN ("Document Type"::"Credit Memo") -> IF ("Return Shipment No." = '') = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.DeletePurchLines

IF condition: PurchLine2.FIND('>')
- Source: Codeunit378.txt:427
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.ReadLines

IF condition: LanguageCode = ''
- Source: Codeunit378.txt:448
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LanguageCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: Codeunit378.txt:450
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: Codeunit378.txt:454
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: Codeunit378.txt:457
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = False -> IF (NOT ExtTextHeader.FIND('+')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExtTextLine.FIND('-')
- Source: Codeunit378.txt:466
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = True -> IF (NOT ExtTextHeader.FIND('+')) = True
  - Incoming path 2: IF (LanguageCode = '') = True -> IF (NOT ExtTextHeader.FIND('+')) = False
  - Incoming path 3: IF (LanguageCode = '') = False -> IF (NOT ExtTextHeader.FIND('+')) = True -> IF (NOT ExtTextHeader.FIND('+')) = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 379.GetNewLineNumber

IF condition: LineNoBuffer.GET(OldLineNo)
- Source: Codeunit379.txt:29
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.AddTempRecordToSet

IF condition: SignFactor <> 1
- Source: Codeunit6500.txt:962
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SignFactor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry.FINDFIRST
- Source: Codeunit6500.txt:974
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SignFactor <> 1) = True
    - Unresolved incoming values: TempItemLedgEntry.FINDFIRST
  - Incoming path 2: IF (SignFactor <> 1) = False
    - Unresolved incoming values: TempItemLedgEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ExistingExpirationDate

IF condition: NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)
- Source: Codeunit6500.txt:2367
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Variant, LotNo, SerialNo, ItemLedgEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)
- Source: Codeunit6500.txt:2375
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = True
    - Unresolved incoming values: TestMultiple, ItemNo, SerialNo, LotNo
  - Incoming path 2: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = False
    - Unresolved incoming values: TestMultiple, ItemNo, SerialNo, LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemLedgEntry.ISEMPTY
- Source: Codeunit6500.txt:2378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = True -> IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
  - Incoming path 2: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = False -> IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CalcVAT

IF condition: (ToPricesInclVAT = FromPricesInclVAT) OR (Value = 0)
- Source: Codeunit6620.txt:3907
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPricesInclVAT, FromPricesInclVAT, Value
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPricesInclVAT
- Source: Codeunit6620.txt:3910
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPricesInclVAT = FromPricesInclVAT) OR (Value = 0)) = True
    - Unresolved incoming values: ToPricesInclVAT
  - Incoming path 2: IF ((ToPricesInclVAT = FromPricesInclVAT) OR (Value = 0)) = False
    - Unresolved incoming values: ToPricesInclVAT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckUnappliedLines

IF condition: SkippedLine AND MissingExCostRevLink
- Source: Codeunit6620.txt:4640
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SkippedLine, MissingExCostRevLink
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WarningDone
- Source: Codeunit6620.txt:4641
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SkippedLine AND MissingExCostRevLink) = True
    - Unresolved incoming values: WarningDone
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.ConvertFromBase

IF condition: "Qty. per Unit of Measure" = 0
- Source: Codeunit6620.txt:4172
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyDocLines

IF condition: NOT RecalculateAmount
- Source: Codeunit6620.txt:4617
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecalculateAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToPurchLine.Type <> ToPurchLine.Type::" ") AND (ToPurchLine."No." <> '')
- Source: Codeunit6620.txt:4619
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
  - ToPurchLine -> Table 39 (Purchase Line).No. [Field 6, Code20]
- Option member: Type:: - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RecalculateAmount) = True
    - Unresolved incoming values: ToPurchLine.Type, ToPurchLine."No."
  - Incoming path 2: IF (NOT RecalculateAmount) = False
    - Unresolved incoming values: ToPurchLine.Type, ToPurchLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.GetQtyOfPurchILENotShipped

IF condition: NOT FINDFIRST
- Source: Codeunit6620.txt:4254
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FINDSET(FALSE,FALSE)
- Source: Codeunit6620.txt:4258
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True
  - Incoming path 2: IF (NOT FINDFIRST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemLedgerEntryLocal."Entry Type" IN               [ItemLedgerEntryLocal."Entry Type"::Sale,                ItemLedgerEntryLocal."Entry Type"::Purchase]) OR              ((ItemLedgerEntryLocal."Entry Type" IN                [ItemLedgerEnt…
- Source: Codeunit6620.txt:4262
- Table field references:
  - ItemLedgerEntryLocal -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
  - ItemLedgerEntryLocal -> Table 32 (Item Ledger Entry).Job No. [Field 1000, Code20]
- Option member: Entry Type::Sale - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Purchase - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Positive Adjmt. - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Negative Adjmt. - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (NOT FINDSET(FALSE,FALSE)) = True
    - Unresolved incoming values: ItemLedgerEntryLocal."Entry Type"
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (NOT FINDSET(FALSE,FALSE)) = True
    - Unresolved incoming values: ItemLedgerEntryLocal."Entry Type"
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF (NOT FINDSET(FALSE,FALSE)) = False
    - Unresolved incoming values: ItemLedgerEntryLocal."Entry Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.InsertTempItemTrkgEntry

IF condition: QtyBase = 0
- Source: Codeunit6620.txt:3653
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FillExactCostRevLink
- Source: Codeunit6620.txt:3660
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyBase = 0) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: IF (QtyBase = 0) = False
    - Unresolved incoming values: FillExactCostRevLink
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.SetDefaultValuesToPurchLine

IF condition: ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order
- Source: Codeunit6620.txt:4720
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine."Document Type" = ToPurchLine."Document Type"::"Blanket Order"
- Source: Codeunit6620.txt:4762
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Blanket Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order) = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - Incoming path 2: IF (ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order) = False
    - Unresolved incoming values: ToPurchLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine."Document Type" IN          [ToPurchLine."Document Type"::"Return Order",ToPurchLine."Document Type"::"Credit Memo"]
- Source: Codeunit6620.txt:4768
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order) = True -> IF (ToPurchLine."Document Type" = ToPurchLine."Document Type"::"Blanket Order") = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - Incoming path 2: IF (ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order) = False -> IF (ToPurchLine."Document Type" = ToPurchLine."Document Type"::"Blanket Order") = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - Incoming path 3: IF (ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order) = True -> IF (ToPurchLine."Document Type" = ToPurchLine."Document Type"::"Blanket Order") = False
    - Unresolved incoming values: ToPurchLine."Document Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CreateToHeader
- Source: Codeunit6620.txt:4777
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order) = True -> IF (ToPurchLine."Document Type" = ToPurchLine."Document Type"::"Blanket Order") = True -> IF (ToPurchLine."Document Type" IN          [ToPurchLine."Document Type"::"Return Order",ToPurchLine."D…) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: IF (ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order) = False -> IF (ToPurchLine."Document Type" = ToPurchLine."Document Type"::"Blanket Order") = True -> IF (ToPurchLine."Document Type" IN          [ToPurchLine."Document Type"::"Return Order",ToPurchLine."D…) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: IF (ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order) = True -> IF (ToPurchLine."Document Type" = ToPurchLine."Document Type"::"Blanket Order") = False -> IF (ToPurchLine."Document Type" IN          [ToPurchLine."Document Type"::"Return Order",ToPurchLine."D…) = True
    - Unresolved incoming values: CreateToHeader
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.Sign

IF condition: Quantity < 0
- Source: Codeunit6620.txt:4181
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.UpdateRevPurchLineAmount

IF condition: (OrgQtyBase = 0) OR (PurchLine.Quantity = 0)
- Source: Codeunit6620.txt:4099
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OrgQtyBase, PurchLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.DeleteReservEntries

IF condition: ((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Order Type" = ForReqLine."Ref. Order Type"::Transfer))
- Source: Codeunit99000845.txt:1856
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ForReqLine -> Table 246 (Requisition Line).Ref. Order Type [Field 99000905, Option]
- Option member: Ref. Order Type::Transfer - resolved; allowed values: [, Purchase, Prod. Order, Transfer, Assembly]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE, ForReqLine."Ref. Order Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeleteAll
- Source: Codeunit99000845.txt:1865
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True
    - Unresolved incoming values: DeleteAll
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False
    - Unresolved incoming values: DeleteAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR            (CalcReservEntry."Source Type" = DATABASE::"Planning Component")
- Source: Codeunit99000845.txt:1866
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ForReqLine -> Table 246 (Requisition Line).Planning Line Origin [Field 99000915, Option]
- Option member: Planning Line Origin:: - unverified; allowed values: [, Action Message, Planning, Order Planning]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE, ForReqLine."Planning Line Origin"
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE, ForReqLine."Planning Line Origin"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)
- Source: Codeunit99000845.txt:1871
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True
    - Unresolved incoming values: CalcReservEntry2, CalcReservEntry4
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True
    - Unresolved incoming values: CalcReservEntry2, CalcReservEntry4
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry4.FINDFIRST
- Source: Codeunit99000845.txt:1872
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True
    - Unresolved incoming values: CalcReservEntry4.FINDFIRST
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True
    - Unresolved incoming values: CalcReservEntry4.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalcReservEntry4.ISEMPTY
- Source: Codeunit99000845.txt:1875
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalcReservEntry4.ISEMPTY
- Source: Codeunit99000845.txt:1881
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - Incoming path 3: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = False
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" = DATABASE::"Planning Component"
- Source: Codeunit99000845.txt:1885
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = False -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SetPurchLine

IF condition: NewPurchLine.Type = NewPurchLine.Type::Item
- Source: Codeunit99000845.txt:203
- Table field references:
  - NewPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewPurchLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.GetRequirementText

CASE condition: FieldNumber
- Source: Table14.txt:635
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmtFCYToLCY

IF condition: CurrencyCode = ''
- Source: Table330.txt:183
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: Table330.txt:186
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: Table330.txt:195
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Fix Exchange Rate Amount" = "Fix Exchange Rate Amount"::Both
- Source: Table330.txt:196
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: Table330.txt:206
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FixExchangeRateAmt
- Source: Table330.txt:215
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Fix Exchange Rate Amount"
- Source: Table330.txt:225
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmtLCYToFCY

IF condition: CurrencyCode = ''
- Source: Table330.txt:136
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: Table330.txt:141
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Fix Exchange Rate Amount" = "Fix Exchange Rate Amount"::Both
- Source: Table330.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF ("Relational Currency Code" = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FixExchangeRateAmt
- Source: Table330.txt:154
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Fix Exchange Rate Amount"
- Source: Table330.txt:164
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 339.AppliedOutbndEntryExists

IF condition: CostApplication
- Source: Table339.txt:85
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CostApplication
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FilterOnOnlyCostNotAdjusted
- Source: Table339.txt:88
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CostApplication) = True
    - Unresolved incoming values: FilterOnOnlyCostNotAdjusted
  - Incoming path 2: IF (CostApplication) = False
    - Unresolved incoming values: FilterOnOnlyCostNotAdjusted
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 339.Fixed

IF condition: "Outbound Item Entry No." = 0
- Source: Table339.txt:158
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT InboundItemLedgerEntry.GET("Inbound Item Entry No.")
- Source: Table339.txt:160
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Outbound Item Entry No." = 0) = True
  - Incoming path 2: IF ("Outbound Item Entry No." = 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InboundItemLedgerEntry."Applies-to Entry" = "Outbound Item Entry No."
- Source: Table339.txt:162
- Table field references:
  - InboundItemLedgerEntry -> Table 32 (Item Ledger Entry).Applies-to Entry [Field 28, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Outbound Item Entry No." = 0) = True -> IF (NOT InboundItemLedgerEntry.GET("Inbound Item Entry No.")) = True
    - Unresolved incoming values: InboundItemLedgerEntry."Applies-to Entry"
  - Incoming path 2: IF ("Outbound Item Entry No." = 0) = False -> IF (NOT InboundItemLedgerEntry.GET("Inbound Item Entry No.")) = True
    - Unresolved incoming values: InboundItemLedgerEntry."Applies-to Entry"
  - Incoming path 3: IF ("Outbound Item Entry No." = 0) = True -> IF (NOT InboundItemLedgerEntry.GET("Inbound Item Entry No.")) = False
    - Unresolved incoming values: InboundItemLedgerEntry."Applies-to Entry"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OutboundItemLedgerEntry.GET("Outbound Item Entry No.")
- Source: Table339.txt:164
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Outbound Item Entry No." = 0) = True -> IF (NOT InboundItemLedgerEntry.GET("Inbound Item Entry No.")) = True -> IF (InboundItemLedgerEntry."Applies-to Entry" = "Outbound Item Entry No.") = True
  - Incoming path 2: IF ("Outbound Item Entry No." = 0) = False -> IF (NOT InboundItemLedgerEntry.GET("Inbound Item Entry No.")) = True -> IF (InboundItemLedgerEntry."Applies-to Entry" = "Outbound Item Entry No.") = True
  - Incoming path 3: IF ("Outbound Item Entry No." = 0) = True -> IF (NOT InboundItemLedgerEntry.GET("Inbound Item Entry No.")) = False -> IF (InboundItemLedgerEntry."Applies-to Entry" = "Outbound Item Entry No.") = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OutboundItemLedgerEntry."Applies-to Entry" = "Inbound Item Entry No."
- Source: Table339.txt:166
- Table field references:
  - OutboundItemLedgerEntry -> Table 32 (Item Ledger Entry).Applies-to Entry [Field 28, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Outbound Item Entry No." = 0) = True -> IF (NOT InboundItemLedgerEntry.GET("Inbound Item Entry No.")) = True -> IF (InboundItemLedgerEntry."Applies-to Entry" = "Outbound Item Entry No.") = True -> IF (NOT OutboundItemLedgerEntry.GET("Outbound Item Entry No.")) = True
    - Unresolved incoming values: OutboundItemLedgerEntry."Applies-to Entry"
  - Incoming path 2: IF ("Outbound Item Entry No." = 0) = False -> IF (NOT InboundItemLedgerEntry.GET("Inbound Item Entry No.")) = True -> IF (InboundItemLedgerEntry."Applies-to Entry" = "Outbound Item Entry No.") = True -> IF (NOT OutboundItemLedgerEntry.GET("Outbound Item Entry No.")) = True
    - Unresolved incoming values: OutboundItemLedgerEntry."Applies-to Entry"
  - Incoming path 3: IF ("Outbound Item Entry No." = 0) = True -> IF (NOT InboundItemLedgerEntry.GET("Inbound Item Entry No.")) = False -> IF (InboundItemLedgerEntry."Applies-to Entry" = "Outbound Item Entry No.") = True -> IF (NOT OutboundItemLedgerEntry.GET("Outbound Item Entry No.")) = True
    - Unresolved incoming values: OutboundItemLedgerEntry."Applies-to Entry"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.Signed

CASE condition: "Document Type"
- Source: Table39.txt:3363
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.UpdateWithWarehouseReceive

IF condition: Type = Type::Item
- Source: Table39.txt:4170
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Table39.txt:4171
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireReceive("Location Code")
- Source: Table39.txt:4173
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> CASE TRUE IN (("Document Type" IN ["Document Type"::Quote,"Document Type"::Order]) AND (Quantity >= 0))
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireShipment("Location Code")
- Source: Table39.txt:4178
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> CASE TRUE IN (("Document Type" IN ["Document Type"::Quote,"Document Type"::Order]) AND (Quantity < 0))
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireShipment("Location Code")
- Source: Table39.txt:4183
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> CASE TRUE IN (("Document Type" = "Document Type"::"Return Order") AND (Quantity >= 0))
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireReceive("Location Code")
- Source: Table39.txt:4188
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> CASE TRUE IN (("Document Type" = "Document Type"::"Return Order") AND (Quantity < 0))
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

### Codeunit 6500.GetLotSNDataSet

IF condition: LotNo <> ''
- Source: Codeunit6500.txt:2348
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit6500.txt:2351
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemLedgEntry.ISEMPTY
- Source: Codeunit6500.txt:2355
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
  - Incoming path 2: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
  - Incoming path 3: IF (LotNo <> '') = False -> IF (SerialNo <> '') = False
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ItemTrackingOption

IF condition: LotNo <> ''
- Source: Codeunit6500.txt:2557
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit6500.txt:2560
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: Codeunit6500.txt:2561
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RetrieveAppliedExpirationDate

IF condition: ItemApplnEntry.FINDFIRST
- Source: Codeunit6500.txt:3388
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemApplnEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6520.SpecificTracking

IF condition: ((SerialNo <> '') AND ItemTrackingCode."SN Specific Tracking") OR          ((LotNo <> '') AND ItemTrackingCode."Lot Specific Tracking")
- Source: Codeunit6520.txt:812
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SerialNo, ItemTrackingCode."SN Specific Tracking", LotNo, ItemTrackingCode."Lot Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000778.DerivePlanningFilter

IF condition: FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")
- Source: Codeunit99000778.txt:868
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FilterPlanningComponent.GET(FromReservEntry.GETFILTER("Source ID"),FromReservEntry.GETFILTER("Source Batch Name"),                FilterPlanningComponent."Worksheet Line No.",FilterPlanningComponent."Line No.")
- Source: Codeunit99000778.txt:872
- Table field references:
  - FilterPlanningComponent -> Table 99000829 (Planning Component).Worksheet Line No. [Field 3, Integer]
  - FilterPlanningComponent -> Table 99000829 (Planning Component).Line No. [Field 5, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True
    - Unresolved incoming values: FilterPlanningComponent."Worksheet Line No.", FilterPlanningComponent."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FilterPlanningComponent."Ref. Order Type"
- Source: Codeunit99000778.txt:883
- Table field references:
  - FilterPlanningComponent -> Table 99000829 (Planning Component).Ref. Order Type [Field 46, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")
- Source: Codeunit99000778.txt:894
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),                  FromReservEntry.GETFILTER("Source Batch Name"),FilterReqLine."Line No.")
- Source: Codeunit99000778.txt:896
- Table field references:
  - FilterReqLine -> Table 246 (Requisition Line).Line No. [Field 3, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False -> IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True
    - Unresolved incoming values: FilterReqLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FilterReqLine."Action Message" > FilterReqLine."Action Message"::New
- Source: Codeunit99000778.txt:900
- Table field references:
  - FilterReqLine -> Table 246 (Requisition Line).Action Message [Field 99000916, Option]
- Option member: Action Message::New - resolved; allowed values: [, New, Change Qty., Reschedule, Resched. & Chg. Qty., Cancel]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False -> IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True -> IF (NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),                  FromReservEntry.GETF…) = True
    - Unresolved incoming values: FilterReqLine."Action Message"
  - Incoming path 2: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False -> IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True -> IF (NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),                  FromReservEntry.GETF…) = False
    - Unresolved incoming values: FilterReqLine."Action Message"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FilterReqLine."Ref. Order Type"
- Source: Codeunit99000778.txt:904
- Table field references:
  - FilterReqLine -> Table 246 (Requisition Line).Ref. Order Type [Field 99000905, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.SignFactor

CASE condition: ReservEntry."Source Type"
- Source: Codeunit99000830.txt:425
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3,5]
- Source: Codeunit99000830.txt:427
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" = 1
- Source: Codeunit99000830.txt:432
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Requisition Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3,5]
- Source: Codeunit99000830.txt:437
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Purchase Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Source Subtype" = 4) AND Inbound
- Source: Codeunit99000830.txt:442
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Item Journal Line")
    - Unresolved incoming values: ReservEntry."Source Subtype", Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [1,3,4,5]
- Source: Codeunit99000830.txt:445
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Item Journal Line") -> IF ((ReservEntry."Source Subtype" = 4) AND Inbound) = False
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" = 0
- Source: Codeunit99000830.txt:464
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Transfer Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3]
- Source: Codeunit99000830.txt:469
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Service Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoTrack

IF condition: CalcReservEntry."Item No." = ''
- Source: Codeunit99000845.txt:2592
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment"
- Source: Codeunit99000845.txt:2596
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
  - ForSalesLine -> Table 37 (Sales Line).Drop Shipment [Field 73, Boolean]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True
    - Unresolved incoming values: Item."Order Tracking Policy", ForSalesLine."Drop Shipment"
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False
    - Unresolved incoming values: Item."Order Tracking Policy", ForSalesLine."Drop Shipment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Service Line"]
- Source: Codeunit99000845.txt:2599
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (CalcReservEntry."Source Subtype" IN [1,5])
- Source: Codeunit99000845.txt:2600
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]
- Source: Codeunit99000845.txt:2603
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Subtype" = 0
- Source: Codeunit99000845.txt:2605
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToTrack = 0
- Source: Codeunit99000845.txt:2612
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 2610)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 2610)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 2610)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToTrack <> 0
- Source: Codeunit99000845.txt:2620
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 2617)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 2617)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 2617)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentBindingIsSet
- Source: Codeunit99000845.txt:2621
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True -> IF (QtyToTrack <> 0) = True
    - Unresolved incoming values: CurrentBindingIsSet
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True -> IF (QtyToTrack <> 0) = True
    - Unresolved incoming values: CurrentBindingIsSet
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True -> IF (QtyToTrack <> 0) = True
    - Unresolved incoming values: CurrentBindingIsSet
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:2625
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CallCalcReservedQtyOnPick

IF condition: Positive AND          (CalcReservEntry."Location Code" <> '') AND          Location.GET(CalcReservEntry."Location Code") AND          (Location."Bin Mandatory" OR Location."Require Pick")
- Source: Codeunit99000845.txt:3681
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Location Code [Field 3, Code10]
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Positive, CalcReservEntry."Location Code", Location."Bin Mandatory", Location."Require Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.DeleteReservEntries2

IF condition: ReservEntry.ISEMPTY
- Source: Codeunit99000845.txt:1914
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)
- Source: Codeunit99000845.txt:1928
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE, DownToQuantity
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = False
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE, DownToQuantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")
- Source: Codeunit99000845.txt:1929
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source ID [Field 12, Code20]
  - ReservEntry -> Table 337 (Reservation Entry).Source Batch Name [Field 13, Code10]
  - ReservEntry -> Table 337 (Reservation Entry).Source Ref. No. [Field 15, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True
    - Unresolved incoming values: ReservEntry."Source ID", ReservEntry."Source Batch Name", ReservEntry."Source Ref. No."
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True
    - Unresolved incoming values: ReservEntry."Source ID", ReservEntry."Source Batch Name", ReservEntry."Source Ref. No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking"
- Source: Codeunit99000845.txt:1933
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 3: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = False
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ItemTrackingHandling
- Source: Codeunit99000845.txt:1935
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))
- Source: Codeunit99000845.txt:1943
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = False -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match)
    - Unresolved incoming values: CurrentSerialNo, CurrentLotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)
- Source: Codeunit99000845.txt:1945
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = False -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True
    - QtyToReleaseForLotSN := QuantityTracked2(ReservEntry) (source line 1944)
      - Upstream ReservEntry has no tracked assignment on this path
    - Unresolved incoming values: CurrentQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * QtyTracked * DownToQuantity < 0
- Source: Codeunit99000845.txt:1956
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None)
    - QtyTracked := QuantityTracked(ReservEntry) (source line 1924)
      - Upstream ReservEntry has no tracked assignment on this path
    - DownToQuantity := DownToQuantity - ReqLine."Original Quantity" (source line 1930)
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 1930
      - Upstream ReqLine."Original Quantity" has no tracked assignment on this path
    - Unresolved incoming values: SignFactor
  - Incoming path 2: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned CurrentQty at line 1946
    - Unresolved incoming values: SignFactor, QtyTracked
  - Incoming path 3: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned QuantityTracked2(ReservEntry) at line 1944
    - Unresolved incoming values: SignFactor, QtyTracked
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyTracked) < ABS(DownToQuantity)
- Source: Codeunit99000845.txt:1959
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None) -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - QtyTracked := QuantityTracked(ReservEntry) (source line 1924)
      - Upstream ReservEntry has no tracked assignment on this path
    - DownToQuantity := DownToQuantity - ReqLine."Original Quantity" (source line 1930)
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 1930
      - Upstream ReqLine."Original Quantity" has no tracked assignment on this path
  - Incoming path 2: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned CurrentQty at line 1946
    - Unresolved incoming values: QtyTracked
  - Incoming path 3: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned QuantityTracked2(ReservEntry) at line 1944
    - Unresolved incoming values: QtyTracked
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET AND (QtyToRelease <> 0)
- Source: Codeunit99000845.txt:1966
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None) -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 1962)
      - Depends on QtyTracked assigned QuantityTracked(ReservEntry) at line 1924
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 1930
  - Incoming path 2: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 1962)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on DownToQuantity assigned (QtyTracked - QtyToReleaseForLotSN) * SignFactor at line 1947
  - Incoming path 3: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 1962)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on DownToQuantity assigned (QtyTracked - QtyToReleaseForLotSN) * SignFactor at line 1947
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Status
- Source: Codeunit99000845.txt:1967
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll
- Source: Codeunit99000845.txt:1985
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE 
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> CASE 
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 3: CASE 
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DeleteAll AND                      ((CalcReservEntry4."Lot No." <> '') OR (CalcReservEntry4."Serial No." <> ''))
- Source: Codeunit99000845.txt:1989
- Table field references:
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE  -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = True
    - Unresolved incoming values: DeleteAll, CalcReservEntry4."Lot No.", CalcReservEntry4."Serial No."
  - Incoming path 2: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> CASE  -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = True
    - Unresolved incoming values: DeleteAll, CalcReservEntry4."Lot No.", CalcReservEntry4."Serial No."
  - Incoming path 3: CASE  -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = True
    - Unresolved incoming values: DeleteAll, CalcReservEntry4."Lot No.", CalcReservEntry4."Serial No."
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")
- Source: Codeunit99000845.txt:2009
- Table field references:
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Release, CalcReservEntry4."Source Type", DATABASE
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Release, CalcReservEntry4."Source Type", DATABASE
  - Incoming path 3: CASE 
    - Unresolved incoming values: Release, CalcReservEntry4."Source Type", DATABASE
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll
- Source: Codeunit99000845.txt:2010
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None
- Source: Codeunit99000845.txt:2019
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry4."Quantity (Base)" > 0
- Source: Codeunit99000845.txt:2020
- Table field references:
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: CalcReservEntry4."Quantity (Base)"
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: CalcReservEntry4."Quantity (Base)"
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: CalcReservEntry4."Quantity (Base)"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToRelease <> 0
- Source: Codeunit99000845.txt:2029
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 2025)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 2025)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 2025)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:2032
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyToRelease <> 0) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE  -> IF (QtyToRelease <> 0) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE  -> IF (QtyToRelease <> 0) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingHandling = ItemTrackingHandling::None
- Source: Codeunit99000845.txt:2038
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: ItemTrackingHandling
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: ItemTrackingHandling
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: ItemTrackingHandling
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT QuantityIsValidated
- Source: Codeunit99000845.txt:2042
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: QuantityIsValidated
  - Incoming path 2: CASE 
    - Unresolved incoming values: QuantityIsValidated
  - Incoming path 3: CASE 
    - Unresolved incoming values: QuantityIsValidated
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.FINDFIRST
- Source: Codeunit99000845.txt:2051
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - Incoming path 2: CASE 
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - Incoming path 3: CASE 
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HandleItemTracking2
- Source: Codeunit99000845.txt:2057
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: HandleItemTracking2
  - Incoming path 2: CASE 
    - Unresolved incoming values: HandleItemTracking2
  - Incoming path 3: CASE 
    - Unresolved incoming values: HandleItemTracking2
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RunThroughActionMsg
- Source: Codeunit99000845.txt:2060
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: RunThroughActionMsg
  - Incoming path 2: CASE 
    - Unresolved incoming values: RunThroughActionMsg
  - Incoming path 3: CASE 
    - Unresolved incoming values: RunThroughActionMsg
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry.GET(ActionMessageEntry."Reservation Entry",FALSE)
- Source: Codeunit99000845.txt:2063
- Table field references:
  - ActionMessageEntry -> Table 99000849 (Action Message Entry).Reservation Entry [Field 3, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ActionMessageEntry."Reservation Entry"
  - Incoming path 2: CASE 
    - Unresolved incoming values: ActionMessageEntry."Reservation Entry"
  - Incoming path 3: CASE 
    - Unresolved incoming values: ActionMessageEntry."Reservation Entry"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetItemSetup

IF condition: ReservEntry."Item No." <> Item."No."
- Source: Codeunit99000845.txt:3043
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Item No.", Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: Codeunit99000845.txt:3045
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Item No." <> Item."No.") = True
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequireReceive

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:503
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequireShipment

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:487
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.FindCurrency

IF condition: (CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)
- Source: Table330.txt:323
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode2, CacheNo, CurrencyCode, Date2, Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: Table330.txt:326
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)) = False
    - Unresolved incoming values: Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 339.InboundApplied

IF condition: NOT OriginalEntry.GET(EntryNo)
- Source: Table339.txt:462
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: EntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OriginalEntry."Entry Type" = OriginalEntry."Entry Type"::Transfer
- Source: Table339.txt:464
- Table field references:
  - OriginalEntry -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OriginalEntry.GET(EntryNo)) = True
    - Unresolved incoming values: OriginalEntry."Entry Type"
  - Incoming path 2: IF (NOT OriginalEntry.GET(EntryNo)) = False
    - Unresolved incoming values: OriginalEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OriginalEntry.Quantity < 0
- Source: Table339.txt:469
- Table field references:
  - OriginalEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OriginalEntry.GET(EntryNo)) = True -> IF (OriginalEntry."Entry Type" = OriginalEntry."Entry Type"::Transfer) = True
    - Unresolved incoming values: OriginalEntry.Quantity
  - Incoming path 2: IF (NOT OriginalEntry.GET(EntryNo)) = False -> IF (OriginalEntry."Entry Type" = OriginalEntry."Entry Type"::Transfer) = True
    - Unresolved incoming values: OriginalEntry.Quantity
  - Incoming path 3: IF (NOT OriginalEntry.GET(EntryNo)) = True -> IF (OriginalEntry."Entry Type" = OriginalEntry."Entry Type"::Transfer) = False
    - Unresolved incoming values: OriginalEntry.Quantity
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Applications.FINDSET
- Source: Table339.txt:472
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OriginalEntry.GET(EntryNo)) = True -> IF (OriginalEntry."Entry Type" = OriginalEntry."Entry Type"::Transfer) = True -> IF (OriginalEntry.Quantity < 0) = True
    - Unresolved incoming values: Applications.FINDSET
  - Incoming path 2: IF (NOT OriginalEntry.GET(EntryNo)) = False -> IF (OriginalEntry."Entry Type" = OriginalEntry."Entry Type"::Transfer) = True -> IF (OriginalEntry.Quantity < 0) = True
    - Unresolved incoming values: Applications.FINDSET
  - Incoming path 3: IF (NOT OriginalEntry.GET(EntryNo)) = True -> IF (OriginalEntry."Entry Type" = OriginalEntry."Entry Type"::Transfer) = False -> IF (OriginalEntry.Quantity < 0) = True
    - Unresolved incoming values: Applications.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 339.OutboundApplied

IF condition: NOT OriginalEntry.GET(EntryNo)
- Source: Table339.txt:435
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: EntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OriginalEntry."Entry Type" = OriginalEntry."Entry Type"::Transfer
- Source: Table339.txt:437
- Table field references:
  - OriginalEntry -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OriginalEntry.GET(EntryNo)) = True
    - Unresolved incoming values: OriginalEntry."Entry Type"
  - Incoming path 2: IF (NOT OriginalEntry.GET(EntryNo)) = False
    - Unresolved incoming values: OriginalEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Applications.FINDSET
- Source: Table339.txt:443
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OriginalEntry.GET(EntryNo)) = True -> IF (OriginalEntry."Entry Type" = OriginalEntry."Entry Type"::Transfer) = True
    - Unresolved incoming values: Applications.FINDSET
  - Incoming path 2: IF (NOT OriginalEntry.GET(EntryNo)) = False -> IF (OriginalEntry."Entry Type" = OriginalEntry."Entry Type"::Transfer) = True
    - Unresolved incoming values: Applications.FINDSET
  - Incoming path 3: IF (NOT OriginalEntry.GET(EntryNo)) = True -> IF (OriginalEntry."Entry Type" = OriginalEntry."Entry Type"::Transfer) = False
    - Unresolved incoming values: Applications.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.InitOutstanding

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Table39.txt:2727
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.InitQtyToReceive

IF condition: (PurchSetup."Default Qty. to Receive" = PurchSetup."Default Qty. to Receive"::Remainder) OR          ("Document Type" = "Document Type"::Invoice)
- Source: Table39.txt:2802
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Default Qty. to Receive [Field 36, Option]
- Option member: Default Qty. to Receive::Remainder - resolved; allowed values: Remainder, Blank
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetup."Default Qty. to Receive"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Receive" <> 0
- Source: Table39.txt:2808
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchSetup."Default Qty. to Receive" = PurchSetup."Default Qty. to Receive"::Remainder) OR        …) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.InitQtyToShip

IF condition: (PurchSetup."Default Qty. to Receive" = PurchSetup."Default Qty. to Receive"::Remainder) OR          ("Document Type" = "Document Type"::"Credit Memo")
- Source: Table39.txt:2817
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Default Qty. to Receive [Field 36, Option]
- Option member: Default Qty. to Receive::Remainder - resolved; allowed values: Remainder, Blank
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetup."Default Qty. to Receive"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Return Qty. to Ship" <> 0
- Source: Table39.txt:2823
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchSetup."Default Qty. to Receive" = PurchSetup."Default Qty. to Receive"::Remainder) OR        …) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.SetDefaultQuantity

IF condition: PurchSetup."Default Qty. to Receive" = PurchSetup."Default Qty. to Receive"::Blank
- Source: Table39.txt:4654
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Default Qty. to Receive [Field 36, Option]
- Option member: Default Qty. to Receive::Blank - resolved; allowed values: Remainder, Blank
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetup."Default Qty. to Receive"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document Type" = "Document Type"::Order) OR ("Document Type" = "Document Type"::Quote)
- Source: Table39.txt:4655
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchSetup."Default Qty. to Receive" = PurchSetup."Default Qty. to Receive"::Blank) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::"Return Order"
- Source: Table39.txt:4661
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchSetup."Default Qty. to Receive" = PurchSetup."Default Qty. to Receive"::Blank) = True -> IF (("Document Type" = "Document Type"::Order) OR ("Document Type" = "Document Type"::Quote)) = True
  - Incoming path 2: IF (PurchSetup."Default Qty. to Receive" = PurchSetup."Default Qty. to Receive"::Blank) = True -> IF (("Document Type" = "Document Type"::Order) OR ("Document Type" = "Document Type"::Quote)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 296 — Reminder Line | DELETE | 1 | 0 |
| Table 303 — Finance Charge Memo Line | DELETE | 1 | 0 |
| Table 337 — Reservation Entry | DELETE | 5 | 0 |
| Table 37 — Sales Line | DELETE | 1 | 0 |
| Table 39 — Purchase Line | DELETE | 1 | 0 |
| Table 5902 — Service Line | DELETE | 1 | 0 |
| Table 6520 — Item Tracing Buffer | DELETE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETE | 2 | 0 |
| Table 99000849 — Action Message Entry | DELETE | 3 | 0 |
| Table 224 — Order Address | DELETEALL | 1 | 0 |
| Table 280 — Extended Text Line | DELETEALL | 1 | 0 |
| Table 288 — Vendor Bank Account | DELETEALL | 1 | 0 |
| Table 290 — VAT Amount Line | DELETEALL | 3 | 0 |
| Table 32 — Item Ledger Entry | DELETEALL | 2 | 0 |
| Table 330 — Currency Exchange Rate | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 1 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 8 | 0 |
| Table 338 — Entry Summary | DELETEALL | 1 | 0 |
| Table 37 — Sales Line | DELETEALL | 5 | 0 |
| Table 39 — Purchase Line | DELETEALL | 6 | 0 |
| Table 43 — Purch. Comment Line | DELETEALL | 3 | 0 |
| Table 460 — Purchase Prepayment % | DELETEALL | 1 | 0 |
| Table 50004 — Proforma Inv. Line | DELETEALL | 1 | 1 |
| Table 5717 — Item Cross Reference | DELETEALL | 1 | 0 |
| Table 5741 — Transfer Line | DELETEALL | 1 | 1 |
| Table 5742 — Transfer Route | DELETEALL | 2 | 0 |
| Table 5765 — Warehouse Request | DELETEALL | 1 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | DELETEALL | 2 | 0 |
| Table 6506 — Item Tracking Comment | DELETEALL | 1 | 0 |
| Table 6507 — Item Entry Relation | DELETEALL | 1 | 0 |
| Table 6508 — Value Entry Relation | DELETEALL | 1 | 0 |
| Table 6520 — Item Tracing Buffer | DELETEALL | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETEALL | 1 | 0 |
| Table 7012 — Purchase Price | DELETEALL | 1 | 0 |
| Table 7014 — Purchase Line Discount | DELETEALL | 1 | 0 |
| Table 7300 — Zone | DELETEALL | 1 | 0 |
| Table 7301 — Warehouse Employee | DELETEALL | 1 | 0 |
| Table 7302 — Bin Content | DELETEALL | 1 | 0 |
| Table 7354 — Bin | DELETEALL | 1 | 0 |
| Table 871 — Social Listening Search Topic | DELETEALL | 1 | 0 |
| Table 97 — Comment Line | DELETEALL | 1 | 0 |
| Table 99 — Item Vendor | DELETEALL | 1 | 0 |
| Table 99000849 — Action Message Entry | DELETEALL | 4 | 0 |
| Table 1022 — Job Planning Line Invoice | INSERT | 1 | 0 |
| Table 280 — Extended Text Line | INSERT | 1 | 0 |
| Table 290 — VAT Amount Line | INSERT | 1 | 0 |
| Table 296 — Reminder Line | INSERT | 1 | 0 |
| Table 303 — Finance Charge Memo Line | INSERT | 1 | 0 |
| Table 32 — Item Ledger Entry | INSERT | 2 | 0 |
| Table 336 — Tracking Specification | INSERT | 1 | 0 |
| Table 337 — Reservation Entry | INSERT | 13 | 0 |
| Table 338 — Entry Summary | INSERT | 2 | 0 |
| Table 343 — Item Application Entry History | INSERT | 1 | 0 |
| Table 37 — Sales Line | INSERT | 9 | 0 |
| Table 38 — Purchase Header | INSERT | 3 | 0 |
| Table 39 — Purchase Line | INSERT | 9 | 0 |
| Table 50004 — Proforma Inv. Line | INSERT | 1 | 1 |
| Table 5741 — Transfer Line | INSERT | 1 | 1 |
| Table 5765 — Warehouse Request | INSERT | 1 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | INSERT | 1 | 0 |
| Table 5902 — Service Line | INSERT | 1 | 0 |
| Table 5964 — Service Contract Line | INSERT | 1 | 0 |
| Table 6504 — Serial No. Information | INSERT | 1 | 0 |
| Table 6505 — Lot No. Information | INSERT | 1 | 0 |
| Table 6506 — Item Tracking Comment | INSERT | 1 | 0 |
| Table 6520 — Item Tracing Buffer | INSERT | 3 | 0 |
| Table 6550 — Whse. Item Tracking Line | INSERT | 5 | 0 |
| Table 901 — Assembly Line | INSERT | 1 | 0 |
| Table 99000849 — Action Message Entry | INSERT | 2 | 0 |
| Table 1003 — Job Planning Line | MODIFY | 1 | 0 |
| Table 290 — VAT Amount Line | MODIFY | 4 | 0 |
| Table 337 — Reservation Entry | MODIFY | 20 | 0 |
| Table 338 — Entry Summary | MODIFY | 1 | 0 |
| Table 339 — Item Application Entry | MODIFY | 1 | 0 |
| Table 37 — Sales Line | MODIFY | 10 | 1 |
| Table 38 — Purchase Header | MODIFY | 1 | 0 |
| Table 39 — Purchase Line | MODIFY | 2 | 0 |
| Table 413 — IC Partner | MODIFY | 2 | 0 |
| Table 50003 — Proforma Inv. Header | MODIFY | 2 | 1 |
| Table 5740 — Transfer Header | MODIFY | 3 | 1 |
| Table 5741 — Transfer Line | MODIFY | 1 | 1 |
| Table 5765 — Warehouse Request | MODIFY | 2 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | MODIFY | 4 | 0 |
| Table 6504 — Serial No. Information | MODIFY | 1 | 0 |
| Table 6505 — Lot No. Information | MODIFY | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | MODIFY | 3 | 0 |
| Table 7012 — Purchase Price | MODIFY | 1 | 0 |
| Table 901 — Assembly Line | MODIFY | 1 | 0 |
| Table 99000754 — Work Center | MODIFY | 1 | 0 |
| Table 99000849 — Action Message Entry | MODIFY | 2 | 0 |
| Table 337 — Reservation Entry | MODIFYALL | 1 | 1 |
| Table 339 — Item Application Entry | MODIFYALL | 1 | 0 |
| Table 5940 — Service Item | MODIFYALL | 1 | 0 |
| Table 1003 — Job Planning Line | READ | 38 | 0 |
| Table 1020 — Job Usage Link | READ | 5 | 0 |
| Table 110 — Sales Shipment Header | READ | 3 | 0 |
| Table 111 — Sales Shipment Line | READ | 19 | 0 |
| Table 112 — Sales Invoice Header | READ | 4 | 0 |
| Table 113 — Sales Invoice Line | READ | 13 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 4 | 0 |
| Table 115 — Sales Cr.Memo Line | READ | 9 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 7 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 13 | 0 |
| Table 122 — Purch. Inv. Header | READ | 9 | 0 |
| Table 123 — Purch. Inv. Line | READ | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 9 | 0 |
| Table 125 — Purch. Cr. Memo Line | READ | 3 | 0 |
| Table 14 — Location | READ | 13 | 0 |
| Table 15 — G/L Account | READ | 15 | 1 |
| Table 156 — Resource | READ | 2 | 0 |
| Table 167 — Job | READ | 3 | 0 |
| Table 169 — Job Ledger Entry | READ | 1 | 0 |
| Table 18 — Customer | READ | 7 | 1 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 19 | 0 |
| Table 210 — Job Journal Line | READ | 1 | 0 |
| Table 224 — Order Address | READ | 1 | 0 |
| Table 23 — Vendor | READ | 7 | 1 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 246 — Requisition Line | READ | 27 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 28 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 32 | 1 |
| Table 279 — Extended Text Header | READ | 52 | 0 |
| Table 280 — Extended Text Line | READ | 6 | 0 |
| Table 288 — Vendor Bank Account | READ | 4 | 0 |
| Table 290 — VAT Amount Line | READ | 3 | 0 |
| Table 295 — Reminder Header | READ | 1 | 0 |
| Table 296 — Reminder Line | READ | 6 | 0 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 302 — Finance Charge Memo Header | READ | 1 | 0 |
| Table 303 — Finance Charge Memo Line | READ | 6 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 3 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 8 | 0 |
| Table 313 — Inventory Setup | READ | 2 | 0 |
| Table 32 — Item Ledger Entry | READ | 250 | 1 |
| Table 325 — VAT Posting Setup | READ | 8 | 1 |
| Table 330 — Currency Exchange Rate | READ | 1 | 0 |
| Table 336 — Tracking Specification | READ | 35 | 0 |
| Table 337 — Reservation Entry | READ | 349 | 1 |
| Table 338 — Entry Summary | READ | 1 | 0 |
| Table 339 — Item Application Entry | READ | 62 | 0 |
| Table 343 — Item Application Entry History | READ | 2 | 0 |
| Table 36 — Sales Header | READ | 8 | 1 |
| Table 37 — Sales Line | READ | 98 | 1 |
| Table 38 — Purchase Header | READ | 25 | 0 |
| Table 39 — Purchase Line | READ | 156 | 1 |
| Table 4 — Currency | READ | 9 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 3 | 0 |
| Table 43 — Purch. Comment Line | READ | 21 | 0 |
| Table 454 — Approval Entry | READ | 7 | 0 |
| Table 460 — Purchase Prepayment % | READ | 2 | 0 |
| Table 50 — Accounting Period | READ | 2 | 0 |
| Table 50004 — Proforma Inv. Line | READ | 6 | 1 |
| Table 5050 — Contact | READ | 6 | 0 |
| Table 5054 — Contact Business Relation | READ | 13 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5405 — Production Order | READ | 5 | 0 |
| Table 5406 — Prod. Order Line | READ | 23 | 0 |
| Table 5407 — Prod. Order Component | READ | 22 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 2 | 0 |
| Table 5600 — Fixed Asset | READ | 2 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5714 — Responsibility Center | READ | 4 | 1 |
| Table 5717 — Item Cross Reference | READ | 15 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5740 — Transfer Header | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 36 | 1 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 2 | 1 |
| Table 5747 — Transfer Receipt Line | READ | 8 | 1 |
| Table 5765 — Warehouse Request | READ | 15 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 16 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 26 | 0 |
| Table 5769 — Warehouse Setup | READ | 6 | 0 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 38 | 0 |
| Table 5804 — Avg. Cost Adjmt. Entry Point | READ | 3 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 89 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 6 | 0 |
| Table 5900 — Service Header | READ | 3 | 0 |
| Table 5902 — Service Line | READ | 35 | 0 |
| Table 5905 — Service Cost | READ | 2 | 0 |
| Table 5940 — Service Item | READ | 2 | 0 |
| Table 5964 — Service Contract Line | READ | 12 | 0 |
| Table 5990 — Service Shipment Header | READ | 1 | 0 |
| Table 5991 — Service Shipment Line | READ | 9 | 0 |
| Table 5992 — Service Invoice Header | READ | 1 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 5994 — Service Cr.Memo Header | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 6 | 1 |
| Table 6504 — Serial No. Information | READ | 2 | 0 |
| Table 6505 — Lot No. Information | READ | 2 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 65 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6520 — Item Tracing Buffer | READ | 17 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 6650 — Return Shipment Header | READ | 7 | 0 |
| Table 6651 — Return Shipment Line | READ | 6 | 0 |
| Table 6660 — Return Receipt Header | READ | 3 | 0 |
| Table 6661 — Return Receipt Line | READ | 9 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 7012 — Purchase Price | READ | 6 | 0 |
| Table 7014 — Purchase Line Discount | READ | 2 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 1 | 0 |
| Table 7302 — Bin Content | READ | 1 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 3 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 6 | 0 |
| Table 7312 — Warehouse Entry | READ | 25 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 12 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 3 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 12 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 10 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7354 — Bin | READ | 1 | 0 |
| Table 800 — Online Map Setup | READ | 2 | 0 |
| Table 83 — Item Journal Line | READ | 11 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 9 — Country/Region | READ | 2 | 1 |
| Table 900 — Assembly Header | READ | 23 | 0 |
| Table 901 — Assembly Line | READ | 30 | 0 |
| Table 91 — User Setup | READ | 11 | 1 |
| Table 910 — Posted Assembly Header | READ | 1 | 0 |
| Table 911 — Posted Assembly Line | READ | 6 | 0 |
| Table 92 — Customer Posting Group | READ | 2 | 1 |
| Table 93 — Vendor Posting Group | READ | 2 | 0 |
| Table 97 — Comment Line | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 4 | 0 |
| Table 99 — Item Vendor | READ | 3 | 0 |
| Table 99000754 — Work Center | READ | 4 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 1 | 0 |
| Table 99000829 — Planning Component | READ | 16 | 0 |
| Table 99000849 — Action Message Entry | READ | 20 | 0 |
| Table 1003 — Job Planning Line | REF | 12 | 0 |
| Table 110 — Sales Shipment Header | REF | 2 | 0 |
| Table 111 — Sales Shipment Line | REF | 4 | 0 |
| Table 112 — Sales Invoice Header | REF | 2 | 0 |
| Table 113 — Sales Invoice Line | REF | 3 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 1 | 0 |
| Table 115 — Sales Cr.Memo Line | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 122 — Purch. Inv. Header | REF | 1 | 0 |
| Table 123 — Purch. Inv. Line | REF | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 4 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 2 | 0 |
| Table 14 — Location | REF | 7 | 0 |
| Table 167 — Job | REF | 5 | 0 |
| Table 18 — Customer | REF | 1 | 0 |
| Table 210 — Job Journal Line | REF | 7 | 0 |
| Table 23 — Vendor | REF | 8 | 0 |
| Table 246 — Requisition Line | REF | 20 | 0 |
| Table 32 — Item Ledger Entry | REF | 26 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 30 | 0 |
| Table 38 — Purchase Header | REF | 2 | 0 |
| Table 39 — Purchase Line | REF | 33 | 0 |
| Table 5071 — Campaign | REF | 2 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5405 — Production Order | REF | 2 | 0 |
| Table 5406 — Prod. Order Line | REF | 30 | 0 |
| Table 5407 — Prod. Order Component | REF | 37 | 0 |
| Table 5714 — Responsibility Center | REF | 7 | 0 |
| Table 5741 — Transfer Line | REF | 23 | 0 |
| Table 5744 — Transfer Shipment Header | REF | 1 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 19 | 0 |
| Table 5990 — Service Shipment Header | REF | 2 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 2 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 5994 — Service Cr.Memo Header | REF | 1 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6651 — Return Shipment Line | REF | 2 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 7 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 6 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 15 | 0 |
| Table 900 — Assembly Header | REF | 19 | 0 |
| Table 901 — Assembly Line | REF | 22 | 0 |
| Table 910 — Posted Assembly Header | REF | 2 | 0 |
| Table 911 — Posted Assembly Line | REF | 3 | 0 |
| Table 99000754 — Work Center | REF | 5 | 0 |
| Table 99000829 — Planning Component | REF | 16 | 0 |
| Table 10 — Shipment Method | RELATION | 2 | 0 |
| Table 1001 — Job Task | RELATION | 3 | 0 |
| Table 122 — Purch. Inv. Header | RELATION | 1 | 0 |
| Table 123 — Purch. Inv. Line | RELATION | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | RELATION | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 26 | 0 |
| Table 15 — G/L Account | RELATION | 14 | 0 |
| Table 167 — Job | RELATION | 9 | 0 |
| Table 18 — Customer | RELATION | 2 | 1 |
| Table 2000000120 — User | RELATION | 4 | 0 |
| Table 204 — Unit of Measure | RELATION | 3 | 0 |
| Table 225 — Post Code | RELATION | 8 | 0 |
| Table 23 — Vendor | RELATION | 10 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 4 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 3 | 0 |
| Table 258 — Transaction Type | RELATION | 3 | 0 |
| Table 259 — Transport Method | RELATION | 3 | 0 |
| Table 27 — Item | RELATION | 42 | 0 |
| Table 270 — Bank Account | RELATION | 1 | 1 |
| Table 282 — Entry/Exit Point | RELATION | 3 | 0 |
| Table 284 — Area | RELATION | 3 | 0 |
| Table 285 — Transaction Specification | RELATION | 3 | 0 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 288 — Vendor Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 1 | 0 |
| Table 318 — Tax Area | RELATION | 5 | 0 |
| Table 32 — Item Ledger Entry | RELATION | 5 | 0 |
| Table 321 — Tax Group | RELATION | 4 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 4 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 3 | 0 |
| Table 337 — Reservation Entry | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 15 | 0 |
| Table 349 — Dimension Value | RELATION | 15 | 0 |
| Table 36 — Sales Header | RELATION | 2 | 0 |
| Table 37 — Sales Line | RELATION | 2 | 0 |
| Table 38 — Purchase Header | RELATION | 4 | 0 |
| Table 39 — Purchase Line | RELATION | 4 | 0 |
| Table 4 — Currency | RELATION | 5 | 0 |
| Table 413 — IC Partner | RELATION | 4 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 3 | 0 |
| Table 5 — Finance Charge Terms | RELATION | 1 | 0 |
| Table 5050 — Contact | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 4 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 6 | 0 |
| Table 5405 — Production Order | RELATION | 2 | 0 |
| Table 5406 — Prod. Order Line | RELATION | 2 | 0 |
| Table 5409 — Prod. Order Routing Line | RELATION | 2 | 0 |
| Table 5600 — Fixed Asset | RELATION | 6 | 0 |
| Table 5606 — FA Posting Group | RELATION | 3 | 0 |
| Table 5611 — Depreciation Book | RELATION | 6 | 0 |
| Table 5626 — Maintenance | RELATION | 3 | 0 |
| Table 5628 — Insurance | RELATION | 3 | 0 |
| Table 5714 — Responsibility Center | RELATION | 4 | 0 |
| Table 5721 — Purchasing | RELATION | 3 | 0 |
| Table 5722 — Item Category | RELATION | 3 | 0 |
| Table 5723 — Product Group | RELATION | 3 | 0 |
| Table 5800 — Item Charge | RELATION | 3 | 0 |
| Table 6635 — Return Reason | RELATION | 4 | 0 |
| Table 7 — Standard Text | RELATION | 1 | 0 |
| Table 7302 — Bin Content | RELATION | 2 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 14 | 0 |
| Table 7600 — Base Calendar | RELATION | 2 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 93 — Vendor Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 3 | 0 |
| Table 99000754 — Work Center | RELATION | 2 | 0 |
| Table 99000763 — Routing Header | RELATION | 2 | 0 |
| Table 38 — Purchase Header | SOURCE | 1 | 0 |
| Table 337 — Reservation Entry | VALIDATE | 28 | 0 |
| Table 37 — Sales Line | VALIDATE | 36 | 0 |
| Table 38 — Purchase Header | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 35 | 0 |
| Table 50004 — Proforma Inv. Line | VALIDATE | 28 | 1 |
| Table 5740 — Transfer Header | VALIDATE | 28 | 1 |
| Table 5741 — Transfer Line | VALIDATE | 2 | 1 |
| Table 6550 — Whse. Item Tracking Line | VALIDATE | 5 | 0 |
| Table 901 — Assembly Line | VALIDATE | 10 | 0 |
| Table 99000754 — Work Center | VALIDATE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 12 | 0 |
| Table 1020 — Job Usage Link | VAR | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 6 | 0 |
| Table 111 — Sales Shipment Line | VAR | 10 | 0 |
| Table 112 — Sales Invoice Header | VAR | 6 | 0 |
| Table 113 — Sales Invoice Line | VAR | 5 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 6 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 6 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 10 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 9 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 9 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 2 | 0 |
| Table 14 — Location | VAR | 14 | 0 |
| Table 15 — G/L Account | VAR | 9 | 0 |
| Table 156 — Resource | VAR | 1 | 0 |
| Table 167 — Job | VAR | 3 | 0 |
| Table 169 — Job Ledger Entry | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 5 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 4 | 0 |
| Table 210 — Job Journal Line | VAR | 5 | 0 |
| Table 224 — Order Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 10 | 1 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 13 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 4 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 2 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 30 | 0 |
| Table 279 — Extended Text Header | VAR | 7 | 0 |
| Table 280 — Extended Text Line | VAR | 1 | 0 |
| Table 288 — Vendor Bank Account | VAR | 2 | 0 |
| Table 290 — VAT Amount Line | VAR | 5 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 296 — Reminder Line | VAR | 5 | 0 |
| Table 3 — Payment Terms | VAR | 3 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 302 — Finance Charge Memo Header | VAR | 1 | 0 |
| Table 303 — Finance Charge Memo Line | VAR | 5 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 4 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 5 | 0 |
| Table 313 — Inventory Setup | VAR | 3 | 0 |
| Table 32 — Item Ledger Entry | VAR | 103 | 0 |
| Table 325 — VAT Posting Setup | VAR | 5 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 5 | 0 |
| Table 336 — Tracking Specification | VAR | 25 | 0 |
| Table 337 — Reservation Entry | VAR | 152 | 0 |
| Table 338 — Entry Summary | VAR | 12 | 0 |
| Table 339 — Item Application Entry | VAR | 17 | 0 |
| Table 343 — Item Application Entry History | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 59 | 1 |
| Table 37 — Sales Line | VAR | 94 | 0 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 68 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 82 | 0 |
| Table 4 — Currency | VAR | 10 | 0 |
| Table 410 — IC G/L Account | VAR | 1 | 0 |
| Table 413 — IC Partner | VAR | 2 | 0 |
| Table 43 — Purch. Comment Line | VAR | 6 | 0 |
| Table 454 — Approval Entry | VAR | 1 | 0 |
| Table 460 — Purchase Prepayment % | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 2 | 1 |
| Table 50 — Accounting Period | VAR | 1 | 0 |
| Table 50003 — Proforma Inv. Header | VAR | 7 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 4 | 1 |
| Table 5050 — Contact | VAR | 3 | 0 |
| Table 5054 — Contact Business Relation | VAR | 3 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 4 | 0 |
| Table 5406 — Prod. Order Line | VAR | 9 | 0 |
| Table 5407 — Prod. Order Component | VAR | 9 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 2 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 2 | 0 |
| Table 5714 — Responsibility Center | VAR | 2 | 1 |
| Table 5717 — Item Cross Reference | VAR | 5 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 7 | 1 |
| Table 5741 — Transfer Line | VAR | 11 | 1 |
| Table 5742 — Transfer Route | VAR | 1 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 2 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 4 | 1 |
| Table 5747 — Transfer Receipt Line | VAR | 2 | 1 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 6 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 9 | 0 |
| Table 5769 — Warehouse Setup | VAR | 2 | 0 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 12 | 0 |
| Table 5804 — Avg. Cost Adjmt. Entry Point | VAR | 1 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 19 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 2 | 0 |
| Table 5902 — Service Line | VAR | 17 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 2 | 0 |
| Table 5964 — Service Contract Line | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 3 | 0 |
| Table 5990 — Service Shipment Header | VAR | 2 | 0 |
| Table 5991 — Service Shipment Line | VAR | 2 | 0 |
| Table 5992 — Service Invoice Header | VAR | 2 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 2 | 0 |
| Table 6502 — Item Tracking Code | VAR | 7 | 0 |
| Table 6504 — Serial No. Information | VAR | 3 | 0 |
| Table 6505 — Lot No. Information | VAR | 3 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 7 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6520 — Item Tracing Buffer | VAR | 34 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 6 | 0 |
| Table 6651 — Return Shipment Line | VAR | 7 | 0 |
| Table 6660 — Return Receipt Header | VAR | 6 | 0 |
| Table 6661 — Return Receipt Line | VAR | 6 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 7012 — Purchase Price | VAR | 2 | 0 |
| Table 7014 — Purchase Line Discount | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 1 | 0 |
| Table 7302 — Bin Content | VAR | 1 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 3 | 0 |
| Table 7312 — Warehouse Entry | VAR | 8 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 4 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 5 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 4 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 4 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 9 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 2 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 800 — Online Map Setup | VAR | 2 | 0 |
| Table 83 — Item Journal Line | VAR | 10 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 9 — Country/Region | VAR | 2 | 1 |
| Table 900 — Assembly Header | VAR | 24 | 0 |
| Table 901 — Assembly Line | VAR | 15 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 4 | 0 |
| Table 91 — User Setup | VAR | 7 | 0 |
| Table 910 — Posted Assembly Header | VAR | 8 | 0 |
| Table 911 — Posted Assembly Line | VAR | 2 | 0 |
| Table 92 — Customer Posting Group | VAR | 2 | 0 |
| Table 93 — Vendor Posting Group | VAR | 2 | 0 |
| Table 97 — Comment Line | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 5 | 0 |
| Table 99 — Item Vendor | VAR | 3 | 0 |
| Table 99000754 — Work Center | VAR | 2 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 1 | 0 |
| Table 99000799 — Order Tracking Entry | VAR | 4 | 0 |
| Table 99000829 — Planning Component | VAR | 9 | 0 |
| Table 99000849 — Action Message Entry | VAR | 4 | 0 |
| Table 1003 — Job Planning Line | WRITE | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | WRITE | 1 | 0 |
| Table 224 — Order Address | WRITE | 1 | 0 |
| Table 280 — Extended Text Line | WRITE | 2 | 0 |
| Table 288 — Vendor Bank Account | WRITE | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 8 | 0 |
| Table 296 — Reminder Line | WRITE | 2 | 0 |
| Table 303 — Finance Charge Memo Line | WRITE | 2 | 0 |
| Table 32 — Item Ledger Entry | WRITE | 4 | 0 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 2 | 0 |
| Table 337 — Reservation Entry | WRITE | 47 | 1 |
| Table 338 — Entry Summary | WRITE | 4 | 0 |
| Table 339 — Item Application Entry | WRITE | 2 | 0 |
| Table 343 — Item Application Entry History | WRITE | 1 | 0 |
| Table 37 — Sales Line | WRITE | 25 | 1 |
| Table 38 — Purchase Header | WRITE | 4 | 0 |
| Table 39 — Purchase Line | WRITE | 18 | 0 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 3 | 0 |
| Table 460 — Purchase Prepayment % | WRITE | 1 | 0 |
| Table 50003 — Proforma Inv. Header | WRITE | 2 | 1 |
| Table 50004 — Proforma Inv. Line | WRITE | 2 | 1 |
| Table 5717 — Item Cross Reference | WRITE | 1 | 0 |
| Table 5740 — Transfer Header | WRITE | 3 | 1 |
| Table 5741 — Transfer Line | WRITE | 3 | 1 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 5765 — Warehouse Request | WRITE | 4 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | WRITE | 7 | 0 |
| Table 5902 — Service Line | WRITE | 2 | 0 |
| Table 5940 — Service Item | WRITE | 1 | 0 |
| Table 5964 — Service Contract Line | WRITE | 1 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6520 — Item Tracing Buffer | WRITE | 8 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 7012 — Purchase Price | WRITE | 2 | 0 |
| Table 7014 — Purchase Line Discount | WRITE | 1 | 0 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 1 | 0 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 1 | 0 |
| Table 901 — Assembly Line | WRITE | 2 | 0 |
| Table 97 — Comment Line | WRITE | 1 | 0 |
| Table 99 — Item Vendor | WRITE | 1 | 0 |
| Table 99000754 — Work Center | WRITE | 1 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 11 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 415.Reopen | CHANGED | Codeunit 5772.Reopen | STANDARD_UNCHANGED |
| Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn | MODIFIED_STANDARD | Codeunit 99000845.DeleteReservEntries | STANDARD_UNCHANGED |
| Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn | MODIFIED_STANDARD | Codeunit 99000845.SetPurchLine | STANDARD_UNCHANGED |
| Codeunit 6500.ExistingExpirationDate | MODIFIED_STANDARD | Codeunit 6520.SpecificTracking | STANDARD_UNCHANGED |
| Codeunit 6620.CopyFromPurchDocAssgntToLine | MODIFIED_STANDARD | Codeunit 5805.InsertItemChargeAssgnt | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchCrMemoLinesToDoc | MODIFIED_STANDARD | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchCrMemoLinesToDoc | MODIFIED_STANDARD | Codeunit 6620.CopyPurchLine | CHANGED |
| Codeunit 6620.CopyPurchDoc | MODIFIED_STANDARD | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchDoc | MODIFIED_STANDARD | Codeunit 415.Reopen | CHANGED |
| Codeunit 6620.CopyPurchDoc | MODIFIED_STANDARD | Codeunit 6620.CopyPurchLine | CHANGED |
| Codeunit 6620.CopyPurchInvExtTextToDoc | MODIFIED_STANDARD | Codeunit 378.InsertPurchExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchInvExtTextToDoc | MODIFIED_STANDARD | Codeunit 378.PurchCheckIfAnyExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchInvLinesToDoc | MODIFIED_STANDARD | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchInvLinesToDoc | MODIFIED_STANDARD | Codeunit 6620.CopyPurchLine | CHANGED |
| Codeunit 6620.CopyPurchLine | CHANGED | Codeunit 378.InsertPurchExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchLine | CHANGED | Codeunit 378.PurchCheckIfAnyExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchLine | CHANGED | Codeunit 379.TransferExtendedText | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchLine | CHANGED | Codeunit 6620.CheckRounding | MODIFIED_STANDARD |
| Codeunit 6620.CopyPurchLine | CHANGED | Codeunit 6620.UpdatePurchLine | MODIFIED_STANDARD |
| Codeunit 6620.CopyPurchLine | CHANGED | Table 39.CheckLocationOnWMS | MODIFIED_STANDARD |
| Codeunit 6620.CopyPurchRcptExtTextToDoc | MODIFIED_STANDARD | Codeunit 378.InsertPurchExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchRcptExtTextToDoc | MODIFIED_STANDARD | Codeunit 378.PurchCheckIfAnyExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchRcptLinesToDoc | MODIFIED_STANDARD | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchRcptLinesToDoc | MODIFIED_STANDARD | Codeunit 6620.CopyPurchLine | CHANGED |
| Codeunit 6620.CopyPurchReturnShptExtTxtToDoc | MODIFIED_STANDARD | Codeunit 378.InsertPurchExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchReturnShptExtTxtToDoc | MODIFIED_STANDARD | Codeunit 378.PurchCheckIfAnyExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchReturnShptLinesToDoc | MODIFIED_STANDARD | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchReturnShptLinesToDoc | MODIFIED_STANDARD | Codeunit 6620.CopyPurchLine | CHANGED |
| Codeunit 6620.InitCurrency | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Codeunit 6620.SplitPstdPurchLinesPerILE | MODIFIED_STANDARD | Table 339.AppliedOutbndEntryExists | STANDARD_UNCHANGED |
| Codeunit 6620.SplitPstdPurchLinesPerILE | MODIFIED_STANDARD | Table 339.Fixed | STANDARD_UNCHANGED |
| Codeunit 6620.SplitPstdPurchLinesPerILE | MODIFIED_STANDARD | Table 339.Returned | STANDARD_UNCHANGED |
| Codeunit 6620.SplitPurchDocLinesPerItemTrkg | MODIFIED_STANDARD | Table 339.Returned | STANDARD_UNCHANGED |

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

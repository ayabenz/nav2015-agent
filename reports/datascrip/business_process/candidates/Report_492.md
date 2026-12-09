# NAV Business Process: Report 492

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 492`
- Maximum call depth: `2`
- Procedures discovered: `25`
- CALL edges: `35`
- Procedures with condition analysis: `25`
- Table metadata loaded: `100`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 25 |
| Call edges | 35 |
| Tables referenced | 99 |
| Unresolved call targets | 0 |
| Table usage READ | 494 |
| Table usage REF | 17 |
| Table usage RELATION | 39 |
| Table usage SOURCE | 1 |
| Table usage VAR | 477 |
| Table usage WRITE | 68 |
| Source effect commit | 1 |
| Source effect error | 4 |
| Source effect exit | 11 |
| Source effect message | 7 |
| Source effect object_run | 1 |
| Source effect record_calculation | 1 |
| Source effect record_filter | 65 |
| Source effect record_lookup | 19 |
| Source effect record_validation | 41 |
| Source effect record_write | 9 |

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
| Table 39 | READ | 3 |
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
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, NextLineNo, LinesNotCopied
  - Incoming path 2: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 3180)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, NextLineNo, LinesNotCopied
  - Incoming path 3: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 3180)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, NextLineNo, LinesNotCopied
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
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, NextLineNo, LinesNotCopied
  - Incoming path 2: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 2993)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, NextLineNo, LinesNotCopied
  - Incoming path 3: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 2993)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, NextLineNo, LinesNotCopied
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 3 | 0 |
| Table 110 — Sales Shipment Header | READ | 2 | 0 |
| Table 111 — Sales Shipment Line | READ | 8 | 0 |
| Table 112 — Sales Invoice Header | READ | 3 | 0 |
| Table 113 — Sales Invoice Line | READ | 9 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 3 | 0 |
| Table 115 — Sales Cr.Memo Line | READ | 9 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 6 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 2 | 0 |
| Table 122 — Purch. Inv. Header | READ | 6 | 0 |
| Table 123 — Purch. Inv. Line | READ | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 6 | 0 |
| Table 125 — Purch. Cr. Memo Line | READ | 3 | 0 |
| Table 15 — G/L Account | READ | 3 | 1 |
| Table 18 — Customer | READ | 6 | 1 |
| Table 21 — Cust. Ledger Entry | READ | 16 | 0 |
| Table 224 — Order Address | READ | 1 | 0 |
| Table 23 — Vendor | READ | 5 | 1 |
| Table 25 — Vendor Ledger Entry | READ | 25 | 0 |
| Table 27 — Item | READ | 5 | 1 |
| Table 288 — Vendor Bank Account | READ | 4 | 0 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 7 | 0 |
| Table 313 — Inventory Setup | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 27 | 1 |
| Table 325 — VAT Posting Setup | READ | 5 | 1 |
| Table 337 — Reservation Entry | READ | 31 | 0 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 36 — Sales Header | READ | 4 | 1 |
| Table 37 — Sales Line | READ | 51 | 1 |
| Table 38 — Purchase Header | READ | 14 | 0 |
| Table 39 — Purchase Line | READ | 61 | 1 |
| Table 4 — Currency | READ | 2 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
| Table 454 — Approval Entry | READ | 7 | 0 |
| Table 460 — Purchase Prepayment % | READ | 2 | 0 |
| Table 50 — Accounting Period | READ | 2 | 0 |
| Table 50004 — Proforma Inv. Line | READ | 6 | 1 |
| Table 5050 — Contact | READ | 6 | 0 |
| Table 5054 — Contact Business Relation | READ | 13 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 0 |
| Table 5714 — Responsibility Center | READ | 4 | 1 |
| Table 5717 — Item Cross Reference | READ | 3 | 0 |
| Table 5741 — Transfer Line | READ | 7 | 1 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 1 |
| Table 5747 — Transfer Receipt Line | READ | 7 | 1 |
| Table 5802 — Value Entry | READ | 8 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 6 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 6 | 0 |
| Table 5940 — Service Item | READ | 2 | 0 |
| Table 5964 — Service Contract Line | READ | 12 | 0 |
| Table 6650 — Return Shipment Header | READ | 6 | 0 |
| Table 6651 — Return Shipment Line | READ | 2 | 0 |
| Table 6660 — Return Receipt Header | READ | 2 | 0 |
| Table 6661 — Return Receipt Line | READ | 7 | 0 |
| Table 7012 — Purchase Price | READ | 6 | 0 |
| Table 7014 — Purchase Line Discount | READ | 2 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 9 — Country/Region | READ | 2 | 1 |
| Table 900 — Assembly Header | READ | 1 | 0 |
| Table 901 — Assembly Line | READ | 8 | 0 |
| Table 91 — User Setup | READ | 11 | 1 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 92 — Customer Posting Group | READ | 2 | 1 |
| Table 93 — Vendor Posting Group | READ | 1 | 0 |
| Table 97 — Comment Line | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 2 | 0 |
| Table 99 — Item Vendor | READ | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 2 | 0 |
| Table 18 — Customer | REF | 1 | 0 |
| Table 23 — Vendor | REF | 7 | 0 |
| Table 37 — Sales Line | REF | 1 | 0 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 5071 — Campaign | REF | 2 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 2 | 0 |
| Table 10 — Shipment Method | RELATION | 2 | 0 |
| Table 14 — Location | RELATION | 1 | 0 |
| Table 18 — Customer | RELATION | 1 | 1 |
| Table 225 — Post Code | RELATION | 4 | 0 |
| Table 23 — Vendor | RELATION | 3 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 270 — Bank Account | RELATION | 1 | 1 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 288 — Vendor Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 1 | 0 |
| Table 318 — Tax Area | RELATION | 1 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 4 | 0 |
| Table 349 — Dimension Value | RELATION | 4 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 5 — Finance Charge Terms | RELATION | 1 | 0 |
| Table 5050 — Contact | RELATION | 1 | 0 |
| Table 5714 — Responsibility Center | RELATION | 1 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 93 — Vendor Posting Group | RELATION | 1 | 0 |
| Table 38 — Purchase Header | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 4 | 0 |
| Table 111 — Sales Shipment Line | VAR | 6 | 0 |
| Table 112 — Sales Invoice Header | VAR | 4 | 0 |
| Table 113 — Sales Invoice Line | VAR | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 4 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 4 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 3 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 4 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 4 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 2 | 0 |
| Table 15 — G/L Account | VAR | 3 | 0 |
| Table 18 — Customer | VAR | 4 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 3 | 0 |
| Table 224 — Order Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 8 | 1 |
| Table 25 — Vendor Ledger Entry | VAR | 3 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 27 — Item | VAR | 5 | 0 |
| Table 288 — Vendor Bank Account | VAR | 2 | 0 |
| Table 3 — Payment Terms | VAR | 3 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 3 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 4 | 0 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 20 | 0 |
| Table 325 — VAT Posting Setup | VAR | 4 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 2 | 0 |
| Table 336 — Tracking Specification | VAR | 2 | 0 |
| Table 337 — Reservation Entry | VAR | 1 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 36 — Sales Header | VAR | 56 | 0 |
| Table 37 — Sales Line | VAR | 71 | 0 |
| Table 38 — Purchase Header | VAR | 55 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 51 | 0 |
| Table 4 — Currency | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 454 — Approval Entry | VAR | 1 | 0 |
| Table 460 — Purchase Prepayment % | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 2 | 1 |
| Table 50 — Accounting Period | VAR | 1 | 0 |
| Table 50003 — Proforma Inv. Header | VAR | 7 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 4 | 1 |
| Table 5050 — Contact | VAR | 3 | 0 |
| Table 5054 — Contact Business Relation | VAR | 3 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5714 — Responsibility Center | VAR | 2 | 1 |
| Table 5717 — Item Cross Reference | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 5 | 1 |
| Table 5741 — Transfer Line | VAR | 3 | 1 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 1 |
| Table 5747 — Transfer Receipt Line | VAR | 1 | 1 |
| Table 5802 — Value Entry | VAR | 2 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 2 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 2 | 0 |
| Table 5940 — Service Item | VAR | 2 | 0 |
| Table 5964 — Service Contract Line | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 3 | 0 |
| Table 6650 — Return Shipment Header | VAR | 4 | 0 |
| Table 6651 — Return Shipment Line | VAR | 3 | 0 |
| Table 6660 — Return Receipt Header | VAR | 4 | 0 |
| Table 6661 — Return Receipt Line | VAR | 4 | 0 |
| Table 7012 — Purchase Price | VAR | 2 | 0 |
| Table 7014 — Purchase Line Discount | VAR | 1 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 9 — Country/Region | VAR | 2 | 1 |
| Table 900 — Assembly Header | VAR | 13 | 0 |
| Table 901 — Assembly Line | VAR | 6 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 3 | 0 |
| Table 91 — User Setup | VAR | 7 | 0 |
| Table 910 — Posted Assembly Header | VAR | 5 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 92 — Customer Posting Group | VAR | 2 | 0 |
| Table 93 — Vendor Posting Group | VAR | 1 | 0 |
| Table 97 — Comment Line | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
| Table 99 — Item Vendor | VAR | 1 | 0 |
| Table 1003 — Job Planning Line | WRITE | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | WRITE | 1 | 0 |
| Table 224 — Order Address | WRITE | 1 | 0 |
| Table 288 — Vendor Bank Account | WRITE | 1 | 0 |
| Table 337 — Reservation Entry | WRITE | 7 | 0 |
| Table 37 — Sales Line | WRITE | 16 | 0 |
| Table 38 — Purchase Header | WRITE | 4 | 0 |
| Table 39 — Purchase Line | WRITE | 13 | 0 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
| Table 460 — Purchase Prepayment % | WRITE | 1 | 0 |
| Table 50003 — Proforma Inv. Header | WRITE | 2 | 1 |
| Table 50004 — Proforma Inv. Line | WRITE | 2 | 1 |
| Table 5717 — Item Cross Reference | WRITE | 1 | 0 |
| Table 5740 — Transfer Header | WRITE | 3 | 1 |
| Table 5741 — Transfer Line | WRITE | 3 | 1 |
| Table 5940 — Service Item | WRITE | 1 | 0 |
| Table 5964 — Service Contract Line | WRITE | 1 | 0 |
| Table 7012 — Purchase Price | WRITE | 2 | 0 |
| Table 7014 — Purchase Line Discount | WRITE | 1 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 1 | 0 |
| Table 901 — Assembly Line | WRITE | 2 | 0 |
| Table 97 — Comment Line | WRITE | 1 | 0 |
| Table 99 — Item Vendor | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 6620.CopyPurchCrMemoLinesToDoc | MODIFIED_STANDARD | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchCrMemoLinesToDoc | MODIFIED_STANDARD | Codeunit 6620.CopyPurchLine | CHANGED |
| Codeunit 6620.CopyPurchDoc | MODIFIED_STANDARD | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchDoc | MODIFIED_STANDARD | Codeunit 415.Reopen | CHANGED |
| Codeunit 6620.CopyPurchDoc | MODIFIED_STANDARD | Codeunit 6620.CopyPurchLine | CHANGED |
| Codeunit 6620.CopyPurchInvLinesToDoc | MODIFIED_STANDARD | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchInvLinesToDoc | MODIFIED_STANDARD | Codeunit 6620.CopyPurchLine | CHANGED |
| Codeunit 6620.CopyPurchRcptLinesToDoc | MODIFIED_STANDARD | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchRcptLinesToDoc | MODIFIED_STANDARD | Codeunit 6620.CopyPurchLine | CHANGED |
| Codeunit 6620.CopyPurchReturnShptLinesToDoc | MODIFIED_STANDARD | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchReturnShptLinesToDoc | MODIFIED_STANDARD | Codeunit 6620.CopyPurchLine | CHANGED |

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

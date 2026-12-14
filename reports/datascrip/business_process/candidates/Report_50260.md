# NAV Business Process: Report 50260

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50260`
- Maximum call depth: `5`
- Procedures discovered: `168`
- CALL edges: `274`
- Procedures with condition analysis: `168`
- Table metadata loaded: `227`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 168 |
| Call edges | 274 |
| Tables referenced | 225 |
| Unresolved call targets | 0 |
| Table usage DELETE | 36 |
| Table usage DELETEALL | 72 |
| Table usage INSERT | 87 |
| Table usage MODIFY | 98 |
| Table usage MODIFYALL | 4 |
| Table usage READ | 2955 |
| Table usage REF | 690 |
| Table usage RELATION | 468 |
| Table usage SOURCE | 4 |
| Table usage VALIDATE | 225 |
| Table usage VAR | 1856 |
| Table usage WRITE | 297 |
| Source effect commit | 3 |
| Source effect error | 13 |
| Source effect exit | 194 |
| Source effect message | 9 |
| Source effect object_run | 1 |
| Source effect record_calculation | 21 |
| Source effect record_filter | 247 |
| Source effect record_lookup | 54 |
| Source effect record_validation | 108 |
| Source effect record_write | 79 |

## 3. Procedure call paths

### Report 50260.InitializeRequest

- Depth: 0
- Call path: Report 50260.InitializeRequest
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50260.LookupDocNo

- Depth: 0
- Call path: Report 50260.LookupDocNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 2 |
| Table 112 | READ | 2 |
| Table 114 | READ | 2 |
| Table 36 | READ | 4 |
| Table 6660 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — CASE (DocType) = DocType::Quote,
        DocType::"Blanket Order",
        DocType::Order,
        DocType::Invoice,
        DocType::"Return Order",
        DocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50260.txt:251` — `FromSalesHeader.SETRANGE("Document Type",CopyDocMgt.SalesHeaderDocType(DocType));`
- **record_filter** — CASE (DocType) = DocType::Quote,
        DocType::"Blanket Order",
        DocType::Order,
        DocType::Invoice,
        DocType::"Return Order",
        DocType::"Credit Memo" → IF (SalesHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50260.txt:253` — `FromSalesHeader.SETFILTER("No.",'<>%1',SalesHeader."No.");`

---

### Report 50260.SetSalesHeader

- Depth: 0
- Call path: Report 50260.SetSalesHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50260.txt:169` — `NewSalesHeader.TESTFIELD("No.");`

---

### Report 50260.ValidateDocNo

- Depth: 0
- Call path: Report 50260.ValidateDocNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 1 |
| Table 112 | READ | 1 |
| Table 114 | READ | 1 |
| Table 36 | READ | 1 |
| Table 6660 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (DocNo = '') ELSE → IF (FromSalesHeader."No." = '') THEN → CASE (DocType) = DocType::Quote,
            DocType::"Blanket Order",
            DocType::Order,
            DocType::Invoice,
            DocType::"Return Order",
            DocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50260.txt:189` — `FromSalesHeader.GET(CopyDocMgt.SalesHeaderDocType(DocType),DocNo);`
- **record_lookup** — IF (DocNo = '') ELSE → IF (FromSalesHeader."No." = '') THEN → CASE (DocType) = DocType::"Posted Shipment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50260.txt:192` — `FromSalesShptHeader.GET(DocNo);`
- **message** — IF (DocNo = '') ELSE → IF (FromSalesHeader."No." = '') THEN → CASE (DocType) = DocType::"Posted Shipment" → IF (SalesHeader."Document Type" IN
                   [SalesHeader."Document Type"::"Return Order",SalesHeader."Document Type"::"Credit Memo"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50260.txt:198` — `MESSAGE(Text000,SELECTSTR(1 + DocType,Text003),SELECTSTR(1 + DocType2,Text003),Text001);`
- **record_lookup** — IF (DocNo = '') ELSE → IF (FromSalesHeader."No." = '') THEN → CASE (DocType) = DocType::"Posted Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50260.txt:203` — `FromSalesInvHeader.GET(DocNo);`
- **record_lookup** — IF (DocNo = '') ELSE → IF (FromSalesHeader."No." = '') THEN → CASE (DocType) = DocType::"Posted Return Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50260.txt:208` — `FromReturnRcptHeader.GET(DocNo);`
- **message** — IF (DocNo = '') ELSE → IF (FromSalesHeader."No." = '') THEN → CASE (DocType) = DocType::"Posted Return Receipt" → IF (SalesHeader."Document Type" IN
                   [SalesHeader."Document Type"::Order,SalesHeader."Document Type"::Invoice]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50260.txt:214` — `MESSAGE(Text000,SELECTSTR(1 + DocType,Text003),SELECTSTR(1 + DocType2,Text003),Text002);`
- **record_lookup** — IF (DocNo = '') ELSE → IF (FromSalesHeader."No." = '') THEN → CASE (DocType) = DocType::"Posted Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50260.txt:219` — `FromSalesCrMemoHeader.GET(DocNo);`

---

### Report 50260.ValidateIncludeHeader

- Depth: 0
- Call path: Report 50260.ValidateIncludeHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.CopySalesDoc

- Depth: 1
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 48

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | DELETEALL | 1 |
| Table 110 | READ | 1 |
| Table 111 | READ | 2 |
| Table 112 | READ | 2 |
| Table 113 | READ | 2 |
| Table 114 | READ | 2 |
| Table 115 | READ | 2 |
| Table 18 | READ | 2 |
| Table 21 | READ | 8 |
| Table 3 | READ | 1 |
| Table 36 | READ | 2 |
| Table 37 | READ | 11 |
| Table 6660 | READ | 1 |
| Table 6661 | READ | 2 |
| Table 98 | READ | 1 |
| Table 13 | REF | 1 |
| Table 18 | REF | 1 |
| Table 5071 | REF | 1 |
| Table 5105 | REF | 1 |
| Table 5714 | REF | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (FromDocNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:190` — `ERROR(Text000);`
- **record_lookup** — CASE (FromDocType) = SalesDocType::Quote,
          SalesDocType::"Blanket Order",
          SalesDocType::Order,
          SalesDocType::Invoice,
          SalesDocType::"Return Order",
          SalesDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:202` — `FromSalesHeader.GET(SalesHeaderDocType(FromDocType),FromDocNo);`
- **error** — CASE (FromDocType) = SalesDocType::Quote,
          SalesDocType::"Blanket Order",
          SalesDocType::Order,
          SalesDocType::Invoice,
          SalesDocType::"Return Order",
          SalesDocType::"Credit Memo" → IF ((FromSalesHeader."Document Type" = "Document Type") AND
                 (FromSalesHeader."No." = "No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:211` — `ERROR(Text001,"Document Type","No.");`
- **record_calculation** — CASE (FromDocType) = SalesDocType::Quote,
          SalesDocType::"Blanket Order",
          SalesDocType::Order,
          SalesDocType::Invoice,
          SalesDocType::"Return Order",
          SalesDocType::"Credit Memo" → IF ("Document Type" <= "Document Type"::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:214` — `FromSalesHeader.CALCFIELDS("Amount Including VAT");`
- **record_lookup** — CASE (FromDocType) = SalesDocType::"Posted Shipment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:225` — `FromSalesShptHeader.GET(FromDocNo);`
- **record_lookup** — CASE (FromDocType) = SalesDocType::"Posted Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:233` — `FromSalesInvHeader.GET(FromDocNo);`
- **record_validation** — CASE (FromDocType) = SalesDocType::"Posted Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:238` — `FromSalesInvHeader.TESTFIELD("Prepayment Invoice",FALSE);`
- **record_calculation** — CASE (FromDocType) = SalesDocType::"Posted Invoice" → IF ("Document Type" <= "Document Type"::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:241` — `FromSalesInvHeader.CALCFIELDS("Amount Including VAT");`
- **record_lookup** — CASE (FromDocType) = SalesDocType::"Posted Return Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:254` — `FromReturnRcptHeader.GET(FromDocNo);`
- **record_lookup** — CASE (FromDocType) = SalesDocType::"Posted Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:262` — `FromSalesCrMemoHeader.GET(FromDocNo);`
- **record_calculation** — CASE (FromDocType) = SalesDocType::"Posted Credit Memo" → IF ("Document Type" <= "Document Type"::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:265` — `FromSalesCrMemoHeader.CALCFIELDS("Amount Including VAT");`
- **record_filter** — IF (CreateToHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:281` — `ToSalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (CreateToHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:282` — `ToSalesLine.SETRANGE("Document No.","No.");`
- **record_filter** — IF (CreateToHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:284` — `ToSalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (CreateToHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:285` — `ToSalesLine.SETRANGE("Document No.","No.");`
- **commit** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (NOT ToSalesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:288` — `COMMIT;`
- **exit** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (NOT ToSalesLine.ISEMPTY) THEN → IF (NOT
                 CONFIRM(
                   Text002 +
                   Text003,TRUE,
                   "Document Type","No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:295` — `EXIT;`
- **record_write** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (NOT ToSalesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:296` — `ToSalesLine.DELETEALL(TRUE);`
- **message** — IF (IncludeHeader) THEN → CASE (FromDocType) = SalesDocType::"Posted Invoice" → IF ((UPPERCASE(USERID) = 'DATASCRIP\ARI_FERDIAN')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:342` — `MESSAGE(FromSalesHeader."User FRONT ID");`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = SalesDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = SalesDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:386` — `CustLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = SalesDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = SalesDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (FromDocType = SalesDocType::"Posted Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:388` — `CustLedgEntry.SETRANGE("Document Type",CustLedgEntry."Document Type"::Invoice)`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = SalesDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = SalesDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (FromDocType = SalesDocType::"Posted Invoice") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:390` — `CustLedgEntry.SETRANGE("Document Type",CustLedgEntry."Document Type"::"Credit Memo");`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = SalesDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = SalesDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:391` — `CustLedgEntry.SETRANGE("Document No.",FromDocNo);`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = SalesDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = SalesDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:392` — `CustLedgEntry.SETRANGE("Customer No.","Bill-to Customer No.");`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = SalesDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = SalesDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:393` — `CustLedgEntry.SETRANGE(Open,TRUE);`
- **record_calculation** — IF (IncludeHeader) THEN → IF (((FromDocType = SalesDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = SalesDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (CustLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:402` — `CustLedgEntry.CALCFIELDS("Remaining Amount");`
- **object_run** — IF (IncludeHeader) THEN → IF (((FromDocType = SalesDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = SalesDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (CustLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:406` — `CODEUNIT.RUN(CODEUNIT::"Cust. Entry-Edit",CustLedgEntry);`
- **record_lookup** — IF (IncludeHeader) THEN → IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:416` — `GLSetUp.GET;`
- **record_lookup** — IF (IncludeHeader) THEN → IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN → IF (("Payment Terms Code" <> '') AND ("Document Date" <> 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:419` — `PaymentTerms.GET("Payment Terms Code")`
- **record_filter** — CASE (FromDocType) = SalesDocType::Quote,
          SalesDocType::"Blanket Order",
          SalesDocType::Order,
          SalesDocType::Invoice,
          SalesDocType::"Return Order",
          SalesDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:446` — `FromSalesLine.RESET;`
- **record_filter** — CASE (FromDocType) = SalesDocType::Quote,
          SalesDocType::"Blanket Order",
          SalesDocType::Order,
          SalesDocType::Invoice,
          SalesDocType::"Return Order",
          SalesDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:447` — `FromSalesLine.SETRANGE("Document Type",FromSalesHeader."Document Type");`
- **record_filter** — CASE (FromDocType) = SalesDocType::Quote,
          SalesDocType::"Blanket Order",
          SalesDocType::Order,
          SalesDocType::Invoice,
          SalesDocType::"Return Order",
          SalesDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:448` — `FromSalesLine.SETRANGE("Document No.",FromSalesHeader."No.");`
- **record_filter** — CASE (FromDocType) = SalesDocType::Quote,
          SalesDocType::"Blanket Order",
          SalesDocType::Order,
          SalesDocType::Invoice,
          SalesDocType::"Return Order",
          SalesDocType::"Credit Memo" → IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:450` — `FromSalesLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Shipment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:481` — `FromSalesShptLine.RESET;`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Shipment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:482` — `FromSalesShptLine.SETRANGE("Document No.",FromSalesShptHeader."No.");`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Shipment" → IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:484` — `FromSalesShptLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:490` — `FromSalesInvLine.RESET;`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:491` — `FromSalesInvLine.SETRANGE("Document No.",FromSalesInvHeader."No.");`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Invoice" → IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:493` — `FromSalesInvLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Return Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:499` — `FromReturnRcptLine.RESET;`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Return Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:500` — `FromReturnRcptLine.SETRANGE("Document No.",FromReturnRcptHeader."No.");`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Return Receipt" → IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:502` — `FromReturnRcptLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:508` — `FromSalesCrMemoLine.RESET;`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:509` — `FromSalesCrMemoLine.SETRANGE("Document No.",FromSalesCrMemoHeader."No.");`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Credit Memo" → IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:511` — `FromSalesCrMemoLine.SETFILTER(Quantity,'<=0');`
- **message** — CASE (TRUE) = MissingExCostRevLink AND (LinesNotCopied <> 0) (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:541` — `MESSAGE(Text019 + Text020 + Text004);`
- **message** — CASE (TRUE) = MissingExCostRevLink (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:543` — `MESSAGE(Text019);`
- **message** — CASE (TRUE) = LinesNotCopied <> 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:545` — `MESSAGE(Text004);`

---

### Codeunit 6620.SalesHeaderDocType

- Depth: 1
- Call path: Report 50260.LookupDocNo → Codeunit 6620.SalesHeaderDocType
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
- Call path: Report 50260 → Codeunit 6620.SetProperties
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.SkipCopyLine

- Depth: 1
- Call path: Report 50260 → Codeunit 6620.SkipCopyLine
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 379.ClearLineNumbers

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 379.ClearLineNumbers
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit379.txt:37` — `LineNoBuffer.DELETEALL;`

---

### Codeunit 414.Reopen

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 414.Reopen
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:209-211` — `WITH SalesHeader DO BEGIN
        IF Status = Status::Open THEN
          EXIT;`

---

### Codeunit 6620.CheckCopyFromSalesCrMemoAvail

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesCrMemoAvail
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 115 | READ | 6 |

**Source-level effects by branch**

- **exit** — IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document Type"::Invoice])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1688` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1690-1691` — `WITH ToSalesLine DO BEGIN
        FromSalesCrMemoLine.SETRANGE("Document No.",FromSalesCrMemoHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1692` — `FromSalesCrMemoLine.SETRANGE(Type,FromSalesCrMemoLine.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1693` — `FromSalesCrMemoLine.SETFILTER("No.",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1694` — `FromSalesCrMemoLine.SETRANGE("Prepayment Line",FALSE);`

---

### Codeunit 6620.CheckCopyFromSalesHeaderAvail

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesHeaderAvail
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1550-1552` — `WITH ToSalesHeader DO
        IF "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] THEN BEGIN
          FromSalesLine.SETRANGE("Document Type",FromSalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1553` — `FromSalesLine.SETRANGE("Document No.",FromSalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1554` — `FromSalesLine.SETRANGE(Type,FromSalesLine.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1555` — `FromSalesLine.SETFILTER("No.",'<>%1','');`

---

### Codeunit 6620.CheckCopyFromSalesInvoiceAvail

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesInvoiceAvail
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 113 | READ | 6 |

**Source-level effects by branch**

- **exit** — IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document Type"::Invoice])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1629` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1631-1632` — `WITH ToSalesLine DO BEGIN
        FromSalesInvLine.SETRANGE("Document No.",FromSalesInvHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1633` — `FromSalesInvLine.SETRANGE(Type,FromSalesInvLine.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1634` — `FromSalesInvLine.SETFILTER("No.",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1635` — `FromSalesInvLine.SETRANGE("Prepayment Line",FALSE);`

---

### Codeunit 6620.CheckCopyFromSalesRetRcptAvail

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesRetRcptAvail
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6661 | READ | 5 |

**Source-level effects by branch**

- **exit** — IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document Type"::Invoice])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1659` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1661-1662` — `WITH ToSalesLine DO BEGIN
        FromReturnRcptLine.SETRANGE("Document No.",FromReturnRcptHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1663` — `FromReturnRcptLine.SETRANGE(Type,FromReturnRcptLine.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1664` — `FromReturnRcptLine.SETFILTER("No.",'<>%1','');`

---

### Codeunit 6620.CheckCopyFromSalesShptAvail

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesShptAvail
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 5 |

**Source-level effects by branch**

- **exit** — IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document Type"::Invoice])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1589` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1591-1592` — `WITH ToSalesLine DO BEGIN
        FromSalesShptLine.SETRANGE("Document No.",FromSalesShptHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1593` — `FromSalesShptLine.SETRANGE(Type,FromSalesShptLine.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1594` — `FromSalesShptLine.SETFILTER("No.",'<>%1','');`

---

### Codeunit 6620.CheckCreditLimit

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCreditLimit
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (SkipTestCreditLimit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4630` — `EXIT;`

---

### Codeunit 6620.CheckFromSalesCrMemoHeader

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckFromSalesCrMemoHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4927-4928` — `WITH SalesHeaderTo DO BEGIN
        SalesCrMemoHeaderFrom.TESTFIELD("Sell-to Customer No.","Sell-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4929` — `SalesCrMemoHeaderFrom.TESTFIELD("Bill-to Customer No.","Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4930` — `SalesCrMemoHeaderFrom.TESTFIELD("Customer Posting Group","Customer Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4931` — `SalesCrMemoHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4932` — `SalesCrMemoHeaderFrom.TESTFIELD("Currency Code","Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4933` — `SalesCrMemoHeaderFrom.TESTFIELD("Prices Including VAT","Prices Including VAT");`

---

### Codeunit 6620.CheckFromSalesHeader

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckFromSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4879-4880` — `WITH SalesHeaderTo DO BEGIN
        SalesHeaderFrom.TESTFIELD("Sell-to Customer No.","Sell-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4881` — `SalesHeaderFrom.TESTFIELD("Bill-to Customer No.","Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4882` — `SalesHeaderFrom.TESTFIELD("Customer Posting Group","Customer Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4883` — `SalesHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4884` — `SalesHeaderFrom.TESTFIELD("Currency Code","Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4885` — `SalesHeaderFrom.TESTFIELD("Prices Including VAT","Prices Including VAT");`

---

### Codeunit 6620.CheckFromSalesInvHeader

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckFromSalesInvHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4903-4904` — `WITH SalesHeaderTo DO BEGIN
        SalesInvoiceHeaderFrom.TESTFIELD("Sell-to Customer No.","Sell-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4905` — `SalesInvoiceHeaderFrom.TESTFIELD("Bill-to Customer No.","Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4906` — `SalesInvoiceHeaderFrom.TESTFIELD("Customer Posting Group","Customer Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4907` — `SalesInvoiceHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4908` — `SalesInvoiceHeaderFrom.TESTFIELD("Currency Code","Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4909` — `SalesInvoiceHeaderFrom.TESTFIELD("Prices Including VAT","Prices Including VAT");`

---

### Codeunit 6620.CheckFromSalesReturnRcptHeader

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckFromSalesReturnRcptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4915-4916` — `WITH SalesHeaderTo DO BEGIN
        ReturnReceiptHeaderFrom.TESTFIELD("Sell-to Customer No.","Sell-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4917` — `ReturnReceiptHeaderFrom.TESTFIELD("Bill-to Customer No.","Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4918` — `ReturnReceiptHeaderFrom.TESTFIELD("Customer Posting Group","Customer Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4919` — `ReturnReceiptHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4920` — `ReturnReceiptHeaderFrom.TESTFIELD("Currency Code","Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4921` — `ReturnReceiptHeaderFrom.TESTFIELD("Prices Including VAT","Prices Including VAT");`

---

### Codeunit 6620.CheckFromSalesShptHeader

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckFromSalesShptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4891-4892` — `WITH SalesHeaderTo DO BEGIN
        SalesShipmentHeaderFrom.TESTFIELD("Sell-to Customer No.","Sell-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4893` — `SalesShipmentHeaderFrom.TESTFIELD("Bill-to Customer No.","Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4894` — `SalesShipmentHeaderFrom.TESTFIELD("Customer Posting Group","Customer Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4895` — `SalesShipmentHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4896` — `SalesShipmentHeaderFrom.TESTFIELD("Currency Code","Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4897` — `SalesShipmentHeaderFrom.TESTFIELD("Prices Including VAT","Prices Including VAT");`

---

### Codeunit 6620.CopyFieldsFromOldSalesHeader

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopyFieldsFromOldSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.CopyFromSalesDocAssgntToLine

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopyFromSalesDocAssgntToLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5809 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1417-1418` — `WITH FromSalesLine DO BEGIN
        FromItemChargeAssgntSales.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1419` — `FromItemChargeAssgntSales.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1420` — `FromItemChargeAssgntSales.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1421` — `FromItemChargeAssgntSales.SETRANGE("Document Line No.","Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1422-1423` — `FromItemChargeAssgntSales.SETFILTER(
          "Applies-to Doc. Type",'<>%1',"Document Type");`

---

### Codeunit 6620.CopySalesCrMemoLinesToDoc

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | DELETEALL | 1 |
| Table 37 | DELETEALL | 1 |
| Table 37 | INSERT | 1 |
| Table 114 | READ | 1 |
| Table 115 | READ | 1 |
| Table 337 | READ | 3 |
| Table 337 | WRITE | 1 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2254` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2259` — `FromSalesLineBuf.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2260` — `FromSalesLineBuf.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2261` — `TempItemTrkgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2262` — `TempItemTrkgEntry.DELETEALL;`
- **record_lookup** — IF (FromSalesCrMemoHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2273` — `FromSalesCrMemoHeader.GET("Document No.");`
- **record_write** — IF (NOT SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2314` — `FromSalesLineBuf.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2321-2323` — `WITH FromSalesLineBuf DO BEGIN
        // Sorting according to Sales Line Document No.,Line No.
        SETCURRENTKEY("Document Type","Document No.","Line No.");`
- **record_lookup** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2352` — `FromSalesCrMemoLine.GET("Shipment No.","Return Receipt Line No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0)) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2363` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0)) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2364` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0)) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2365` — `TempItemTrkgEntry.SETRANGE("Source ID","Document No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0)) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2366` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.","Line No.");`

---

### Codeunit 6620.CopySalesInvLinesToDoc

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesInvLinesToDoc
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | DELETEALL | 1 |
| Table 37 | DELETEALL | 1 |
| Table 37 | INSERT | 1 |
| Table 112 | READ | 1 |
| Table 113 | READ | 1 |
| Table 337 | READ | 3 |
| Table 337 | WRITE | 1 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2035` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2040` — `FromSalesLineBuf.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2041` — `FromSalesLineBuf.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2042` — `TempItemTrkgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2043` — `TempItemTrkgEntry.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2046` — `TempSalesInvLine.DELETEALL;`
- **record_write** — IF (Type = Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2059` — `TempSalesInvLine.INSERT;`
- **record_lookup** — IF (FromSalesInvHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2063` — `FromSalesInvHeader.GET("Document No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2066` — `FromSalesInvHeader.TESTFIELD("Prices Including VAT",ToSalesHeader."Prices Including VAT");`
- **record_write** — IF (NOT SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2105` — `FromSalesLineBuf.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2113-2115` — `WITH FromSalesLineBuf DO BEGIN
        // Sorting according to Sales Line Document No.,Line No.
        SETCURRENTKEY("Document Type","Document No.","Line No.");`
- **record_lookup** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2162` — `FromSalesInvLine.GET("Shipment No.","Return Receipt Line No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0)) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2173` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0)) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2174` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0)) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2175` — `TempItemTrkgEntry.SETRANGE("Source ID","Document No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0)) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2176` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.","Line No.");`

---

### Codeunit 6620.CopySalesLine

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 1 |
| Table 18 | READ | 1 |
| Table 311 | READ | 1 |
| Table 37 | READ | 3 |
| Table 92 | READ | 1 |
| Table 37 | VALIDATE | 9 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1032` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1035` — `SalesSetup.GET;`
- **record_lookup** — IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1037` — `CustPostingGroup.GET(Cust."Customer Posting Group");`
- **record_validation** — IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1038` — `CustPostingGroup.TESTFIELD("Invoice Rounding Account");`
- **exit** — IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND
         (FromSalesLine."Attached to Line No." <> 0) OR
         FromSalesLine."Prepayment Line" OR RoundingLineInserted) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1045` — `EXIT(FALSE);`
- **record_validation** — IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND
         (ToSalesLine."Document Type" IN [ToSalesLine."Document Type"::"Return Order",ToSalesLine."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1060` — `ToSalesLine.VALIDATE("Line Discount %");`
- **record_validation** — IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND
         (ToSalesLine."Document Type" IN [ToSalesLine."Document Type"::"Return Order",ToSalesLine."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1061` — `ToSalesLine.VALIDATE("Inv. Discount Amount",InvDiscountAmount);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1063` — `ToSalesLine.VALIDATE("Currency Code",FromSalesHeader."Currency Code");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1074` — `ToSalesLine.VALIDATE("Unit Price",FromSalesLine."Unit Price");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1075` — `ToSalesLine.VALIDATE("Line Discount %",FromSalesLine."Line Discount %");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1076-1078` — `ToSalesLine.VALIDATE(
            "Line Discount Amount",
            ROUND(FromSalesLine."Line Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1079-1081` — `ToSalesLine.VALIDATE(
            "Inv. Discount Amount",
            ROUND(FromSalesLine."Inv. Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1083` — `ToSalesLine.VALIDATE("Appl.-from Item Entry",FromSalesLine."Appl.-from Item Entry");`
- **record_validation** — IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1094` — `ToSalesLine.VALIDATE(Quantity,-FromSalesLine.Quantity);`
- **record_filter** — IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) THEN → IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1105` — `ToSalesLine2.SETRANGE("Document Type",ToSalesLine."Document Type");`
- **record_filter** — IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) THEN → IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1106` — `ToSalesLine2.SETRANGE("Document No.",ToSalesLine."Document No.");`
- **record_lookup** — IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) THEN → IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1107` — `ToSalesLine2.FINDLAST;`
- **record_write** — IF (CopyThisLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1121` — `ToSalesLine.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1127` — `EXIT(TRUE);`

---

### Codeunit 6620.CopySalesReturnRcptLinesToDoc

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesReturnRcptLinesToDoc
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 3 |
| Table 37 | READ | 2 |
| Table 6660 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2443` — `EXIT;`
- **record_lookup** — IF (FromReturnRcptHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2457` — `FromReturnRcptHeader.GET("Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopySalesLine(
                       ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2510` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (CopyLine) THEN → IF (CopySalesLine(
                       ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2511` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopySalesLine(
                       ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2512` — `TempItemTrkgEntry.SETRANGE("Source ID",FromSalesLineBuf."Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopySalesLine(
                       ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2513` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.",FromSalesLineBuf."Line No.");`

---

### Codeunit 6620.CopySalesShptLinesToDoc

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesShptLinesToDoc
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 1 |
| Table 337 | READ | 3 |
| Table 37 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1879` — `EXIT;`
- **record_lookup** — IF (FromSalesShptHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1893` — `FromSalesShptHeader.GET("Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopySalesLine(
                       ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1953` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (CopyLine) THEN → IF (CopySalesLine(
                       ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1954` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopySalesLine(
                       ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1955` — `TempItemTrkgEntry.SETRANGE("Source ID",FromSalesLineBuf."Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopySalesLine(
                       ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1956` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.",FromSalesLineBuf."Line No.");`

---

### Codeunit 6620.DeleteSalesLinesWithNegQty

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.DeleteSalesLinesWithNegQty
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.GenerateAsmDataFromNonPosted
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.InitAsmCopyHandling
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

### Codeunit 6620.LinkJobPlanningLine

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.LinkJobPlanningLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1022 | INSERT | 1 |
| Table 1003 | MODIFY | 1 |
| Table 1003 | READ | 3 |
| Table 37 | READ | 3 |
| Table 1003 | WRITE | 1 |
| Table 1022 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4208` — `JobPlanningLine.SETCURRENTKEY("Job Contract Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4209` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4210` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4211-4212` — `REPEAT
        JobPlanningLine.SETRANGE("Job Contract Entry No.",SalesLine."Job Contract Entry No.");`
- **exit** — IF (JobPlanningLine.FINDFIRST) THEN → CASE (SalesHeader."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4229` — `EXIT;`
- **record_write** — IF (JobPlanningLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4234` — `JobPlanningLineInvoice.INSERT;`
- **record_write** — IF (JobPlanningLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4237` — `JobPlanningLine.MODIFY;`

---

### Codeunit 6620.WarnSalesInvoicePmtDisc

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.WarnSalesInvoicePmtDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 8 |

**Source-level effects by branch**

- **exit** — IF (HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1470` — `EXIT;`
- **record_filter** — IF (IncludeHeader AND
         (ToSalesHeader."Document Type" IN
          [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1476` — `CustLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (IncludeHeader AND
         (ToSalesHeader."Document Type" IN
          [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1477` — `CustLedgEntry.SETRANGE("Document Type",FromSalesHeader."Document Type"::Invoice);`
- **record_filter** — IF (IncludeHeader AND
         (ToSalesHeader."Document Type" IN
          [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1478` — `CustLedgEntry.SETRANGE("Document No.",FromDocNo);`
- **message** — IF (IncludeHeader AND
         (ToSalesHeader."Document Type" IN
          [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"])) THEN → IF (CustLedgEntry.FINDFIRST) THEN → IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND
             (CustLedgEntry."Journal Batch Name" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1483` — `MESSAGE(Text006,SELECTSTR(FromDocType,Text007),FromDocNo);`
- **record_filter** — IF (IncludeHeader AND
         (ToSalesHeader."Document Type" IN
          [ToSalesHeader."Document Type"::Invoice,ToSalesHeader."Document Type"::Order,
           ToSalesHeader."Document Type"::Quote,ToSalesHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1493` — `CustLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (IncludeHeader AND
         (ToSalesHeader."Document Type" IN
          [ToSalesHeader."Document Type"::Invoice,ToSalesHeader."Document Type"::Order,
           ToSalesHeader."Document Type"::Quote,ToSalesHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1494` — `CustLedgEntry.SETRANGE("Document Type",FromSalesHeader."Document Type"::"Credit Memo");`
- **record_filter** — IF (IncludeHeader AND
         (ToSalesHeader."Document Type" IN
          [ToSalesHeader."Document Type"::Invoice,ToSalesHeader."Document Type"::Order,
           ToSalesHeader."Document Type"::Quote,ToSalesHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1495` — `CustLedgEntry.SETRANGE("Document No.",FromDocNo);`
- **message** — IF (IncludeHeader AND
         (ToSalesHeader."Document Type" IN
          [ToSalesHeader."Document Type"::Invoice,ToSalesHeader."Document Type"::Order,
           ToSalesHeader."Document Type"::Quote,ToSalesHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN → IF (CustLedgEntry.FINDFIRST) THEN → IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND
             (CustLedgEntry."Journal Batch Name" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1500` — `MESSAGE(Text006,SELECTSTR(FromDocType - 1,Text007),FromDocNo);`

---

### Table 18.CheckBlockedCustOnDocs

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Table 18.CheckBlockedCustOnDocs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.AsmToOrderExists

- Depth: 2
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Table 37.AsmToOrderExists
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

### Codeunit 312.SalesHeaderCheck

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCreditLimit → Codeunit 312.SalesHeaderCheck
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT GUIALLOWED) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:39` — `EXIT;`
- **error** — IF (CustCheckCreditLimit.SalesHeaderShowWarning(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit312.txt:45` — `ERROR(Text000);`

---

### Codeunit 378.InsertSalesExtText

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 378.InsertSalesExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 1 |
| Table 37 | READ | 3 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:233` — `ToSalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:234` — `ToSalesLine.SETRANGE("Document Type",SalesLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:235` — `ToSalesLine.SETRANGE("Document No.",SalesLine."Document No.");`
- **error** — IF (ToSalesLine.FIND('>')) THEN → IF (LineSpacing = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:242` — `ERROR(Text000);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:248` — `TmpExtTextLine.RESET;`
- **record_write** — IF (TmpExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:258` — `ToSalesLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:262` — `TmpExtTextLine.DELETEALL;`

---

### Codeunit 378.SalesCheckIfAnyExtText

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 378.SalesCheckIfAnyExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 156 | READ | 1 |
| Table 27 | READ | 1 |
| Table 279 | READ | 8 |
| Table 36 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:63` — `SalesLine.TESTFIELD("Document No.");`
- **record_lookup** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:64` — `SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.");`
- **record_filter** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:65` — `ExtTextHeader.SETRANGE("Table Name",SalesLine.Type);`
- **record_filter** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:66` — `ExtTextHeader.SETRANGE("No.",SalesLine."No.");`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:69` — `ExtTextHeader.SETRANGE("Sales Quote",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:71` — `ExtTextHeader.SETRANGE("Sales Blanket Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:73` — `ExtTextHeader.SETRANGE("Sales Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:75` — `ExtTextHeader.SETRANGE("Sales Invoice",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:77` — `ExtTextHeader.SETRANGE("Sales Return Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:79` — `ExtTextHeader.SETRANGE("Sales Credit Memo",TRUE);`
- **exit** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:81` — `EXIT(ReadLines(ExtTextHeader,SalesHeader."Document Date",SalesHeader."Language Code"));`

---

### Codeunit 379.TransferExtendedText

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 379.TransferExtendedText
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

### Codeunit 414.ReopenATOs

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 414.Reopen → Codeunit 414.ReopenATOs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:369` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:370` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`

---

### Codeunit 5771.Reopen

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 414.Reopen → Codeunit 5771.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | MODIFY | 1 |
| Table 5765 | READ | 8 |
| Table 37 | REF | 1 |
| Table 5765 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:91` — `WhseRqst.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:92` — `WhseRqst.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:93` — `WhseRqst.SETRANGE(Type,WhseRqst.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:94` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Sales Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:95` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:96` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:97` — `WhseRqst.SETRANGE("Document Status",Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5771.txt:102` — `WhseRqst.MODIFY;`

---

### Codeunit 5807.InsertItemChargeAssgnt

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopyFromSalesDocAssgntToLine → Codeunit 5807.InsertItemChargeAssgnt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5809 | INSERT | 1 |
| Table 5809 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5807.txt:43` — `ItemChargeAssgntSales2.INSERT;`

---

### Codeunit 6500.CollectItemTrkgPerPstdDocLine

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CollectItemTrkgPerPstdDocLine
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

### Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | INSERT | 1 |
| Table 37 | MODIFY | 1 |
| Table 37 | REF | 1 |
| Table 337 | VALIDATE | 2 |
| Table 37 | VALIDATE | 1 |
| Table 337 | WRITE | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR
         (ToSalesLine.Quantity = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3005` — `EXIT;`
- **record_validation** — IF (FillExactCostRevLink) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3045` — `ReservEntry.VALIDATE("Quantity (Base)","Shipped Qty. Not Returned" * SignFactor)`
- **record_validation** — IF (FillExactCostRevLink) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3047` — `ReservEntry.VALIDATE("Quantity (Base)",Quantity * SignFactor);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3075` — `ReservEntry.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3077` — `TempReservEntry.INSERT;`
- **record_validation** — IF (FillExactCostRevLink AND NOT MissingExCostRevLink) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3082-3084` — `ToSalesLine.VALIDATE(
              "Unit Cost (LCY)",
              ABS(TotalCostLCY / ItemLedgEntryQty) * ToSalesLine."Qty. per Unit of Measure");`
- **record_write** — IF (FillExactCostRevLink AND NOT MissingExCostRevLink) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3089` — `ToSalesLine.MODIFY;`

---

### Codeunit 6620.CheckATOItemAvailable

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesHeaderAvail → Codeunit 6620.CheckATOItemAvailable
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1745` — `EXIT;`

---

### Codeunit 6620.CheckItemAvailable

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesCrMemoAvail → Codeunit 6620.CheckItemAvailable
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | VALIDATE | 2 |

**Source-level effects by branch**

- **exit** — IF (HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1715` — `EXIT;`
- **record_validation** — IF (ToSalesLine."Shipment Date" = 0D) THEN → IF (ToSalesHeader."Shipment Date" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1728` — `ToSalesLine.VALIDATE("Shipment Date",ToSalesHeader."Shipment Date")`
- **record_validation** — IF (ToSalesLine."Shipment Date" = 0D) THEN → IF (ToSalesHeader."Shipment Date" <> 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1730` — `ToSalesLine.VALIDATE("Shipment Date",WORKDATE);`

---

### Codeunit 6620.CheckPostedATOItemAvailable

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesShptAvail → Codeunit 6620.CheckPostedATOItemAvailable
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1763` — `EXIT;`

---

### Codeunit 6620.CollectItemTrkgPerPstDocLine

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.CollectItemTrkgPerPstDocLine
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

### Codeunit 6620.CopyReturnRcptExtTextToDoc

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesReturnRcptLinesToDoc → Codeunit 6620.CopyReturnRcptExtTextToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2539` — `ToSalesLine2.SETRANGE("Document No.",ToSalesLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2540` — `ToSalesLine2.SETRANGE("Attached to Line No.",ToSalesLine."Line No.");`

---

### Codeunit 6620.CopySalesCrMemoExtTextToDoc

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.CopySalesCrMemoExtTextToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2393` — `ToSalesLine2.SETRANGE("Document No.",ToSalesLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2394` — `ToSalesLine2.SETRANGE("Attached to Line No.",ToSalesLine."Line No.");`

---

### Codeunit 6620.CopySalesInvExtTextToDoc

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesInvLinesToDoc → Codeunit 6620.CopySalesInvExtTextToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2204` — `ToSalesLine2.SETRANGE("Document No.",ToSalesLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2205` — `ToSalesLine2.SETRANGE("Attached to Line No.",ToSalesLine."Line No.");`

---

### Codeunit 6620.CopySalesShptExtTextToDoc

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesShptLinesToDoc → Codeunit 6620.CopySalesShptExtTextToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1982` — `ToSalesLine2.SETRANGE("Document No.",ToSalesLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1983` — `ToSalesLine2.SETRANGE("Attached to Line No.",ToSalesLine."Line No.");`

---

### Codeunit 6620.GenerateAsmDataFromPosted

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesShptLinesToDoc → Codeunit 6620.GenerateAsmDataFromPosted
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 911 | READ | 3 |

**Source-level effects by branch**

- **exit** — CASE (DocType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4382` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4384` — `TempAsmHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4385` — `PostedAsmLine.SETRANGE("Document No.",PostedAsmHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4391` — `TempAsmLine.INSERT;`

---

### Codeunit 6620.GetAsmDataFromSalesInvLine

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesInvLinesToDoc → Codeunit 6620.GetAsmDataFromSalesInvLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 1 |
| Table 32 | READ | 1 |
| Table 5802 | READ | 8 |

**Source-level effects by branch**

- **exit** — IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4404` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4405` — `ValueEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4406` — `ValueEntry.SETRANGE("Document No.",TempSalesInvLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4407` — `ValueEntry.SETRANGE("Document Type",ValueEntry."Document Type"::"Sales Invoice");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4408` — `ValueEntry.SETRANGE("Document Line No.",TempSalesInvLine."Line No.");`
- **exit** — IF (NOT ValueEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4410` — `EXIT(FALSE);`
- **exit** — IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4412` — `EXIT(FALSE);`
- **exit** — IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4414` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4415` — `SalesShipmentLine.GET(ItemLedgerEntry."Document No.",ItemLedgerEntry."Document Line No.");`
- **exit** — IF (NOT SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4417` — `EXIT(FALSE);`
- **record_filter** — IF (ValueEntry.COUNT > 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4420` — `ValueEntry2.SETFILTER("Item Ledger Entry No.",'<>%1',ValueEntry."Item Ledger Entry No.");`
- **error** — IF (ValueEntry.COUNT > 1) THEN → IF (NOT ValueEntry2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4422` — `ERROR(Text032,TempSalesInvLine."Document No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4425` — `EXIT(TRUE);`

---

### Codeunit 6620.GetLastToSalesLineNo

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.GetLastToSalesLineNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3699` — `ToSalesLine.SETRANGE("Document Type",ToSalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3700` — `ToSalesLine.SETRANGE("Document No.",ToSalesHeader."No.");`
- **exit** — IF (ToSalesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3702` — `EXIT(ToSalesLine."Line No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3703` — `EXIT(0);`

---

### Codeunit 6620.HandleAsmAttachedToSalesLine

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.HandleAsmAttachedToSalesLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | MODIFY | 2 |
| Table 27 | READ | 1 |
| Table 37 | VALIDATE | 1 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1216-1218` — `WITH ToSalesLine DO BEGIN
        IF Type <> Type::Item THEN
          EXIT;`
- **exit** — IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::Order,"Document Type"::"Blanket Order"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1220` — `EXIT;`
- **record_write** — IF (AsmHdrExistsForFromDocLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1225` — `ToSalesLine.MODIFY;`
- **record_lookup** — IF (AsmHdrExistsForFromDocLine) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1228` — `Item.GET(ToSalesLine."No.");`
- **record_validation** — IF (AsmHdrExistsForFromDocLine) ELSE → IF ((Item."Assembly Policy" = Item."Assembly Policy"::"Assemble-to-Order") AND
           (Item."Replenishment System" = Item."Replenishment System"::Assembly)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1232` — `ToSalesLine.VALIDATE("Qty. to Assemble to Order",ToSalesLine.Quantity);`
- **record_write** — IF (AsmHdrExistsForFromDocLine) ELSE → IF ((Item."Assembly Policy" = Item."Assembly Policy"::"Assemble-to-Order") AND
           (Item."Replenishment System" = Item."Replenishment System"::Assembly)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1233` — `ToSalesLine.MODIFY;`

---

### Codeunit 6620.InitCurrency

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.InitCurrency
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

### Codeunit 6620.InsertOldSalesCombDocNoLine

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.InsertOldSalesCombDocNoLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3781` — `ToSalesLine2.INSERT;`

---

### Codeunit 6620.InsertOldSalesDocNoLine

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.InsertOldSalesDocNoLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (SkipCopyFromDescription) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3749` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3757` — `ToSalesLine2.INSERT;`

---

### Codeunit 6620.IsCopyItemTrkg

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.IsCopyItemTrkg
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

### Codeunit 6620.IsRecalculateAmount

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.IsRecalculateAmount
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

### Codeunit 6620.IsSalesFillExactCostRevLink

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.IsSalesFillExactCostRevLink
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3826-3829` — `WITH ToSalesHeader DO
        CASE FromDocType OF
          FromDocType::"Sales Shipment":
            EXIT("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3830-3833` — `FromDocType::"Sales Invoice":
            EXIT(
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND
              ("Currency Code" = CurrencyCode));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3834-3835` — `FromDocType::"Sales Return Receipt":
            EXIT("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3836-3839` — `FromDocType::"Sales Credit Memo":
            EXIT(
              ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND
              ("Currency Code" = CurrencyCode));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3841` — `EXIT(FALSE);`

---

### Codeunit 6620.IsTimeForUpdate

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.IsTimeForUpdate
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.OpenWindow
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.ReCalcSalesLine

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.ReCalcSalesLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3921-3926` — `WITH ToSalesHeader DO BEGIN
        IF NOT IsRecalculateAmount(
             FromSalesHeader."Currency Code","Currency Code",
             FromSalesHeader."Prices Including VAT","Prices Including VAT")
        THEN
          EXIT;`

---

### Codeunit 6620.RetrieveSalesInvLine

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesInvLinesToDoc → Codeunit 6620.RetrieveSalesInvLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT LineCountsEqual) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4441` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4442` — `TempSalesInvLine.FINDSET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4445` — `EXIT((SalesLine.Type = TempSalesInvLine.Type) AND (SalesLine."No." = TempSalesInvLine."No."));`

---

### Codeunit 6620.SplitPstdSalesLinesPerILE

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.SplitPstdSalesLinesPerILE
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | DELETEALL | 1 |
| Table 37 | INSERT | 1 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2570` — `FromSalesLineBuf.RESET;`
- **record_write** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2571` — `FromSalesLineBuf.DELETEALL;`
- **exit** — IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2578` — `EXIT(FALSE);`
- **exit** — IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR
         NOT FillExactCostRevLink OR MoveNegLines OR
         NOT ExactCostRevMandatory) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2583` — `EXIT(FALSE);`
- **exit** — IF (Quantity >= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2593` — `EXIT(FALSE);`
- **record_write** — IF ("Shipped Qty. Not Returned" < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2630` — `FromSalesLineBuf.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2638` — `EXIT(TRUE);`

---

### Codeunit 6620.SplitSalesDocLinesPerItemTrkg

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.SplitSalesDocLinesPerItemTrkg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | DELETEALL | 1 |
| Table 37 | DELETEALL | 1 |
| Table 37 | INSERT | 1 |
| Table 337 | READ | 1 |
| Table 337 | WRITE | 1 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2649` — `FromSalesLineBuf.RESET;`
- **record_write** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2650` — `FromSalesLineBuf.DELETEALL;`
- **record_filter** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2651` — `TempItemTrkgEntry.RESET;`
- **record_write** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2652` — `TempItemTrkgEntry.DELETEALL;`
- **exit** — IF (MoveNegLines OR NOT ExactCostRevMandatory) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2657` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2725` — `FromSalesLineBuf.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:2740` — `EXIT(TRUE);`

---

### Codeunit 6620.UpdateSalesLine

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.UpdateSalesLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 325 | READ | 1 |
| Table 37 | VALIDATE | 19 |

**Source-level effects by branch**

- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1136` — `ToSalesLine.VALIDATE(Type,FromSalesLine.Type);`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1137` — `ToSalesLine.VALIDATE(Description,FromSalesLine.Description);`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1138` — `ToSalesLine.VALIDATE("Description 2",FromSalesLine."Description 2");`
- **record_lookup** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") THEN → IF (GLAcc."No." <> FromSalesLine."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1143` — `GLAcc.GET(FromSalesLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") THEN → IF (CopyThisLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1146` — `ToSalesLine.VALIDATE("No.",FromSalesLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1148` — `ToSalesLine.VALIDATE("No.",FromSalesLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1149` — `ToSalesLine.VALIDATE("Variant Code",FromSalesLine."Variant Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1150` — `ToSalesLine.VALIDATE("Location Code",FromSalesLine."Location Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1151` — `ToSalesLine.VALIDATE("Unit of Measure",FromSalesLine."Unit of Measure");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1152` — `ToSalesLine.VALIDATE("Unit of Measure Code",FromSalesLine."Unit of Measure Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1153` — `ToSalesLine.VALIDATE(Quantity,FromSalesLine.Quantity);`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) THEN → IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR
               (FromSalesHeader."Prices Including VAT" <> ToSalesHeader."Prices Including VAT")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1162` — `ToSalesLine.VALIDATE("Unit Price",FromSalesLine."Unit Price");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) THEN → IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR
               (FromSalesHeader."Prices Including VAT" <> ToSalesHeader."Prices Including VAT")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1163` — `ToSalesLine.VALIDATE("Line Discount %",FromSalesLine."Line Discount %");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) THEN → IF (ToSalesLine.Quantity <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1166` — `ToSalesLine.VALIDATE("Line Discount Amount",FromSalesLine."Line Discount Amount");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1168` — `ToSalesLine.VALIDATE("Work Type Code",FromSalesLine."Work Type Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF ((ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) AND
             (FromSalesLine."Purchasing Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1172` — `ToSalesLine.VALIDATE("Purchasing Code",FromSalesLine."Purchasing Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type = FromSalesLine.Type::" ") AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1175` — `ToSalesLine.VALIDATE("No.",FromSalesLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") ELSE → IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) THEN → IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1184` — `ToSalesLine.VALIDATE("Line Discount %",FromSalesLine."Line Discount %");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") ELSE → IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) THEN → IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1185-1186` — `ToSalesLine.VALIDATE(
              "Inv. Discount Amount",ROUND(FromSalesLine."Inv. Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") ELSE → IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:1188` — `ToSalesLine.VALIDATE("Unit Cost (LCY)",FromSalesLine."Unit Cost (LCY)");`

---

### Table 1003.UpdateQtyToTransfer

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.LinkJobPlanningLine → Table 1003.UpdateQtyToTransfer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 111.AsmToShipmentExists

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesShptAvail → Table 111.AsmToShipmentExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 910 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT PostedAssembleToOrderLink.AsmExistsForPostedShipmentLine(Rec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table111.txt:629` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table111.txt:630` — `EXIT(PostedAsmHeader.GET(PostedAssembleToOrderLink."Assembly Document No."));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table111.txt:630` — `EXIT(PostedAsmHeader.GET(PostedAssembleToOrderLink."Assembly Document No."));`

---

### Table 113.GetItemLedgEntries

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesInvLinesToDoc → Table 113.GetItemLedgEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 5802 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — IF (SetQuantity) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table113.txt:437` — `TempItemLedgEntry.RESET;`
- **record_write** — IF (SetQuantity) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table113.txt:438` — `TempItemLedgEntry.DELETEALL;`
- **exit** — IF (SetQuantity) THEN → IF (Type <> Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table113.txt:441` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table113.txt:445` — `ValueEntry.SETFILTER("Invoiced Quantity",'<>0');`
- **record_lookup** — IF (ValueEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table113.txt:447-448` — `REPEAT
          ItemLedgEntry.GET(ValueEntry."Item Ledger Entry No.");`

---

### Table 115.GetItemLedgEntries

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Table 115.GetItemLedgEntries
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
  - Evidence: `Table115.txt:390` — `TempItemLedgEntry.RESET;`
- **record_write** — IF (SetQuantity) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table115.txt:391` — `TempItemLedgEntry.DELETEALL;`
- **exit** — IF (SetQuantity) THEN → IF (Type <> Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table115.txt:394` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table115.txt:398` — `ValueEntry.SETFILTER("Invoiced Quantity",'<>0');`
- **record_lookup** — IF (ValueEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table115.txt:400-401` — `REPEAT
          ItemLedgEntry.GET(ValueEntry."Item Ledger Entry No.");`

---

### Table 18.CustBlockedErrorMessage

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Table 18.CheckBlockedCustOnDocs → Table 18.CustBlockedErrorMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table18.txt:1489` — `ERROR(Text006,Action,Cust2."No.",Cust2.Blocked);`

---

### Table 37.AutoReserve

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Table 37.AutoReserve
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **commit** — IF (QtyToReserveBase <> 0) THEN → IF (NOT FullAutoReservation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3336` — `COMMIT;`

---

### Table 37.CheckLocationOnWMS

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Table 37.CheckLocationOnWMS
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 2 |

**Source-level effects by branch**

- **error** — IF (Type = Type::Item) THEN → IF ("Quantity (Base)" <> 0) THEN → CASE ("Document Type") = "Document Type"::Invoice → IF ("Shipment No." = '') THEN → IF (Location.GET("Location Code") AND Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:5170` — `ERROR(Text016,DialogText,FIELDCAPTION("Line No."),"Line No.");`
- **error** — IF (Type = Type::Item) THEN → IF ("Quantity (Base)" <> 0) THEN → CASE ("Document Type") = "Document Type"::"Credit Memo" → IF ("Return Receipt No." = '') THEN → IF (Location.GET("Location Code") AND Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:5176` — `ERROR(Text016,DialogText,FIELDCAPTION("Line No."),"Line No.");`

---

### Table 37.SetSalesHeader

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Table 37.SetSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:2977` — `SalesHeader.TESTFIELD("Currency Factor");`
- **record_lookup** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:2978` — `Currency.GET(SalesHeader."Currency Code");`
- **record_validation** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:2979` — `Currency.TESTFIELD("Amount Rounding Precision");`

---

### Table 904.AsmExistsForSalesLine

- Depth: 3
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Table 37.AsmToOrderExists → Table 904.AsmExistsForSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:958` — `EXIT(FINDFIRST);`

---

### Codeunit 311.RaiseUpdateInterruptedError

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesCrMemoAvail → Codeunit 6620.CheckItemAvailable → Codeunit 311.RaiseUpdateInterruptedError
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:467` — `ERROR(Text000);`

---

### Codeunit 311.SalesLineCheck

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesCrMemoAvail → Codeunit 6620.CheckItemAvailable → Codeunit 311.SalesLineCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.ShowAsmWarningYesNo

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesHeaderAvail → Codeunit 6620.CheckATOItemAvailable → Codeunit 311.ShowAsmWarningYesNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 378.DeleteSalesLines

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 378.SalesCheckIfAnyExtText → Codeunit 378.DeleteSalesLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | DELETE | 1 |
| Table 37 | READ | 5 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:377` — `SalesLine2.SETRANGE("Document Type",SalesLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:378` — `SalesLine2.SETRANGE("Document No.",SalesLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:379` — `SalesLine2.SETRANGE("Attached to Line No.",SalesLine."Line No.");`
- **record_write** — IF (SalesLine2.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:382-383` — `REPEAT
          SalesLine2.DELETE(TRUE);`
- **exit** — IF (SalesLine2.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:385` — `EXIT(TRUE);`

---

### Codeunit 378.ReadLines

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 378.SalesCheckIfAnyExtText → Codeunit 378.ReadLines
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 379.TransferExtendedText → Codeunit 379.GetNewLineNumber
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 379.TransferExtendedText → Codeunit 379.InsertLineNumbers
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CollectItemTrkgPerPstdDocLine → Codeunit 6500.AddTempRecordToSet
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 6500.ExistingExpirationDate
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.SplitSalesDocLinesPerItemTrkg → Codeunit 6620.CalcDistributedQty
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

### Codeunit 6620.CalculateRevSalesLineAmount

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 6620.CalculateRevSalesLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | VALIDATE | 3 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4090` — `SalesLine.VALIDATE("Unit Price",UnitPrice);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4091` — `SalesLine.VALIDATE("Line Discount Amount",LineDiscAmt);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4092` — `SalesLine.VALIDATE("Inv. Discount Amount",InvDiscAmt);`

---

### Codeunit 6620.CalcVAT

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.ReCalcSalesLine → Codeunit 6620.CalcVAT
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.SplitPstdSalesLinesPerILE → Codeunit 6620.CheckUnappliedLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **message** — IF (SkippedLine AND MissingExCostRevLink) THEN → IF (NOT WarningDone) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4642` — `MESSAGE(Text030);`

---

### Codeunit 6620.CopyAsmOrderToAsmOrder

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.HandleAsmAttachedToSalesLine → Codeunit 6620.CopyAsmOrderToAsmOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | MODIFY | 1 |
| Table 900 | READ | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (ToAsmHeaderDocType = -1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4285` — `EXIT;`
- **record_lookup** — IF (BasicAsmOrderCopy) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4288` — `ToAsmHeader.GET(ToAsmHeaderDocType,ToAsmHeaderDocNo)`
- **exit** — IF (BasicAsmOrderCopy) ELSE → IF (ToSalesLine.AsmToOrderExists(FromAsmHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4291` — `EXIT;`
- **record_write** — IF (InclAsmHeader) THEN → IF (BasicAsmOrderCopy) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4300` — `TempToAsmHeader.INSERT;`
- **record_write** — IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) THEN → IF (ToSalesLine."Shipment Date" = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4321` — `ToSalesLine.MODIFY;`

---

### Codeunit 6620.CopySalesExtTextLines

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.CopySalesCrMemoExtTextToDoc → Codeunit 6620.CopySalesExtTextLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3728` — `ToSalesLine2.INSERT;`

---

### Codeunit 6620.GetAsmOrderType

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.HandleAsmAttachedToSalesLine → Codeunit 6620.GetAsmOrderType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (SalesLineDocType IN [SalesLineDocType::Quote,SalesLineDocType::Order,SalesLineDocType::"Blanket Order"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4463` — `EXIT(SalesLineDocType);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4464` — `EXIT(-1);`

---

### Codeunit 6620.GetItem

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.UpdateSalesLine → Codeunit 6620.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

---

### Codeunit 6620.GetSalesDocType

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.SplitPstdSalesLinesPerILE → Codeunit 6620.GetSalesDocType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3868-3871` — `WITH ItemLedgEntry DO
        CASE "Document Type" OF
          "Document Type"::"Sales Shipment":
            EXIT(SalesLine."Document Type"::Order);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3872-3873` — `"Document Type"::"Sales Invoice":
            EXIT(SalesLine."Document Type"::Invoice);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3874-3875` — `"Document Type"::"Sales Credit Memo":
            EXIT(SalesLine."Document Type"::"Credit Memo");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:3876-3877` — `"Document Type"::"Sales Return Receipt":
            EXIT(SalesLine."Document Type"::"Return Order");`

---

### Codeunit 6620.InsertTempItemTrkgEntry

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.SplitSalesDocLinesPerItemTrkg → Codeunit 6620.InsertTempItemTrkgEntry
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.SplitSalesDocLinesPerItemTrkg → Codeunit 6620.IsSplitItemLedgEntry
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

### Codeunit 6620.SetDefaultValuesToSalesLine

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.UpdateSalesLine → Codeunit 6620.SetDefaultValuesToSalesLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.UpdateRevSalesLineAmount

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.SplitPstdSalesLinesPerILE → Codeunit 6620.UpdateRevSalesLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF ((OrgQtyBase = 0) OR (SalesLine.Quantity = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4060` — `EXIT;`

---

### Codeunit 903.Reopen

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 414.Reopen → Codeunit 414.ReopenATOs → Codeunit 903.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit903.txt:54-56` — `WITH AssemblyHeader DO BEGIN
        IF Status = Status::Open THEN
          EXIT;`

---

### Codeunit 99000831.UpdateOrderTracking

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 99000831.UpdateOrderTracking
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | DELETE | 2 |
| Table 337 | MODIFY | 1 |
| Table 337 | READ | 1 |
| Table 32 | REF | 1 |
| Table 337 | VALIDATE | 1 |
| Table 337 | WRITE | 3 |

**Source-level effects by branch**

- **record_write** — IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:837` — `ReservEntry.DELETE;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:840` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:845` — `SurplusEntry.TESTFIELD("Entry No.",0);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:846` — `TempReservEntry.TESTFIELD("Item No.",Item."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:851` — `TempReservEntry.DELETE;`
- **record_write** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (ReservEntry."Quantity (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:854` — `ReservEntry.DELETE`
- **record_validation** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (ReservEntry."Quantity (Base)" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:856` — `ReservEntry.VALIDATE("Quantity (Base)");`
- **record_write** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (ReservEntry."Quantity (Base)" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:857` — `ReservEntry.MODIFY;`
- **record_write** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (NOT TempReservEntry.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:861` — `TempReservEntry.MODIFY;`

---

### Codeunit 99000832.ReservQuantity

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Table 37.AutoReserve → Codeunit 99000832.ReservQuantity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000845.AutoReserve

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Table 37.AutoReserve → Codeunit 99000845.AutoReserve
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 3 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1204` — `CalcReservEntry.TESTFIELD("Source Type");`
- **exit** — IF (StopReservation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1226` — `EXIT;`
- **exit** — IF (RemainingQtyToReserveBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1244` — `EXIT;`

---

### Codeunit 99000845.DeleteReservEntries

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 99000845.DeleteReservEntries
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

### Codeunit 99000845.SetSalesLine

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 99000845.SetSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:125` — `TempTrackingSpecification.DELETEALL;`

---

### Page 343.SalesHeaderShowWarning

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCreditLimit → Codeunit 312.SalesHeaderCheck → Page 343.SalesHeaderShowWarning
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:205` — `SalesSetup.GET;`
- **exit** — IF (SalesSetup."Credit Warnings" =
         SalesSetup."Credit Warnings"::"No Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:209` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:229` — `CustRec.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:230` — `CustRec.GET(SalesHeader."Bill-to Customer No.");`
- **exit** — IF (CustRec."Cr. Limit Parent Customer No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:232` — `EXIT(ShowWarningCrLimitGroup(SalesHeader."Bill-to Customer No.",CustRec."Cr. Limit Parent Customer No.",NewOrderAmountLCY,0,TRUE))`
- **exit** — IF (CustRec."Cr. Limit Parent Customer No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:234` — `EXIT(ShowWarning(SalesHeader."Bill-to Customer No.",NewOrderAmountLCY,0,TRUE));`

---

### Table 113.FilterPstdDocLineValueEntries

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesInvLinesToDoc → Table 113.GetItemLedgEntries → Table 113.FilterPstdDocLineValueEntries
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
  - Evidence: `Table113.txt:461` — `ValueEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table113.txt:462` — `ValueEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table113.txt:463` — `ValueEntry.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table113.txt:464` — `ValueEntry.SETRANGE("Document Type",ValueEntry."Document Type"::"Sales Invoice");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table113.txt:465` — `ValueEntry.SETRANGE("Document Line No.","Line No.");`

---

### Table 115.FilterPstdDocLineValueEntries

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Table 115.GetItemLedgEntries → Table 115.FilterPstdDocLineValueEntries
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
  - Evidence: `Table115.txt:414` — `ValueEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table115.txt:415` — `ValueEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table115.txt:416` — `ValueEntry.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table115.txt:417` — `ValueEntry.SETRANGE("Document Type",ValueEntry."Document Type"::"Sales Credit Memo");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table115.txt:418` — `ValueEntry.SETRANGE("Document Line No.","Line No.");`

---

### Table 14.GetRequirementText

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Table 37.CheckLocationOnWMS → Table 14.GetRequirementText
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.ReCalcSalesLine → Table 330.ExchangeAmtFCYToLCY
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.ReCalcSalesLine → Table 330.ExchangeAmtLCYToFCY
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Table 337.UpdateItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.GetUnitCost

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.UpdateSalesLine → Table 37.GetUnitCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.IsShipment

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Table 37.IsShipment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4604` — `EXIT(SignedXX("Quantity (Base)") < 0);`

---

### Table 37.ShowReservation

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Table 37.AutoReserve → Table 37.ShowReservation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.UpdateWithWarehouseShip

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.UpdateSalesLine → Table 37.UpdateWithWarehouseShip
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 4.InitRoundingPrecision

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.InitCurrency → Table 4.InitRoundingPrecision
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

### Table 904.ATOCopyCheckAvailShowWarning

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesHeaderAvail → Codeunit 6620.CheckATOItemAvailable → Table 904.ATOCopyCheckAvailShowWarning
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (SalesLine."Qty. to Assemble to Order" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:791` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:793` — `SalesSetup.GET;`
- **exit** — IF (NOT SalesSetup."Stockout Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:795` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:800` — `TempAsmHeader.INSERT;`
- **exit** — IF (NOT Recalculate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:803` — `EXIT(TransAvailAsmLinesToAsmLines(FromAsmHeader,TempAsmHeader,TempAsmLine,TRUE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:804` — `EXIT(TransAvailBOMCompToAsmLines(TempAsmHeader,TempAsmLine));`

---

### Table 904.PstdATOCopyCheckAvailShowWarn

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesShptAvail → Codeunit 6620.CheckPostedATOItemAvailable → Table 904.PstdATOCopyCheckAvailShowWarn
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (SalesLine."Qty. to Assemble to Order" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:812` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:814` — `SalesSetup.GET;`
- **exit** — IF (NOT SalesSetup."Stockout Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:816` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:821` — `TempAsmHeader.INSERT;`
- **exit** — IF (NOT Recalculate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:824` — `EXIT(TransAvailPstdAsmLnsToAsmLns(FromPostedAsmHeader,TempAsmHeader,TempAsmLine));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:825` — `EXIT(TransAvailBOMCompToAsmLines(TempAsmHeader,TempAsmLine));`

---

### Table 914.AsmExistsForPostedShipmentLine

- Depth: 4
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesShptAvail → Table 111.AsmToShipmentExists → Table 914.AsmExistsForPostedShipmentLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table914.txt:59` — `EXIT(FINDFIRST);`

---

### Codeunit 311.SalesLineShowWarning

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesCrMemoAvail → Codeunit 6620.CheckItemAvailable → Codeunit 311.SalesLineCheck → Codeunit 311.SalesLineShowWarning
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 2 |
| Table 79 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (SalesLine."Drop Shipment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:121` — `EXIT(FALSE);`
- **exit** — IF (SalesLine.IsServiceItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:123` — `EXIT(FALSE);`
- **exit** — IF (SalesLine.FullQtyIsForAsmToOrder) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:125` — `EXIT(FALSE);`
- **exit** — IF (NOT ShowWarningForThisItem(SalesLine."No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:127` — `EXIT(FALSE);`
- **record_lookup** — IF (OldSalesLine.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:132` — `CompanyInfo.GET;`
- **record_calculation** — IF (OldSalesLine.FIND) THEN → IF ((OldSalesLine."Document Type" = OldSalesLine."Document Type"::Order) AND
           (OldSalesLine."No." = SalesLine."No.") AND
           (OldSalesLine."Variant Code" = SalesLine."Variant Code") AND
           (OldSalesLine."Location Code" = SalesLine."Location Code") AND
           (OldSalesLine."Bin Code" = SalesLine."Bin Code") AND
           NOT OldSalesLine."Drop Shipment" AND
           (OldSalesLine."Shipment Date" <= LookAheadDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:146` — `OldSalesLine.CALCFIELDS("Reserved Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:155-165` — `EXIT(
        ShowWarning(
          SalesLine."No.",
          SalesLine."Variant Code",
          SalesLine."Location Code",
          SalesLine."Unit of Measure Code",
          SalesLine."Qty. per Unit of Measure",
          -SalesLine."Outstanding Quantity",
          OldItemNetChange,
          SalesLine."Shipment Date",
          OldSalesLine."Shipment Date",Recalculate));`

---

### Codeunit 311.ShowAndHandleAvailabilityPage

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesCrMemoAvail → Codeunit 6620.CheckItemAvailable → Codeunit 311.SalesLineCheck → Codeunit 311.ShowAndHandleAvailabilityPage
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT GUIALLOWED) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:486` — `EXIT(FALSE);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:495` — `COMMIT;`

---

### Codeunit 5402.GetQtyPerUnitOfMeasure

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.UpdateSalesLine → Table 37.GetUnitCost → Codeunit 5402.GetQtyPerUnitOfMeasure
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

### Codeunit 6500.GetLotSNDataSet

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 6500.ExistingExpirationDate → Codeunit 6500.GetLotSNDataSet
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Table 337.UpdateItemTracking → Codeunit 6500.ItemTrackingOption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.RetrieveAppliedExpirationDate

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CollectItemTrkgPerPstdDocLine → Codeunit 6500.AddTempRecordToSet → Codeunit 6500.RetrieveAppliedExpirationDate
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 6500.ExistingExpirationDate → Codeunit 6520.SpecificTracking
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

### Codeunit 6620.CheckAsmOrderAvailability

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.HandleAsmAttachedToSalesLine → Codeunit 6620.CopyAsmOrderToAsmOrder → Codeunit 6620.CheckAsmOrderAvailability
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | READ | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4580` — `TempToAsmHeader.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4595` — `TempToAsmLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4599` — `TempToAsmLine.DELETEALL;`

---

### Codeunit 6620.CreateToAsmLines

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.HandleAsmAttachedToSalesLine → Codeunit 6620.CopyAsmOrderToAsmOrder → Codeunit 6620.CreateToAsmLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | INSERT | 1 |
| Table 901 | MODIFY | 1 |
| Table 901 | READ | 2 |
| Table 901 | VALIDATE | 10 |
| Table 901 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (AvailabilityCheck) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4513` — `TempToAsmHeader.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4521` — `ToAssemblyLine.INSERT(NOT AvailabilityCheck);`
- **record_validation** — IF (AvailabilityCheck) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4530` — `ToAssemblyLine.VALIDATE(Type,FromAsmLine.Type);`
- **record_validation** — IF (AvailabilityCheck) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4531` — `ToAssemblyLine.VALIDATE("No.",FromAsmLine."No.");`
- **record_validation** — IF (AvailabilityCheck) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4532` — `ToAssemblyLine.VALIDATE("Resource Usage Type",FromAsmLine."Resource Usage Type");`
- **record_validation** — IF (AvailabilityCheck) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4533` — `ToAssemblyLine.VALIDATE("Unit of Measure Code",FromAsmLine."Unit of Measure Code");`
- **record_validation** — IF (AvailabilityCheck) ELSE → IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4535` — `ToAssemblyLine.VALIDATE("Quantity per",FromAsmLine."Quantity per");`
- **record_validation** — IF (AvailabilityCheck) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4536` — `ToAssemblyLine.VALIDATE(Quantity,GetAppliedQuantityForAsmLine(BasicAsmOrderCopy,ToAsmHeader,FromAsmLine,ToSalesLine));`
- **record_validation** — IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4546` — `ToAssemblyLine.VALIDATE("Unit Cost",FromAsmLine."Unit Cost");`
- **record_validation** — IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4555` — `ToAssemblyLine.VALIDATE("Quantity to Consume",ToAsmHeader."Quantity to Assemble" * FromAsmLine."Quantity per");`
- **record_validation** — IF (ToAssemblyLine.Type = ToAssemblyLine.Type::Item) THEN → IF (AvailabilityCheck) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4562` — `ToAssemblyLine.VALIDATE("Location Code",FromAsmLine."Location Code");`
- **record_validation** — IF (ToAssemblyLine.Type = ToAssemblyLine.Type::Item) THEN → IF (AvailabilityCheck) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4563` — `ToAssemblyLine.VALIDATE("Variant Code",FromAsmLine."Variant Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4566` — `ToAssemblyLine.MODIFY(NOT AvailabilityCheck);`

---

### Codeunit 6620.ProcessToAsmHeader

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.HandleAsmAttachedToSalesLine → Codeunit 6620.CopyAsmOrderToAsmOrder → Codeunit 6620.ProcessToAsmHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 904.Reopen

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 414.Reopen → Codeunit 414.ReopenATOs → Codeunit 903.Reopen → Codeunit 904.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | MODIFY | 1 |
| Table 7325 | MODIFY | 1 |
| Table 5765 | READ | 8 |
| Table 7325 | READ | 5 |
| Table 901 | REF | 1 |
| Table 5765 | WRITE | 1 |
| Table 7325 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:57` — `WhseRqst.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:58` — `WhseRqst.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:59` — `WhseRqst.SETRANGE(Type,WhseRqst.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:60` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Assembly Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:61` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:62` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:63` — `WhseRqst.SETRANGE("Document Status",Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:68` — `WhseRqst.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:71` — `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Assembly);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:72` — `WhsePickRqst.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:73` — `WhsePickRqst.SETRANGE(Status,Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit904.txt:77` — `WhsePickRqst.MODIFY;`

---

### Codeunit 905.ShowAvailability

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesHeaderAvail → Codeunit 6620.CheckATOItemAvailable → Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 905 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:515` — `AssemblySetup.GET;`
- **exit** — IF (NOT GUIALLOWED OR
         TempAssemblyLine.ISEMPTY OR
         (NOT AssemblySetup."Stockout Warning" AND NOT ShowPageEvenIfEnoughComponentsAvailable) OR
         NOT GetWarningMode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:521` — `EXIT(FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:522` — `TmpAssemblyHeader.TESTFIELD("Item No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:523` — `Item.GET(TmpAssemblyHeader."Item No.");`

---

### Codeunit 99000778.DerivePlanningFilter

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 99000845.DeleteReservEntries → Codeunit 99000778.DerivePlanningFilter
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 99000845.SetSalesLine → Codeunit 99000830.SignFactor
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

### Codeunit 99000831.GetItem

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 99000831.UpdateOrderTracking → Codeunit 99000831.GetItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:884` — `Item.GET(ItemNo);`

---

### Codeunit 99000845.AutoReserveOneLine

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1259` — `CalcReservEntry.TESTFIELD("Source Type");`
- **exit** — IF (RemainingQtyToReserveBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1262` — `EXIT;`

---

### Codeunit 99000845.AutoTrack

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack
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

### Codeunit 99000845.CalculateRemainingQty

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.CalculateRemainingQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | READ | 1 |
| Table 246 | READ | 1 |
| Table 37 | READ | 1 |
| Table 39 | READ | 1 |
| Table 5406 | READ | 1 |
| Table 5407 | READ | 1 |
| Table 5741 | READ | 2 |
| Table 5902 | READ | 1 |
| Table 900 | READ | 1 |
| Table 901 | READ | 1 |
| Table 99000829 | READ | 1 |
| Table 1003 | REF | 1 |
| Table 246 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2070` — `CalcReservEntry.TESTFIELD("Source Type");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2075` — `ForSalesLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Requisition Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2081` — `ForReqLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2087` — `ForPurchLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2093` — `ForProdOrderLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2099` — `ForProdOrderComp.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2105` — `ForAssemblyHeader.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2111` — `ForAssemblyLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Planning Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2117` — `ForPlanningComponent.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Transfer Line" → CASE (CalcReservEntry."Source Subtype") = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2125` — `ForTransLine.CALCFIELDS("Reserved Quantity Outbnd.","Reserved Qty. Outbnd. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Transfer Line" → CASE (CalcReservEntry."Source Subtype") = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2131` — `ForTransLine.CALCFIELDS("Reserved Quantity Inbnd.","Reserved Qty. Inbnd. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2138` — `ForServiceLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Job Planning Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2144` — `ForJobPlanningLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **error** — CASE (CalcReservEntry."Source Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2149` — `ERROR(Text003);`

---

### Codeunit 99000845.CallCalcReservedQtyOnPick

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 99000845.SetSalesLine → Codeunit 99000845.CallCalcReservedQtyOnPick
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 99000845.SetSalesLine → Codeunit 99000845.GetItemSetup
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

### Codeunit 99000845.MatchSurplus

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 99000831.UpdateOrderTracking → Codeunit 99000845.MatchSurplus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | DELETE | 1 |
| Table 337 | MODIFY | 1 |
| Table 337 | READ | 13 |
| Table 337 | VALIDATE | 1 |
| Table 337 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (QtyToTrack = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2641` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2644-2646` — `SurplusEntry.SETCURRENTKEY(
        "Item No.","Variant Code","Location Code","Reservation Status",
        "Shipment Date","Expected Receipt Date","Serial No.","Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2647` — `SurplusEntry.SETRANGE("Item No.",ReservEntry."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2648` — `SurplusEntry.SETRANGE("Variant Code",ReservEntry."Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2649` — `SurplusEntry.SETRANGE("Location Code",ReservEntry."Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2650` — `SurplusEntry.SETRANGE("Reservation Status",SurplusEntry."Reservation Status"::Surplus);`
- **record_filter** — IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2655` — `SurplusEntry.SETFILTER("Expected Receipt Date",GetAvailabilityFilter2(AvailabilityDate,SearchForSupply));`
- **record_filter** — IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2656` — `SurplusEntry.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — IF (SearchForSupply) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2661` — `SurplusEntry.SETFILTER("Shipment Date",GetAvailabilityFilter2(AvailabilityDate,SearchForSupply));`
- **record_filter** — IF (SearchForSupply) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2662` — `SurplusEntry.SETFILTER("Quantity (Base)",'<0')`
- **record_filter** — IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2665` — `SurplusEntry.SETFILTER("Lot No.",GetFieldFilter);`
- **record_filter** — IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2667` — `SurplusEntry.SETFILTER("Serial No.",GetFieldFilter);`
- **record_write** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2677` — `SurplusEntry.DELETE;`
- **record_validation** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2681` — `SurplusEntry.VALIDATE("Quantity (Base)",SurplusEntry."Quantity (Base)" + QtyToTrack);`
- **record_write** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2682` — `SurplusEntry.MODIFY;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2690` — `EXIT(QtyToTrack);`

---

### Codeunit 99000845.SetPointerFilter

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SetPointerFilter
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

### Codeunit 99000845.SetValueArray

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.SetValueArray
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — CASE (EntryStatus) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2457` — `EXIT(15);`
- **exit** — CASE (EntryStatus) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2479` — `EXIT(18);`
- **exit** — CASE (EntryStatus) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2486` — `EXIT(3);`
- **exit** — CASE (EntryStatus) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2492` — `EXIT(2);`

---

### Codeunit 99000845.SourceQuantity

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2785` — `EXIT(GetSourceRecordValue(ReservEntry,SetAsCurrent,0));`

---

### Page 343.SalesLineAmount

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCreditLimit → Codeunit 312.SalesHeaderCheck → Page 343.SalesHeaderShowWarning → Page 343.SalesLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:334` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:335` — `SalesLine.SETRANGE("Document Type",DocType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:336` — `SalesLine.SETRANGE("Document No.",DocNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:337` — `SalesLine.CALCSUMS("Outstanding Amount (LCY)","Shipped Not Invoiced (LCY)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page343.txt:338` — `EXIT(SalesLine."Outstanding Amount (LCY)" + SalesLine."Shipped Not Invoiced (LCY)");`

---

### Page 343.ShowWarning

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCreditLimit → Codeunit 312.SalesHeaderCheck → Page 343.SalesHeaderShowWarning → Page 343.ShowWarning
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (NewCustNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:355` — `EXIT;`
- **exit** — IF (SalesSetup."Credit Warnings" IN
         [SalesSetup."Credit Warnings"::"Both Warnings",
          SalesSetup."Credit Warnings"::"Credit Limit"]) THEN → IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:369` — `ExitValue := 1;`
- **exit** — IF (CheckOverDueBalance AND
         (SalesSetup."Credit Warnings" IN
          [SalesSetup."Credit Warnings"::"Both Warnings",
           SalesSetup."Credit Warnings"::"Overdue Balance"])) THEN → IF ("Balance Due (LCY)" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:378` — `ExitValue := ExitValue + 2;`
- **exit** — IF (ExitValue > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:390` — `EXIT(TRUE);`

---

### Page 343.ShowWarningCrLimitGroup

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCreditLimit → Codeunit 312.SalesHeaderCheck → Page 343.SalesHeaderShowWarning → Page 343.ShowWarningCrLimitGroup
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 6 |

**Source-level effects by branch**

- **exit** — IF (NewCustNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:454` — `EXIT;`
- **record_filter** — IF (SalesSetup."Credit Warnings" IN
         [SalesSetup."Credit Warnings"::"Both Warnings",
          SalesSetup."Credit Warnings"::"Credit Limit"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:467` — `CustRec.RESET;`
- **record_filter** — IF (SalesSetup."Credit Warnings" IN
         [SalesSetup."Credit Warnings"::"Both Warnings",
          SalesSetup."Credit Warnings"::"Credit Limit"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:468` — `CustRec.SETFILTER(CustRec."Cr. Limit Parent Customer No.", CustNo);`
- **exit** — IF (SalesSetup."Credit Warnings" IN
         [SalesSetup."Credit Warnings"::"Both Warnings",
          SalesSetup."Credit Warnings"::"Credit Limit"]) THEN → IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:476` — `ExitValue := 1;`
- **record_filter** — IF (CheckOverDueBalance AND
         (SalesSetup."Credit Warnings" IN
          [SalesSetup."Credit Warnings"::"Both Warnings",
           SalesSetup."Credit Warnings"::"Overdue Balance"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:483` — `CustRec.RESET;`
- **record_filter** — IF (CheckOverDueBalance AND
         (SalesSetup."Credit Warnings" IN
          [SalesSetup."Credit Warnings"::"Both Warnings",
           SalesSetup."Credit Warnings"::"Overdue Balance"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:484` — `CustRec.SETFILTER(CustRec."Cr. Limit Parent Customer No.", CustNo);`
- **exit** — IF (CheckOverDueBalance AND
         (SalesSetup."Credit Warnings" IN
          [SalesSetup."Credit Warnings"::"Both Warnings",
           SalesSetup."Credit Warnings"::"Overdue Balance"])) THEN → IF (CustRec."Balance Due (LCY)" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:490` — `ExitValue := ExitValue + 2;`
- **exit** — IF (ExitValue > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page343.txt:502` — `EXIT(TRUE);`

---

### Page 498.SetSalesLine

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Table 37.AutoReserve → Table 37.ShowReservation → Page 498.SetSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page498.txt:344` — `CurrentSalesLine.TESTFIELD("Job No.",'');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page498.txt:345` — `CurrentSalesLine.TESTFIELD("Drop Shipment",FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page498.txt:346` — `CurrentSalesLine.TESTFIELD(Type,CurrentSalesLine.Type::Item);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page498.txt:347` — `CurrentSalesLine.TESTFIELD("Shipment Date");`

---

### Table 14.RequireReceive

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.UpdateSalesLine → Table 37.UpdateWithWarehouseShip → Table 14.RequireReceive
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.UpdateSalesLine → Table 37.UpdateWithWarehouseShip → Table 14.RequireShipment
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
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6620.ReCalcSalesLine → Table 330.ExchangeAmtFCYToLCY → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.GetItem

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.UpdateSalesLine → Table 37.GetUnitCost → Table 37.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ("No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3002` — `Item.GET("No.");`

---

### Table 37.GetSKU

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.UpdateSalesLine → Table 37.GetUnitCost → Table 37.GetSKU
- Object origin: MODIFIED_STANDARD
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
  - Evidence: `Table37.txt:3599` — `EXIT(TRUE);`
- **exit** — IF (SKU.GET("Location Code","No.","Variant Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3601` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:3603` — `EXIT(FALSE);`

---

### Table 37.InitOutstanding

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.UpdateSalesLine → Codeunit 6620.SetDefaultValuesToSalesLine → Table 37.InitOutstanding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.InitQtyToReceive

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.UpdateSalesLine → Codeunit 6620.SetDefaultValuesToSalesLine → Table 37.InitQtyToReceive
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.InitQtyToShip

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.UpdateSalesLine → Codeunit 6620.SetDefaultValuesToSalesLine → Table 37.InitQtyToShip
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.SetDefaultQuantity

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.UpdateSalesLine → Table 37.UpdateWithWarehouseShip → Table 37.SetDefaultQuantity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.SignedXX

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesCrMemoLinesToDoc → Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Table 37.IsShipment → Table 37.SignedXX
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — CASE ("Document Type") = "Document Type"::Quote,
        "Document Type"::Order,
        "Document Type"::Invoice,
        "Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3426` — `EXIT(-Value);`
- **exit** — CASE ("Document Type") = "Document Type"::"Return Order",
        "Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3429` — `EXIT(Value);`

---

### Table 900.ShowDueDateBeforeWorkDateMsg

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.HandleAsmAttachedToSalesLine → Codeunit 6620.CopyAsmOrderToAsmOrder → Table 900.ShowDueDateBeforeWorkDateMsg
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table900.txt:1276` — `EXIT;`

---

### Table 904.InsertAsmHeader

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CopySalesLine → Codeunit 6620.HandleAsmAttachedToSalesLine → Codeunit 6620.CopyAsmOrderToAsmOrder → Table 904.InsertAsmHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | INSERT | 1 |
| Table 900 | VALIDATE | 2 |
| Table 900 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:239` — `AsmHeader.VALIDATE("Document Type",NewDocType);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:240` — `AsmHeader.VALIDATE("No.",NewDocNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:241` — `AsmHeader.INSERT(TRUE);`

---

### Table 904.SalesLineCheckAvailShowWarning

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesCrMemoAvail → Codeunit 6620.CheckItemAvailable → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 901 | READ | 3 |

**Source-level effects by branch**

- **exit** — IF (SalesLine."Qty. to Assemble to Order" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:766` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:768` — `SalesSetup.GET;`
- **exit** — IF (NOT SalesSetup."Stockout Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:770` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:777` — `TempAsmHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:779` — `AsmLine.SETRANGE("Document Type",AsmHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:780` — `AsmLine.SETRANGE("Document No.",AsmHeader."No.");`
- **exit** — IF (SalesLine.AsmToOrderExists(AsmHeader) AND NOT AsmLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:782` — `EXIT(TransAvailAsmLinesToAsmLines(AsmHeader,TempAsmHeader,TempAsmLine,FALSE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:783` — `EXIT(TransAvailBOMCompToAsmLines(TempAsmHeader,TempAsmLine));`

---

### Table 904.TransAvailAsmLinesToAsmLines

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesHeaderAvail → Codeunit 6620.CheckATOItemAvailable → Table 904.ATOCopyCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | INSERT | 1 |
| Table 901 | READ | 5 |
| Table 901 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:849` — `FromAsmLine.SETRANGE("Document Type",FromAsmHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:850` — `FromAsmLine.SETRANGE("Document No.",FromAsmHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:851` — `FromAsmLine.SETRANGE(Type,FromAsmLine.Type::Item);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:864` — `ToAsmLine.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:867` — `EXIT(ShowAsmWarning);`

---

### Table 904.TransAvailBOMCompToAsmLines

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesHeaderAvail → Codeunit 6620.CheckATOItemAvailable → Table 904.ATOCopyCheckAvailShowWarning → Table 904.TransAvailBOMCompToAsmLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | INSERT | 1 |
| Table 90 | READ | 4 |
| Table 901 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:875` — `BOMComponent.SETRANGE("Parent Item No.",ToAsmHeader."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:876` — `BOMComponent.SETRANGE(Type,BOMComponent.Type::Item);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:887` — `ToAsmLine.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:890` — `EXIT(ShowAsmWarning);`

---

### Table 904.TransAvailPstdAsmLnsToAsmLns

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesShptAvail → Codeunit 6620.CheckPostedATOItemAvailable → Table 904.PstdATOCopyCheckAvailShowWarn → Table 904.TransAvailPstdAsmLnsToAsmLns
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | INSERT | 1 |
| Table 911 | READ | 4 |
| Table 901 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:898` — `FromPostedAsmLine.SETRANGE("Document No.",FromPostedAsmHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:899` — `FromPostedAsmLine.SETRANGE(Type,FromPostedAsmLine.Type::Item);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:908` — `ToAsmLine.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:911` — `EXIT(ShowAsmWarning);`

---

### Table 904.TransAvailSalesLineToAsmHeader

- Depth: 5
- Call path: Report 50260 → Codeunit 6620.CopySalesDoc → Codeunit 6620.CheckCopyFromSalesHeaderAvail → Codeunit 6620.CheckATOItemAvailable → Table 904.ATOCopyCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Report 50260.LookupDocNo

CASE condition: DocType
- Source: Report50260.txt:242
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)
- Source: Report50260.txt:252
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy…
    - Unresolved incoming values: SalesHeader."Document Type", DocType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')
- Source: Report50260.txt:257
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Sell-to Customer No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (SalesHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = True
    - Unresolved incoming values: DocNo, SalesHeader."Sell-to Customer No."
  - Incoming path 2: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (SalesHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = False
    - Unresolved incoming values: DocNo, SalesHeader."Sell-to Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesHeader.SETCURRENTKEY("Document Type","Sell-to Customer No.")
- Source: Report50260.txt:258
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (SalesHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = True -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True
  - Incoming path 2: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (SalesHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = False -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesHeader.FIND('=><')
- Source: Report50260.txt:260
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (SalesHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = True -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesHeader.SETCURRENTKEY("Document Type","Sell-to Customer No.")) = True
  - Incoming path 2: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (SalesHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = False -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesHeader.SETCURRENTKEY("Document Type","Sell-to Customer No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,FromSalesHeader) = ACTION::LookupOK
- Source: Report50260.txt:262
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (SalesHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = True -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesHeader.SETCURRENTKEY("Document Type","Sell-to Customer No.")) = True -> IF (FromSalesHeader.FIND('=><')) = True
    - Unresolved incoming values: FromSalesHeader, ACTION
  - Incoming path 2: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (SalesHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = False -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesHeader.SETCURRENTKEY("Document Type","Sell-to Customer No.")) = True -> IF (FromSalesHeader.FIND('=><')) = True
    - Unresolved incoming values: FromSalesHeader, ACTION
  - Incoming path 3: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (SalesHeader."Document Type" = CopyDocMgt.SalesHeaderDocType(DocType)) = True -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesHeader.SETCURRENTKEY("Document Type","Sell-to Customer No.")) = True -> IF (FromSalesHeader.FIND('=><')) = False
    - Unresolved incoming values: FromSalesHeader, ACTION
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')
- Source: Report50260.txt:268
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Sell-to Customer No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Shipment")
    - Unresolved incoming values: DocNo, SalesHeader."Sell-to Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesShptHeader.SETCURRENTKEY("Sell-to Customer No.")
- Source: Report50260.txt:269
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Shipment") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesShptHeader.FIND('=><')
- Source: Report50260.txt:271
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Shipment") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesShptHeader.SETCURRENTKEY("Sell-to Customer No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,FromSalesShptHeader) = ACTION::LookupOK
- Source: Report50260.txt:273
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Shipment") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesShptHeader.SETCURRENTKEY("Sell-to Customer No.")) = True -> IF (FromSalesShptHeader.FIND('=><')) = True
    - Unresolved incoming values: FromSalesShptHeader, ACTION
  - Incoming path 2: CASE DocType IN (DocType::"Posted Shipment") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesShptHeader.SETCURRENTKEY("Sell-to Customer No.")) = True -> IF (FromSalesShptHeader.FIND('=><')) = False
    - Unresolved incoming values: FromSalesShptHeader, ACTION
  - Incoming path 3: CASE DocType IN (DocType::"Posted Shipment") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesShptHeader.SETCURRENTKEY("Sell-to Customer No.")) = False
    - Unresolved incoming values: FromSalesShptHeader, ACTION
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')
- Source: Report50260.txt:279
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Sell-to Customer No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Invoice")
    - Unresolved incoming values: DocNo, SalesHeader."Sell-to Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesInvHeader.SETCURRENTKEY("Sell-to Customer No.")
- Source: Report50260.txt:280
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Invoice") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesInvHeader.FIND('=><')
- Source: Report50260.txt:282
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Invoice") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesInvHeader.SETCURRENTKEY("Sell-to Customer No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,FromSalesInvHeader) = ACTION::LookupOK
- Source: Report50260.txt:284
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Invoice") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesInvHeader.SETCURRENTKEY("Sell-to Customer No.")) = True -> IF (FromSalesInvHeader.FIND('=><')) = True
    - Unresolved incoming values: FromSalesInvHeader, ACTION
  - Incoming path 2: CASE DocType IN (DocType::"Posted Invoice") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesInvHeader.SETCURRENTKEY("Sell-to Customer No.")) = True -> IF (FromSalesInvHeader.FIND('=><')) = False
    - Unresolved incoming values: FromSalesInvHeader, ACTION
  - Incoming path 3: CASE DocType IN (DocType::"Posted Invoice") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesInvHeader.SETCURRENTKEY("Sell-to Customer No.")) = False
    - Unresolved incoming values: FromSalesInvHeader, ACTION
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')
- Source: Report50260.txt:290
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Sell-to Customer No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Return Receipt")
    - Unresolved incoming values: DocNo, SalesHeader."Sell-to Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReturnRcptHeader.SETCURRENTKEY("Sell-to Customer No.")
- Source: Report50260.txt:291
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Return Receipt") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReturnRcptHeader.FIND('=><')
- Source: Report50260.txt:293
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Return Receipt") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromReturnRcptHeader.SETCURRENTKEY("Sell-to Customer No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,FromReturnRcptHeader) = ACTION::LookupOK
- Source: Report50260.txt:295
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Return Receipt") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromReturnRcptHeader.SETCURRENTKEY("Sell-to Customer No.")) = True -> IF (FromReturnRcptHeader.FIND('=><')) = True
    - Unresolved incoming values: FromReturnRcptHeader, ACTION
  - Incoming path 2: CASE DocType IN (DocType::"Posted Return Receipt") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromReturnRcptHeader.SETCURRENTKEY("Sell-to Customer No.")) = True -> IF (FromReturnRcptHeader.FIND('=><')) = False
    - Unresolved incoming values: FromReturnRcptHeader, ACTION
  - Incoming path 3: CASE DocType IN (DocType::"Posted Return Receipt") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromReturnRcptHeader.SETCURRENTKEY("Sell-to Customer No.")) = False
    - Unresolved incoming values: FromReturnRcptHeader, ACTION
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')
- Source: Report50260.txt:301
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Sell-to Customer No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Credit Memo")
    - Unresolved incoming values: DocNo, SalesHeader."Sell-to Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesCrMemoHeader.SETCURRENTKEY("Sell-to Customer No.")
- Source: Report50260.txt:302
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Credit Memo") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesCrMemoHeader.FIND('=><')
- Source: Report50260.txt:304
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Credit Memo") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesCrMemoHeader.SETCURRENTKEY("Sell-to Customer No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,FromSalesCrMemoHeader) = ACTION::LookupOK
- Source: Report50260.txt:306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Credit Memo") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesCrMemoHeader.SETCURRENTKEY("Sell-to Customer No.")) = True -> IF (FromSalesCrMemoHeader.FIND('=><')) = True
    - Unresolved incoming values: FromSalesCrMemoHeader, ACTION
  - Incoming path 2: CASE DocType IN (DocType::"Posted Credit Memo") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesCrMemoHeader.SETCURRENTKEY("Sell-to Customer No.")) = True -> IF (FromSalesCrMemoHeader.FIND('=><')) = False
    - Unresolved incoming values: FromSalesCrMemoHeader, ACTION
  - Incoming path 3: CASE DocType IN (DocType::"Posted Credit Memo") -> IF ((DocNo = '') AND (SalesHeader."Sell-to Customer No." <> '')) = True -> IF (FromSalesCrMemoHeader.SETCURRENTKEY("Sell-to Customer No.")) = False
    - Unresolved incoming values: FromSalesCrMemoHeader, ACTION
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50260.ValidateDocNo

IF condition: DocNo = ''
- Source: Report50260.txt:177
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesHeader."No." = ''
- Source: Report50260.txt:180
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo = '') = False
    - Unresolved incoming values: FromSalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DocType
- Source: Report50260.txt:182
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" IN                    [SalesHeader."Document Type"::"Return Order",SalesHeader."Document Type"::"Credit Memo"]
- Source: Report50260.txt:194
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo = '') = False -> IF (FromSalesHeader."No." = '') = True -> CASE DocType IN (DocType::"Posted Shipment")
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" IN                    [SalesHeader."Document Type"::Order,SalesHeader."Document Type"::Invoice]
- Source: Report50260.txt:210
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo = '') = False -> IF (FromSalesHeader."No." = '') = True -> CASE DocType IN (DocType::"Posted Return Receipt")
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesDoc

IF condition: FromDocNo = ''
- Source: Codeunit6620.txt:189
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromDocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromDocType
- Source: Codeunit6620.txt:194
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: Codeunit6620.txt:206
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp…
    - Unresolved incoming values: MoveNegLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "No.")
- Source: Codeunit6620.txt:208
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - FromSalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True
    - Unresolved incoming values: FromSalesHeader."Document Type", FromSalesHeader."No."
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = False
    - Unresolved incoming values: FromSalesHeader."Document Type", FromSalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <= "Document Type"::Invoice
- Source: Codeunit6620.txt:213
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: Codeunit6620.txt:220
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: Codeunit6620.txt:228
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Shipment")
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <= "Document Type"::Invoice
- Source: Codeunit6620.txt:240
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Invoice")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: Codeunit6620.txt:243
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Invoice") -> IF ("Document Type" <= "Document Type"::Invoice) = True
    - Unresolved incoming values: IncludeHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: Codeunit6620.txt:249
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Invoice") -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (IncludeHeader) = True
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Invoice") -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (IncludeHeader) = False
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Invoice") -> IF ("Document Type" <= "Document Type"::Invoice) = False
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: Codeunit6620.txt:257
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Return Receipt")
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <= "Document Type"::Invoice
- Source: Codeunit6620.txt:264
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Credit Memo")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: Codeunit6620.txt:267
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Credit Memo") -> IF ("Document Type" <= "Document Type"::Invoice) = True
    - Unresolved incoming values: IncludeHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: Codeunit6620.txt:273
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Credit Memo") -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (IncludeHeader) = True
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Credit Memo") -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (IncludeHeader) = False
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Credit Memo") -> IF ("Document Type" <= "Document Type"::Invoice) = False
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateToHeader
- Source: Codeunit6620.txt:279
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True
    - Unresolved incoming values: CreateToHeader
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: Codeunit6620.txt:286
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - Incoming path 2: CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - Incoming path 3: CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ToSalesLine.ISEMPTY
- Source: Codeunit6620.txt:287
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToSalesLine.ISEMPTY
  - Incoming path 2: IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToSalesLine.ISEMPTY
  - Incoming path 3: IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToSalesLine.ISEMPTY
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                  CONFIRM(                    Text002 +                    Text003,TRUE,                    "Document Type","No.")
- Source: Codeunit6620.txt:289
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (NOT ToSalesLine.ISEMPTY) = True
    - Unresolved incoming values: Text002, Text003
  - Incoming path 2: IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (NOT ToSalesLine.ISEMPTY) = True
    - Unresolved incoming values: Text002, Text003
  - Incoming path 3: IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (NOT ToSalesLine.ISEMPTY) = True
    - Unresolved incoming values: Text002, Text003
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine.FINDLAST
- Source: Codeunit6620.txt:300
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE 
    - Unresolved incoming values: ToSalesLine.FINDLAST
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE 
    - Unresolved incoming values: ToSalesLine.FINDLAST
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE 
    - Unresolved incoming values: ToSalesLine.FINDLAST
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: Codeunit6620.txt:305
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE  -> IF (ToSalesLine.FINDLAST) = True -> CASE 
    - Unresolved incoming values: IncludeHeader
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE  -> IF (ToSalesLine.FINDLAST) = True -> CASE 
    - Unresolved incoming values: IncludeHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE  -> IF (ToSalesLine.FINDLAST) = True -> CASE 
    - Unresolved incoming values: IncludeHeader
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(FromSalesHeader."Sell-to Customer No.")
- Source: Codeunit6620.txt:306
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Sell-to Customer No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE  -> IF (ToSalesLine.FINDLAST) = True -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromSalesHeader."Sell-to Customer No."
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE  -> IF (ToSalesLine.FINDLAST) = True -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromSalesHeader."Sell-to Customer No."
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE  -> IF (ToSalesLine.FINDLAST) = True -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromSalesHeader."Sell-to Customer No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(FromSalesHeader."Bill-to Customer No.")
- Source: Codeunit6620.txt:308
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Bill-to Customer No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToSalesLine.FINDLAST) = True -> CASE  -> IF (IncludeHeader) = True -> IF (Cust.GET(FromSalesHeader."Sell-to Customer No.")) = True -> CASE 
    - Unresolved incoming values: FromSalesHeader."Bill-to Customer No."
  - Incoming path 2: CASE  -> IF (ToSalesLine.FINDLAST) = True -> CASE  -> IF (IncludeHeader) = True -> IF (Cust.GET(FromSalesHeader."Sell-to Customer No.")) = True -> CASE 
    - Unresolved incoming values: FromSalesHeader."Bill-to Customer No."
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE 
    - Unresolved incoming values: FromSalesHeader."Bill-to Customer No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromDocType
- Source: Codeunit6620.txt:311
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <> "Document Type"::Order
- Source: Codeunit6620.txt:322
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo…
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromDocType = SalesDocType::"Return Order"
- Source: Codeunit6620.txt:324
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> IF ("Document Type" <> "Document Type"::Order) = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> IF ("Document Type" <> "Document Type"::Order) = False
    - Unresolved incoming values: FromDocType, SalesDocType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromDocType IN [SalesDocType::Quote,SalesDocType::"Blanket Order"]
- Source: Codeunit6620.txt:326
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> IF ("Document Type" <> "Document Type"::Order) = True -> IF (FromDocType = SalesDocType::"Return Order") = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> IF ("Document Type" <> "Document Type"::Order) = False -> IF (FromDocType = SalesDocType::"Return Order") = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> IF ("Document Type" <> "Document Type"::Order) = True -> IF (FromDocType = SalesDocType::"Return Order") = False
    - Unresolved incoming values: FromDocType, SalesDocType
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldSalesHeader."Posting Date" = 0D
- Source: Codeunit6620.txt:327
- Table field references:
  - OldSalesHeader -> Table 36 (Sales Header).Posting Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> IF ("Document Type" <> "Document Type"::Order) = True -> IF (FromDocType = SalesDocType::"Return Order") = True -> IF (FromDocType IN [SalesDocType::Quote,SalesDocType::"Blanket Order"]) = True
    - Unresolved incoming values: OldSalesHeader."Posting Date"
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> IF ("Document Type" <> "Document Type"::Order) = False -> IF (FromDocType = SalesDocType::"Return Order") = True -> IF (FromDocType IN [SalesDocType::Quote,SalesDocType::"Blanket Order"]) = True
    - Unresolved incoming values: OldSalesHeader."Posting Date"
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> IF ("Document Type" <> "Document Type"::Order) = True -> IF (FromDocType = SalesDocType::"Return Order") = False -> IF (FromDocType IN [SalesDocType::Quote,SalesDocType::"Blanket Order"]) = True
    - Unresolved incoming values: OldSalesHeader."Posting Date"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (UPPERCASE(USERID) = 'DATASCRIP\ARI_FERDIAN')
- Source: Codeunit6620.txt:341
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::"Posted Invoice")
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status = Status::Released
- Source: Codeunit6620.txt:360
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Cust.GET(FromSalesHeader."Sell-to Customer No.")) = True -> CASE  -> IF (Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> CASE 
    - Unresolved incoming values: Status
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE 
    - Unresolved incoming values: Status
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE  -> IF (Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> CASE 
    - Unresolved incoming values: Status
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR IncludeHeader
- Source: Codeunit6620.txt:364
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - Incoming path 2: CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - Incoming path 3: CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateLines
- Source: Codeunit6620.txt:368
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 2: CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 3: CASE 
    - Unresolved incoming values: RecalculateLines
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((FromDocType = SalesDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR              ((FromDocType = SalesDocType::"Posted Credit Memo") AND               …
- Source: Codeunit6620.txt:381
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 2: CASE 
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 3: CASE 
    - Unresolved incoming values: FromDocType, SalesDocType
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromDocType = SalesDocType::"Posted Invoice"
- Source: Codeunit6620.txt:387
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (((FromDocType = SalesDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 2: CASE  -> IF (((FromDocType = SalesDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 3: CASE  -> IF (((FromDocType = SalesDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgEntry.FINDFIRST
- Source: Codeunit6620.txt:394
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
  - Incoming path 2: CASE 
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
  - Incoming path 3: CASE 
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromDocType = SalesDocType::"Posted Invoice"
- Source: Codeunit6620.txt:395
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 2: CASE  -> IF (CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 3: CASE  -> IF (CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Blanket Order","Document Type"::Quote]
- Source: Codeunit6620.txt:410
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Codeunit6620.txt:414
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Payment Terms Code" <> '') AND ("Document Date" <> 0D)
- Source: Codeunit6620.txt:418
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
  - Incoming path 2: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
  - Incoming path 3: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PaymentTerms."Calc. Pmt. Disc. on Cr. Memos"
- Source: Codeunit6620.txt:422
- Table field references:
  - PaymentTerms -> Table 3 (Payment Terms).Calc. Pmt. Disc. on Cr. Memos [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (("Payment Terms Code" <> '') AND ("Document Date" <> 0D)) = True -> CASE 
    - Unresolved incoming values: PaymentTerms."Calc. Pmt. Disc. on Cr. Memos"
  - Incoming path 2: CASE 
    - Unresolved incoming values: PaymentTerms."Calc. Pmt. Disc. on Cr. Memos"
  - Incoming path 3: CASE 
    - Unresolved incoming values: PaymentTerms."Calc. Pmt. Disc. on Cr. Memos"
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateToHeader
- Source: Codeunit6620.txt:429
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: CASE 
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: CASE 
    - Unresolved incoming values: CreateToHeader
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

- 16 additional IF/CASE nodes omitted for report size.

### Codeunit 6620.SalesHeaderDocType

CASE condition: DocType
- Source: Codeunit6620.txt:120
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.Reopen

IF condition: "Document Type" <> "Document Type"::Order
- Source: Codeunit414.txt:214
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]
- Source: Codeunit414.txt:222
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" <> "Document Type"::Order) = True
  - Incoming path 2: IF ("Document Type" <> "Document Type"::Order) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckCopyFromSalesCrMemoAvail

IF condition: NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document Type"::Invoice])
- Source: Codeunit6620.txt:1687
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesCrMemoLine.FIND('-')
- Source: Codeunit6620.txt:1695
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True
  - Incoming path 2: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckCopyFromSalesHeaderAvail

IF condition: FromSalesLine.FIND('-')
- Source: Codeunit6620.txt:1556
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::Order
- Source: Codeunit6620.txt:1566
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesLine.FIND('-')) = True
  - Incoming path 2: IF (FromSalesLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::Order
- Source: Codeunit6620.txt:1572
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesLine.FIND('-')) = True -> IF ("Document Type" = "Document Type"::Order) = True
  - Incoming path 2: IF (FromSalesLine.FIND('-')) = False -> IF ("Document Type" = "Document Type"::Order) = True
  - Incoming path 3: IF (FromSalesLine.FIND('-')) = True -> IF ("Document Type" = "Document Type"::Order) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckCopyFromSalesInvoiceAvail

IF condition: NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document Type"::Invoice])
- Source: Codeunit6620.txt:1628
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesInvLine.FIND('-')
- Source: Codeunit6620.txt:1636
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True
  - Incoming path 2: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckCopyFromSalesRetRcptAvail

IF condition: NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document Type"::Invoice])
- Source: Codeunit6620.txt:1658
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReturnRcptLine.FIND('-')
- Source: Codeunit6620.txt:1665
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True
  - Incoming path 2: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckCopyFromSalesShptAvail

IF condition: NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document Type"::Invoice])
- Source: Codeunit6620.txt:1588
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesShptLine.FIND('-')
- Source: Codeunit6620.txt:1595
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True
  - Incoming path 2: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::Order
- Source: Codeunit6620.txt:1606
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True -> IF (FromSalesShptLine.FIND('-')) = True
  - Incoming path 2: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = False -> IF (FromSalesShptLine.FIND('-')) = True
  - Incoming path 3: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True -> IF (FromSalesShptLine.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesShptLine.AsmToShipmentExists(FromPostedAsmHeader)
- Source: Codeunit6620.txt:1607
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True -> IF (FromSalesShptLine.FIND('-')) = True -> IF ("Document Type" = "Document Type"::Order) = True
    - Unresolved incoming values: FromPostedAsmHeader
  - Incoming path 2: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = False -> IF (FromSalesShptLine.FIND('-')) = True -> IF ("Document Type" = "Document Type"::Order) = True
    - Unresolved incoming values: FromPostedAsmHeader
  - Incoming path 3: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True -> IF (FromSalesShptLine.FIND('-')) = False -> IF ("Document Type" = "Document Type"::Order) = True
    - Unresolved incoming values: FromPostedAsmHeader
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::Order
- Source: Codeunit6620.txt:1613
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True -> IF (FromSalesShptLine.FIND('-')) = True -> IF ("Document Type" = "Document Type"::Order) = True -> IF (FromSalesShptLine.AsmToShipmentExists(FromPostedAsmHeader)) = True
  - Incoming path 2: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = False -> IF (FromSalesShptLine.FIND('-')) = True -> IF ("Document Type" = "Document Type"::Order) = True -> IF (FromSalesShptLine.AsmToShipmentExists(FromPostedAsmHeader)) = True
  - Incoming path 3: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True -> IF (FromSalesShptLine.FIND('-')) = False -> IF ("Document Type" = "Document Type"::Order) = True -> IF (FromSalesShptLine.AsmToShipmentExists(FromPostedAsmHeader)) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesShptLine.AsmToShipmentExists(FromPostedAsmHeader)
- Source: Codeunit6620.txt:1614
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True -> IF (FromSalesShptLine.FIND('-')) = True -> IF ("Document Type" = "Document Type"::Order) = True -> IF (FromSalesShptLine.AsmToShipmentExists(FromPostedAsmHeader)) = True -> IF ("Document Type" = "Document Type"::Order) = True
    - Unresolved incoming values: FromPostedAsmHeader
  - Incoming path 2: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = False -> IF (FromSalesShptLine.FIND('-')) = True -> IF ("Document Type" = "Document Type"::Order) = True -> IF (FromSalesShptLine.AsmToShipmentExists(FromPostedAsmHeader)) = True -> IF ("Document Type" = "Document Type"::Order) = True
    - Unresolved incoming values: FromPostedAsmHeader
  - Incoming path 3: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True -> IF (FromSalesShptLine.FIND('-')) = False -> IF ("Document Type" = "Document Type"::Order) = True -> IF (FromSalesShptLine.AsmToShipmentExists(FromPostedAsmHeader)) = True -> IF ("Document Type" = "Document Type"::Order) = True
    - Unresolved incoming values: FromPostedAsmHeader
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckCreditLimit

IF condition: SkipTestCreditLimit
- Source: Codeunit6620.txt:4629
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SkipTestCreditLimit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: Codeunit6620.txt:4632
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SkipTestCreditLimit) = True
    - Unresolved incoming values: IncludeHeader
  - Incoming path 2: IF (SkipTestCreditLimit) = False
    - Unresolved incoming values: IncludeHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyFromSalesDocAssgntToLine

IF condition: FromItemChargeAssgntSales.FIND('-')
- Source: Codeunit6620.txt:1424
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesCrMemoLinesToDoc

IF condition: (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)
- Source: Codeunit6620.txt:2253
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type", gVar_SkipCopyLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: Codeunit6620.txt:2270
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesCrMemoHeader."No." <> "Document No."
- Source: Codeunit6620.txt:2272
- Table field references:
  - FromSalesCrMemoHeader -> Table 114 (Sales Cr.Memo Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromSalesCrMemoHeader."No."
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromSalesCrMemoHeader."No."
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromSalesCrMemoHeader."No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,FromSalesLineBuf,                  FromSalesLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,FALSE)
- Source: Codeunit6620.txt:2289
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntryBuf, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntryBuf, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntryBuf, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: Codeunit6620.txt:2293
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitLine
- Source: Codeunit6620.txt:2301
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2294)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2294)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2294)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsRecalculateAmount(                    FromSalesHeader."Currency Code",ToSalesHeader."Currency Code",                    FromSalesHeader."Prices Including VAT",ToSalesHeader."Prices Including VAT")
- Source: Codeunit6620.txt:2308
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
  - ToSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
  - FromSalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
  - ToSalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6620.txt:2324
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromSalesHeader."Currency Code",ToSalesHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromSalesHeader."Currency Code",ToSalesHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (IsTimeForUpdate) = False -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromSalesHeader."Currency Code",ToSalesHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: Codeunit6620.txt:2328
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromSalesHeader."Currency Code",ToSalesHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromSalesHeader."Currency Code",ToSalesHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 3: IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromSalesHeader."Currency Code",ToSalesHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Shipment No." <> OldCrMemoDocNo
- Source: Codeunit6620.txt:2330
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: OldCrMemoDocNo
  - Incoming path 2: CASE 
    - Unresolved incoming values: OldCrMemoDocNo
  - Incoming path 3: CASE 
    - Unresolved incoming values: OldCrMemoDocNo
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)
- Source: Codeunit6620.txt:2335
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE 
  - Incoming path 2: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE 
  - Incoming path 3: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type <> Type::" ") OR ("Attached to Line No." = 0)
- Source: Codeunit6620.txt:2340
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 2: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 3: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE 
    - Unresolved incoming values: Type
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')
- Source: Codeunit6620.txt:2348
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromSalesLine2 := FromSalesLineBuf (source line 2342)
      - Upstream FromSalesLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 2337)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 2337
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, LinesNotCopied
  - Incoming path 2: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromSalesLine2 := FromSalesLineBuf (source line 2342)
      - Upstream FromSalesLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 2337)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 2337
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, LinesNotCopied
  - Incoming path 3: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromSalesLine2 := FromSalesLineBuf (source line 2342)
      - Upstream FromSalesLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 2337)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 2337
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, LinesNotCopied
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type = Type::Item) AND (Quantity <> 0)
- Source: Codeunit6620.txt:2355
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - Incoming path 2: IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - Incoming path 3: IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)
- Source: Codeunit6620.txt:2359
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - Incoming path 2: CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - Incoming path 3: CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR NOT ExactCostRevMandatory
- Source: Codeunit6620.txt:2360
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 2: IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 3: IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesInvLinesToDoc

IF condition: (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)
- Source: Codeunit6620.txt:2034
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type", gVar_SkipCopyLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: Codeunit6620.txt:2054
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type = Type::Item
- Source: Codeunit6620.txt:2056
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: Type
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False
    - Unresolved incoming values: Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesInvHeader."No." <> "Document No."
- Source: Codeunit6620.txt:2062
- Table field references:
  - FromSalesInvHeader -> Table 112 (Sales Invoice Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True
    - Unresolved incoming values: FromSalesInvHeader."No."
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True
    - Unresolved incoming values: FromSalesInvHeader."No."
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (Type = Type::Item) = True
    - Unresolved incoming values: FromSalesInvHeader."No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,FromSalesLineBuf,                  FromSalesLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,FALSE)
- Source: Codeunit6620.txt:2080
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntryBuf, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntryBuf, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntryBuf, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: Codeunit6620.txt:2084
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitLine
- Source: Codeunit6620.txt:2092
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2085)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2085)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2085)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsRecalculateAmount(                    FromSalesHeader."Currency Code",ToSalesHeader."Currency Code",                    FromSalesHeader."Prices Including VAT",ToSalesHeader."Prices Including VAT")
- Source: Codeunit6620.txt:2099
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
  - ToSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
  - FromSalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
  - ToSalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - Incoming path 2: IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - Incoming path 3: IF (IsTimeForUpdate) = False -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6620.txt:2117
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: FINDSET
  - Incoming path 2: CASE 
    - Unresolved incoming values: FINDSET
  - Incoming path 3: CASE 
    - Unresolved incoming values: FINDSET
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6620.txt:2122
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FINDSET) = True -> CASE 
    - Unresolved incoming values: FINDSET
  - Incoming path 2: CASE  -> IF (FINDSET) = True -> CASE 
    - Unresolved incoming values: FINDSET
  - Incoming path 3: CASE  -> IF (FINDSET) = True -> CASE 
    - Unresolved incoming values: FINDSET
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: Codeunit6620.txt:2126
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FINDSET) = True -> CASE  -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: CASE  -> IF (FINDSET) = True -> CASE  -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 3: CASE  -> IF (FINDSET) = True -> CASE  -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Shipment No." <> OldInvDocNo
- Source: Codeunit6620.txt:2128
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FINDSET) = True -> CASE  -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: OldInvDocNo
  - Incoming path 2: CASE  -> IF (FINDSET) = True -> CASE  -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: OldInvDocNo
  - Incoming path 3: CASE  -> IF (FINDSET) = True -> CASE  -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: OldInvDocNo
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)
- Source: Codeunit6620.txt:2133
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True -> CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE 
  - Incoming path 2: CASE  -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True -> CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE 
  - Incoming path 3: CASE  -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True -> CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type <> Type::" ") OR ("Attached to Line No." = 0)
- Source: Codeunit6620.txt:2138
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 2: IF (IsTimeForUpdate) = True -> CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 3: IF (IsTimeForUpdate) = True -> CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE 
    - Unresolved incoming values: Type
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type = Type::Item
- Source: Codeunit6620.txt:2146
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - Unresolved incoming values: Type
  - Incoming path 2: CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - Unresolved incoming values: Type
  - Incoming path 3: CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - Unresolved incoming values: Type
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmHdrExistsForFromDocLine
- Source: Codeunit6620.txt:2150
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (Type = Type::Item) = True
    - Unresolved incoming values: AsmHdrExistsForFromDocLine
  - Incoming path 2: IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (Type = Type::Item) = True
    - Unresolved incoming values: AsmHdrExistsForFromDocLine
  - Incoming path 3: IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (Type = Type::Item) = True
    - Unresolved incoming values: AsmHdrExistsForFromDocLine
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmHdrExistsForFromDocLine
- Source: Codeunit6620.txt:2152
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (Type = Type::Item) = True -> IF (AsmHdrExistsForFromDocLine) = True
    - AsmHdrExistsForFromDocLine := GetAsmDataFromSalesInvLine(ToSalesHeader."Document Type") (source line 2151)
      - Upstream ToSalesHeader."Document Type" has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (Type = Type::Item) = True -> IF (AsmHdrExistsForFromDocLine) = True
    - AsmHdrExistsForFromDocLine := GetAsmDataFromSalesInvLine(ToSalesHeader."Document Type") (source line 2151)
      - Upstream ToSalesHeader."Document Type" has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (Type = Type::Item) = True -> IF (AsmHdrExistsForFromDocLine) = True
    - AsmHdrExistsForFromDocLine := GetAsmDataFromSalesInvLine(ToSalesHeader."Document Type") (source line 2151)
      - Upstream ToSalesHeader."Document Type" has no tracked assignment on this path
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')
- Source: Codeunit6620.txt:2158
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLine2, NextLineNo, LinesNotCopied
  - Incoming path 2: CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLine2, NextLineNo, LinesNotCopied
  - Incoming path 3: CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLine2, NextLineNo, LinesNotCopied
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type = Type::Item) AND (Quantity <> 0)
- Source: Codeunit6620.txt:2165
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - Incoming path 3: CASE  -> CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)
- Source: Codeunit6620.txt:2169
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - Incoming path 3: CASE  -> CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR NOT ExactCostRevMandatory
- Source: Codeunit6620.txt:2170
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 3: CASE  -> CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesLine

IF condition: (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)
- Source: Codeunit6620.txt:1031
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type", gVar_SkipCopyLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")
- Source: Codeunit6620.txt:1036
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
  - FromSalesHeader -> Table 36 (Sales Header).Bill-to Customer No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True
    - Unresolved incoming values: SalesSetup."Invoice Rounding", FromSalesHeader."Bill-to Customer No."
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False
    - Unresolved incoming values: SalesSetup."Invoice Rounding", FromSalesHeader."Bill-to Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND          (FromSalesLine."Attached to Line No." <> 0) OR          FromSalesLine."Prepayment Line" OR RoundingLineInserted
- Source: Codeunit6620.txt:1041
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Language Code [Field 41, Code10]
  - FromSalesHeader -> Table 36 (Sales Header).Language Code [Field 41, Code10]
  - FromSalesLine -> Table 37 (Sales Line).Attached to Line No. [Field 80, Integer]
  - FromSalesLine -> Table 37 (Sales Line).Prepayment Line [Field 123, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True
    - RoundingLineInserted := FromSalesLine."No." = CustPostingGroup."Invoice Rounding Account" (source line 1039)
      - Upstream FromSalesLine."No." has no tracked assignment on this path
      - Upstream CustPostingGroup."Invoice Rounding Account" has no tracked assignment on this path
    - Unresolved incoming values: ToSalesHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines, FromSalesLine."Attached to Line No.", FromSalesLine."Prepayment Line"
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True
    - RoundingLineInserted := FromSalesLine."No." = CustPostingGroup."Invoice Rounding Account" (source line 1039)
      - Upstream FromSalesLine."No." has no tracked assignment on this path
      - Upstream CustPostingGroup."Invoice Rounding Account" has no tracked assignment on this path
    - Unresolved incoming values: ToSalesHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines, FromSalesLine."Attached to Line No.", FromSalesLine."Prepayment Line"
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False
    - Unresolved incoming values: ToSalesHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines, FromSalesLine."Attached to Line No.", FromSalesLine."Prepayment Line", RoundingLineInserted
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateLines AND NOT FromSalesLine."System-Created Entry"
- Source: Codeunit6620.txt:1047
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).System-Created Entry [Field 101, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True
    - Unresolved incoming values: RecalculateLines, FromSalesLine."System-Created Entry"
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True
    - Unresolved incoming values: RecalculateLines, FromSalesLine."System-Created Entry"
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True
    - Unresolved incoming values: RecalculateLines, FromSalesLine."System-Created Entry"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLine."Document Type"::"Return Order",ToSalesLine."Document Type"::"Credit Memo"])
- Source: Codeunit6620.txt:1055
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True
    - ToSalesLine."Document Type" := ToSalesHeader."Document Type" (source line 1052)
      - Upstream ToSalesHeader."Document Type" has no tracked assignment on this path
    - Unresolved incoming values: ToSalesLine.Type
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True
    - ToSalesLine."Document Type" := ToSalesHeader."Document Type" (source line 1052)
      - Upstream ToSalesHeader."Document Type" has no tracked assignment on this path
    - Unresolved incoming values: ToSalesLine.Type
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True
    - ToSalesLine."Document Type" := ToSalesHeader."Document Type" (source line 1052)
      - Upstream ToSalesHeader."Document Type" has no tracked assignment on this path
    - Unresolved incoming values: ToSalesLine.Type
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (FromSalesLine."Appl.-from Item Entry" <> 0) AND          NOT MoveNegLines
- Source: Codeunit6620.txt:1068
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLine -> Table 37 (Sales Line).Appl.-from Item Entry [Field 5811, Integer]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True
    - Unresolved incoming values: ExactCostRevMandatory, FromSalesLine.Type, FromSalesLine."Appl.-from Item Entry", MoveNegLines
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True
    - Unresolved incoming values: ExactCostRevMandatory, FromSalesLine.Type, FromSalesLine."Appl.-from Item Entry", MoveNegLines
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True
    - Unresolved incoming values: ExactCostRevMandatory, FromSalesLine.Type, FromSalesLine."Appl.-from Item Entry", MoveNegLines
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateAmount
- Source: Codeunit6620.txt:1073
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CreateToHeader
- Source: Codeunit6620.txt:1084
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Shipment Date" = 0D
- Source: Codeunit6620.txt:1085
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Shipment Date [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToSalesLine."Shipment Date"
  - Incoming path 2: IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToSalesLine."Shipment Date"
  - Incoming path 3: IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToSalesLine."Shipment Date"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesHeader."Shipment Date" <> 0D
- Source: Codeunit6620.txt:1086
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Shipment Date [Field 21, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToSalesLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToSalesHeader."Shipment Date"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToSalesLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToSalesHeader."Shipment Date"
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToSalesLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToSalesHeader."Shipment Date"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")
- Source: Codeunit6620.txt:1093
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines, ToSalesLine.Type
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines, ToSalesLine.Type
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines, ToSalesLine.Type
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines
- Source: Codeunit6620.txt:1102
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Language Code [Field 41, Code10]
  - FromSalesHeader -> Table 36 (Sales Header).Language Code [Field 41, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines
  - Incoming path 2: CASE  -> CASE  -> IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines
  - Incoming path 3: CASE  -> CASE  -> IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)
- Source: Codeunit6620.txt:1103
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE  -> IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True
    - Unresolved incoming values: ToSalesLine
  - Incoming path 2: CASE  -> CASE  -> IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE  -> IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True
    - Unresolved incoming values: ToSalesLine
  - Incoming path 3: CASE  -> CASE  -> IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE  -> IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True
    - Unresolved incoming values: ToSalesLine
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RecalculateLines
- Source: Codeunit6620.txt:1114
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE  -> IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 2: IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE  -> IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 3: IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE  -> IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE 
    - Unresolved incoming values: RecalculateLines
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyThisLine
- Source: Codeunit6620.txt:1120
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - Incoming path 2: IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - Incoming path 3: IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine.Reserve = ToSalesLine.Reserve::Always
- Source: Codeunit6620.txt:1123
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Reserve [Field 96, Option]
- Option member: Reserve::Always - resolved; allowed values: Never, Optional, Always
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE  -> IF (CopyThisLine) = True
    - Unresolved incoming values: ToSalesLine.Reserve
  - Incoming path 2: IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE  -> IF (CopyThisLine) = True
    - Unresolved incoming values: ToSalesLine.Reserve
  - Incoming path 3: IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE  -> IF (CopyThisLine) = True
    - Unresolved incoming values: ToSalesLine.Reserve
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesReturnRcptLinesToDoc

IF condition: (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)
- Source: Codeunit6620.txt:2442
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type", gVar_SkipCopyLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: Codeunit6620.txt:2454
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReturnRcptHeader."No." <> "Document No."
- Source: Codeunit6620.txt:2456
- Table field references:
  - FromReturnRcptHeader -> Table 6660 (Return Receipt Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromReturnRcptHeader."No."
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromReturnRcptHeader."No."
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromReturnRcptHeader."No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document No." <> OldDocNo
- Source: Codeunit6620.txt:2466
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromReturnRcptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSalesLineBuf,                  FromSalesLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,TRUE)
- Source: Codeunit6620.txt:2473
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntry, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntry, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntry, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: Codeunit6620.txt:2477
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitLine
- Source: Codeunit6620.txt:2485
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2478)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2478)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2478)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyLine
- Source: Codeunit6620.txt:2492
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - Incoming path 2: IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - Incoming path 3: IF (IsTimeForUpdate) = False -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertDocNoLine
- Source: Codeunit6620.txt:2494
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - Incoming path 2: IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - Incoming path 3: IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attached to Line No." = 0)
- Source: Codeunit6620.txt:2498
- Table field references:
  - FromSalesLineBuf -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLineBuf -> Table 37 (Sales Line).Attached to Line No. [Field 80, Integer]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: FromSalesLineBuf.Type, FromSalesLineBuf."Attached to Line No."
  - Incoming path 2: CASE 
    - Unresolved incoming values: FromSalesLineBuf.Type, FromSalesLineBuf."Attached to Line No."
  - Incoming path 3: CASE 
    - Unresolved incoming values: FromSalesLineBuf.Type, FromSalesLineBuf."Attached to Line No."
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: Codeunit6620.txt:2503
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 3: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)
- Source: Codeunit6620.txt:2505
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLineBuf, NextLineNo, LinesNotCopied
  - Incoming path 2: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLineBuf, NextLineNo, LinesNotCopied
  - Incoming path 3: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLineBuf, NextLineNo, LinesNotCopied
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: Codeunit6620.txt:2508
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SplitLine
- Source: Codeunit6620.txt:2509
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - Incoming path 2: IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - Incoming path 3: IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesShptLinesToDoc

IF condition: (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)
- Source: Codeunit6620.txt:1878
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type", gVar_SkipCopyLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: Codeunit6620.txt:1890
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesShptHeader."No." <> "Document No."
- Source: Codeunit6620.txt:1892
- Table field references:
  - FromSalesShptHeader -> Table 110 (Sales Shipment Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromSalesShptHeader."No."
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromSalesShptHeader."No."
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromSalesShptHeader."No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document No." <> OldDocNo
- Source: Codeunit6620.txt:1902
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromSalesShptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSalesLineBuf,                  FromSalesLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,TRUE)
- Source: Codeunit6620.txt:1909
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntry, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntry, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntry, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: Codeunit6620.txt:1913
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitLine
- Source: Codeunit6620.txt:1921
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 1914)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 1914)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 1914)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyLine
- Source: Codeunit6620.txt:1928
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - Incoming path 2: IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - Incoming path 3: IF (IsTimeForUpdate) = False -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmHdrExistsForFromDocLine
- Source: Codeunit6620.txt:1932
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: AsmHdrExistsForFromDocLine
  - Incoming path 2: IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: AsmHdrExistsForFromDocLine
  - Incoming path 3: IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: AsmHdrExistsForFromDocLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertDocNoLine
- Source: Codeunit6620.txt:1937
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: InsertDocNoLine
  - Incoming path 2: CASE 
    - Unresolved incoming values: InsertDocNoLine
  - Incoming path 3: CASE 
    - Unresolved incoming values: InsertDocNoLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attached to Line No." = 0)
- Source: Codeunit6620.txt:1941
- Table field references:
  - FromSalesLineBuf -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLineBuf -> Table 37 (Sales Line).Attached to Line No. [Field 80, Integer]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (InsertDocNoLine) = True -> CASE 
    - Unresolved incoming values: FromSalesLineBuf.Type, FromSalesLineBuf."Attached to Line No."
  - Incoming path 2: CASE  -> IF (InsertDocNoLine) = True -> CASE 
    - Unresolved incoming values: FromSalesLineBuf.Type, FromSalesLineBuf."Attached to Line No."
  - Incoming path 3: CASE  -> IF (InsertDocNoLine) = True -> CASE 
    - Unresolved incoming values: FromSalesLineBuf.Type, FromSalesLineBuf."Attached to Line No."
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: Codeunit6620.txt:1946
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (InsertDocNoLine) = True -> CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: CASE  -> IF (InsertDocNoLine) = True -> CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 3: CASE  -> IF (InsertDocNoLine) = True -> CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)
- Source: Codeunit6620.txt:1948
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InsertDocNoLine) = True -> CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLineBuf, NextLineNo, LinesNotCopied
  - Incoming path 2: IF (InsertDocNoLine) = True -> CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLineBuf, NextLineNo, LinesNotCopied
  - Incoming path 3: IF (InsertDocNoLine) = True -> CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLineBuf, NextLineNo, LinesNotCopied
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: Codeunit6620.txt:1951
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SplitLine
- Source: Codeunit6620.txt:1952
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - Incoming path 2: IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - Incoming path 3: IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - 93 additional incoming paths omitted.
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

### Codeunit 6620.LinkJobPlanningLine

IF condition: JobPlanningLine.FINDFIRST
- Source: Codeunit6620.txt:4213
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: JobPlanningLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesHeader."Document Type"
- Source: Codeunit6620.txt:4217
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.WarnSalesInvoicePmtDisc

IF condition: HideDialog
- Source: Codeunit6620.txt:1469
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"])
- Source: Codeunit6620.txt:1472
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True
    - Unresolved incoming values: IncludeHeader, ToSalesHeader."Document Type"
  - Incoming path 2: IF (HideDialog) = False
    - Unresolved incoming values: IncludeHeader, ToSalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgEntry.FINDFIRST
- Source: Codeunit6620.txt:1479
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" = '')
- Source: Codeunit6620.txt:1480
- Table field references:
  - CustLedgEntry.Pmt. Disc. Given (LCY) Journal Batch Name: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: CustLedgEntry."Pmt. Disc. Given (LCY)", CustLedgEntry."Journal Batch Name"
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: CustLedgEntry."Pmt. Disc. Given (LCY)", CustLedgEntry."Journal Batch Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Type"::Invoice,ToSalesHeader."Document Type"::Order,            ToSalesHeader."Document Type"::Quote,ToSalesHeader."Document Type"::"Blanket Or…
- Source: Codeunit6620.txt:1487
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Quote - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Blanket Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = True
    - Unresolved incoming values: IncludeHeader, ToSalesHeader."Document Type", FromDocType
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = True
    - Unresolved incoming values: IncludeHeader, ToSalesHeader."Document Type", FromDocType
  - Incoming path 3: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = False
    - Unresolved incoming values: IncludeHeader, ToSalesHeader."Document Type", FromDocType
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgEntry.FINDFIRST
- Source: Codeunit6620.txt:1496
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
  - Incoming path 3: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = False -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" = '')
- Source: Codeunit6620.txt:1497
- Table field references:
  - CustLedgEntry.Pmt. Disc. Given (LCY) Journal Batch Name: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: CustLedgEntry."Pmt. Disc. Given (LCY)", CustLedgEntry."Journal Batch Name"
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: CustLedgEntry."Pmt. Disc. Given (LCY)", CustLedgEntry."Journal Batch Name"
  - Incoming path 3: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = False -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: CustLedgEntry."Pmt. Disc. Given (LCY)", CustLedgEntry."Journal Batch Name"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.AsmToOrderExists

IF condition: NOT ATOLink.AsmExistsForSalesLine(Rec)
- Source: Table37.txt:4901
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 312.SalesHeaderCheck

IF condition: NOT GUIALLOWED
- Source: Codeunit312.txt:38
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustCheckCreditLimit.SalesHeaderShowWarning(SalesHeader)
- Source: Codeunit312.txt:41
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GUIALLOWED) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (NOT GUIALLOWED) = False
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.InsertSalesExtText

IF condition: ToSalesLine.FIND('>')
- Source: Codeunit378.txt:237
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineSpacing = 0
- Source: Codeunit378.txt:241
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True
    - LineSpacing := (ToSalesLine."Line No." - SalesLine."Line No.") DIV           (1 + TmpExtTextLine.COUNT) (source line 238)
      - Upstream ToSalesLine."Line No." has no tracked assignment on this path
      - Upstream SalesLine."Line No." has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TmpExtTextLine.FIND('-')
- Source: Codeunit378.txt:249
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True
  - Incoming path 2: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = False
  - Incoming path 3: IF (ToSalesLine.FIND('>')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.SalesCheckIfAnyExtText

IF condition: SalesLine."Line No." <> 0
- Source: Codeunit378.txt:34
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Unconditionally
- Source: Codeunit378.txt:39
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = True
    - Unresolved incoming values: Unconditionally
  - Incoming path 2: IF (SalesLine."Line No." <> 0) = False
    - Unresolved incoming values: Unconditionally
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesLine.Type
- Source: Codeunit378.txt:42
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.GET(SalesLine."No.")
- Source: Codeunit378.txt:47
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE SalesLine.Type IN (SalesLine.Type::"G/L Account")
    - Unresolved incoming values: SalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET(SalesLine."No.")
- Source: Codeunit378.txt:52
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE SalesLine.Type IN (SalesLine.Type::Item)
    - Unresolved incoming values: SalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Res.GET(SalesLine."No.")
- Source: Codeunit378.txt:57
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE SalesLine.Type IN (SalesLine.Type::Resource)
    - Unresolved incoming values: SalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AutoText
- Source: Codeunit378.txt:62
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = True -> IF (Unconditionally) = True
    - AutoText := TRUE (source line 40)
  - Incoming path 2: IF (SalesLine."Line No." <> 0) = False -> IF (Unconditionally) = True
    - AutoText := TRUE (source line 40)
  - Incoming path 3: IF (SalesLine."Line No." <> 0) = True -> IF (Unconditionally) = False -> CASE SalesLine.Type IN (SalesLine.Type::" ")
    - AutoText := TRUE (source line 44)
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesLine."Document Type"
- Source: Codeunit378.txt:67
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 379.TransferExtendedText

IF condition: AttachedLineNo <> 0
- Source: Codeunit379.txt:43
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AttachedLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.ReopenATOs

IF condition: SalesLine.FINDSET
- Source: Codeunit414.txt:371
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5771.Reopen

IF condition: WhseRqst.FINDSET
- Source: Codeunit5771.txt:99
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CollectItemTrkgPerPstdDocLine

IF condition: ItemLedgEntry.FINDSET
- Source: Codeunit6500.txt:3218
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn

IF condition: (ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)
- Source: Codeunit6500.txt:3002
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - ToSalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesLine.Type, ToSalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: Codeunit6500.txt:3007
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = False
    - Unresolved incoming values: FillExactCostRevLink
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLine."Document Type"::"Credit Memo"]
- Source: Codeunit6500.txt:3016
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 2: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 3: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False
    - Unresolved incoming values: ToSalesLine."Document Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Document Type"::"Return Order"]
- Source: Codeunit6500.txt:3037
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 2: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 3: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: Codeunit6500.txt:3044
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 3: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True
    - Unresolved incoming values: FillExactCostRevLink
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.Positive
- Source: Codeunit6500.txt:3050
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 3048)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 2: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 3048)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 3: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 3048)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: Codeunit6500.txt:3058
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 3: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True
    - Unresolved incoming values: FillExactCostRevLink
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LinkThisEntry
- Source: Codeunit6500.txt:3059
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: LinkThisEntry
  - Incoming path 2: IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: LinkThisEntry
  - Incoming path 3: IF (FillExactCostRevLink) = False -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: LinkThisEntry
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT MissingExCostRevLink
- Source: Codeunit6500.txt:3061
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True -> IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True
    - Unresolved incoming values: MissingExCostRevLink
  - Incoming path 2: IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True -> IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True
    - Unresolved incoming values: MissingExCostRevLink
  - Incoming path 3: IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True -> IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True
    - Unresolved incoming values: MissingExCostRevLink
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink AND NOT MissingExCostRevLink
- Source: Codeunit6500.txt:3081
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: FillExactCostRevLink, MissingExCostRevLink
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: FillExactCostRevLink, MissingExCostRevLink
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: FillExactCostRevLink, MissingExCostRevLink
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromShptOrRcpt
- Source: Codeunit6500.txt:3085
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT MissingExCostRevLink) = True
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 2: CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT MissingExCostRevLink) = True
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 3: CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT MissingExCostRevLink) = True
    - Unresolved incoming values: FromShptOrRcpt
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckATOItemAvailable

IF condition: HideDialog
- Source: Codeunit6620.txt:1744
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ATOLink.ATOCopyCheckAvailShowWarning(            AsmHeader,ToSalesLine,TempAsmHeader,TempAsmLine,            NOT FromSalesLine.AsmToOrderExists(AsmHeader))
- Source: Codeunit6620.txt:1747
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True
    - Unresolved incoming values: AsmHeader, ToSalesLine, TempAsmHeader, TempAsmLine
  - Incoming path 2: IF (HideDialog) = False
    - Unresolved incoming values: AsmHeader, ToSalesLine, TempAsmHeader, TempAsmLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCheckAvail.ShowAsmWarningYesNo(TempAsmHeader,TempAsmLine)
- Source: Codeunit6620.txt:1751
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (ATOLink.ATOCopyCheckAvailShowWarning(            AsmHeader,ToSalesLine,TempAsmHeader,TempAsmLine,  …) = True
    - Unresolved incoming values: TempAsmHeader, TempAsmLine
  - Incoming path 2: IF (HideDialog) = False -> IF (ATOLink.ATOCopyCheckAvailShowWarning(            AsmHeader,ToSalesLine,TempAsmHeader,TempAsmLine,  …) = True
    - Unresolved incoming values: TempAsmHeader, TempAsmLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckItemAvailable

IF condition: HideDialog
- Source: Codeunit6620.txt:1714
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Shipment Date" = 0D
- Source: Codeunit6620.txt:1726
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Shipment Date [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True
    - Unresolved incoming values: ToSalesLine."Shipment Date"
  - Incoming path 2: IF (HideDialog) = False
    - Unresolved incoming values: ToSalesLine."Shipment Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesHeader."Shipment Date" <> 0D
- Source: Codeunit6620.txt:1727
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Shipment Date [Field 21, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (ToSalesLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToSalesHeader."Shipment Date"
  - Incoming path 2: IF (HideDialog) = False -> IF (ToSalesLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToSalesHeader."Shipment Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCheckAvail.SalesLineCheck(ToSalesLine,TRUE)
- Source: Codeunit6620.txt:1733
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (ToSalesLine."Shipment Date" = 0D) = True -> IF (ToSalesHeader."Shipment Date" <> 0D) = True
    - Unresolved incoming values: ToSalesLine
  - Incoming path 2: IF (HideDialog) = False -> IF (ToSalesLine."Shipment Date" = 0D) = True -> IF (ToSalesHeader."Shipment Date" <> 0D) = True
    - Unresolved incoming values: ToSalesLine
  - Incoming path 3: IF (HideDialog) = True -> IF (ToSalesLine."Shipment Date" = 0D) = True -> IF (ToSalesHeader."Shipment Date" <> 0D) = False
    - Unresolved incoming values: ToSalesLine
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckPostedATOItemAvailable

IF condition: HideDialog
- Source: Codeunit6620.txt:1762
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ATOLink.PstdATOCopyCheckAvailShowWarn(            PostedAsmHeader,ToSalesLine,TempAsmHeader,TempAsmLine,            NOT FromSalesShptLine.AsmToShipmentExists(PostedAsmHeader))
- Source: Codeunit6620.txt:1765
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True
    - Unresolved incoming values: PostedAsmHeader, ToSalesLine, TempAsmHeader, TempAsmLine
  - Incoming path 2: IF (HideDialog) = False
    - Unresolved incoming values: PostedAsmHeader, ToSalesLine, TempAsmHeader, TempAsmLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCheckAvail.ShowAsmWarningYesNo(TempAsmHeader,TempAsmLine)
- Source: Codeunit6620.txt:1769
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (ATOLink.PstdATOCopyCheckAvailShowWarn(            PostedAsmHeader,ToSalesLine,TempAsmHeader,TempAsm…) = True
    - Unresolved incoming values: TempAsmHeader, TempAsmLine
  - Incoming path 2: IF (HideDialog) = False -> IF (ATOLink.PstdATOCopyCheckAvailShowWarn(            PostedAsmHeader,ToSalesLine,TempAsmHeader,TempAsm…) = True
    - Unresolved incoming values: TempAsmHeader, TempAsmLine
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

### Codeunit 6620.CopyReturnRcptExtTextToDoc

IF condition: ToSalesLine2.ISEMPTY
- Source: Codeunit6620.txt:2541
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6620.txt:2545
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine2.ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (ToSalesLine2.ISEMPTY) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesCrMemoExtTextToDoc

IF condition: ToSalesLine2.ISEMPTY
- Source: Codeunit6620.txt:2395
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6620.txt:2399
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine2.ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (ToSalesLine2.ISEMPTY) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesInvExtTextToDoc

IF condition: ToSalesLine2.ISEMPTY
- Source: Codeunit6620.txt:2206
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6620.txt:2210
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine2.ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (ToSalesLine2.ISEMPTY) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesShptExtTextToDoc

IF condition: ToSalesLine2.ISEMPTY
- Source: Codeunit6620.txt:1984
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6620.txt:1988
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine2.ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (ToSalesLine2.ISEMPTY) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.GenerateAsmDataFromPosted

CASE condition: DocType
- Source: Codeunit6620.txt:4374
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostedAsmLine.FINDSET
- Source: Codeunit6620.txt:4386
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Quote)
    - Unresolved incoming values: PostedAsmLine.FINDSET
  - Incoming path 2: CASE DocType IN (DocType::Order)
    - Unresolved incoming values: PostedAsmLine.FINDSET
  - Incoming path 3: CASE DocType IN (DocType::"Blanket Order")
    - Unresolved incoming values: PostedAsmLine.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.GetAsmDataFromSalesInvLine

IF condition: TempSalesInvLine.Type <> TempSalesInvLine.Type::Item
- Source: Codeunit6620.txt:4403
- Table field references:
  - TempSalesInvLine -> Table 113 (Sales Invoice Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempSalesInvLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ValueEntry.FINDFIRST
- Source: Codeunit6620.txt:4409
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True
    - Unresolved incoming values: ValueEntry.FINDFIRST
  - Incoming path 2: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = False
    - Unresolved incoming values: ValueEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")
- Source: Codeunit6620.txt:4411
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Item Ledger Entry No. [Field 11, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = True
    - Unresolved incoming values: ValueEntry."Item Ledger Entry No."
  - Incoming path 2: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = False -> IF (NOT ValueEntry.FINDFIRST) = True
    - Unresolved incoming values: ValueEntry."Item Ledger Entry No."
  - Incoming path 3: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = False
    - Unresolved incoming values: ValueEntry."Item Ledger Entry No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment"
- Source: Codeunit6620.txt:4413
- Table field references:
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Document Type [Field 79, Option]
- Option member: Document Type::Sales Shipment - resolved; allowed values: [, Sales Shipment, Sales Invoice, Sales Return Receipt, Sales Credit Memo, Purchase Receipt, Purchase Invoice, Purchase Return Shipment, Purchase Credit Memo, Transfer Shipment, Transfer Receipt, Service Shipment, Service Invoice, Service Credit Memo, Posted Assembly]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = True -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True
    - Unresolved incoming values: ItemLedgerEntry."Document Type"
  - Incoming path 2: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = False -> IF (NOT ValueEntry.FINDFIRST) = True -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True
    - Unresolved incoming values: ItemLedgerEntry."Document Type"
  - Incoming path 3: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = False -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True
    - Unresolved incoming values: ItemLedgerEntry."Document Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)
- Source: Codeunit6620.txt:4416
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = True -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True
    - Unresolved incoming values: PostedAsmHeader
  - Incoming path 2: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = False -> IF (NOT ValueEntry.FINDFIRST) = True -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True
    - Unresolved incoming values: PostedAsmHeader
  - Incoming path 3: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = False -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True
    - Unresolved incoming values: PostedAsmHeader
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry.COUNT > 1
- Source: Codeunit6620.txt:4418
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = True -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True -> IF (NOT SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) = True
    - Unresolved incoming values: ValueEntry.COUNT
  - Incoming path 2: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = False -> IF (NOT ValueEntry.FINDFIRST) = True -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True -> IF (NOT SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) = True
    - Unresolved incoming values: ValueEntry.COUNT
  - Incoming path 3: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = False -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True -> IF (NOT SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) = True
    - Unresolved incoming values: ValueEntry.COUNT
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ValueEntry2.ISEMPTY
- Source: Codeunit6620.txt:4421
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = True -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True -> IF (NOT SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) = True -> IF (ValueEntry.COUNT > 1) = True
    - Unresolved incoming values: ValueEntry2.ISEMPTY
  - Incoming path 2: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = False -> IF (NOT ValueEntry.FINDFIRST) = True -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True -> IF (NOT SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) = True -> IF (ValueEntry.COUNT > 1) = True
    - Unresolved incoming values: ValueEntry2.ISEMPTY
  - Incoming path 3: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = False -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True -> IF (NOT SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) = True -> IF (ValueEntry.COUNT > 1) = True
    - Unresolved incoming values: ValueEntry2.ISEMPTY
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.GetLastToSalesLineNo

IF condition: ToSalesLine.FINDLAST
- Source: Codeunit6620.txt:3701
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.HandleAsmAttachedToSalesLine

IF condition: NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::Order,"Document Type"::"Blanket Order"])
- Source: Codeunit6620.txt:1219
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmHdrExistsForFromDocLine
- Source: Codeunit6620.txt:1222
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::Order,"Document Type"::"Blanket Or…) = True
    - Unresolved incoming values: AsmHdrExistsForFromDocLine
  - Incoming path 2: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::Order,"Document Type"::"Blanket Or…) = False
    - Unresolved incoming values: AsmHdrExistsForFromDocLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Assembly Policy" = Item."Assembly Policy"::"Assemble-to-Order") AND            (Item."Replenishment System" = Item."Replenishment System"::Assembly)
- Source: Codeunit6620.txt:1229
- Table field references:
  - Item -> Table 27 (Item).Assembly Policy [Field 910, Option]
  - Item -> Table 27 (Item).Replenishment System [Field 5419, Option]
- Option member: Assembly Policy::Assemble-to-Order - resolved; allowed values: Assemble-to-Stock, Assemble-to-Order
- Option member: Replenishment System::Assembly - resolved; allowed values: Purchase, Prod. Order, , Assembly
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::Order,"Document Type"::"Blanket Or…) = True -> IF (AsmHdrExistsForFromDocLine) = False
    - Unresolved incoming values: Item."Assembly Policy", Item."Replenishment System"
  - Incoming path 2: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::Order,"Document Type"::"Blanket Or…) = False -> IF (AsmHdrExistsForFromDocLine) = False
    - Unresolved incoming values: Item."Assembly Policy", Item."Replenishment System"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.InitCurrency

IF condition: CurrencyCode <> ''
- Source: Codeunit6620.txt:4137
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.InsertOldSalesCombDocNoLine

IF condition: CopyFromInvoice
- Source: Codeunit6620.txt:3769
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CopyFromInvoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.InsertOldSalesDocNoLine

IF condition: SkipCopyFromDescription
- Source: Codeunit6620.txt:3748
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

### Codeunit 6620.ReCalcSalesLine

IF condition: FromSalesHeader."Currency Code" <> "Currency Code"
- Source: Codeunit6620.txt:3928
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromSalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.Quantity <> 0
- Source: Codeunit6620.txt:3929
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True
    - Unresolved incoming values: SalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesHeader."Currency Code" <> ''
- Source: Codeunit6620.txt:3933
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True -> IF (SalesLine.Quantity <> 0) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code"
  - Incoming path 2: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True -> IF (SalesLine.Quantity <> 0) = False
    - Unresolved incoming values: FromSalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: Codeunit6620.txt:3948
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True -> IF (SalesLine.Quantity <> 0) = True -> IF (FromSalesHeader."Currency Code" <> '') = True
  - Incoming path 2: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True -> IF (SalesLine.Quantity <> 0) = False -> IF (FromSalesHeader."Currency Code" <> '') = True
  - Incoming path 3: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True -> IF (SalesLine.Quantity <> 0) = True -> IF (FromSalesHeader."Currency Code" <> '') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.Quantity <> 0
- Source: Codeunit6620.txt:3962
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True -> IF (SalesLine.Quantity <> 0) = True -> IF (FromSalesHeader."Currency Code" <> '') = True -> IF ("Currency Code" <> '') = True
    - Unresolved incoming values: SalesLine.Quantity
  - Incoming path 2: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True -> IF (SalesLine.Quantity <> 0) = False -> IF (FromSalesHeader."Currency Code" <> '') = True -> IF ("Currency Code" <> '') = True
    - Unresolved incoming values: SalesLine.Quantity
  - Incoming path 3: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True -> IF (SalesLine.Quantity <> 0) = True -> IF (FromSalesHeader."Currency Code" <> '') = False -> IF ("Currency Code" <> '') = True
    - Unresolved incoming values: SalesLine.Quantity
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.RetrieveSalesInvLine

IF condition: NOT LineCountsEqual
- Source: Codeunit6620.txt:4440
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LineCountsEqual
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PosNo > 1
- Source: Codeunit6620.txt:4443
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT LineCountsEqual) = True
    - Unresolved incoming values: PosNo
  - Incoming path 2: IF (NOT LineCountsEqual) = False
    - Unresolved incoming values: PosNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.SplitPstdSalesLinesPerILE

IF condition: FromShptOrRcpt
- Source: Codeunit6620.txt:2569
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromShptOrRcpt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)
- Source: Codeunit6620.txt:2577
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine.Quantity
  - Incoming path 2: IF (FromShptOrRcpt) = False
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLink OR MoveNegLines OR          NOT ExactCostRevMandatory
- Source: Codeunit6620.txt:2579
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True
    - Unresolved incoming values: ItemLedgEntry, CopyItemTrkg, FillExactCostRevLink, MoveNegLines, ExactCostRevMandatory
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True
    - Unresolved incoming values: ItemLedgEntry, CopyItemTrkg, FillExactCostRevLink, MoveNegLines, ExactCostRevMandatory
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = False
    - CopyItemTrkg := FALSE (source line 2575)
    - Unresolved incoming values: ItemLedgEntry, FillExactCostRevLink, MoveNegLines, ExactCostRevMandatory
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity >= 0
- Source: Codeunit6620.txt:2587
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True
    - Unresolved incoming values: Quantity
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = False -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True
    - Unresolved incoming values: Quantity
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLineBuf."Document Type"::"Return Order"]
- Source: Codeunit6620.txt:2589
- Table field references:
  - FromSalesLineBuf -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromSalesLineBuf."Document Type"
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromSalesLineBuf."Document Type"
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = False -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromSalesLineBuf."Document Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Shipped Qty. Not Returned" < 0
- Source: Codeunit6620.txt:2600
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = False -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: -"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")
- Source: Codeunit6620.txt:2603
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = False -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesLine."Quantity (Base)" > 0
- Source: Codeunit6620.txt:2604
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - Incoming path 2: IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - Incoming path 3: IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = False -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesLineBuf."Qty. per Unit of Measure" = 0
- Source: Codeunit6620.txt:2608
- Table field references:
  - FromSalesLineBuf -> Table 37 (Sales Line).Qty. per Unit of Measure [Field 5404, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True -> IF (FromSalesLine."Quantity (Base)" > 0) = True
    - Unresolved incoming values: FromSalesLineBuf."Qty. per Unit of Measure"
  - Incoming path 2: IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True -> IF (FromSalesLine."Quantity (Base)" > 0) = True
    - Unresolved incoming values: FromSalesLineBuf."Qty. per Unit of Measure"
  - Incoming path 3: IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True -> IF (FromSalesLine."Quantity (Base)" > 0) = True
    - Unresolved incoming values: FromSalesLineBuf."Qty. per Unit of Measure"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetSalesDocType(ItemLedgEntry) IN                [FromSalesLineBuf."Document Type"::Order,FromSalesLineBuf."Document Type"::"Return Order"]
- Source: Codeunit6620.txt:2620
- Table field references:
  - FromSalesLineBuf -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True -> IF (FromSalesLine."Quantity (Base)" > 0) = True -> IF (FromSalesLineBuf."Qty. per Unit of Measure" = 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromSalesLineBuf."Document Type"
  - Incoming path 2: IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True -> IF (FromSalesLine."Quantity (Base)" > 0) = True -> IF (FromSalesLineBuf."Qty. per Unit of Measure" = 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromSalesLineBuf."Document Type"
  - Incoming path 3: IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True -> IF (FromSalesLine."Quantity (Base)" > 0) = True -> IF (FromSalesLineBuf."Qty. per Unit of Measure" = 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromSalesLineBuf."Document Type"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromShptOrRcpt
- Source: Codeunit6620.txt:2625
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 2: CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 3: CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLine."Quantity (Base)" <> 0) AND FillExactCostRevLink
- Source: Codeunit6620.txt:2634
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT FromShptOrRcpt) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", FillExactCostRevLink
  - Incoming path 2: CASE  -> IF (NOT FromShptOrRcpt) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", FillExactCostRevLink
  - Incoming path 3: CASE  -> IF (NOT FromShptOrRcpt) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", FillExactCostRevLink
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.SplitSalesDocLinesPerItemTrkg

IF condition: FromShptOrRcpt
- Source: Codeunit6620.txt:2648
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromShptOrRcpt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR NOT ExactCostRevMandatory
- Source: Codeunit6620.txt:2656
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 2: IF (FromShptOrRcpt) = False
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesLine."Quantity (Base)" < 0
- Source: Codeunit6620.txt:2659
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf[1]."Document Type"::"Return Order"]
- Source: Codeunit6620.txt:2673
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True
    - Unresolved incoming values: ItemLedgEntry, SalesLineBuf
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True
    - Unresolved incoming values: ItemLedgEntry, SalesLineBuf
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromSalesLine."Quantity (Base)" < 0) = True
    - Unresolved incoming values: ItemLedgEntry, SalesLineBuf
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromShptOrRcpt
- Source: Codeunit6620.txt:2680
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True
    - Unresolved incoming values: FromShptOrRcpt
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Positive
- Source: Codeunit6620.txt:2687
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True
    - Unresolved incoming values: Positive
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True
    - Unresolved incoming values: Positive
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Sales Return Receipt","Document Type"::"Sales Credit Memo"]
- Source: Codeunit6620.txt:2692
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Remaining Quantity" < FromSalesLine."Quantity (Base)" * SignFactor
- Source: Codeunit6620.txt:2693
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True -> IF ("Document Type" IN ["Document Type"::"Sales Return Receipt","Document Type"::"Sales Credit Memo"]) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", SignFactor
  - Incoming path 2: IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True -> IF ("Document Type" IN ["Document Type"::"Sales Return Receipt","Document Type"::"Sales Credit Memo"]) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", SignFactor
  - Incoming path 3: IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True -> IF ("Document Type" IN ["Document Type"::"Sales Return Receipt","Document Type"::"Sales Credit Memo"]) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", SignFactor
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: -"Shipped Qty. Not Returned" < FromSalesLine."Quantity (Base)" * SignFactor
- Source: Codeunit6620.txt:2698
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True -> IF ("Document Type" IN ["Document Type"::"Sales Return Receipt","Document Type"::"Sales Credit Memo"]) = False
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", SignFactor
  - Incoming path 2: IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True -> IF ("Document Type" IN ["Document Type"::"Sales Return Receipt","Document Type"::"Sales Credit Memo"]) = False
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", SignFactor
  - Incoming path 3: IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True -> IF ("Document Type" IN ["Document Type"::"Sales Return Receipt","Document Type"::"Sales Credit Memo"]) = False
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", SignFactor
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReversibleQtyBase <> 0
- Source: Codeunit6620.txt:2703
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - ReversibleQtyBase := "Remaining Quantity" * SignFactor (source line 2694)
      - Upstream SignFactor has no tracked assignment on this path
  - Incoming path 2: CASE 
    - ReversibleQtyBase := "Remaining Quantity" * SignFactor (source line 2694)
      - Upstream SignFactor has no tracked assignment on this path
  - Incoming path 3: CASE 
    - ReversibleQtyBase := "Remaining Quantity" * SignFactor (source line 2694)
      - Upstream SignFactor has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Positive
- Source: Codeunit6620.txt:2704
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ReversibleQtyBase <> 0) = True
    - Unresolved incoming values: Positive
  - Incoming path 2: CASE  -> IF (ReversibleQtyBase <> 0) = True
    - Unresolved incoming values: Positive
  - Incoming path 3: CASE  -> IF (ReversibleQtyBase <> 0) = True
    - Unresolved incoming values: Positive
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsSplitItemLedgEntry(ItemLedgEntry)
- Source: Codeunit6620.txt:2705
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ReversibleQtyBase <> 0) = True -> IF (NOT Positive) = True
    - Unresolved incoming values: ItemLedgEntry
  - Incoming path 2: CASE  -> IF (ReversibleQtyBase <> 0) = True -> IF (NOT Positive) = True
    - Unresolved incoming values: ItemLedgEntry
  - Incoming path 3: CASE  -> IF (ReversibleQtyBase <> 0) = True -> IF (NOT Positive) = True
    - Unresolved incoming values: ItemLedgEntry
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLineBuf[i]."Qty. per Unit of Measure" = 0
- Source: Codeunit6620.txt:2709
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ReversibleQtyBase <> 0) = True -> IF (NOT Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE 
    - Unresolved incoming values: SalesLineBuf, i
  - Incoming path 2: CASE  -> IF (ReversibleQtyBase <> 0) = True -> IF (NOT Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE 
    - Unresolved incoming values: SalesLineBuf, i
  - Incoming path 3: CASE  -> IF (ReversibleQtyBase <> 0) = True -> IF (NOT Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE 
    - Unresolved incoming values: SalesLineBuf, i
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromShptOrRcpt
- Source: Codeunit6620.txt:2729
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE  -> IF (SalesLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 2: IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE  -> IF (SalesLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 3: IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE  -> IF (SalesLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLine."Quantity (Base)" <> 0) AND NOT Positive AND TempItemTrkgEntry.ISEMPTY
- Source: Codeunit6620.txt:2736
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (SalesLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> CASE  -> IF (NOT FromShptOrRcpt) = True -> CASE 
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", Positive, TempItemTrkgEntry.ISEMPTY
  - Incoming path 2: CASE  -> IF (SalesLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> CASE  -> IF (NOT FromShptOrRcpt) = True -> CASE 
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", Positive, TempItemTrkgEntry.ISEMPTY
  - Incoming path 3: CASE  -> IF (SalesLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> CASE  -> IF (NOT FromShptOrRcpt) = True -> CASE 
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", Positive, TempItemTrkgEntry.ISEMPTY
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.UpdateSalesLine

IF condition: RecalculateLines AND NOT FromSalesLine."System-Created Entry"
- Source: Codeunit6620.txt:1135
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).System-Created Entry [Field 101, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecalculateLines, FromSalesLine."System-Created Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')
- Source: Codeunit6620.txt:1139
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine.Type = ToSalesLine.Type::"G/L Account"
- Source: Codeunit6620.txt:1140
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type::G/L Account - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True
    - Unresolved incoming values: ToSalesLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc."No." <> FromSalesLine."No."
- Source: Codeunit6620.txt:1142
- Table field references:
  - GLAcc -> Table 15 (G/L Account).No. [Field 1, Code20]
  - FromSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True
    - Unresolved incoming values: GLAcc."No.", FromSalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyThisLine
- Source: Codeunit6620.txt:1145
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True
    - CopyThisLine := GLAcc."Direct Posting" (source line 1144)
      - Upstream GLAcc."Direct Posting" has no tracked assignment on this path
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False
    - CopyThisLine := GLAcc."Direct Posting" (source line 1144)
      - Upstream GLAcc."Direct Posting" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])
- Source: Codeunit6620.txt:1155
- Table field references:
  - FromSalesLine.Type IN: unresolved (field_not_found)
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Option member: Type::Resource - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True
    - Unresolved incoming values: FromSalesLine.Type IN, FromSalesLine.Type
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True
    - Unresolved incoming values: FromSalesLine.Type IN, FromSalesLine.Type
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False
    - Unresolved incoming values: FromSalesLine.Type IN, FromSalesLine.Type
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHeader."Prices Including VAT" <> ToSalesHeader."Prices Including VAT")
- Source: Codeunit6620.txt:1156
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
  - ToSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
  - FromSalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
  - ToSalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine.Quantity <> 0
- Source: Codeunit6620.txt:1165
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True
    - Unresolved incoming values: ToSalesLine.Quantity
  - Incoming path 2: IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True
    - Unresolved incoming values: ToSalesLine.Quantity
  - Incoming path 3: IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True
    - Unresolved incoming values: ToSalesLine.Quantity
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) AND              (FromSalesLine."Purchasing Code" <> '')
- Source: Codeunit6620.txt:1169
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - FromSalesLine -> Table 37 (Sales Line).Purchasing Code [Field 5711, Code10]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True -> IF (ToSalesLine.Quantity <> 0) = True
    - Unresolved incoming values: ToSalesLine."Document Type", FromSalesLine."Purchasing Code"
  - Incoming path 2: IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True -> IF (ToSalesLine.Quantity <> 0) = True
    - Unresolved incoming values: ToSalesLine."Document Type", FromSalesLine."Purchasing Code"
  - Incoming path 3: IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True -> IF (ToSalesLine.Quantity <> 0) = True
    - Unresolved incoming values: ToSalesLine."Document Type", FromSalesLine."Purchasing Code"
  - 22 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLine.Type = FromSalesLine.Type::" ") AND (FromSalesLine."No." <> '')
- Source: Codeunit6620.txt:1174
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True -> IF (ToSalesLine.Quantity <> 0) = True -> IF ((ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) AND              (FromSalesLine.…) = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine."No."
  - Incoming path 2: IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True -> IF (ToSalesLine.Quantity <> 0) = True -> IF ((ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) AND              (FromSalesLine.…) = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine."No."
  - Incoming path 3: IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True -> IF (ToSalesLine.Quantity <> 0) = True -> IF ((ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) AND              (FromSalesLine.…) = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine."No."
  - 48 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order
- Source: Codeunit6620.txt:1178
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False
    - Unresolved incoming values: ToSalesLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)
- Source: Codeunit6620.txt:1182
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Appl.-from Item Entry [Field 5811, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True
    - Unresolved incoming values: RecalculateAmount, FromSalesLine."Appl.-from Item Entry"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False
    - Unresolved incoming values: RecalculateAmount, FromSalesLine."Appl.-from Item Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')
- Source: Codeunit6620.txt:1183
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - ToSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True
    - Unresolved incoming values: ToSalesLine.Type, ToSalesLine."No."
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True
    - Unresolved incoming values: ToSalesLine.Type, ToSalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")
- Source: Codeunit6620.txt:1190
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).VAT Bus. Posting Group [Field 89, Code10]
  - ToSalesLine -> Table 37 (Sales Line).VAT Prod. Posting Group [Field 90, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True
    - Unresolved incoming values: ToSalesLine."VAT Bus. Posting Group", ToSalesLine."VAT Prod. Posting Group"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True
    - Unresolved incoming values: ToSalesLine."VAT Bus. Posting Group", ToSalesLine."VAT Prod. Posting Group"
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = False
    - Unresolved incoming values: ToSalesLine."VAT Bus. Posting Group", ToSalesLine."VAT Prod. Posting Group"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')
- Source: Codeunit6620.txt:1194
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - ToSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True
    - Unresolved incoming values: ToSalesLine.Type, ToSalesLine."No."
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True
    - Unresolved incoming values: ToSalesLine.Type, ToSalesLine."No."
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = False -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True
    - Unresolved incoming values: ToSalesLine.Type, ToSalesLine."No."
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment
- Source: Codeunit6620.txt:1196
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
  - ToSalesLine.IsShipment: unresolved (field_not_found)
- Option member: Costing Method::Standard - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True
    - Unresolved incoming values: Item."Costing Method", ToSalesLine.IsShipment
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True
    - Unresolved incoming values: Item."Costing Method", ToSalesLine.IsShipment
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = False -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True
    - Unresolved incoming values: Item."Costing Method", ToSalesLine.IsShipment
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.Reserve = Item.Reserve::Optional
- Source: Codeunit6620.txt:1199
- Table field references:
  - Item -> Table 27 (Item).Reserve [Field 100, Option]
- Option member: Reserve::Optional - resolved; allowed values: Never, Optional, Always
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True
    - Unresolved incoming values: Item.Reserve
  - Incoming path 2: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True
    - Unresolved incoming values: Item.Reserve
  - Incoming path 3: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = False -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True
    - Unresolved incoming values: Item.Reserve
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine.Reserve = ToSalesLine.Reserve::Always
- Source: Codeunit6620.txt:1203
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Reserve [Field 96, Option]
- Option member: Reserve::Always - resolved; allowed values: Never, Optional, Always
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True -> IF (Item.Reserve = Item.Reserve::Optional) = True
    - ToSalesLine.Reserve := ToSalesHeader.Reserve (source line 1200)
      - Upstream ToSalesHeader.Reserve has no tracked assignment on this path
  - Incoming path 2: IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True -> IF (Item.Reserve = Item.Reserve::Optional) = True
    - ToSalesLine.Reserve := ToSalesHeader.Reserve (source line 1200)
      - Upstream ToSalesHeader.Reserve has no tracked assignment on this path
  - Incoming path 3: IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = False -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True -> IF (Item.Reserve = Item.Reserve::Optional) = True
    - ToSalesLine.Reserve := ToSalesHeader.Reserve (source line 1200)
      - Upstream ToSalesHeader.Reserve has no tracked assignment on this path
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesHeader."Shipment Date" <> 0D
- Source: Codeunit6620.txt:1204
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Shipment Date [Field 21, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True -> IF (Item.Reserve = Item.Reserve::Optional) = True -> IF (ToSalesLine.Reserve = ToSalesLine.Reserve::Always) = True
    - Unresolved incoming values: ToSalesHeader."Shipment Date"
  - Incoming path 2: IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True -> IF (Item.Reserve = Item.Reserve::Optional) = True -> IF (ToSalesLine.Reserve = ToSalesLine.Reserve::Always) = True
    - Unresolved incoming values: ToSalesHeader."Shipment Date"
  - Incoming path 3: IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = False -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True -> IF (Item.Reserve = Item.Reserve::Optional) = True -> IF (ToSalesLine.Reserve = ToSalesLine.Reserve::Always) = True
    - Unresolved incoming values: ToSalesHeader."Shipment Date"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 1003.UpdateQtyToTransfer

IF condition: "Contract Line"
- Source: Table1003.txt:1397
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 111.AsmToShipmentExists

IF condition: NOT PostedAssembleToOrderLink.AsmExistsForPostedShipmentLine(Rec)
- Source: Table111.txt:628
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 113.GetItemLedgEntries

IF condition: SetQuantity
- Source: Table113.txt:436
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetQuantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type <> Type::Item
- Source: Table113.txt:440
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry.FINDSET
- Source: Table113.txt:446
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True
    - Unresolved incoming values: ValueEntry.FINDSET
  - Incoming path 2: IF (SetQuantity) = True -> IF (Type <> Type::Item) = False
    - Unresolved incoming values: ValueEntry.FINDSET
  - Incoming path 3: IF (SetQuantity) = False
    - Unresolved incoming values: ValueEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SetQuantity
- Source: Table113.txt:450
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True -> IF (ValueEntry.FINDSET) = True
    - Unresolved incoming values: SetQuantity
  - Incoming path 2: IF (SetQuantity) = True -> IF (Type <> Type::Item) = False -> IF (ValueEntry.FINDSET) = True
    - Unresolved incoming values: SetQuantity
  - Incoming path 3: IF (SetQuantity) = False -> IF (ValueEntry.FINDSET) = True
    - Unresolved incoming values: SetQuantity
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TempItemLedgEntry."Shipped Qty. Not Returned") > ABS(TempItemLedgEntry.Quantity)
- Source: Table113.txt:452
- Table field references:
  - TempItemLedgEntry -> Table 32 (Item Ledger Entry).Shipped Qty. Not Returned [Field 5818, Decimal]
  - TempItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True
    - TempItemLedgEntry.Quantity := ValueEntry."Invoiced Quantity" (source line 451)
      - Upstream ValueEntry."Invoiced Quantity" has no tracked assignment on this path
    - Unresolved incoming values: TempItemLedgEntry."Shipped Qty. Not Returned"
  - Incoming path 2: IF (SetQuantity) = True -> IF (Type <> Type::Item) = False -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True
    - TempItemLedgEntry.Quantity := ValueEntry."Invoiced Quantity" (source line 451)
      - Upstream ValueEntry."Invoiced Quantity" has no tracked assignment on this path
    - Unresolved incoming values: TempItemLedgEntry."Shipped Qty. Not Returned"
  - Incoming path 3: IF (SetQuantity) = False -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True
    - TempItemLedgEntry.Quantity := ValueEntry."Invoiced Quantity" (source line 451)
      - Upstream ValueEntry."Invoiced Quantity" has no tracked assignment on this path
    - Unresolved incoming values: TempItemLedgEntry."Shipped Qty. Not Returned"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry.INSERT
- Source: Table113.txt:455
- Table field references:
  - TempItemLedgEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True -> IF (ABS(TempItemLedgEntry."Shipped Qty. Not Returned") > ABS(TempItemLedgEntry.Quantity)) = True
    - Unresolved incoming values: TempItemLedgEntry.INSERT
  - Incoming path 2: IF (SetQuantity) = True -> IF (Type <> Type::Item) = False -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True -> IF (ABS(TempItemLedgEntry."Shipped Qty. Not Returned") > ABS(TempItemLedgEntry.Quantity)) = True
    - Unresolved incoming values: TempItemLedgEntry.INSERT
  - Incoming path 3: IF (SetQuantity) = False -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True -> IF (ABS(TempItemLedgEntry."Shipped Qty. Not Returned") > ABS(TempItemLedgEntry.Quantity)) = True
    - Unresolved incoming values: TempItemLedgEntry.INSERT
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 115.GetItemLedgEntries

IF condition: SetQuantity
- Source: Table115.txt:389
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetQuantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type <> Type::Item
- Source: Table115.txt:393
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry.FINDSET
- Source: Table115.txt:399
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True
    - Unresolved incoming values: ValueEntry.FINDSET
  - Incoming path 2: IF (SetQuantity) = True -> IF (Type <> Type::Item) = False
    - Unresolved incoming values: ValueEntry.FINDSET
  - Incoming path 3: IF (SetQuantity) = False
    - Unresolved incoming values: ValueEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SetQuantity
- Source: Table115.txt:403
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True -> IF (ValueEntry.FINDSET) = True
    - Unresolved incoming values: SetQuantity
  - Incoming path 2: IF (SetQuantity) = True -> IF (Type <> Type::Item) = False -> IF (ValueEntry.FINDSET) = True
    - Unresolved incoming values: SetQuantity
  - Incoming path 3: IF (SetQuantity) = False -> IF (ValueEntry.FINDSET) = True
    - Unresolved incoming values: SetQuantity
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TempItemLedgEntry."Shipped Qty. Not Returned") > ABS(TempItemLedgEntry.Quantity)
- Source: Table115.txt:405
- Table field references:
  - TempItemLedgEntry -> Table 32 (Item Ledger Entry).Shipped Qty. Not Returned [Field 5818, Decimal]
  - TempItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True
    - TempItemLedgEntry.Quantity := ValueEntry."Invoiced Quantity" (source line 404)
      - Upstream ValueEntry."Invoiced Quantity" has no tracked assignment on this path
    - Unresolved incoming values: TempItemLedgEntry."Shipped Qty. Not Returned"
  - Incoming path 2: IF (SetQuantity) = True -> IF (Type <> Type::Item) = False -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True
    - TempItemLedgEntry.Quantity := ValueEntry."Invoiced Quantity" (source line 404)
      - Upstream ValueEntry."Invoiced Quantity" has no tracked assignment on this path
    - Unresolved incoming values: TempItemLedgEntry."Shipped Qty. Not Returned"
  - Incoming path 3: IF (SetQuantity) = False -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True
    - TempItemLedgEntry.Quantity := ValueEntry."Invoiced Quantity" (source line 404)
      - Upstream ValueEntry."Invoiced Quantity" has no tracked assignment on this path
    - Unresolved incoming values: TempItemLedgEntry."Shipped Qty. Not Returned"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry.INSERT
- Source: Table115.txt:408
- Table field references:
  - TempItemLedgEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SetQuantity) = True -> IF (Type <> Type::Item) = True -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True -> IF (ABS(TempItemLedgEntry."Shipped Qty. Not Returned") > ABS(TempItemLedgEntry.Quantity)) = True
    - Unresolved incoming values: TempItemLedgEntry.INSERT
  - Incoming path 2: IF (SetQuantity) = True -> IF (Type <> Type::Item) = False -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True -> IF (ABS(TempItemLedgEntry."Shipped Qty. Not Returned") > ABS(TempItemLedgEntry.Quantity)) = True
    - Unresolved incoming values: TempItemLedgEntry.INSERT
  - Incoming path 3: IF (SetQuantity) = False -> IF (ValueEntry.FINDSET) = True -> IF (SetQuantity) = True -> IF (ABS(TempItemLedgEntry."Shipped Qty. Not Returned") > ABS(TempItemLedgEntry.Quantity)) = True
    - Unresolved incoming values: TempItemLedgEntry.INSERT
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 18.CustBlockedErrorMessage

IF condition: Transaction
- Source: Table18.txt:1485
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Transaction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.AutoReserve

IF condition: QtyToReserveBase <> 0
- Source: Table37.txt:3330
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToReserveBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FullAutoReservation
- Source: Table37.txt:3335
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToReserveBase <> 0) = True
    - Unresolved incoming values: FullAutoReservation
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text011,TRUE)
- Source: Table37.txt:3337
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToReserveBase <> 0) = True -> IF (NOT FullAutoReservation) = True
    - Unresolved incoming values: Text011
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.CheckLocationOnWMS

IF condition: Type = Type::Item
- Source: Table37.txt:5162
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Quantity (Base)" <> 0
- Source: Table37.txt:5164
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Document Type"
- Source: Table37.txt:5165
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Shipment No." = ''
- Source: Table37.txt:5167
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> IF ("Quantity (Base)" <> 0) = True -> CASE "Document Type" IN ("Document Type"::Invoice)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.GET("Location Code") AND Location."Directed Put-away and Pick"
- Source: Table37.txt:5168
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> IF ("Quantity (Base)" <> 0) = True -> CASE "Document Type" IN ("Document Type"::Invoice) -> IF ("Shipment No." = '') = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Return Receipt No." = ''
- Source: Table37.txt:5173
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> IF ("Quantity (Base)" <> 0) = True -> CASE "Document Type" IN ("Document Type"::"Credit Memo")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.GET("Location Code") AND Location."Directed Put-away and Pick"
- Source: Table37.txt:5174
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> IF ("Quantity (Base)" <> 0) = True -> CASE "Document Type" IN ("Document Type"::"Credit Memo") -> IF ("Return Receipt No." = '') = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.SetSalesHeader

IF condition: SalesHeader."Currency Code" = ''
- Source: Table37.txt:2974
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.SalesLineCheck

IF condition: SalesLineShowWarning(SalesLine,Recalculate)
- Source: Codeunit311.txt:51
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine, Recalculate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Rollback
- Source: Codeunit311.txt:54
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLineShowWarning(SalesLine,Recalculate)) = True
    - Rollback := ShowAndHandleAvailabilityPage (source line 52)
      - Upstream ShowAndHandleAvailabilityPage has no tracked assignment on this path
  - Incoming path 2: IF (SalesLineShowWarning(SalesLine,Recalculate)) = False
    - Unresolved incoming values: Rollback
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ATOLink.SalesLineCheckAvailShowWarning(SalesLine,TempAsmHeader,TempAsmLine)
- Source: Codeunit311.txt:55
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLineShowWarning(SalesLine,Recalculate)) = True -> IF (NOT Rollback) = True
    - Unresolved incoming values: SalesLine, TempAsmHeader, TempAsmLine
  - Incoming path 2: IF (SalesLineShowWarning(SalesLine,Recalculate)) = False -> IF (NOT Rollback) = True
    - Unresolved incoming values: SalesLine, TempAsmHeader, TempAsmLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.DeleteSalesLines

IF condition: SalesLine2.FIND('>')
- Source: Codeunit378.txt:381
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

### Codeunit 6620.CopyAsmOrderToAsmOrder

IF condition: ToAsmHeaderDocType = -1
- Source: Codeunit6620.txt:4284
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToAsmHeaderDocType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BasicAsmOrderCopy
- Source: Codeunit6620.txt:4287
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToAsmHeaderDocType = -1) = True
    - BasicAsmOrderCopy := ToAsmHeaderDocNo <> '' (source line 4286)
      - Upstream ToAsmHeaderDocNo has no tracked assignment on this path
  - Incoming path 2: IF (ToAsmHeaderDocType = -1) = False
    - BasicAsmOrderCopy := ToAsmHeaderDocNo <> '' (source line 4286)
      - Upstream ToAsmHeaderDocNo has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine.AsmToOrderExists(FromAsmHeader)
- Source: Codeunit6620.txt:4290
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = False
    - Unresolved incoming values: FromAsmHeader
  - Incoming path 2: IF (ToAsmHeaderDocType = -1) = False -> IF (BasicAsmOrderCopy) = False
    - Unresolved incoming values: FromAsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InclAsmHeader
- Source: Codeunit6620.txt:4297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = True
    - Unresolved incoming values: InclAsmHeader
  - Incoming path 2: IF (ToAsmHeaderDocType = -1) = False -> IF (BasicAsmOrderCopy) = True
    - Unresolved incoming values: InclAsmHeader
  - Incoming path 3: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = False -> IF (ToSalesLine.AsmToOrderExists(FromAsmHeader)) = True
    - InclAsmHeader := TRUE (source line 4294)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BasicAsmOrderCopy
- Source: Codeunit6620.txt:4298
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = True
    - BasicAsmOrderCopy := ToAsmHeaderDocNo <> '' (source line 4286)
      - Upstream ToAsmHeaderDocNo has no tracked assignment on this path
  - Incoming path 2: IF (ToAsmHeaderDocType = -1) = False -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = True
    - BasicAsmOrderCopy := ToAsmHeaderDocNo <> '' (source line 4286)
      - Upstream ToAsmHeaderDocNo has no tracked assignment on this path
  - Incoming path 3: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = False -> IF (ToSalesLine.AsmToOrderExists(FromAsmHeader)) = True -> IF (InclAsmHeader) = True
    - Unresolved incoming values: BasicAsmOrderCopy
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BasicAsmOrderCopy
- Source: Codeunit6620.txt:4306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = False
    - BasicAsmOrderCopy := ToAsmHeaderDocNo <> '' (source line 4286)
      - Upstream ToAsmHeaderDocNo has no tracked assignment on this path
  - Incoming path 2: IF (ToAsmHeaderDocType = -1) = False -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = False
    - BasicAsmOrderCopy := ToAsmHeaderDocNo <> '' (source line 4286)
      - Upstream ToAsmHeaderDocNo has no tracked assignment on this path
  - Incoming path 3: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = False -> IF (ToSalesLine.AsmToOrderExists(FromAsmHeader)) = True -> IF (InclAsmHeader) = False
    - Unresolved incoming values: BasicAsmOrderCopy
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT BasicAsmOrderCopy
- Source: Codeunit6620.txt:4309
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True
    - Unresolved incoming values: BasicAsmOrderCopy
  - Incoming path 2: IF (ToAsmHeaderDocType = -1) = False -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True
    - Unresolved incoming values: BasicAsmOrderCopy
  - Incoming path 3: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = False -> IF (ToSalesLine.AsmToOrderExists(FromAsmHeader)) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True
    - Unresolved incoming values: BasicAsmOrderCopy
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order
- Source: Codeunit6620.txt:4318
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True -> IF (NOT BasicAsmOrderCopy) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 2: IF (ToAsmHeaderDocType = -1) = False -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True -> IF (NOT BasicAsmOrderCopy) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 3: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = False -> IF (ToSalesLine.AsmToOrderExists(FromAsmHeader)) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True -> IF (NOT BasicAsmOrderCopy) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Shipment Date" = 0D
- Source: Codeunit6620.txt:4319
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Shipment Date [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True -> IF (NOT BasicAsmOrderCopy) = True -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) = True
    - Unresolved incoming values: ToSalesLine."Shipment Date"
  - Incoming path 2: IF (ToAsmHeaderDocType = -1) = False -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True -> IF (NOT BasicAsmOrderCopy) = True -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) = True
    - Unresolved incoming values: ToSalesLine."Shipment Date"
  - Incoming path 3: IF (BasicAsmOrderCopy) = False -> IF (ToSalesLine.AsmToOrderExists(FromAsmHeader)) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True -> IF (NOT BasicAsmOrderCopy) = True -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) = True
    - Unresolved incoming values: ToSalesLine."Shipment Date"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.GetAsmOrderType

IF condition: SalesLineDocType IN [SalesLineDocType::Quote,SalesLineDocType::Order,SalesLineDocType::"Blanket Order"]
- Source: Codeunit6620.txt:4462
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLineDocType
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

### Codeunit 6620.SetDefaultValuesToSalesLine

IF condition: ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order
- Source: Codeunit6620.txt:4650
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Document Type" = ToSalesLine."Document Type"::"Blanket Order"
- Source: Codeunit6620.txt:4695
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Blanket Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 2: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False
    - Unresolved incoming values: ToSalesLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Document Type" IN          [ToSalesLine."Document Type"::"Return Order",ToSalesLine."Document Type"::"Credit Memo"]
- Source: Codeunit6620.txt:4700
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::"Blanket Order") = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 2: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::"Blanket Order") = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 3: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::"Blanket Order") = False
    - Unresolved incoming values: ToSalesLine."Document Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CreateToHeader AND RecalculateLines
- Source: Codeunit6620.txt:4707
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::"Blanket Order") = True -> IF (ToSalesLine."Document Type" IN          [ToSalesLine."Document Type"::"Return Order",ToSalesLine."D…) = True
    - Unresolved incoming values: CreateToHeader, RecalculateLines
  - Incoming path 2: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::"Blanket Order") = True -> IF (ToSalesLine."Document Type" IN          [ToSalesLine."Document Type"::"Return Order",ToSalesLine."D…) = True
    - Unresolved incoming values: CreateToHeader, RecalculateLines
  - Incoming path 3: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::"Blanket Order") = False -> IF (ToSalesLine."Document Type" IN          [ToSalesLine."Document Type"::"Return Order",ToSalesLine."D…) = True
    - Unresolved incoming values: CreateToHeader, RecalculateLines
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.UpdateRevSalesLineAmount

IF condition: (OrgQtyBase = 0) OR (SalesLine.Quantity = 0)
- Source: Codeunit6620.txt:4059
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OrgQtyBase, SalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 903.Reopen

IF condition: "Document Type" = "Document Type"::Order
- Source: Codeunit903.txt:61
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.UpdateOrderTracking

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::None
- Source: Codeunit99000831.txt:831
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)
- Source: Codeunit99000831.txt:847
- Table field references:
  - TempReservEntry -> Table 337 (Reservation Entry).Entry No. [Field 1, Integer]
  - TempReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: TempReservEntry."Entry No.", TempReservEntry.Positive
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: TempReservEntry."Entry No.", TempReservEntry.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus
- Source: Codeunit99000831.txt:848
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry."Entry No." <> 0
- Source: Codeunit99000831.txt:852
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: SurplusEntry."Entry No."
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: SurplusEntry."Entry No."
  - Incoming path 3: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = False
    - Unresolved incoming values: SurplusEntry."Entry No."
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Quantity (Base)" = 0
- Source: Codeunit99000831.txt:853
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Entry No." <> 0) = True
    - ReservEntry."Quantity (Base)" := ReservationMgt.MatchSurplus(ReservEntry,SurplusEntry,                 ReservEntry."Quantity (Base)",NOT ReservEntry.Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 849)
      - Upstream ReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Entry No." <> 0) = True
    - ReservEntry."Quantity (Base)" := ReservationMgt.MatchSurplus(ReservEntry,SurplusEntry,                 ReservEntry."Quantity (Base)",NOT ReservEntry.Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 849)
      - Upstream ReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Entry No." <> 0) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempReservEntry.INSERT
- Source: Codeunit99000831.txt:860
- Table field references:
  - TempReservEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Entry No." <> 0) = True -> IF (ReservEntry."Quantity (Base)" = 0) = True
    - Unresolved incoming values: TempReservEntry.INSERT
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Entry No." <> 0) = True -> IF (ReservEntry."Quantity (Base)" = 0) = True
    - Unresolved incoming values: TempReservEntry.INSERT
  - Incoming path 3: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Entry No." <> 0) = True -> IF (ReservEntry."Quantity (Base)" = 0) = True
    - Unresolved incoming values: TempReservEntry.INSERT
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000832.ReservQuantity

CASE condition: SalesLine."Document Type"
- Source: Codeunit99000832.txt:132
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoReserve

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Service Line"]
- Source: Codeunit99000845.txt:1206
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]
- Source: Codeunit99000845.txt:1209
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = False
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]
- Source: Codeunit99000845.txt:1212
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = False
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" = DATABASE::"Sales Line"
- Source: Codeunit99000845.txt:1216
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)
- Source: Codeunit99000845.txt:1217
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
  - ForSalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype", ForSalesLine.Quantity
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype", ForSalesLine.Quantity
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype", ForSalesLine.Quantity
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" = DATABASE::"Sales Line"
- Source: Codeunit99000845.txt:1220
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CalcReservEntry."Source Subtype" = 5) AND (ForSalesLine.Quantity >= 0)
- Source: Codeunit99000845.txt:1221
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
  - ForSalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype", ForSalesLine.Quantity
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype", ForSalesLine.Quantity
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype", ForSalesLine.Quantity
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StopReservation
- Source: Codeunit99000845.txt:1224
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 5) AND (ForSalesLine.Quantity >= 0)) = True
    - StopReservation := TRUE (source line 1222)
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 5) AND (ForSalesLine.Quantity >= 0)) = True
    - StopReservation := TRUE (source line 1222)
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 5) AND (ForSalesLine.Quantity >= 0)) = True
    - StopReservation := TRUE (source line 1222)
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))
- Source: Codeunit99000845.txt:1230
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: MaxQtyToReserveBase, RemainingQtyToReserveBase
  - Incoming path 2: CASE 
    - Unresolved incoming values: MaxQtyToReserveBase, RemainingQtyToReserveBase
  - Incoming path 3: CASE 
    - Unresolved incoming values: MaxQtyToReserveBase, RemainingQtyToReserveBase
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (RemainingQtyToReserveBase <> 0) AND          HandleItemTracking AND          ItemTrackingCode."SN Specific Tracking"
- Source: Codeunit99000845.txt:1235
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE 
    - RemainingQtyToReserveBase := MaxQtyToReserveBase (source line 1232)
      - Upstream MaxQtyToReserveBase has no tracked assignment on this path
    - Unresolved incoming values: HandleItemTracking, ItemTrackingCode."SN Specific Tracking"
  - Incoming path 2: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE 
    - RemainingQtyToReserveBase := MaxQtyToReserveBase (source line 1232)
      - Upstream MaxQtyToReserveBase has no tracked assignment on this path
    - Unresolved incoming values: HandleItemTracking, ItemTrackingCode."SN Specific Tracking"
  - Incoming path 3: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE 
    - RemainingQtyToReserveBase := MaxQtyToReserveBase (source line 1232)
      - Upstream MaxQtyToReserveBase has no tracked assignment on this path
    - Unresolved incoming values: HandleItemTracking, ItemTrackingCode."SN Specific Tracking"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainingQtyToReserveBase = 0
- Source: Codeunit99000845.txt:1242
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE  -> IF ((RemainingQtyToReserveBase <> 0) AND          HandleItemTracking AND          ItemTrackingCode."SN …) = True -> CASE 
    - RemainingQtyToReserveBase := 1 (source line 1239)
  - Incoming path 2: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE  -> IF ((RemainingQtyToReserveBase <> 0) AND          HandleItemTracking AND          ItemTrackingCode."SN …) = True -> CASE 
    - RemainingQtyToReserveBase := 1 (source line 1239)
  - Incoming path 3: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE  -> IF ((RemainingQtyToReserveBase <> 0) AND          HandleItemTracking AND          ItemTrackingCode."SN …) = True -> CASE 
    - RemainingQtyToReserveBase := 1 (source line 1239)
  - 69 additional incoming paths omitted.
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

### Codeunit 99000845.SetSalesLine

IF condition: NewSalesLine.Type = NewSalesLine.Type::Item
- Source: Codeunit99000845.txt:134
- Table field references:
  - NewSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewSalesLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 343.SalesHeaderShowWarning

IF condition: SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning"
- Source: Page343.txt:206
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Credit Warnings [Field 4, Option]
- Option member: Credit Warnings::No Warning - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Credit Warnings"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Currency Code" = ''
- Source: Page343.txt:210
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 2: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = False
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SalesHeader."Document Type" IN               [SalesHeader."Document Type"::Quote,                SalesHeader."Document Type"::Order,                SalesHeader."Document Type"::"Return Order"])
- Source: Page343.txt:219
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Quote - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True -> IF (SalesHeader."Currency Code" = '') = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = False -> IF (SalesHeader."Currency Code" = '') = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 3: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True -> IF (SalesHeader."Currency Code" = '') = False
    - Unresolved incoming values: SalesHeader."Document Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustRec."Cr. Limit Parent Customer No." <> ''
- Source: Page343.txt:231
- Table field references:
  - CustRec -> Table 18 (Customer).Cr. Limit Parent Customer No. [Field 50022, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True -> IF (SalesHeader."Currency Code" = '') = True -> IF (NOT (SalesHeader."Document Type" IN               [SalesHeader."Document Type"::Quote,             …) = True
    - Unresolved incoming values: CustRec."Cr. Limit Parent Customer No."
  - Incoming path 2: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = False -> IF (SalesHeader."Currency Code" = '') = True -> IF (NOT (SalesHeader."Document Type" IN               [SalesHeader."Document Type"::Quote,             …) = True
    - Unresolved incoming values: CustRec."Cr. Limit Parent Customer No."
  - Incoming path 3: IF (SalesSetup."Credit Warnings" =          SalesSetup."Credit Warnings"::"No Warning") = True -> IF (SalesHeader."Currency Code" = '') = False -> IF (NOT (SalesHeader."Document Type" IN               [SalesHeader."Document Type"::Quote,             …) = True
    - Unresolved incoming values: CustRec."Cr. Limit Parent Customer No."
  - 5 additional incoming paths omitted.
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

### Table 37.GetUnitCost

IF condition: GetSKU
- Source: Table37.txt:3612
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GetSKU
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.UpdateWithWarehouseShip

IF condition: Type = Type::Item
- Source: Table37.txt:4265
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Table37.txt:4266
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireShipment("Location Code")
- Source: Table37.txt:4268
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> CASE TRUE IN (("Document Type" IN ["Document Type"::Quote,"Document Type"::Order]) AND (Quantity >= 0))
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireReceive("Location Code")
- Source: Table37.txt:4273
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> CASE TRUE IN (("Document Type" IN ["Document Type"::Quote,"Document Type"::Order]) AND (Quantity < 0))
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireReceive("Location Code")
- Source: Table37.txt:4278
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> CASE TRUE IN (("Document Type" = "Document Type"::"Return Order") AND (Quantity >= 0))
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireShipment("Location Code")
- Source: Table37.txt:4283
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

### Table 904.ATOCopyCheckAvailShowWarning

IF condition: SalesLine."Qty. to Assemble to Order" = 0
- Source: Table904.txt:790
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Qty. to Assemble to Order [Field 900, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Qty. to Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesSetup."Stockout Warning"
- Source: Table904.txt:794
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Stockout Warning [Field 5, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Assemble to Order" = 0) = True
    - Unresolved incoming values: SalesSetup."Stockout Warning"
  - Incoming path 2: IF (SalesLine."Qty. to Assemble to Order" = 0) = False
    - Unresolved incoming values: SalesSetup."Stockout Warning"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Recalculate
- Source: Table904.txt:802
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = True
    - Unresolved incoming values: Recalculate
  - Incoming path 2: IF (SalesLine."Qty. to Assemble to Order" = 0) = False -> IF (NOT SalesSetup."Stockout Warning") = True
    - Unresolved incoming values: Recalculate
  - Incoming path 3: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = False
    - Unresolved incoming values: Recalculate
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.PstdATOCopyCheckAvailShowWarn

IF condition: SalesLine."Qty. to Assemble to Order" = 0
- Source: Table904.txt:811
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Qty. to Assemble to Order [Field 900, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Qty. to Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesSetup."Stockout Warning"
- Source: Table904.txt:815
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Stockout Warning [Field 5, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Assemble to Order" = 0) = True
    - Unresolved incoming values: SalesSetup."Stockout Warning"
  - Incoming path 2: IF (SalesLine."Qty. to Assemble to Order" = 0) = False
    - Unresolved incoming values: SalesSetup."Stockout Warning"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Recalculate
- Source: Table904.txt:823
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = True
    - Unresolved incoming values: Recalculate
  - Incoming path 2: IF (SalesLine."Qty. to Assemble to Order" = 0) = False -> IF (NOT SalesSetup."Stockout Warning") = True
    - Unresolved incoming values: Recalculate
  - Incoming path 3: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = False
    - Unresolved incoming values: Recalculate
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.SalesLineShowWarning

IF condition: SalesLine."Drop Shipment"
- Source: Codeunit311.txt:120
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Drop Shipment [Field 73, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Drop Shipment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.IsServiceItem
- Source: Codeunit311.txt:122
- Table field references:
  - SalesLine.IsServiceItem: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Drop Shipment") = True
    - Unresolved incoming values: SalesLine.IsServiceItem
  - Incoming path 2: IF (SalesLine."Drop Shipment") = False
    - Unresolved incoming values: SalesLine.IsServiceItem
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FullQtyIsForAsmToOrder
- Source: Codeunit311.txt:124
- Table field references:
  - SalesLine.FullQtyIsForAsmToOrder: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = True
    - Unresolved incoming values: SalesLine.FullQtyIsForAsmToOrder
  - Incoming path 2: IF (SalesLine."Drop Shipment") = False -> IF (SalesLine.IsServiceItem) = True
    - Unresolved incoming values: SalesLine.FullQtyIsForAsmToOrder
  - Incoming path 3: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = False
    - Unresolved incoming values: SalesLine.FullQtyIsForAsmToOrder
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ShowWarningForThisItem(SalesLine."No.")
- Source: Codeunit311.txt:126
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = True -> IF (SalesLine.FullQtyIsForAsmToOrder) = True
    - Unresolved incoming values: SalesLine."No."
  - Incoming path 2: IF (SalesLine."Drop Shipment") = False -> IF (SalesLine.IsServiceItem) = True -> IF (SalesLine.FullQtyIsForAsmToOrder) = True
    - Unresolved incoming values: SalesLine."No."
  - Incoming path 3: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = False -> IF (SalesLine.FullQtyIsForAsmToOrder) = True
    - Unresolved incoming values: SalesLine."No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldSalesLine.FIND
- Source: Codeunit311.txt:131
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = True -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True
    - Unresolved incoming values: OldSalesLine.FIND
  - Incoming path 2: IF (SalesLine."Drop Shipment") = False -> IF (SalesLine.IsServiceItem) = True -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True
    - Unresolved incoming values: OldSalesLine.FIND
  - Incoming path 3: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = False -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True
    - Unresolved incoming values: OldSalesLine.FIND
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldSalesLine."Document Type" = OldSalesLine."Document Type"::Order) AND            (OldSalesLine."No." = SalesLine."No.") AND            (OldSalesLine."Variant Code" = SalesLine."Variant Code") AND            (OldSalesLine."Location Code"…
- Source: Codeunit311.txt:137
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - OldSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
  - OldSalesLine -> Table 37 (Sales Line).Variant Code [Field 5402, Code10]
  - SalesLine -> Table 37 (Sales Line).Variant Code [Field 5402, Code10]
  - OldSalesLine -> Table 37 (Sales Line).Location Code [Field 7, Code10]
  - SalesLine -> Table 37 (Sales Line).Location Code [Field 7, Code10]
  - OldSalesLine -> Table 37 (Sales Line).Bin Code [Field 5403, Code20]
  - 3 additional field references omitted.
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = True -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True -> IF (OldSalesLine.FIND) = True
    - LookAheadDate := AvailableToPromise.AdjustedEndingDate(             CALCDATE(CompanyInfo."Check-Avail. Period Calc.",SalesLine."Shipment Date"),             CompanyInfo."Check-Avail. Time Bucket") (source line 133)
      - Upstream CompanyInfo."Check-Avail. Period Calc." has no tracked assignment on this path
      - Upstream SalesLine."Shipment Date" has no tracked assignment on this path
    - Unresolved incoming values: OldSalesLine."Document Type", OldSalesLine."No.", SalesLine."No.", OldSalesLine."Variant Code", SalesLine."Variant Code", OldSalesLine."Location Code", SalesLine."Location Code", OldSalesLine."Bin Code" (+3 more)
  - Incoming path 2: IF (SalesLine."Drop Shipment") = False -> IF (SalesLine.IsServiceItem) = True -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True -> IF (OldSalesLine.FIND) = True
    - LookAheadDate := AvailableToPromise.AdjustedEndingDate(             CALCDATE(CompanyInfo."Check-Avail. Period Calc.",SalesLine."Shipment Date"),             CompanyInfo."Check-Avail. Time Bucket") (source line 133)
      - Upstream CompanyInfo."Check-Avail. Period Calc." has no tracked assignment on this path
      - Upstream SalesLine."Shipment Date" has no tracked assignment on this path
    - Unresolved incoming values: OldSalesLine."Document Type", OldSalesLine."No.", SalesLine."No.", OldSalesLine."Variant Code", SalesLine."Variant Code", OldSalesLine."Location Code", SalesLine."Location Code", OldSalesLine."Bin Code" (+3 more)
  - Incoming path 3: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = False -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True -> IF (OldSalesLine.FIND) = True
    - LookAheadDate := AvailableToPromise.AdjustedEndingDate(             CALCDATE(CompanyInfo."Check-Avail. Period Calc.",SalesLine."Shipment Date"),             CompanyInfo."Check-Avail. Time Bucket") (source line 133)
      - Upstream CompanyInfo."Check-Avail. Period Calc." has no tracked assignment on this path
      - Upstream SalesLine."Shipment Date" has no tracked assignment on this path
    - Unresolved incoming values: OldSalesLine."Document Type", OldSalesLine."No.", SalesLine."No.", OldSalesLine."Variant Code", SalesLine."Variant Code", OldSalesLine."Location Code", SalesLine."Location Code", OldSalesLine."Bin Code" (+3 more)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Document Type" = SalesLine."Document Type"::Order
- Source: Codeunit311.txt:153
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = True -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True -> IF (OldSalesLine.FIND) = True -> IF ((OldSalesLine."Document Type" = OldSalesLine."Document Type"::Order) AND            (OldSalesLine."…) = True
    - Unresolved incoming values: SalesLine."Document Type"
  - Incoming path 2: IF (SalesLine."Drop Shipment") = False -> IF (SalesLine.IsServiceItem) = True -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True -> IF (OldSalesLine.FIND) = True -> IF ((OldSalesLine."Document Type" = OldSalesLine."Document Type"::Order) AND            (OldSalesLine."…) = True
    - Unresolved incoming values: SalesLine."Document Type"
  - Incoming path 3: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = False -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True -> IF (OldSalesLine.FIND) = True -> IF ((OldSalesLine."Document Type" = OldSalesLine."Document Type"::Order) AND            (OldSalesLine."…) = True
    - Unresolved incoming values: SalesLine."Document Type"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ShowAndHandleAvailabilityPage

IF condition: NOT GUIALLOWED
- Source: Codeunit311.txt:485
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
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

### Codeunit 6620.CheckAsmOrderAvailability

IF condition: TempToAsmLine.FINDLAST
- Source: Codeunit6620.txt:4582
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempToAsmLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmLineOnDestinationOrder.FINDSET
- Source: Codeunit6620.txt:4590
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempToAsmLine.FINDLAST) = True
    - Unresolved incoming values: AsmLineOnDestinationOrder.FINDSET
  - Incoming path 2: IF (TempToAsmLine.FINDLAST) = False
    - Unresolved incoming values: AsmLineOnDestinationOrder.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AssemblyLineMgt.ShowAvailability(FALSE,TempToAsmHeader,TempToAsmLine)
- Source: Codeunit6620.txt:4597
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempToAsmLine.FINDLAST) = True -> IF (AsmLineOnDestinationOrder.FINDSET) = True
    - Unresolved incoming values: TempToAsmHeader, TempToAsmLine
  - Incoming path 2: IF (TempToAsmLine.FINDLAST) = False -> IF (AsmLineOnDestinationOrder.FINDSET) = True
    - Unresolved incoming values: TempToAsmHeader, TempToAsmLine
  - Incoming path 3: IF (TempToAsmLine.FINDLAST) = True -> IF (AsmLineOnDestinationOrder.FINDSET) = False
    - Unresolved incoming values: TempToAsmHeader, TempToAsmLine
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CreateToAsmLines

IF condition: AvailabilityCheck
- Source: Codeunit6620.txt:4511
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AvailabilityCheck
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromAsmLine.FINDSET
- Source: Codeunit6620.txt:4515
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityCheck) = True
    - Unresolved incoming values: FromAsmLine.FINDSET
  - Incoming path 2: IF (AvailabilityCheck) = False
    - Unresolved incoming values: FromAsmLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityCheck
- Source: Codeunit6620.txt:4522
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = True
    - Unresolved incoming values: AvailabilityCheck
  - Incoming path 2: IF (AvailabilityCheck) = False -> IF (FromAsmLine.FINDSET) = True
    - Unresolved incoming values: AvailabilityCheck
  - Incoming path 3: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = False
    - Unresolved incoming values: AvailabilityCheck
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToAssemblyLine.Type <> ToAssemblyLine.Type::" "
- Source: Codeunit6620.txt:4534
- Table field references:
  - ToAssemblyLine -> Table 901 (Assembly Line).Type [Field 10, Option]
- Option member: Type:: - unverified; allowed values: [, Item, Resource]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = False
    - Unresolved incoming values: ToAssemblyLine.Type
  - Incoming path 2: IF (AvailabilityCheck) = False -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = False
    - Unresolved incoming values: ToAssemblyLine.Type
  - Incoming path 3: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = False -> IF (AvailabilityCheck) = False
    - Unresolved incoming values: ToAssemblyLine.Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToAssemblyLine.Type <> ToAssemblyLine.Type::" "
- Source: Codeunit6620.txt:4545
- Table field references:
  - ToAssemblyLine -> Table 901 (Assembly Line).Type [Field 10, Option]
- Option member: Type:: - unverified; allowed values: [, Item, Resource]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = True
    - Unresolved incoming values: ToAssemblyLine.Type
  - Incoming path 2: IF (AvailabilityCheck) = False -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = True
    - Unresolved incoming values: ToAssemblyLine.Type
  - Incoming path 3: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = False -> IF (AvailabilityCheck) = True
    - Unresolved incoming values: ToAssemblyLine.Type
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityCheck
- Source: Codeunit6620.txt:4547
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True
    - Unresolved incoming values: AvailabilityCheck
  - Incoming path 2: IF (AvailabilityCheck) = False -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True
    - Unresolved incoming values: AvailabilityCheck
  - Incoming path 3: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = False -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True
    - Unresolved incoming values: AvailabilityCheck
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToAssemblyLine.Type = ToAssemblyLine.Type::Item
- Source: Codeunit6620.txt:4557
- Table field references:
  - ToAssemblyLine -> Table 901 (Assembly Line).Type [Field 10, Option]
- Option member: Type::Item - resolved; allowed values: [, Item, Resource]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True -> IF (AvailabilityCheck) = True
    - Unresolved incoming values: ToAssemblyLine.Type
  - Incoming path 2: IF (AvailabilityCheck) = False -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True -> IF (AvailabilityCheck) = True
    - Unresolved incoming values: ToAssemblyLine.Type
  - Incoming path 3: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = False -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True -> IF (AvailabilityCheck) = True
    - Unresolved incoming values: ToAssemblyLine.Type
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityCheck
- Source: Codeunit6620.txt:4558
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type = ToAssemblyLine.Type::Item) = True
    - Unresolved incoming values: AvailabilityCheck
  - Incoming path 2: IF (AvailabilityCheck) = False -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type = ToAssemblyLine.Type::Item) = True
    - Unresolved incoming values: AvailabilityCheck
  - Incoming path 3: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = False -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type = ToAssemblyLine.Type::Item) = True
    - Unresolved incoming values: AvailabilityCheck
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.ProcessToAsmHeader

IF condition: BasicAsmOrderCopy
- Source: Codeunit6620.txt:4481
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BasicAsmOrderCopy
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Shipment Date" <> 0D
- Source: Codeunit6620.txt:4486
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Shipment Date [Field 10, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (BasicAsmOrderCopy) = False
    - Unresolved incoming values: ToSalesLine."Shipment Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AvailabilityCheck
- Source: Codeunit6620.txt:4497
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BasicAsmOrderCopy) = True
    - Unresolved incoming values: AvailabilityCheck
  - Incoming path 2: IF (BasicAsmOrderCopy) = False -> IF (ToSalesLine."Shipment Date" <> 0D) = True
    - Unresolved incoming values: AvailabilityCheck
  - Incoming path 3: IF (BasicAsmOrderCopy) = False -> IF (ToSalesLine."Shipment Date" <> 0D) = False
    - Unresolved incoming values: AvailabilityCheck
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 904.Reopen

IF condition: WhseRqst.FINDSET
- Source: Codeunit904.txt:65
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhsePickRqst.FIND('-')
- Source: Codeunit904.txt:74
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseRqst.FINDSET) = True
  - Incoming path 2: IF (WhseRqst.FINDSET) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 905.ShowAvailability

IF condition: NOT GUIALLOWED OR          TempAssemblyLine.ISEMPTY OR          (NOT AssemblySetup."Stockout Warning" AND NOT ShowPageEvenIfEnoughComponentsAvailable) OR          NOT GetWarningMode
- Source: Codeunit905.txt:516
- Table field references:
  - AssemblySetup -> Table 905 (Assembly Setup).Stockout Warning [Field 5, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED, AssemblySetup."Stockout Warning", ShowPageEvenIfEnoughComponentsAvailable, GetWarningMode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowPageEvenIfEnoughComponentsAvailable OR QtyAvailTooLow
- Source: Codeunit905.txt:531
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GUIALLOWED OR          TempAssemblyLine.ISEMPTY OR          (NOT AssemblySetup."Stockout Warnin…) = True
    - QtyAvailTooLow := QtyAvailToMake < TmpAssemblyHeader."Remaining Quantity" (source line 529)
      - Upstream QtyAvailToMake has no tracked assignment on this path
      - Upstream TmpAssemblyHeader."Remaining Quantity" has no tracked assignment on this path
    - Unresolved incoming values: ShowPageEvenIfEnoughComponentsAvailable
  - Incoming path 2: IF (NOT GUIALLOWED OR          TempAssemblyLine.ISEMPTY OR          (NOT AssemblySetup."Stockout Warnin…) = False
    - QtyAvailTooLow := QtyAvailToMake < TmpAssemblyHeader."Remaining Quantity" (source line 529)
      - Upstream QtyAvailToMake has no tracked assignment on this path
      - Upstream TmpAssemblyHeader."Remaining Quantity" has no tracked assignment on this path
    - Unresolved incoming values: ShowPageEvenIfEnoughComponentsAvailable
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

### Codeunit 99000831.GetItem

IF condition: Item."No." <> ItemNo
- Source: Codeunit99000831.txt:883
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoReserveOneLine

IF condition: RemainingQtyToReserveBase = 0
- Source: Codeunit99000845.txt:1261
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RemainingQtyToReserveBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Item.GET(CalcReservEntry."Item No.")
- Source: Codeunit99000845.txt:1264
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RemainingQtyToReserveBase = 0) = True
    - Unresolved incoming values: CalcReservEntry."Item No."
  - Incoming path 2: IF (RemainingQtyToReserveBase = 0) = False
    - Unresolved incoming values: CalcReservEntry."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit99000845.txt:1269
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RemainingQtyToReserveBase = 0) = True -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = True
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (RemainingQtyToReserveBase = 0) = False -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = True
    - Unresolved incoming values: Positive
  - Incoming path 3: IF (RemainingQtyToReserveBase = 0) = True -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = False
    - Unresolved incoming values: Positive
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::LIFO
- Source: Codeunit99000845.txt:1272
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::LIFO - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RemainingQtyToReserveBase = 0) = True -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = True -> IF (Positive) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF (RemainingQtyToReserveBase = 0) = False -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = True -> IF (Positive) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: IF (RemainingQtyToReserveBase = 0) = True -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = False -> IF (Positive) = True
    - Unresolved incoming values: Item."Costing Method"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReservSummEntryNo
- Source: Codeunit99000845.txt:1286
- Assignment provenance: no tracked prior explicit assignment found.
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

### Codeunit 99000845.CalculateRemainingQty

CASE condition: CalcReservEntry."Source Type"
- Source: Codeunit99000845.txt:2072
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CalcReservEntry."Source Subtype"
- Source: Codeunit99000845.txt:2122
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: no tracked prior explicit assignment found.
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

### Codeunit 99000845.MatchSurplus

IF condition: QtyToTrack = 0
- Source: Codeunit99000845.txt:2640
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToTrack
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchForSupply
- Source: Codeunit99000845.txt:2651
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True
    - Unresolved incoming values: SearchForSupply
  - Incoming path 2: IF (QtyToTrack = 0) = False
    - Unresolved incoming values: SearchForSupply
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded2(ReservEntry,SearchForSupply,0)
- Source: Codeunit99000845.txt:2664
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded2(ReservEntry,SearchForSupply,1)
- Source: Codeunit99000845.txt:2666
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry.FIND(Search)
- Source: Codeunit99000845.txt:2668
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '+' (source line 2653)
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '+' (source line 2653)
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '-' (source line 2659)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)
- Source: Codeunit99000845.txt:2671
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", QtyToTrack
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", QtyToTrack
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", QtyToTrack
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingPolicy = TrackingPolicy::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:2678
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = True
    - Unresolved incoming values: TrackingPolicy
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = True
    - Unresolved incoming values: TrackingPolicy
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = True
    - Unresolved incoming values: TrackingPolicy
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingPolicy = TrackingPolicy::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:2684
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = False
    - Unresolved incoming values: TrackingPolicy
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = False
    - Unresolved incoming values: TrackingPolicy
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = False
    - Unresolved incoming values: TrackingPolicy
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SetValueArray

CASE condition: EntryStatus
- Source: Codeunit99000845.txt:2439
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 343.ShowWarning

IF condition: NewCustNo = ''
- Source: Page343.txt:354
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewCustNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           SalesSetup."Credit Warnings"::"Credit Limit"]
- Source: Page343.txt:363
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Credit Warnings [Field 4, Option]
- Option member: Credit Warnings::Both Warnings - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Option member: Credit Warnings::Credit Limit - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True
    - Unresolved incoming values: SalesSetup."Credit Warnings"
  - Incoming path 2: IF (NewCustNo = '') = False
    - Unresolved incoming values: SalesSetup."Credit Warnings"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)
- Source: Page343.txt:368
- Table field references:
  - Rec -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True
    - Unresolved incoming values: CustCreditAmountLCY
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True
    - Unresolved incoming values: CustCreditAmountLCY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit Warnings"::"Both Warnings",            SalesSetup."Credit Warnings"::"Overdue Balance"])
- Source: Page343.txt:371
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Credit Warnings [Field 4, Option]
- Option member: Credit Warnings::Both Warnings - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Option member: Credit Warnings::Overdue Balance - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = True
    - Unresolved incoming values: CheckOverDueBalance, SalesSetup."Credit Warnings"
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = True
    - Unresolved incoming values: CheckOverDueBalance, SalesSetup."Credit Warnings"
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = False
    - Unresolved incoming values: CheckOverDueBalance, SalesSetup."Credit Warnings"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Balance Due (LCY)" > 0
- Source: Page343.txt:377
- Table field references:
  - Rec -> Table 18 (Customer).Balance Due (LCY) [Field 67, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = False -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExitValue > 0
- Source: Page343.txt:381
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF ("Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 378)
      - Depends on ExitValue assigned ExitValue + 2 at line 378
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF ("Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 378)
      - Depends on ExitValue assigned ExitValue + 2 at line 378
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF ((CustCreditAmountLCY > "Credit Limit (LCY)") AND ("Credit Limit (LCY)" <> 0)) = False -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF ("Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 378)
      - Depends on ExitValue assigned ExitValue + 2 at line 378
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ExitValue
- Source: Page343.txt:382
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 343.ShowWarningCrLimitGroup

IF condition: NewCustNo = ''
- Source: Page343.txt:453
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewCustNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Page343.txt:460
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (NewCustNo = '') = False
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           SalesSetup."Credit Warnings"::"Credit Limit"]
- Source: Page343.txt:463
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Credit Warnings [Field 4, Option]
- Option member: Credit Warnings::Both Warnings - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Option member: Credit Warnings::Credit Limit - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: SalesSetup."Credit Warnings"
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (FINDFIRST) = True
    - Unresolved incoming values: SalesSetup."Credit Warnings"
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (FINDFIRST) = False
    - Unresolved incoming values: SalesSetup."Credit Warnings"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustRec.FIND('-')
- Source: Page343.txt:469
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (FINDFIRST) = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> 0)
- Source: Page343.txt:475
- Table field references:
  - CustRec -> Table 18 (Customer).Credit Limit Group (LCY) [Field 50023, Decimal]
  - Rec -> Table 18 (Customer).Credit Limit Group (LCY) [Field 50023, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True
    - Unresolved incoming values: CustCreditAmountLCYGroup, CustRec."Credit Limit Group (LCY)"
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True
    - Unresolved incoming values: CustCreditAmountLCYGroup, CustRec."Credit Limit Group (LCY)"
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (FINDFIRST) = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True
    - Unresolved incoming values: CustCreditAmountLCYGroup, CustRec."Credit Limit Group (LCY)"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit Warnings"::"Both Warnings",            SalesSetup."Credit Warnings"::"Overdue Balance"])
- Source: Page343.txt:478
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Credit Warnings [Field 4, Option]
- Option member: Credit Warnings::Both Warnings - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Option member: Credit Warnings::Overdue Balance - resolved; allowed values: Both Warnings, Credit Limit, Overdue Balance, No Warning
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True
    - Unresolved incoming values: CheckOverDueBalance, SalesSetup."Credit Warnings"
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True
    - Unresolved incoming values: CheckOverDueBalance, SalesSetup."Credit Warnings"
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (FINDFIRST) = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True
    - Unresolved incoming values: CheckOverDueBalance, SalesSetup."Credit Warnings"
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustRec.FIND('-')
- Source: Page343.txt:485
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewCustNo = '') = True -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - Incoming path 2: IF (NewCustNo = '') = False -> IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - Incoming path 3: IF (NewCustNo = '') = True -> IF (FINDFIRST) = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustRec."Balance Due (LCY)" > 0
- Source: Page343.txt:489
- Table field references:
  - CustRec -> Table 18 (Customer).Balance Due (LCY) [Field 67, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF (CustRec.FIND('-')) = True
    - Unresolved incoming values: CustRec."Balance Due (LCY)"
  - Incoming path 2: IF (FINDFIRST) = True -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF (CustRec.FIND('-')) = True
    - Unresolved incoming values: CustRec."Balance Due (LCY)"
  - Incoming path 3: IF (FINDFIRST) = False -> IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF (CustRec.FIND('-')) = True
    - Unresolved incoming values: CustRec."Balance Due (LCY)"
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExitValue > 0
- Source: Page343.txt:493
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF (CustRec.FIND('-')) = True -> IF (CustRec."Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 490)
      - Depends on ExitValue assigned ExitValue + 2 at line 490
  - Incoming path 2: IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF (CustRec.FIND('-')) = True -> IF (CustRec."Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 490)
      - Depends on ExitValue assigned ExitValue + 2 at line 490
  - Incoming path 3: IF (SalesSetup."Credit Warnings" IN          [SalesSetup."Credit Warnings"::"Both Warnings",           …) = True -> IF (CustRec.FIND('-')) = True -> IF ((CustCreditAmountLCYGroup > "Credit Limit Group (LCY)") AND (CustRec."Credit Limit Group (LCY)" <> …) = True -> IF (CheckOverDueBalance AND          (SalesSetup."Credit Warnings" IN           [SalesSetup."Credit War…) = True -> IF (CustRec.FIND('-')) = True -> IF (CustRec."Balance Due (LCY)" > 0) = True
    - ExitValue := ExitValue + 2 (source line 490)
      - Depends on ExitValue assigned ExitValue + 2 at line 490
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ExitValue
- Source: Page343.txt:494
- Assignment provenance: no tracked prior explicit assignment found.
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

### Table 37.GetItem

IF condition: "No." <> Item."No."
- Source: Table37.txt:3001
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.GetSKU

IF condition: (SKU."Location Code" = "Location Code") AND          (SKU."Item No." = "No.") AND          (SKU."Variant Code" = "Variant Code")
- Source: Table37.txt:3595
- Table field references:
  - SKU -> Table 5700 (Stockkeeping Unit).Location Code [Field 3, Code10]
  - SKU -> Table 5700 (Stockkeeping Unit).Item No. [Field 1, Code20]
  - SKU -> Table 5700 (Stockkeeping Unit).Variant Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SKU."Location Code", SKU."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SKU.GET("Location Code","No.","Variant Code")
- Source: Table37.txt:3600
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SKU."Location Code" = "Location Code") AND          (SKU."Item No." = "No.") AND          (SKU."Va…) = True
  - Incoming path 2: IF ((SKU."Location Code" = "Location Code") AND          (SKU."Item No." = "No.") AND          (SKU."Va…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.InitOutstanding

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Table37.txt:2787
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.InitQtyToReceive

IF condition: (SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Remainder) OR          ("Document Type" = "Document Type"::"Credit Memo")
- Source: Table37.txt:2877
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Default Quantity to Ship [Field 36, Option]
- Option member: Default Quantity to Ship::Remainder - resolved; allowed values: Remainder, Blank
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Default Quantity to Ship"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Return Qty. to Receive" <> 0
- Source: Table37.txt:2883
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Remainder) OR      …) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.InitQtyToShip

IF condition: (SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Remainder) OR          ("Document Type" = "Document Type"::Invoice)
- Source: Table37.txt:2860
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Default Quantity to Ship [Field 36, Option]
- Option member: Default Quantity to Ship::Remainder - resolved; allowed values: Remainder, Blank
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Default Quantity to Ship"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Ship" <> 0
- Source: Table37.txt:2866
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Remainder) OR      …) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.SetDefaultQuantity

IF condition: SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Blank
- Source: Table37.txt:4761
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Default Quantity to Ship [Field 36, Option]
- Option member: Default Quantity to Ship::Blank - resolved; allowed values: Remainder, Blank
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Default Quantity to Ship"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document Type" = "Document Type"::Order) OR ("Document Type" = "Document Type"::Quote)
- Source: Table37.txt:4762
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Blank) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::"Return Order"
- Source: Table37.txt:4768
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Blank) = True -> IF (("Document Type" = "Document Type"::Order) OR ("Document Type" = "Document Type"::Quote)) = True
  - Incoming path 2: IF (SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Blank) = True -> IF (("Document Type" = "Document Type"::Order) OR ("Document Type" = "Document Type"::Quote)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.SignedXX

CASE condition: "Document Type"
- Source: Table37.txt:3421
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 900.ShowDueDateBeforeWorkDateMsg

IF condition: TempAssemblyLine.FINDSET
- Source: Table900.txt:1272
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempAssemblyLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.SalesLineCheckAvailShowWarning

IF condition: SalesLine."Qty. to Assemble to Order" = 0
- Source: Table904.txt:765
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Qty. to Assemble to Order [Field 900, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Qty. to Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesSetup."Stockout Warning"
- Source: Table904.txt:769
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Stockout Warning [Field 5, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Assemble to Order" = 0) = True
    - Unresolved incoming values: SalesSetup."Stockout Warning"
  - Incoming path 2: IF (SalesLine."Qty. to Assemble to Order" = 0) = False
    - Unresolved incoming values: SalesSetup."Stockout Warning"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.AsmToOrderExists(AsmHeader)
- Source: Table904.txt:774
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = True
    - Unresolved incoming values: AsmHeader
  - Incoming path 2: IF (SalesLine."Qty. to Assemble to Order" = 0) = False -> IF (NOT SalesSetup."Stockout Warning") = True
    - Unresolved incoming values: AsmHeader
  - Incoming path 3: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = False
    - Unresolved incoming values: AsmHeader
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.AsmToOrderExists(AsmHeader) AND NOT AsmLine.ISEMPTY
- Source: Table904.txt:781
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = True -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True
    - Unresolved incoming values: AsmHeader, AsmLine.ISEMPTY
  - Incoming path 2: IF (SalesLine."Qty. to Assemble to Order" = 0) = False -> IF (NOT SalesSetup."Stockout Warning") = True -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True
    - Unresolved incoming values: AsmHeader, AsmLine.ISEMPTY
  - Incoming path 3: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = False -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True
    - Unresolved incoming values: AsmHeader, AsmLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.TransAvailAsmLinesToAsmLines

IF condition: FromAsmLine.FIND('-')
- Source: Table904.txt:852
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InitQtyConsumed
- Source: Table904.txt:855
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromAsmLine.FIND('-')) = True
    - Unresolved incoming values: InitQtyConsumed
  - Incoming path 2: IF (FromAsmLine.FIND('-')) = False
    - Unresolved incoming values: InitQtyConsumed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToAsmLine.UpdateAvailWarning
- Source: Table904.txt:862
- Table field references:
  - ToAsmLine.UpdateAvailWarning: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromAsmLine.FIND('-')) = True -> IF (InitQtyConsumed) = True
    - Unresolved incoming values: ToAsmLine.UpdateAvailWarning
  - Incoming path 2: IF (FromAsmLine.FIND('-')) = False -> IF (InitQtyConsumed) = True
    - Unresolved incoming values: ToAsmLine.UpdateAvailWarning
  - Incoming path 3: IF (FromAsmLine.FIND('-')) = True -> IF (InitQtyConsumed) = False
    - Unresolved incoming values: ToAsmLine.UpdateAvailWarning
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.TransAvailBOMCompToAsmLines

IF condition: BOMComponent.FIND('-')
- Source: Table904.txt:877
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToAsmLine.UpdateAvailWarning
- Source: Table904.txt:885
- Table field references:
  - ToAsmLine.UpdateAvailWarning: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BOMComponent.FIND('-')) = True
    - Unresolved incoming values: ToAsmLine.UpdateAvailWarning
  - Incoming path 2: IF (BOMComponent.FIND('-')) = False
    - Unresolved incoming values: ToAsmLine.UpdateAvailWarning
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.TransAvailPstdAsmLnsToAsmLns

IF condition: FromPostedAsmLine.FIND('-')
- Source: Table904.txt:900
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToAsmLine.UpdateAvailWarning
- Source: Table904.txt:906
- Table field references:
  - ToAsmLine.UpdateAvailWarning: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPostedAsmLine.FIND('-')) = True
    - Unresolved incoming values: ToAsmLine.UpdateAvailWarning
  - Incoming path 2: IF (FromPostedAsmLine.FIND('-')) = False
    - Unresolved incoming values: ToAsmLine.UpdateAvailWarning
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 296 — Reminder Line | DELETE | 1 | 0 |
| Table 303 — Finance Charge Memo Line | DELETE | 1 | 0 |
| Table 336 — Tracking Specification | DELETE | 2 | 0 |
| Table 337 — Reservation Entry | DELETE | 19 | 0 |
| Table 37 — Sales Line | DELETE | 1 | 0 |
| Table 39 — Purchase Line | DELETE | 1 | 0 |
| Table 5902 — Service Line | DELETE | 1 | 0 |
| Table 6520 — Item Tracing Buffer | DELETE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETE | 2 | 0 |
| Table 900 — Assembly Header | DELETE | 1 | 0 |
| Table 901 — Assembly Line | DELETE | 1 | 0 |
| Table 910 — Posted Assembly Header | DELETE | 1 | 0 |
| Table 97 — Comment Line | DELETE | 1 | 1 |
| Table 99000849 — Action Message Entry | DELETE | 3 | 0 |
| Table 172 — Standard Customer Sales Code | DELETEALL | 1 | 0 |
| Table 222 — Ship-to Address | DELETEALL | 1 | 0 |
| Table 280 — Extended Text Line | DELETEALL | 1 | 0 |
| Table 287 — Customer Bank Account | DELETEALL | 1 | 0 |
| Table 290 — VAT Amount Line | DELETEALL | 3 | 0 |
| Table 32 — Item Ledger Entry | DELETEALL | 1 | 0 |
| Table 330 — Currency Exchange Rate | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 3 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 8 | 0 |
| Table 338 — Entry Summary | DELETEALL | 1 | 0 |
| Table 37 — Sales Line | DELETEALL | 6 | 0 |
| Table 39 — Purchase Line | DELETEALL | 5 | 0 |
| Table 44 — Sales Comment Line | DELETEALL | 4 | 0 |
| Table 459 — Sales Prepayment % | DELETEALL | 1 | 0 |
| Table 50004 — Proforma Inv. Line | DELETEALL | 1 | 1 |
| Table 5717 — Item Cross Reference | DELETEALL | 1 | 0 |
| Table 5741 — Transfer Line | DELETEALL | 1 | 1 |
| Table 5742 — Transfer Route | DELETEALL | 2 | 0 |
| Table 5765 — Warehouse Request | DELETEALL | 3 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | DELETEALL | 2 | 0 |
| Table 6506 — Item Tracking Comment | DELETEALL | 1 | 0 |
| Table 6507 — Item Entry Relation | DELETEALL | 1 | 0 |
| Table 6508 — Value Entry Relation | DELETEALL | 1 | 0 |
| Table 6520 — Item Tracing Buffer | DELETEALL | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETEALL | 1 | 0 |
| Table 7002 — Sales Price | DELETEALL | 1 | 0 |
| Table 7004 — Sales Line Discount | DELETEALL | 1 | 0 |
| Table 7300 — Zone | DELETEALL | 1 | 0 |
| Table 7301 — Warehouse Employee | DELETEALL | 1 | 0 |
| Table 7302 — Bin Content | DELETEALL | 1 | 0 |
| Table 7325 — Whse. Pick Request | DELETEALL | 1 | 0 |
| Table 7354 — Bin | DELETEALL | 1 | 0 |
| Table 871 — Social Listening Search Topic | DELETEALL | 1 | 0 |
| Table 901 — Assembly Line | DELETEALL | 1 | 0 |
| Table 97 — Comment Line | DELETEALL | 1 | 0 |
| Table 99000849 — Action Message Entry | DELETEALL | 7 | 0 |
| Table 1022 — Job Planning Line Invoice | INSERT | 1 | 0 |
| Table 280 — Extended Text Line | INSERT | 1 | 0 |
| Table 290 — VAT Amount Line | INSERT | 1 | 0 |
| Table 296 — Reminder Line | INSERT | 1 | 0 |
| Table 303 — Finance Charge Memo Line | INSERT | 1 | 0 |
| Table 32 — Item Ledger Entry | INSERT | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 2 | 0 |
| Table 337 — Reservation Entry | INSERT | 18 | 0 |
| Table 338 — Entry Summary | INSERT | 2 | 0 |
| Table 36 — Sales Header | INSERT | 3 | 0 |
| Table 37 — Sales Line | INSERT | 11 | 0 |
| Table 38 — Purchase Header | INSERT | 1 | 0 |
| Table 39 — Purchase Line | INSERT | 9 | 0 |
| Table 50004 — Proforma Inv. Line | INSERT | 1 | 1 |
| Table 5741 — Transfer Line | INSERT | 1 | 1 |
| Table 5765 — Warehouse Request | INSERT | 2 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | INSERT | 1 | 0 |
| Table 5902 — Service Line | INSERT | 1 | 0 |
| Table 5964 — Service Contract Line | INSERT | 1 | 0 |
| Table 6504 — Serial No. Information | INSERT | 1 | 0 |
| Table 6505 — Lot No. Information | INSERT | 1 | 0 |
| Table 6506 — Item Tracking Comment | INSERT | 1 | 0 |
| Table 6520 — Item Tracing Buffer | INSERT | 3 | 0 |
| Table 6550 — Whse. Item Tracking Line | INSERT | 5 | 0 |
| Table 7325 — Whse. Pick Request | INSERT | 1 | 0 |
| Table 900 — Assembly Header | INSERT | 3 | 0 |
| Table 901 — Assembly Line | INSERT | 9 | 0 |
| Table 906 — Assembly Comment Line | INSERT | 1 | 0 |
| Table 99000849 — Action Message Entry | INSERT | 3 | 0 |
| Table 1003 — Job Planning Line | MODIFY | 1 | 0 |
| Table 18 — Customer | MODIFY | 5 | 1 |
| Table 290 — VAT Amount Line | MODIFY | 4 | 0 |
| Table 337 — Reservation Entry | MODIFY | 37 | 0 |
| Table 338 — Entry Summary | MODIFY | 1 | 0 |
| Table 36 — Sales Header | MODIFY | 1 | 0 |
| Table 37 — Sales Line | MODIFY | 9 | 1 |
| Table 38 — Purchase Header | MODIFY | 1 | 0 |
| Table 39 — Purchase Line | MODIFY | 1 | 0 |
| Table 413 — IC Partner | MODIFY | 2 | 0 |
| Table 50003 — Proforma Inv. Header | MODIFY | 2 | 1 |
| Table 5740 — Transfer Header | MODIFY | 3 | 1 |
| Table 5741 — Transfer Line | MODIFY | 1 | 1 |
| Table 5765 — Warehouse Request | MODIFY | 4 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | MODIFY | 4 | 0 |
| Table 5940 — Service Item | MODIFY | 1 | 0 |
| Table 6504 — Serial No. Information | MODIFY | 1 | 0 |
| Table 6505 — Lot No. Information | MODIFY | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | MODIFY | 3 | 0 |
| Table 7325 — Whse. Pick Request | MODIFY | 2 | 0 |
| Table 900 — Assembly Header | MODIFY | 5 | 0 |
| Table 901 — Assembly Line | MODIFY | 6 | 0 |
| Table 99000754 — Work Center | MODIFY | 1 | 0 |
| Table 99000849 — Action Message Entry | MODIFY | 2 | 0 |
| Table 337 — Reservation Entry | MODIFYALL | 1 | 1 |
| Table 5940 — Service Item | MODIFYALL | 1 | 0 |
| Table 5965 — Service Contract Header | MODIFYALL | 2 | 0 |
| Table 1001 — Job Task | READ | 2 | 0 |
| Table 1003 — Job Planning Line | READ | 36 | 0 |
| Table 1020 — Job Usage Link | READ | 17 | 0 |
| Table 110 — Sales Shipment Header | READ | 9 | 1 |
| Table 111 — Sales Shipment Line | READ | 22 | 0 |
| Table 112 — Sales Invoice Header | READ | 10 | 1 |
| Table 113 — Sales Invoice Line | READ | 14 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 10 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 9 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 3 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 7 | 0 |
| Table 122 — Purch. Inv. Header | READ | 3 | 0 |
| Table 123 — Purch. Inv. Line | READ | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 3 | 0 |
| Table 125 — Purch. Cr. Memo Line | READ | 3 | 0 |
| Table 14 — Location | READ | 21 | 0 |
| Table 15 — G/L Account | READ | 16 | 1 |
| Table 156 — Resource | READ | 13 | 0 |
| Table 167 — Job | READ | 6 | 0 |
| Table 169 — Job Ledger Entry | READ | 1 | 0 |
| Table 172 — Standard Customer Sales Code | READ | 1 | 0 |
| Table 18 — Customer | READ | 62 | 1 |
| Table 200 — Work Type | READ | 3 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 4 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 28 | 0 |
| Table 210 — Job Journal Line | READ | 1 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 225 — Post Code | READ | 3 | 1 |
| Table 23 — Vendor | READ | 4 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 246 — Requisition Line | READ | 29 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 19 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 57 | 1 |
| Table 279 — Extended Text Header | READ | 52 | 0 |
| Table 280 — Extended Text Line | READ | 6 | 0 |
| Table 287 — Customer Bank Account | READ | 4 | 0 |
| Table 289 — Payment Method | READ | 1 | 0 |
| Table 290 — VAT Amount Line | READ | 3 | 0 |
| Table 295 — Reminder Header | READ | 1 | 0 |
| Table 296 — Reminder Line | READ | 6 | 0 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 30 — Item Translation | READ | 2 | 0 |
| Table 302 — Finance Charge Memo Header | READ | 1 | 0 |
| Table 303 — Finance Charge Memo Line | READ | 6 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 18 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 313 — Inventory Setup | READ | 4 | 0 |
| Table 32 — Item Ledger Entry | READ | 244 | 1 |
| Table 325 — VAT Posting Setup | READ | 5 | 1 |
| Table 330 — Currency Exchange Rate | READ | 1 | 0 |
| Table 336 — Tracking Specification | READ | 67 | 1 |
| Table 337 — Reservation Entry | READ | 501 | 1 |
| Table 338 — Entry Summary | READ | 1 | 0 |
| Table 339 — Item Application Entry | READ | 39 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 36 — Sales Header | READ | 49 | 1 |
| Table 37 — Sales Line | READ | 237 | 1 |
| Table 38 — Purchase Header | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 70 | 0 |
| Table 4 — Currency | READ | 11 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 4 | 0 |
| Table 44 — Sales Comment Line | READ | 28 | 0 |
| Table 454 — Approval Entry | READ | 7 | 0 |
| Table 459 — Sales Prepayment % | READ | 3 | 0 |
| Table 480 — Dimension Set Entry | READ | 9 | 1 |
| Table 50 — Accounting Period | READ | 2 | 0 |
| Table 50004 — Proforma Inv. Line | READ | 6 | 1 |
| Table 5050 — Contact | READ | 6 | 0 |
| Table 5054 — Contact Business Relation | READ | 16 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 0 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5401 — Item Variant | READ | 2 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 2 | 0 |
| Table 5405 — Production Order | READ | 5 | 0 |
| Table 5406 — Prod. Order Line | READ | 26 | 0 |
| Table 5407 — Prod. Order Component | READ | 25 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5600 — Fixed Asset | READ | 1 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 3 | 0 |
| Table 5717 — Item Cross Reference | READ | 15 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 2 | 1 |
| Table 5740 — Transfer Header | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 42 | 1 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 2 | 1 |
| Table 5747 — Transfer Receipt Line | READ | 7 | 1 |
| Table 5765 — Warehouse Request | READ | 37 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 16 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 34 | 0 |
| Table 5769 — Warehouse Setup | READ | 6 | 0 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5790 — Shipping Agent Services | READ | 3 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 37 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 6 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 65 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 3 | 0 |
| Table 5900 — Service Header | READ | 9 | 0 |
| Table 5902 — Service Line | READ | 48 | 0 |
| Table 5904 — Service Item Group | READ | 1 | 0 |
| Table 5905 — Service Cost | READ | 2 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 0 |
| Table 5940 — Service Item | READ | 9 | 0 |
| Table 5964 — Service Contract Line | READ | 12 | 0 |
| Table 5965 — Service Contract Header | READ | 8 | 0 |
| Table 5990 — Service Shipment Header | READ | 1 | 0 |
| Table 5991 — Service Shipment Line | READ | 9 | 0 |
| Table 5992 — Service Invoice Header | READ | 1 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 5994 — Service Cr.Memo Header | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 7 | 1 |
| Table 6504 — Serial No. Information | READ | 2 | 0 |
| Table 6505 — Lot No. Information | READ | 2 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 65 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6520 — Item Tracing Buffer | READ | 17 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 6650 — Return Shipment Header | READ | 3 | 0 |
| Table 6651 — Return Shipment Line | READ | 2 | 0 |
| Table 6660 — Return Receipt Header | READ | 7 | 1 |
| Table 6661 — Return Receipt Line | READ | 11 | 0 |
| Table 7 — Standard Text | READ | 2 | 0 |
| Table 7002 — Sales Price | READ | 2 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7030 — Campaign Target Group | READ | 4 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 1 | 0 |
| Table 7302 — Bin Content | READ | 2 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 3 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 6 | 0 |
| Table 7312 — Warehouse Entry | READ | 25 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 12 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 4 | 1 |
| Table 7319 — Posted Whse. Receipt Line | READ | 3 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 12 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 10 | 0 |
| Table 7325 — Whse. Pick Request | READ | 9 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7354 — Bin | READ | 2 | 0 |
| Table 79 — Company Information | READ | 3 | 0 |
| Table 800 — Online Map Setup | READ | 2 | 0 |
| Table 827 — DO Payment Credit Card | READ | 1 | 0 |
| Table 83 — Item Journal Line | READ | 13 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 90 — BOM Component | READ | 12 | 0 |
| Table 900 — Assembly Header | READ | 35 | 0 |
| Table 901 — Assembly Line | READ | 113 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 1 | 0 |
| Table 905 — Assembly Setup | READ | 8 | 0 |
| Table 906 — Assembly Comment Line | READ | 4 | 0 |
| Table 91 — User Setup | READ | 1 | 0 |
| Table 910 — Posted Assembly Header | READ | 3 | 0 |
| Table 911 — Posted Assembly Line | READ | 10 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 4 | 1 |
| Table 93 — Vendor Posting Group | READ | 1 | 0 |
| Table 97 — Comment Line | READ | 9 | 0 |
| Table 98 — General Ledger Setup | READ | 7 | 0 |
| Table 99000754 — Work Center | READ | 3 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 2 | 0 |
| Table 99000829 — Planning Component | READ | 19 | 0 |
| Table 99000849 — Action Message Entry | READ | 35 | 0 |
| Table 99000880 — Order Promising Line | READ | 4 | 0 |
| Table 1003 — Job Planning Line | REF | 31 | 0 |
| Table 110 — Sales Shipment Header | REF | 2 | 0 |
| Table 111 — Sales Shipment Line | REF | 5 | 0 |
| Table 112 — Sales Invoice Header | REF | 2 | 0 |
| Table 113 — Sales Invoice Line | REF | 5 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 1 | 0 |
| Table 115 — Sales Cr.Memo Line | REF | 3 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 122 — Purch. Inv. Header | REF | 1 | 0 |
| Table 123 — Purch. Inv. Line | REF | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 2 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 2 | 0 |
| Table 14 — Location | REF | 7 | 0 |
| Table 156 — Resource | REF | 1 | 0 |
| Table 167 — Job | REF | 3 | 0 |
| Table 18 — Customer | REF | 7 | 0 |
| Table 210 — Job Journal Line | REF | 9 | 0 |
| Table 23 — Vendor | REF | 1 | 0 |
| Table 246 — Requisition Line | REF | 39 | 0 |
| Table 27 — Item | REF | 2 | 0 |
| Table 32 — Item Ledger Entry | REF | 40 | 1 |
| Table 36 — Sales Header | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 72 | 0 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 50 | 1 |
| Table 5071 — Campaign | REF | 2 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5405 — Production Order | REF | 2 | 0 |
| Table 5406 — Prod. Order Line | REF | 51 | 0 |
| Table 5407 — Prod. Order Component | REF | 57 | 0 |
| Table 5714 — Responsibility Center | REF | 5 | 0 |
| Table 5741 — Transfer Line | REF | 46 | 0 |
| Table 5744 — Transfer Shipment Header | REF | 1 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 39 | 0 |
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
| Table 83 — Item Journal Line | REF | 26 | 1 |
| Table 900 — Assembly Header | REF | 40 | 0 |
| Table 901 — Assembly Line | REF | 47 | 0 |
| Table 910 — Posted Assembly Header | REF | 2 | 0 |
| Table 911 — Posted Assembly Line | REF | 3 | 0 |
| Table 99000829 — Planning Component | REF | 36 | 0 |
| Table 10 — Shipment Method | RELATION | 1 | 0 |
| Table 1001 — Job Task | RELATION | 5 | 0 |
| Table 110 — Sales Shipment Header | RELATION | 1 | 0 |
| Table 111 — Sales Shipment Line | RELATION | 2 | 0 |
| Table 112 — Sales Invoice Header | RELATION | 1 | 0 |
| Table 113 — Sales Invoice Line | RELATION | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | RELATION | 1 | 0 |
| Table 115 — Sales Cr.Memo Line | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 37 | 0 |
| Table 15 — G/L Account | RELATION | 16 | 0 |
| Table 152 — Resource Group | RELATION | 1 | 0 |
| Table 156 — Resource | RELATION | 15 | 0 |
| Table 167 — Job | RELATION | 17 | 1 |
| Table 169 — Job Ledger Entry | RELATION | 1 | 0 |
| Table 17 — G/L Entry | RELATION | 1 | 0 |
| Table 18 — Customer | RELATION | 14 | 0 |
| Table 200 — Work Type | RELATION | 5 | 0 |
| Table 2000000120 — User | RELATION | 3 | 0 |
| Table 203 — Res. Ledger Entry | RELATION | 1 | 0 |
| Table 204 — Unit of Measure | RELATION | 5 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 2 | 0 |
| Table 222 — Ship-to Address | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 9 | 0 |
| Table 23 — Vendor | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 6 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 6 | 0 |
| Table 258 — Transaction Type | RELATION | 4 | 0 |
| Table 259 — Transport Method | RELATION | 4 | 0 |
| Table 27 — Item | RELATION | 76 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 4 | 0 |
| Table 284 — Area | RELATION | 4 | 0 |
| Table 285 — Transaction Specification | RELATION | 4 | 0 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 287 — Customer Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 2 | 0 |
| Table 292 — Reminder Terms | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 3 | 0 |
| Table 318 — Tax Area | RELATION | 6 | 0 |
| Table 32 — Item Ledger Entry | RELATION | 2 | 0 |
| Table 321 — Tax Group | RELATION | 5 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 5 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 4 | 0 |
| Table 337 — Reservation Entry | RELATION | 1 | 0 |
| Table 340 — Customer Discount Group | RELATION | 5 | 0 |
| Table 348 — Dimension | RELATION | 20 | 0 |
| Table 349 — Dimension Value | RELATION | 20 | 0 |
| Table 36 — Sales Header | RELATION | 5 | 0 |
| Table 37 — Sales Line | RELATION | 6 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 6 | 0 |
| Table 413 — IC Partner | RELATION | 4 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 5 | 0 |
| Table 5 — Finance Charge Terms | RELATION | 1 | 0 |
| Table 5050 — Contact | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 8 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 10 | 0 |
| Table 560 — VAT Clause | RELATION | 3 | 0 |
| Table 5600 — Fixed Asset | RELATION | 4 | 0 |
| Table 5606 — FA Posting Group | RELATION | 4 | 0 |
| Table 5611 — Depreciation Book | RELATION | 8 | 0 |
| Table 5714 — Responsibility Center | RELATION | 5 | 0 |
| Table 5721 — Purchasing | RELATION | 4 | 0 |
| Table 5722 — Item Category | RELATION | 4 | 0 |
| Table 5723 — Product Group | RELATION | 5 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 2 | 0 |
| Table 5800 — Item Charge | RELATION | 4 | 0 |
| Table 5957 — Service Zone | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 6 | 0 |
| Table 6635 — Return Reason | RELATION | 4 | 0 |
| Table 7 — Standard Text | RELATION | 2 | 0 |
| Table 7302 — Bin Content | RELATION | 3 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 17 | 0 |
| Table 7600 — Base Calendar | RELATION | 2 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 900 — Assembly Header | RELATION | 1 | 0 |
| Table 91 — User Setup | RELATION | 1 | 0 |
| Table 910 — Posted Assembly Header | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 5 | 0 |
| Table 18 — Customer | SOURCE | 1 | 0 |
| Table 338 — Entry Summary | SOURCE | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 1 | 0 |
| Table 900 — Assembly Header | SOURCE | 1 | 0 |
| Table 337 — Reservation Entry | VALIDATE | 37 | 0 |
| Table 37 — Sales Line | VALIDATE | 47 | 0 |
| Table 38 — Purchase Header | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 34 | 0 |
| Table 50004 — Proforma Inv. Line | VALIDATE | 28 | 1 |
| Table 5740 — Transfer Header | VALIDATE | 28 | 1 |
| Table 5741 — Transfer Line | VALIDATE | 2 | 1 |
| Table 5940 — Service Item | VALIDATE | 2 | 0 |
| Table 6550 — Whse. Item Tracking Line | VALIDATE | 5 | 0 |
| Table 900 — Assembly Header | VALIDATE | 13 | 0 |
| Table 901 — Assembly Line | VALIDATE | 27 | 0 |
| Table 99000754 — Work Center | VALIDATE | 1 | 0 |
| Table 1001 — Job Task | VAR | 2 | 0 |
| Table 1003 — Job Planning Line | VAR | 17 | 0 |
| Table 1020 — Job Usage Link | VAR | 4 | 0 |
| Table 1022 — Job Planning Line Invoice | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 9 | 1 |
| Table 111 — Sales Shipment Line | VAR | 16 | 0 |
| Table 112 — Sales Invoice Header | VAR | 10 | 1 |
| Table 113 — Sales Invoice Line | VAR | 6 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 10 | 1 |
| Table 115 — Sales Cr.Memo Line | VAR | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 5 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 4 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 5 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 3 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 5 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 2 | 0 |
| Table 14 — Location | VAR | 26 | 0 |
| Table 15 — G/L Account | VAR | 10 | 0 |
| Table 156 — Resource | VAR | 8 | 0 |
| Table 167 — Job | VAR | 6 | 0 |
| Table 169 — Job Ledger Entry | VAR | 1 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 28 | 0 |
| Table 200 — Work Type | VAR | 2 | 0 |
| Table 202 — Resource Cost | VAR | 2 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 3 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 5 | 0 |
| Table 210 — Job Journal Line | VAR | 6 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 3 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 246 — Requisition Line | VAR | 20 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 3 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 2 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 54 | 0 |
| Table 279 — Extended Text Header | VAR | 7 | 0 |
| Table 280 — Extended Text Line | VAR | 1 | 0 |
| Table 287 — Customer Bank Account | VAR | 2 | 0 |
| Table 289 — Payment Method | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | VAR | 5 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 296 — Reminder Line | VAR | 5 | 0 |
| Table 3 — Payment Terms | VAR | 3 | 0 |
| Table 30 — Item Translation | VAR | 2 | 0 |
| Table 302 — Finance Charge Memo Header | VAR | 1 | 0 |
| Table 303 — Finance Charge Memo Line | VAR | 5 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 13 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 4 | 0 |
| Table 32 — Item Ledger Entry | VAR | 87 | 0 |
| Table 325 — VAT Posting Setup | VAR | 4 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 7 | 0 |
| Table 336 — Tracking Specification | VAR | 47 | 0 |
| Table 337 — Reservation Entry | VAR | 235 | 0 |
| Table 338 — Entry Summary | VAR | 15 | 0 |
| Table 339 — Item Application Entry | VAR | 7 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 103 | 1 |
| Table 37 — Sales Line | VAR | 198 | 0 |
| Table 38 — Purchase Header | VAR | 46 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 68 | 0 |
| Table 4 — Currency | VAR | 12 | 0 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 2 | 0 |
| Table 44 — Sales Comment Line | VAR | 8 | 0 |
| Table 454 — Approval Entry | VAR | 1 | 0 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 3 | 1 |
| Table 50 — Accounting Period | VAR | 2 | 0 |
| Table 50003 — Proforma Inv. Header | VAR | 7 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 4 | 1 |
| Table 5050 — Contact | VAR | 3 | 0 |
| Table 5054 — Contact Business Relation | VAR | 4 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5401 — Item Variant | VAR | 2 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 2 | 0 |
| Table 5405 — Production Order | VAR | 4 | 0 |
| Table 5406 — Prod. Order Line | VAR | 13 | 0 |
| Table 5407 — Prod. Order Component | VAR | 12 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 4 | 0 |
| Table 5717 — Item Cross Reference | VAR | 5 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5740 — Transfer Header | VAR | 8 | 1 |
| Table 5741 — Transfer Line | VAR | 17 | 1 |
| Table 5742 — Transfer Route | VAR | 1 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 2 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 4 | 1 |
| Table 5747 — Transfer Receipt Line | VAR | 1 | 1 |
| Table 5765 — Warehouse Request | VAR | 5 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 6 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 16 | 0 |
| Table 5769 — Warehouse Setup | VAR | 2 | 0 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 2 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 12 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 2 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 13 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 6 | 0 |
| Table 5902 — Service Line | VAR | 27 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 3 | 0 |
| Table 5964 — Service Contract Line | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 4 | 0 |
| Table 5990 — Service Shipment Header | VAR | 2 | 0 |
| Table 5991 — Service Shipment Line | VAR | 2 | 0 |
| Table 5992 — Service Invoice Header | VAR | 2 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 2 | 0 |
| Table 6502 — Item Tracking Code | VAR | 8 | 0 |
| Table 6504 — Serial No. Information | VAR | 3 | 0 |
| Table 6505 — Lot No. Information | VAR | 3 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 7 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6520 — Item Tracing Buffer | VAR | 34 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 5 | 0 |
| Table 6651 — Return Shipment Line | VAR | 3 | 0 |
| Table 6660 — Return Receipt Header | VAR | 7 | 1 |
| Table 6661 — Return Receipt Line | VAR | 8 | 0 |
| Table 7 — Standard Text | VAR | 2 | 0 |
| Table 7002 — Sales Price | VAR | 1 | 0 |
| Table 7004 — Sales Line Discount | VAR | 1 | 0 |
| Table 7030 — Campaign Target Group | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 1 | 0 |
| Table 7302 — Bin Content | VAR | 2 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 3 | 0 |
| Table 7312 — Warehouse Entry | VAR | 8 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 4 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 1 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 5 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 4 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 11 | 0 |
| Table 7325 — Whse. Pick Request | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 10 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 3 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 5 | 0 |
| Table 800 — Online Map Setup | VAR | 2 | 0 |
| Table 81 — Gen. Journal Line | VAR | 2 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 17 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 90 — BOM Component | VAR | 9 | 0 |
| Table 900 — Assembly Header | VAR | 92 | 0 |
| Table 901 — Assembly Line | VAR | 69 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 14 | 0 |
| Table 905 — Assembly Setup | VAR | 3 | 0 |
| Table 906 — Assembly Comment Line | VAR | 2 | 0 |
| Table 91 — User Setup | VAR | 1 | 0 |
| Table 910 — Posted Assembly Header | VAR | 13 | 0 |
| Table 911 — Posted Assembly Line | VAR | 3 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 3 | 0 |
| Table 92 — Customer Posting Group | VAR | 3 | 0 |
| Table 93 — Vendor Posting Group | VAR | 1 | 0 |
| Table 97 — Comment Line | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 6 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 2 | 0 |
| Table 99000799 — Order Tracking Entry | VAR | 4 | 0 |
| Table 99000829 — Planning Component | VAR | 12 | 0 |
| Table 99000849 — Action Message Entry | VAR | 7 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 99000880 — Order Promising Line | VAR | 1 | 0 |
| Table 1003 — Job Planning Line | WRITE | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | WRITE | 1 | 0 |
| Table 172 — Standard Customer Sales Code | WRITE | 1 | 0 |
| Table 18 — Customer | WRITE | 5 | 1 |
| Table 222 — Ship-to Address | WRITE | 1 | 0 |
| Table 280 — Extended Text Line | WRITE | 2 | 0 |
| Table 287 — Customer Bank Account | WRITE | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 8 | 0 |
| Table 296 — Reminder Line | WRITE | 2 | 0 |
| Table 303 — Finance Charge Memo Line | WRITE | 2 | 0 |
| Table 32 — Item Ledger Entry | WRITE | 2 | 0 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 7 | 0 |
| Table 337 — Reservation Entry | WRITE | 83 | 1 |
| Table 338 — Entry Summary | WRITE | 4 | 0 |
| Table 36 — Sales Header | WRITE | 4 | 0 |
| Table 37 — Sales Line | WRITE | 27 | 1 |
| Table 38 — Purchase Header | WRITE | 2 | 0 |
| Table 39 — Purchase Line | WRITE | 16 | 0 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
| Table 44 — Sales Comment Line | WRITE | 4 | 0 |
| Table 459 — Sales Prepayment % | WRITE | 1 | 0 |
| Table 50003 — Proforma Inv. Header | WRITE | 2 | 1 |
| Table 50004 — Proforma Inv. Line | WRITE | 2 | 1 |
| Table 5717 — Item Cross Reference | WRITE | 1 | 0 |
| Table 5740 — Transfer Header | WRITE | 3 | 1 |
| Table 5741 — Transfer Line | WRITE | 3 | 1 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 5765 — Warehouse Request | WRITE | 9 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 7 | 0 |
| Table 5902 — Service Line | WRITE | 2 | 0 |
| Table 5940 — Service Item | WRITE | 2 | 0 |
| Table 5964 — Service Contract Line | WRITE | 1 | 0 |
| Table 5965 — Service Contract Header | WRITE | 2 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6520 — Item Tracing Buffer | WRITE | 8 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 7002 — Sales Price | WRITE | 1 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 1 | 0 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 1 | 0 |
| Table 7325 — Whse. Pick Request | WRITE | 4 | 0 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 1 | 0 |
| Table 900 — Assembly Header | WRITE | 9 | 0 |
| Table 901 — Assembly Line | WRITE | 17 | 0 |
| Table 906 — Assembly Comment Line | WRITE | 1 | 0 |
| Table 910 — Posted Assembly Header | WRITE | 1 | 0 |
| Table 97 — Comment Line | WRITE | 2 | 0 |
| Table 99000754 — Work Center | WRITE | 1 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 15 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 311.SalesLineCheck | MODIFIED_STANDARD | Codeunit 311.ShowAndHandleAvailabilityPage | CHANGED |
| Codeunit 311.SalesLineCheck | MODIFIED_STANDARD | Table 904.SalesLineCheckAvailShowWarning | STANDARD_UNCHANGED |
| Codeunit 311.ShowAsmWarningYesNo | MODIFIED_STANDARD | Codeunit 905.ShowAvailability | STANDARD_UNCHANGED |
| Codeunit 414.Reopen | CHANGED | Codeunit 414.ReopenATOs | MODIFIED_STANDARD |
| Codeunit 414.Reopen | CHANGED | Codeunit 5771.Reopen | STANDARD_UNCHANGED |
| Codeunit 414.ReopenATOs | MODIFIED_STANDARD | Codeunit 903.Reopen | STANDARD_UNCHANGED |
| Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn | MODIFIED_STANDARD | Codeunit 99000831.UpdateOrderTracking | STANDARD_UNCHANGED |
| Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn | MODIFIED_STANDARD | Codeunit 99000845.DeleteReservEntries | STANDARD_UNCHANGED |
| Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn | MODIFIED_STANDARD | Codeunit 99000845.SetSalesLine | STANDARD_UNCHANGED |
| Codeunit 6500.ExistingExpirationDate | MODIFIED_STANDARD | Codeunit 6520.SpecificTracking | STANDARD_UNCHANGED |
| Codeunit 6620.CheckATOItemAvailable | MODIFIED_STANDARD | Table 904.ATOCopyCheckAvailShowWarning | STANDARD_UNCHANGED |
| Codeunit 6620.CheckAsmOrderAvailability | MODIFIED_STANDARD | Codeunit 905.ShowAvailability | STANDARD_UNCHANGED |
| Codeunit 6620.CheckCreditLimit | MODIFIED_STANDARD | Codeunit 312.SalesHeaderCheck | CHANGED |
| Codeunit 6620.CheckPostedATOItemAvailable | MODIFIED_STANDARD | Table 904.PstdATOCopyCheckAvailShowWarn | STANDARD_UNCHANGED |
| Codeunit 6620.CopyAsmOrderToAsmOrder | MODIFIED_STANDARD | Table 900.ShowDueDateBeforeWorkDateMsg | STANDARD_UNCHANGED |
| Codeunit 6620.CopyAsmOrderToAsmOrder | MODIFIED_STANDARD | Table 904.InsertAsmHeader | STANDARD_UNCHANGED |
| Codeunit 6620.CopyFromSalesDocAssgntToLine | MODIFIED_STANDARD | Codeunit 5807.InsertItemChargeAssgnt | STANDARD_UNCHANGED |
| Codeunit 6620.CopyReturnRcptExtTextToDoc | MODIFIED_STANDARD | Codeunit 378.InsertSalesExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopyReturnRcptExtTextToDoc | MODIFIED_STANDARD | Codeunit 378.SalesCheckIfAnyExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesCrMemoExtTextToDoc | MODIFIED_STANDARD | Codeunit 378.InsertSalesExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesCrMemoExtTextToDoc | MODIFIED_STANDARD | Codeunit 378.SalesCheckIfAnyExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6500.CollectItemTrkgPerPstdDocLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.CollectItemTrkgPerPstDocLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.CopySalesCrMemoExtTextToDoc | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.GetLastToSalesLineNo | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.InitCurrency | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.InsertOldSalesCombDocNoLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.InsertOldSalesDocNoLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.IsCopyItemTrkg | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.IsRecalculateAmount | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.IsSalesFillExactCostRevLink | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.IsTimeForUpdate | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.OpenWindow | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.ReCalcSalesLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.SplitPstdSalesLinesPerILE | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.SplitSalesDocLinesPerItemTrkg | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Table 115.GetItemLedgEntries | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckCopyFromSalesCrMemoAvail | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckCopyFromSalesHeaderAvail | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckCopyFromSalesInvoiceAvail | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckCopyFromSalesRetRcptAvail | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckCopyFromSalesShptAvail | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckCreditLimit | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckFromSalesCrMemoHeader | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckFromSalesHeader | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckFromSalesInvHeader | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckFromSalesReturnRcptHeader | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckFromSalesShptHeader | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CopyFieldsFromOldSalesHeader | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CopyFromSalesDocAssgntToLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.DeleteSalesLinesWithNegQty | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.GenerateAsmDataFromNonPosted | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.InitAsmCopyHandling | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.LinkJobPlanningLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.SalesHeaderDocType | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.WarnSalesInvoicePmtDisc | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Table 18.CheckBlockedCustOnDocs | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Table 37.AsmToOrderExists | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvExtTextToDoc | MODIFIED_STANDARD | Codeunit 378.InsertSalesExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesInvExtTextToDoc | MODIFIED_STANDARD | Codeunit 378.SalesCheckIfAnyExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6500.CollectItemTrkgPerPstdDocLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.CollectItemTrkgPerPstDocLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.CopySalesInvExtTextToDoc | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.GetAsmDataFromSalesInvLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.GetLastToSalesLineNo | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.InitAsmCopyHandling | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.InitCurrency | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.InsertOldSalesCombDocNoLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.InsertOldSalesDocNoLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.IsCopyItemTrkg | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.IsRecalculateAmount | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.IsSalesFillExactCostRevLink | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.IsTimeForUpdate | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.OpenWindow | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.ReCalcSalesLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.RetrieveSalesInvLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.SplitPstdSalesLinesPerILE | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.SplitSalesDocLinesPerItemTrkg | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Table 113.GetItemLedgEntries | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesLine | CHANGED | Codeunit 378.InsertSalesExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesLine | CHANGED | Codeunit 378.SalesCheckIfAnyExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesLine | CHANGED | Codeunit 379.TransferExtendedText | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesLine | CHANGED | Codeunit 6620.HandleAsmAttachedToSalesLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesLine | CHANGED | Codeunit 6620.UpdateSalesLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesLine | CHANGED | Table 37.AutoReserve | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesLine | CHANGED | Table 37.CheckLocationOnWMS | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesLine | CHANGED | Table 37.SetSalesHeader | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6500.CollectItemTrkgPerPstdDocLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.CollectItemTrkgPerPstDocLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.CopyReturnRcptExtTextToDoc | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.GetLastToSalesLineNo | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.InitCurrency | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.InsertOldSalesDocNoLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.IsSalesFillExactCostRevLink | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.IsTimeForUpdate | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.OpenWindow | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.SplitPstdSalesLinesPerILE | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.SplitSalesDocLinesPerItemTrkg | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptExtTextToDoc | MODIFIED_STANDARD | Codeunit 378.InsertSalesExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesShptExtTextToDoc | MODIFIED_STANDARD | Codeunit 378.SalesCheckIfAnyExtText | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6500.CollectItemTrkgPerPstdDocLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.CollectItemTrkgPerPstDocLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.CopySalesShptExtTextToDoc | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.GenerateAsmDataFromPosted | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.GetLastToSalesLineNo | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.InitAsmCopyHandling | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.InitCurrency | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.InsertOldSalesDocNoLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.IsSalesFillExactCostRevLink | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.IsTimeForUpdate | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.OpenWindow | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.SplitPstdSalesLinesPerILE | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.SplitSalesDocLinesPerItemTrkg | MODIFIED_STANDARD |
| Codeunit 6620.InitCurrency | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Codeunit 6620.LinkJobPlanningLine | MODIFIED_STANDARD | Table 1003.UpdateQtyToTransfer | STANDARD_UNCHANGED |
| Page 343.SalesHeaderShowWarning | CHANGED | Page 343.SalesLineAmount | MODIFIED_STANDARD |
| Page 343.SalesHeaderShowWarning | CHANGED | Page 343.ShowWarning | MODIFIED_STANDARD |
| Page 343.SalesHeaderShowWarning | CHANGED | Page 343.ShowWarningCrLimitGroup | ADDED |
| Page 343.SalesHeaderShowWarning | CHANGED | Table 330.ExchangeAmtFCYToLCY | MODIFIED_STANDARD |
| Report 50260.LookupDocNo | CUSTOM | Codeunit 6620.SalesHeaderDocType | MODIFIED_STANDARD |
| Report 50260.ValidateDocNo | CUSTOM | Codeunit 6620.SalesHeaderDocType | MODIFIED_STANDARD |
| Table 111.AsmToShipmentExists | MODIFIED_STANDARD | Table 914.AsmExistsForPostedShipmentLine | STANDARD_UNCHANGED |
| Table 37.AsmToOrderExists | MODIFIED_STANDARD | Table 904.AsmExistsForSalesLine | STANDARD_UNCHANGED |
| Table 37.AutoReserve | MODIFIED_STANDARD | Codeunit 99000845.AutoReserve | STANDARD_UNCHANGED |
| Table 37.AutoReserve | MODIFIED_STANDARD | Codeunit 99000845.SetSalesLine | STANDARD_UNCHANGED |
| Table 37.GetUnitCost | MODIFIED_STANDARD | Codeunit 5402.GetQtyPerUnitOfMeasure | STANDARD_UNCHANGED |
| Table 37.SetSalesHeader | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Table 37.ShowReservation | MODIFIED_STANDARD | Page 498.SetSalesLine | STANDARD_UNCHANGED |
| Table 904.SalesLineCheckAvailShowWarning | STANDARD_UNCHANGED | Table 37.AsmToOrderExists | MODIFIED_STANDARD |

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

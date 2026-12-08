# NAV Business Process: Report 50260

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50260`
- Maximum call depth: `2`
- Procedures discovered: `36`
- CALL edges: `49`
- Procedures with condition analysis: `36`
- Table metadata loaded: `113`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 36 |
| Call edges | 49 |
| Tables referenced | 153 |
| Unresolved call targets | 0 |
| Table usage READ | 776 |
| Table usage REF | 27 |
| Table usage RELATION | 144 |
| Table usage SOURCE | 1 |
| Table usage VAR | 610 |
| Table usage WRITE | 88 |
| Source effect commit | 1 |
| Source effect error | 3 |
| Source effect exit | 24 |
| Source effect message | 8 |
| Source effect object_run | 1 |
| Source effect record_calculation | 4 |
| Source effect record_filter | 87 |
| Source effect record_lookup | 22 |
| Source effect record_validation | 43 |
| Source effect record_write | 17 |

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
| Table 18 | READ | 1 |
| Table 311 | READ | 1 |
| Table 37 | READ | 3 |
| Table 92 | READ | 1 |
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
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, NextLineNo, LinesNotCopied
  - Incoming path 2: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromSalesLine2 := FromSalesLineBuf (source line 2342)
      - Upstream FromSalesLineBuf has no tracked assignment on this path
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, NextLineNo, LinesNotCopied
  - Incoming path 3: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromSalesLine2 := FromSalesLineBuf (source line 2342)
      - Upstream FromSalesLineBuf has no tracked assignment on this path
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, NextLineNo, LinesNotCopied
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 6 | 0 |
| Table 110 — Sales Shipment Header | READ | 6 | 1 |
| Table 111 — Sales Shipment Line | READ | 10 | 0 |
| Table 112 — Sales Invoice Header | READ | 7 | 1 |
| Table 113 — Sales Invoice Line | READ | 9 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 7 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 9 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 2 | 0 |
| Table 122 — Purch. Inv. Header | READ | 2 | 0 |
| Table 123 — Purch. Inv. Line | READ | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | READ | 3 | 0 |
| Table 14 — Location | READ | 7 | 0 |
| Table 15 — G/L Account | READ | 6 | 1 |
| Table 156 — Resource | READ | 3 | 0 |
| Table 167 — Job | READ | 2 | 0 |
| Table 172 — Standard Customer Sales Code | READ | 1 | 0 |
| Table 18 — Customer | READ | 42 | 1 |
| Table 200 — Work Type | READ | 1 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 25 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 225 — Post Code | READ | 3 | 1 |
| Table 23 — Vendor | READ | 3 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 16 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 9 | 1 |
| Table 287 — Customer Bank Account | READ | 4 | 0 |
| Table 289 — Payment Method | READ | 1 | 0 |
| Table 290 — VAT Amount Line | READ | 3 | 0 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 8 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 313 — Inventory Setup | READ | 3 | 0 |
| Table 32 — Item Ledger Entry | READ | 45 | 1 |
| Table 325 — VAT Posting Setup | READ | 5 | 1 |
| Table 337 — Reservation Entry | READ | 31 | 0 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 36 — Sales Header | READ | 35 | 1 |
| Table 37 — Sales Line | READ | 146 | 1 |
| Table 38 — Purchase Header | READ | 1 | 0 |
| Table 39 — Purchase Line | READ | 30 | 0 |
| Table 4 — Currency | READ | 6 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 4 | 0 |
| Table 44 — Sales Comment Line | READ | 7 | 0 |
| Table 454 — Approval Entry | READ | 7 | 0 |
| Table 459 — Sales Prepayment % | READ | 3 | 0 |
| Table 480 — Dimension Set Entry | READ | 9 | 1 |
| Table 50 — Accounting Period | READ | 2 | 0 |
| Table 50004 — Proforma Inv. Line | READ | 6 | 1 |
| Table 5050 — Contact | READ | 6 | 0 |
| Table 5054 — Contact Business Relation | READ | 16 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 0 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5600 — Fixed Asset | READ | 1 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5717 — Item Cross Reference | READ | 15 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 2 | 1 |
| Table 5741 — Transfer Line | READ | 7 | 1 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 1 |
| Table 5747 — Transfer Receipt Line | READ | 7 | 1 |
| Table 5769 — Warehouse Setup | READ | 1 | 0 |
| Table 5790 — Shipping Agent Services | READ | 3 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 8 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 6 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 37 | 0 |
| Table 5900 — Service Header | READ | 5 | 0 |
| Table 5904 — Service Item Group | READ | 1 | 0 |
| Table 5940 — Service Item | READ | 3 | 0 |
| Table 5964 — Service Contract Line | READ | 12 | 0 |
| Table 5965 — Service Contract Header | READ | 8 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 6650 — Return Shipment Header | READ | 2 | 0 |
| Table 6651 — Return Shipment Line | READ | 2 | 0 |
| Table 6660 — Return Receipt Header | READ | 6 | 1 |
| Table 6661 — Return Receipt Line | READ | 8 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 7002 — Sales Price | READ | 2 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7030 — Campaign Target Group | READ | 4 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 4 | 1 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 827 — DO Payment Credit Card | READ | 1 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 900 — Assembly Header | READ | 3 | 0 |
| Table 901 — Assembly Line | READ | 8 | 0 |
| Table 91 — User Setup | READ | 1 | 0 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 4 | 1 |
| Table 93 — Vendor Posting Group | READ | 1 | 0 |
| Table 97 — Comment Line | READ | 9 | 0 |
| Table 98 — General Ledger Setup | READ | 2 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 2 | 0 |
| Table 167 — Job | REF | 3 | 0 |
| Table 18 — Customer | REF | 7 | 0 |
| Table 23 — Vendor | REF | 1 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 5 | 0 |
| Table 5071 — Campaign | REF | 2 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 5 | 0 |
| Table 10 — Shipment Method | RELATION | 1 | 0 |
| Table 1001 — Job Task | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 8 | 0 |
| Table 15 — G/L Account | RELATION | 2 | 0 |
| Table 156 — Resource | RELATION | 4 | 0 |
| Table 167 — Job | RELATION | 5 | 1 |
| Table 18 — Customer | RELATION | 7 | 0 |
| Table 200 — Work Type | RELATION | 1 | 0 |
| Table 204 — Unit of Measure | RELATION | 1 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 5 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 2 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 20 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 287 — Customer Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 2 | 0 |
| Table 292 — Reminder Terms | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 1 | 0 |
| Table 318 — Tax Area | RELATION | 3 | 0 |
| Table 321 — Tax Group | RELATION | 2 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 2 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 1 | 0 |
| Table 340 — Customer Discount Group | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 7 | 0 |
| Table 349 — Dimension Value | RELATION | 7 | 0 |
| Table 36 — Sales Header | RELATION | 2 | 0 |
| Table 37 — Sales Line | RELATION | 2 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 3 | 0 |
| Table 413 — IC Partner | RELATION | 2 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 5 — Finance Charge Terms | RELATION | 1 | 0 |
| Table 5050 — Contact | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 2 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 2 | 0 |
| Table 560 — VAT Clause | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 1 | 0 |
| Table 5606 — FA Posting Group | RELATION | 1 | 0 |
| Table 5611 — Depreciation Book | RELATION | 2 | 0 |
| Table 5714 — Responsibility Center | RELATION | 2 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 0 |
| Table 5723 — Product Group | RELATION | 2 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 2 | 0 |
| Table 5800 — Item Charge | RELATION | 1 | 0 |
| Table 5957 — Service Zone | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 2 | 0 |
| Table 6635 — Return Reason | RELATION | 1 | 0 |
| Table 7 — Standard Text | RELATION | 1 | 0 |
| Table 7302 — Bin Content | RELATION | 2 | 0 |
| Table 7354 — Bin | RELATION | 1 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 2 | 0 |
| Table 1022 — Job Planning Line Invoice | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 5 | 1 |
| Table 111 — Sales Shipment Line | VAR | 8 | 0 |
| Table 112 — Sales Invoice Header | VAR | 5 | 1 |
| Table 113 — Sales Invoice Line | VAR | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 5 | 1 |
| Table 115 — Sales Cr.Memo Line | VAR | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 3 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 3 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 3 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 3 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 3 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 2 | 0 |
| Table 14 — Location | VAR | 5 | 0 |
| Table 15 — G/L Account | VAR | 6 | 0 |
| Table 156 — Resource | VAR | 2 | 0 |
| Table 167 — Job | VAR | 2 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 16 | 0 |
| Table 200 — Work Type | VAR | 1 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 4 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 2 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 2 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 9 | 0 |
| Table 287 — Customer Bank Account | VAR | 2 | 0 |
| Table 289 — Payment Method | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | VAR | 3 | 0 |
| Table 3 — Payment Terms | VAR | 3 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 7 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 2 | 0 |
| Table 32 — Item Ledger Entry | VAR | 29 | 0 |
| Table 325 — VAT Posting Setup | VAR | 4 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 3 | 0 |
| Table 336 — Tracking Specification | VAR | 2 | 0 |
| Table 337 — Reservation Entry | VAR | 2 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 83 | 1 |
| Table 37 — Sales Line | VAR | 91 | 0 |
| Table 38 — Purchase Header | VAR | 43 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 46 | 0 |
| Table 4 — Currency | VAR | 7 | 0 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 2 | 0 |
| Table 44 — Sales Comment Line | VAR | 2 | 0 |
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
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5717 — Item Cross Reference | VAR | 5 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5740 — Transfer Header | VAR | 5 | 1 |
| Table 5741 — Transfer Line | VAR | 3 | 1 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 1 |
| Table 5747 — Transfer Receipt Line | VAR | 1 | 1 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 2 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 3 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 2 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 4 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 1 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 2 | 0 |
| Table 5964 — Service Contract Line | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 4 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 3 | 0 |
| Table 6651 — Return Shipment Line | VAR | 3 | 0 |
| Table 6660 — Return Receipt Header | VAR | 5 | 1 |
| Table 6661 — Return Receipt Line | VAR | 5 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 7002 — Sales Price | VAR | 1 | 0 |
| Table 7004 — Sales Line Discount | VAR | 1 | 0 |
| Table 7030 — Campaign Target Group | VAR | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 1 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 1 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 900 — Assembly Header | VAR | 21 | 0 |
| Table 901 — Assembly Line | VAR | 6 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 7 | 0 |
| Table 91 — User Setup | VAR | 1 | 0 |
| Table 910 — Posted Assembly Header | VAR | 5 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 1 | 0 |
| Table 92 — Customer Posting Group | VAR | 3 | 0 |
| Table 93 — Vendor Posting Group | VAR | 1 | 0 |
| Table 97 — Comment Line | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
| Table 1003 — Job Planning Line | WRITE | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | WRITE | 1 | 0 |
| Table 172 — Standard Customer Sales Code | WRITE | 1 | 0 |
| Table 18 — Customer | WRITE | 5 | 1 |
| Table 222 — Ship-to Address | WRITE | 1 | 0 |
| Table 287 — Customer Bank Account | WRITE | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 6 | 0 |
| Table 337 — Reservation Entry | WRITE | 7 | 0 |
| Table 36 — Sales Header | WRITE | 3 | 0 |
| Table 37 — Sales Line | WRITE | 18 | 0 |
| Table 38 — Purchase Header | WRITE | 2 | 0 |
| Table 39 — Purchase Line | WRITE | 13 | 0 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
| Table 44 — Sales Comment Line | WRITE | 1 | 0 |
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
| Table 901 — Assembly Line | WRITE | 2 | 0 |
| Table 97 — Comment Line | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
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
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.InitAsmCopyHandling | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.InitAsmCopyHandling | MODIFIED_STANDARD |
| Report 50260.LookupDocNo | CUSTOM | Codeunit 6620.SalesHeaderDocType | MODIFIED_STANDARD |
| Report 50260.ValidateDocNo | CUSTOM | Codeunit 6620.SalesHeaderDocType | MODIFIED_STANDARD |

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

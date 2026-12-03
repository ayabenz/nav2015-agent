# NAV Business Process: Report 492

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 492`
- Maximum call depth: `2`
- Procedures discovered: `25`
- CALL edges: `35`
- Procedures with condition analysis: `25`
- Table metadata loaded: `75`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 25 |
| Call edges | 35 |
| Tables referenced | 99 |
| Unresolved call targets | 1 |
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
  - Evidence: `AllObjects.txt:890781` — `FromPurchHeader.SETRANGE("Document Type",CopyDocMgt.PurchHeaderDocType(DocType));`
- **record_filter** — CASE (DocType) = DocType::Quote,
        DocType::"Blanket Order",
        DocType::Order,
        DocType::Invoice,
        DocType::"Return Order",
        DocType::"Credit Memo" → IF (PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:890783` — `FromPurchHeader.SETFILTER("No.",'<>%1',PurchHeader."No.");`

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
  - Evidence: `AllObjects.txt:890705` — `NewPurchHeader.TESTFIELD("No.");`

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
  - Evidence: `AllObjects.txt:890725` — `FromPurchHeader.GET(CopyDocMgt.PurchHeaderDocType(DocType),DocNo);`
- **record_lookup** — IF (DocNo = '') ELSE → IF (DocNo <> FromPurchHeader."No.") THEN → CASE (DocType) = DocType::"Posted Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:890728` — `FromPurchRcptHeader.GET(DocNo);`
- **message** — IF (DocNo = '') ELSE → IF (DocNo <> FromPurchHeader."No.") THEN → CASE (DocType) = DocType::"Posted Receipt" → IF (PurchHeader."Document Type" IN
                   [PurchHeader."Document Type"::"Return Order",PurchHeader."Document Type"::"Credit Memo"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:890734` — `MESSAGE(Text000,SELECTSTR(1 + DocType,Text003),SELECTSTR(1 + DocType2,Text003),Text001);`
- **record_lookup** — IF (DocNo = '') ELSE → IF (DocNo <> FromPurchHeader."No.") THEN → CASE (DocType) = DocType::"Posted Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:890739` — `FromPurchInvHeader.GET(DocNo);`
- **record_lookup** — IF (DocNo = '') ELSE → IF (DocNo <> FromPurchHeader."No.") THEN → CASE (DocType) = DocType::"Posted Return Shipment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:890744` — `FromReturnShptHeader.GET(DocNo);`
- **message** — IF (DocNo = '') ELSE → IF (DocNo <> FromPurchHeader."No.") THEN → CASE (DocType) = DocType::"Posted Return Shipment" → IF (PurchHeader."Document Type" IN
                   [PurchHeader."Document Type"::Order,PurchHeader."Document Type"::Invoice]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:890750` — `MESSAGE(Text000,SELECTSTR(1 + DocType,Text003),SELECTSTR(1 + DocType2,Text003),Text002);`
- **record_lookup** — IF (DocNo = '') ELSE → IF (DocNo <> FromPurchHeader."No.") THEN → CASE (DocType) = DocType::"Posted Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:890755` — `FromPurchCrMemoHeader.GET(DocNo);`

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
  - Evidence: `AllObjects.txt:2931230` — `ERROR(Text000);`
- **record_lookup** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931242` — `FromPurchHeader.GET(PurchHeaderDocType(FromDocType),FromDocNo);`
- **error** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" → IF ((FromPurchHeader."Document Type" = "Document Type") AND
                 (FromPurchHeader."No." = "No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931248` — `ERROR(Text001,"Document Type","No.");`
- **record_lookup** — CASE (FromDocType) = PurchDocType::"Posted Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931254` — `FromPurchRcptHeader.GET(FromDocNo);`
- **record_lookup** — CASE (FromDocType) = PurchDocType::"Posted Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931260` — `FromPurchInvHeader.GET(FromDocNo);`
- **record_validation** — CASE (FromDocType) = PurchDocType::"Posted Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931261` — `FromPurchInvHeader.TESTFIELD("Prepayment Invoice",FALSE);`
- **record_lookup** — CASE (FromDocType) = PurchDocType::"Posted Return Shipment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931268` — `FromReturnShptHeader.GET(FromDocNo);`
- **record_lookup** — CASE (FromDocType) = PurchDocType::"Posted Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931274` — `FromPurchCrMemoHeader.GET(FromDocNo);`
- **record_filter** — IF (CreateToHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931285` — `ToPurchLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (CreateToHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931286` — `ToPurchLine.SETRANGE("Document No.","No.");`
- **record_filter** — IF (CreateToHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931288` — `ToPurchLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (CreateToHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931289` — `ToPurchLine.SETRANGE("Document No.","No.");`
- **commit** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (ToPurchLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931292` — `COMMIT;`
- **exit** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (ToPurchLine.FINDFIRST) THEN → IF (NOT
                 CONFIRM(
                   Text002 +
                   Text003,TRUE,
                   "Document Type","No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931299` — `EXIT;`
- **record_write** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (ToPurchLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931300` — `ToPurchLine.DELETEALL(TRUE);`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931383` — `VendLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (FromDocType = PurchDocType::"Posted Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931385` — `VendLedgEntry.SETRANGE("Document Type",VendLedgEntry."Document Type"::Invoice)`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (FromDocType = PurchDocType::"Posted Invoice") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931387` — `VendLedgEntry.SETRANGE("Document Type",VendLedgEntry."Document Type"::"Credit Memo");`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931388` — `VendLedgEntry.SETRANGE("Document No.",FromDocNo);`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931389` — `VendLedgEntry.SETRANGE("Vendor No.","Pay-to Vendor No.");`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931390` — `VendLedgEntry.SETRANGE(Open,TRUE);`
- **record_calculation** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (VendLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931399` — `VendLedgEntry.CALCFIELDS("Remaining Amount");`
- **object_run** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (VendLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931403` — `CODEUNIT.RUN(CODEUNIT::"Vend. Entry-Edit",VendLedgEntry);`
- **record_lookup** — IF (IncludeHeader) THEN → IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931413` — `GLSetup.GET;`
- **record_lookup** — IF (IncludeHeader) THEN → IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN → IF (("Payment Terms Code" <> '') AND ("Document Date" <> 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931416` — `PaymentTerms.GET("Payment Terms Code")`
- **record_filter** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931443` — `FromPurchLine.RESET;`
- **record_filter** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931444` — `FromPurchLine.SETRANGE("Document Type",FromPurchHeader."Document Type");`
- **record_filter** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931445` — `FromPurchLine.SETRANGE("Document No.",FromPurchHeader."No.");`
- **record_filter** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" → IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931447` — `FromPurchLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931462` — `FromPurchRcptLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931463` — `FromPurchRcptLine.SETRANGE("Document No.",FromPurchRcptHeader."No.");`
- **record_filter** — IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931465` — `FromPurchRcptLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931471` — `FromPurchInvLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931472` — `FromPurchInvLine.SETRANGE("Document No.",FromPurchInvHeader."No.");`
- **record_filter** — IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931474` — `FromPurchInvLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931480` — `FromReturnShptLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931481` — `FromReturnShptLine.SETRANGE("Document No.",FromReturnShptHeader."No.");`
- **record_filter** — IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931483` — `FromReturnShptLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931489` — `FromPurchCrMemoLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931490` — `FromPurchCrMemoLine.SETRANGE("Document No.",FromPurchCrMemoHeader."No.");`
- **record_filter** — IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931492` — `FromPurchCrMemoLine.SETFILTER(Quantity,'<=0');`
- **message** — CASE (TRUE) = MissingExCostRevLink AND (LinesNotCopied <> 0) (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931521` — `MESSAGE(Text019 + Text020 + Text004);`
- **message** — CASE (TRUE) = MissingExCostRevLink (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931523` — `MESSAGE(Text019);`
- **message** — CASE (TRUE) = LinesNotCopied <> 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931525` — `MESSAGE(Text004);`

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
  - Evidence: `AllObjects.txt:2930789` — `EXIT(FromPurchHeader."Document Type"::Quote);`
- **exit** — CASE (DocType) = PurchDocType::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930791` — `EXIT(FromPurchHeader."Document Type"::"Blanket Order");`
- **exit** — CASE (DocType) = PurchDocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930793` — `EXIT(FromPurchHeader."Document Type"::Order);`
- **exit** — CASE (DocType) = PurchDocType::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930795` — `EXIT(FromPurchHeader."Document Type"::Invoice);`
- **exit** — CASE (DocType) = PurchDocType::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930797` — `EXIT(FromPurchHeader."Document Type"::"Return Order");`
- **exit** — CASE (DocType) = PurchDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930799` — `EXIT(FromPurchHeader."Document Type"::"Credit Memo");`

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
  - Evidence: `AllObjects.txt:2795249` — `LineNoBuffer.DELETEALL;`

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
  - Evidence: `AllObjects.txt:2802799-2802801` — `WITH PurchHeader DO BEGIN
        IF Status = Status::Open THEN
          EXIT;`
- **error** — IF ((PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802805` — `ERROR('Untuk reopen PO ini silakan terlebih dahulu minta reject kepada %1',PurchHeader."Approval Now" );`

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
  - Evidence: `AllObjects.txt:2935630-2935631` — `WITH PurchaseHeaderTo DO BEGIN
        PurchCrMemoHdrFrom.TESTFIELD("Buy-from Vendor No.","Buy-from Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935632` — `PurchCrMemoHdrFrom.TESTFIELD("Pay-to Vendor No.","Pay-to Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935633` — `PurchCrMemoHdrFrom.TESTFIELD("Vendor Posting Group","Vendor Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935634` — `PurchCrMemoHdrFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935635` — `PurchCrMemoHdrFrom.TESTFIELD("Currency Code","Currency Code");`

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
  - Evidence: `AllObjects.txt:2935586-2935587` — `WITH PurchaseHeaderTo DO BEGIN
        PurchaseHeaderFrom.TESTFIELD("Buy-from Vendor No.","Buy-from Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935588` — `PurchaseHeaderFrom.TESTFIELD("Pay-to Vendor No.","Pay-to Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935589` — `PurchaseHeaderFrom.TESTFIELD("Vendor Posting Group","Vendor Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935590` — `PurchaseHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935591` — `PurchaseHeaderFrom.TESTFIELD("Currency Code","Currency Code");`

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
  - Evidence: `AllObjects.txt:2935608-2935609` — `WITH PurchaseHeaderTo DO BEGIN
        PurchInvHeaderFrom.TESTFIELD("Buy-from Vendor No.","Buy-from Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935610` — `PurchInvHeaderFrom.TESTFIELD("Pay-to Vendor No.","Pay-to Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935611` — `PurchInvHeaderFrom.TESTFIELD("Vendor Posting Group","Vendor Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935612` — `PurchInvHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935613` — `PurchInvHeaderFrom.TESTFIELD("Currency Code","Currency Code");`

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
  - Evidence: `AllObjects.txt:2935597-2935598` — `WITH PurchaseHeaderTo DO BEGIN
        PurchRcptHeaderFrom.TESTFIELD("Buy-from Vendor No.","Buy-from Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935599` — `PurchRcptHeaderFrom.TESTFIELD("Pay-to Vendor No.","Pay-to Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935600` — `PurchRcptHeaderFrom.TESTFIELD("Vendor Posting Group","Vendor Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935601` — `PurchRcptHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935602` — `PurchRcptHeaderFrom.TESTFIELD("Currency Code","Currency Code");`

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
  - Evidence: `AllObjects.txt:2935619-2935620` — `WITH PurchaseHeaderTo DO BEGIN
        ReturnShipmentHeaderFrom.TESTFIELD("Buy-from Vendor No.","Buy-from Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935621` — `ReturnShipmentHeaderFrom.TESTFIELD("Pay-to Vendor No.","Pay-to Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935622` — `ReturnShipmentHeaderFrom.TESTFIELD("Vendor Posting Group","Vendor Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935623` — `ReturnShipmentHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935624` — `ReturnShipmentHeaderFrom.TESTFIELD("Currency Code","Currency Code");`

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
  - Evidence: `AllObjects.txt:2932091-2932092` — `WITH FromPurchLine DO BEGIN
        FromItemChargeAssgntPurch.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932093` — `FromItemChargeAssgntPurch.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932094` — `FromItemChargeAssgntPurch.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932095` — `FromItemChargeAssgntPurch.SETRANGE("Document Line No.","Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932096-2932097` — `FromItemChargeAssgntPurch.SETFILTER(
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
  - Evidence: `AllObjects.txt:2933744` — `FromPurchLineBuf.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933745` — `FromPurchLineBuf.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933746` — `TempItemTrkgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933747` — `TempItemTrkgEntry.DELETEALL;`
- **record_lookup** — IF (FromPurchCrMemoHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933758` — `FromPurchCrMemoHeader.GET("Document No.");`
- **record_write** — IF (NOT SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933799` — `FromPurchLineBuf.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933806-2933808` — `WITH FromPurchLineBuf DO BEGIN
        // Sorting according to Purchase Line Document No.,Line No.
        SETCURRENTKEY("Document Type","Document No.","Line No.");`
- **record_lookup** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933837` — `FromPurchCrMemoLine.GET("Receipt No.","Return Shipment Line No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF ("Job No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933846` — `ItemLedgEntryBuf.SETFILTER("Entry Type",'<> %1',ItemLedgEntryBuf."Entry Type"::"Negative Adjmt.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933850` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933851` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933852` — `TempItemTrkgEntry.SETRANGE("Source ID","Document No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933853` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.","Line No.");`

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
  - Evidence: `AllObjects.txt:2933557` — `FromPurchLineBuf.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933558` — `FromPurchLineBuf.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933559` — `TempItemTrkgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933560` — `TempItemTrkgEntry.DELETEALL;`
- **record_lookup** — IF (FromPurchInvHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933571` — `FromPurchInvHeader.GET("Document No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933574` — `FromPurchInvHeader.TESTFIELD("Prices Including VAT",ToPurchHeader."Prices Including VAT");`
- **record_write** — IF (NOT SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933613` — `FromPurchLineBuf.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933619-2933621` — `WITH FromPurchLineBuf DO BEGIN
        // Sorting according to Purchase Line Document No.,Line No.
        SETCURRENTKEY("Document Type","Document No.","Line No.");`
- **record_lookup** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933650` — `FromPurchInvLine.GET("Receipt No.","Return Shipment Line No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF ("Job No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933659` — `ItemLedgEntryBuf.SETFILTER("Entry Type",'<> %1',ItemLedgEntryBuf."Entry Type"::"Negative Adjmt.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933663` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933664` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933665` — `TempItemTrkgEntry.SETRANGE("Source ID","Document No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933666` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.","Line No.");`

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
  - Evidence: `AllObjects.txt:2931900` — `EXIT(FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931910` — `ToPurchLine.VALIDATE("Currency Code",FromPurchHeader."Currency Code");`
- **record_validation** — IF (ToPurchLine.Type = ToPurchLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931914` — `ToPurchLine.VALIDATE(Quantity);`
- **record_validation** — IF (ToPurchLine.Type <> ToPurchLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931919` — `ToPurchLine.VALIDATE("Line Discount %");`
- **record_validation** — IF (ToPurchLine.Type <> ToPurchLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931920` — `ToPurchLine.VALIDATE("Inv. Discount Amount",InvDiscountAmount);`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromPurchLine.Type = FromPurchLine.Type::Item) AND
         (FromPurchLine."Appl.-to Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931932` — `ToPurchLine.VALIDATE("Direct Unit Cost",FromPurchLine."Direct Unit Cost");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromPurchLine.Type = FromPurchLine.Type::Item) AND
         (FromPurchLine."Appl.-to Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931933` — `ToPurchLine.VALIDATE("Line Discount %",FromPurchLine."Line Discount %");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromPurchLine.Type = FromPurchLine.Type::Item) AND
         (FromPurchLine."Appl.-to Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931934-2931936` — `ToPurchLine.VALIDATE(
            "Line Discount Amount",
            ROUND(FromPurchLine."Line Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromPurchLine.Type = FromPurchLine.Type::Item) AND
         (FromPurchLine."Appl.-to Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931937-2931939` — `ToPurchLine.VALIDATE(
            "Inv. Discount Amount",
            ROUND(FromPurchLine."Inv. Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromPurchLine.Type = FromPurchLine.Type::Item) AND
         (FromPurchLine."Appl.-to Item Entry" <> 0) AND
         NOT MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931941` — `ToPurchLine.VALIDATE("Appl.-to Item Entry",FromPurchLine."Appl.-to Item Entry");`
- **record_validation** — IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931952` — `ToPurchLine.VALIDATE(Quantity,-FromPurchLine.Quantity);`
- **record_filter** — IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) THEN → IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931959` — `ToPurchLine2.SETRANGE("Document Type",ToPurchLine."Document Type");`
- **record_filter** — IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) THEN → IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931960` — `ToPurchLine2.SETRANGE("Document No.",ToPurchLine."Document No.");`
- **record_lookup** — IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) THEN → IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931961` — `ToPurchLine2.FINDLAST;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931971` — `ToPurchLine.VALIDATE("Job No.",FromPurchLine."Job No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931972` — `ToPurchLine.VALIDATE("Job Task No.",FromPurchLine."Job Task No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931973` — `ToPurchLine.VALIDATE("Job Line Type",FromPurchLine."Job Line Type");`
- **record_write** — IF (CopyThisLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931982` — `ToPurchLine.INSERT`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931985` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:2933423` — `FromPurchRcptHeader.GET("Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933478` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933479` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933480` — `TempItemTrkgEntry.SETRANGE("Source ID",FromPurchLineBuf."Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933481` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.",FromPurchLineBuf."Line No.");`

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
  - Evidence: `AllObjects.txt:2933909` — `FromReturnShptHeader.GET("Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933962` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933963` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933964` — `TempItemTrkgEntry.SETRANGE("Source ID",FromPurchLineBuf."Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933965` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.",FromPurchLineBuf."Line No.");`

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
  - Evidence: `AllObjects.txt:2931655` — `ERROR(Text010);`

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
  - Evidence: `AllObjects.txt:2932157` — `EXIT;`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::"Return Order",ToPurchHeader."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932163` — `VendLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::"Return Order",ToPurchHeader."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932164` — `VendLedgEntry.SETRANGE("Document Type",FromPurchHeader."Document Type"::Invoice);`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::"Return Order",ToPurchHeader."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932165` — `VendLedgEntry.SETRANGE("Document No.",FromDocNo);`
- **message** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::"Return Order",ToPurchHeader."Document Type"::"Credit Memo"])) THEN → IF (VendLedgEntry.FINDFIRST) THEN → IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND
             (VendLedgEntry."Journal Batch Name" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932170` — `MESSAGE(Text009,SELECTSTR(FromDocType,Text007),FromDocNo);`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::Invoice,ToPurchHeader."Document Type"::Order,
           ToPurchHeader."Document Type"::Quote,ToPurchHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932180` — `VendLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::Invoice,ToPurchHeader."Document Type"::Order,
           ToPurchHeader."Document Type"::Quote,ToPurchHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932181` — `VendLedgEntry.SETRANGE("Document Type",FromPurchHeader."Document Type"::"Credit Memo");`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::Invoice,ToPurchHeader."Document Type"::Order,
           ToPurchHeader."Document Type"::Quote,ToPurchHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932182` — `VendLedgEntry.SETRANGE("Document No.",FromDocNo);`
- **message** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::Invoice,ToPurchHeader."Document Type"::Order,
           ToPurchHeader."Document Type"::Quote,ToPurchHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN → IF (VendLedgEntry.FINDFIRST) THEN → IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND
             (VendLedgEntry."Journal Batch Name" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932187` — `MESSAGE(Text006,SELECTSTR(FromDocType - 1,Text007),FromDocNo);`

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
- Source: AllObjects.txt:890772
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)
- Source: AllObjects.txt:890782
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy…
    - Unresolved incoming values: PurchHeader."Document Type", DocType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')
- Source: AllObjects.txt:890787
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Buy-from Vendor No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)) = True
    - Unresolved incoming values: DocNo, PurchHeader."Buy-from Vendor No."
  - Incoming path 2: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)) = False
    - Unresolved incoming values: DocNo, PurchHeader."Buy-from Vendor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchHeader.SETCURRENTKEY("Document Type","Buy-from Vendor No.")
- Source: AllObjects.txt:890788
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)) = True -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True
  - Incoming path 2: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)) = False -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchHeader.FIND('=><')
- Source: AllObjects.txt:890790
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)) = True -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchHeader.SETCURRENTKEY("Document Type","Buy-from Vendor No.")) = True
  - Incoming path 2: CASE DocType IN (DocType::Quote,         DocType::"Blanket Order",         DocType::Order,         DocTy… -> IF (PurchHeader."Document Type" = CopyDocMgt.PurchHeaderDocType(DocType)) = False -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchHeader.SETCURRENTKEY("Document Type","Buy-from Vendor No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,FromPurchHeader) = ACTION::LookupOK
- Source: AllObjects.txt:890792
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
- Source: AllObjects.txt:890798
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Buy-from Vendor No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Receipt")
    - Unresolved incoming values: DocNo, PurchHeader."Buy-from Vendor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchRcptHeader.SETCURRENTKEY("Buy-from Vendor No.")
- Source: AllObjects.txt:890799
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Receipt") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchRcptHeader.FIND('=><')
- Source: AllObjects.txt:890801
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Receipt") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchRcptHeader.SETCURRENTKEY("Buy-from Vendor No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,FromPurchRcptHeader) = ACTION::LookupOK
- Source: AllObjects.txt:890803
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
- Source: AllObjects.txt:890809
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Buy-from Vendor No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Invoice")
    - Unresolved incoming values: DocNo, PurchHeader."Buy-from Vendor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchInvHeader.SETCURRENTKEY("Buy-from Vendor No.")
- Source: AllObjects.txt:890810
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Invoice") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchInvHeader.FIND('=><')
- Source: AllObjects.txt:890812
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Invoice") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchInvHeader.SETCURRENTKEY("Buy-from Vendor No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,FromPurchInvHeader) = ACTION::LookupOK
- Source: AllObjects.txt:890814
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
- Source: AllObjects.txt:890820
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Buy-from Vendor No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Return Shipment")
    - Unresolved incoming values: DocNo, PurchHeader."Buy-from Vendor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReturnShptHeader.SETCURRENTKEY("Buy-from Vendor No.")
- Source: AllObjects.txt:890821
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Return Shipment") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReturnShptHeader.FIND('=><')
- Source: AllObjects.txt:890823
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Return Shipment") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromReturnShptHeader.SETCURRENTKEY("Buy-from Vendor No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,FromReturnShptHeader) = ACTION::LookupOK
- Source: AllObjects.txt:890825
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
- Source: AllObjects.txt:890831
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Buy-from Vendor No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Credit Memo")
    - Unresolved incoming values: DocNo, PurchHeader."Buy-from Vendor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchCrMemoHeader.SETCURRENTKEY("Buy-from Vendor No.")
- Source: AllObjects.txt:890832
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Credit Memo") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchCrMemoHeader.FIND('=><')
- Source: AllObjects.txt:890834
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Credit Memo") -> IF ((DocNo = '') AND (PurchHeader."Buy-from Vendor No." <> '')) = True -> IF (FromPurchCrMemoHeader.SETCURRENTKEY("Buy-from Vendor No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,FromPurchCrMemoHeader) = ACTION::LookupOK
- Source: AllObjects.txt:890836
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
- Source: AllObjects.txt:890713
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocNo <> FromPurchHeader."No."
- Source: AllObjects.txt:890716
- Table field references:
  - FromPurchHeader -> Table 38 (Purchase Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo = '') = False
    - Unresolved incoming values: DocNo, FromPurchHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DocType
- Source: AllObjects.txt:890718
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Document Type" IN                    [PurchHeader."Document Type"::"Return Order",PurchHeader."Document Type"::"Credit Memo"]
- Source: AllObjects.txt:890730
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo = '') = False -> IF (DocNo <> FromPurchHeader."No.") = True -> CASE DocType IN (DocType::"Posted Receipt")
    - Unresolved incoming values: PurchHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Document Type" IN                    [PurchHeader."Document Type"::Order,PurchHeader."Document Type"::Invoice]
- Source: AllObjects.txt:890746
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
- Source: AllObjects.txt:2931229
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromDocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromDocType
- Source: AllObjects.txt:2931234
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: AllObjects.txt:2931243
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp…
    - Unresolved incoming values: MoveNegLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "No.")
- Source: AllObjects.txt:2931245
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
- Source: AllObjects.txt:2931249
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
- Source: AllObjects.txt:2931255
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::"Posted Receipt")
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: AllObjects.txt:2931263
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::"Posted Invoice")
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: AllObjects.txt:2931269
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::"Posted Return Shipment")
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: AllObjects.txt:2931276
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::"Posted Credit Memo")
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateToHeader
- Source: AllObjects.txt:2931283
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
- Source: AllObjects.txt:2931290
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
- Source: AllObjects.txt:2931291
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
- Source: AllObjects.txt:2931293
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
- Source: AllObjects.txt:2931304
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
- Source: AllObjects.txt:2931309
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
- Source: AllObjects.txt:2931310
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
- Source: AllObjects.txt:2931312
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
- Source: AllObjects.txt:2931315
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <> "Document Type"::Order
- Source: AllObjects.txt:2931326
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,             PurchDocType::"Blanket Order",             PurchDo…
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromDocType IN [PurchDocType::Quote,PurchDocType::"Blanket Order"]
- Source: AllObjects.txt:2931328
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,             PurchDocType::"Blanket Order",             PurchDo… -> IF ("Document Type" <> "Document Type"::Order) = True
    - Unresolved incoming values: FromDocType, PurchDocType
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,             PurchDocType::"Blanket Order",             PurchDo… -> IF ("Document Type" <> "Document Type"::Order) = False
    - Unresolved incoming values: FromDocType, PurchDocType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldPurchHeader."Posting Date" = 0D
- Source: AllObjects.txt:2931329
- Table field references:
  - OldPurchHeader -> Table 38 (Purchase Header).Posting Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,             PurchDocType::"Blanket Order",             PurchDo… -> IF ("Document Type" <> "Document Type"::Order) = True -> IF (FromDocType IN [PurchDocType::Quote,PurchDocType::"Blanket Order"]) = True
    - Unresolved incoming values: OldPurchHeader."Posting Date"
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,             PurchDocType::"Blanket Order",             PurchDo… -> IF ("Document Type" <> "Document Type"::Order) = False -> IF (FromDocType IN [PurchDocType::Quote,PurchDocType::"Blanket Order"]) = True
    - Unresolved incoming values: OldPurchHeader."Posting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status = Status::Released
- Source: AllObjects.txt:2931357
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
- Source: AllObjects.txt:2931361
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
- Source: AllObjects.txt:2931363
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
- Source: AllObjects.txt:2931367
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
- Source: AllObjects.txt:2931378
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
- Source: AllObjects.txt:2931384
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
- Source: AllObjects.txt:2931391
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
- Source: AllObjects.txt:2931392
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
- Source: AllObjects.txt:2931407
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2931411
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Payment Terms Code" <> '') AND ("Document Date" <> 0D)
- Source: AllObjects.txt:2931415
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
  - Incoming path 2: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
  - Incoming path 3: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PaymentTerms."Calc. Pmt. Disc. on Cr. Memos"
- Source: AllObjects.txt:2931419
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
- Source: AllObjects.txt:2931426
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
- Source: AllObjects.txt:2931434
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: AllObjects.txt:2931446
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToPurchLine.FINDLAST) = False -> CASE  -> IF (IncludeHeader) = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp…
    - Unresolved incoming values: MoveNegLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchLine.FIND('-')
- Source: AllObjects.txt:2931448
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.FINDLAST) = False -> CASE  -> IF (IncludeHeader) = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True
  - Incoming path 2: IF (ToPurchLine.FINDLAST) = False -> CASE  -> IF (IncludeHeader) = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: AllObjects.txt:2931464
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
- Source: AllObjects.txt:2931473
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
- Source: AllObjects.txt:2931482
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
- Source: AllObjects.txt:2930787
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 415.Reopen

IF condition: (PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')
- Source: AllObjects.txt:2802804
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Approval Now [Field 50056, Code50]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Approval Now"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]
- Source: AllObjects.txt:2802808
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')) = True
  - Incoming path 2: IF ((PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyFromPurchDocAssgntToLine

IF condition: FromItemChargeAssgntPurch.FIND('-')
- Source: AllObjects.txt:2932098
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchCrMemoLinesToDoc

IF condition: IsTimeForUpdate
- Source: AllObjects.txt:2933755
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchCrMemoHeader."No." <> "Document No."
- Source: AllObjects.txt:2933757
- Table field references:
  - FromPurchCrMemoHeader -> Table 124 (Purch. Cr. Memo Hdr.).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromPurchCrMemoHeader."No."
  - Incoming path 2: IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromPurchCrMemoHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,FromPurchLineBuf,                  FromPurchLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,FALSE)
- Source: AllObjects.txt:2933774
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
- Source: AllObjects.txt:2933778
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
- Source: AllObjects.txt:2933786
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2933779)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2933779)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2933779)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency Code",                    FromPurchHeader."Prices Including VAT",ToPurchHeader."Prices Including VAT")
- Source: AllObjects.txt:2933793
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
- Source: AllObjects.txt:2933809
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
- Source: AllObjects.txt:2933813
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
- Source: AllObjects.txt:2933815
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
- Source: AllObjects.txt:2933820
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
- Source: AllObjects.txt:2933825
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
- Source: AllObjects.txt:2933833
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 2933827)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, NextLineNo, LinesNotCopied
  - Incoming path 2: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 2933827)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, NextLineNo, LinesNotCopied
  - Incoming path 3: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 2933827)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, NextLineNo, LinesNotCopied
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')
- Source: AllObjects.txt:2933840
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
- Source: AllObjects.txt:2933844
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
- Source: AllObjects.txt:2933845
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - Incoming path 2: IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - Incoming path 3: IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR NOT ExactCostRevMandatory
- Source: AllObjects.txt:2933847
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
- Source: AllObjects.txt:2933568
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchInvHeader."No." <> "Document No."
- Source: AllObjects.txt:2933570
- Table field references:
  - FromPurchInvHeader -> Table 122 (Purch. Inv. Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromPurchInvHeader."No."
  - Incoming path 2: IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromPurchInvHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,FromPurchLineBuf,                  FromPurchLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,FALSE)
- Source: AllObjects.txt:2933588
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
- Source: AllObjects.txt:2933592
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
- Source: AllObjects.txt:2933600
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2933593)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2933593)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2933593)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency Code",                    FromPurchHeader."Prices Including VAT",ToPurchHeader."Prices Including VAT")
- Source: AllObjects.txt:2933607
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
- Source: AllObjects.txt:2933622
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
- Source: AllObjects.txt:2933626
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
- Source: AllObjects.txt:2933628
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
- Source: AllObjects.txt:2933633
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
- Source: AllObjects.txt:2933638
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
- Source: AllObjects.txt:2933646
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 2933640)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, NextLineNo, LinesNotCopied
  - Incoming path 2: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 2933640)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, NextLineNo, LinesNotCopied
  - Incoming path 3: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 2933640)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, NextLineNo, LinesNotCopied
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')
- Source: AllObjects.txt:2933653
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
- Source: AllObjects.txt:2933657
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
- Source: AllObjects.txt:2933658
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - Incoming path 2: IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - Incoming path 3: IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR NOT ExactCostRevMandatory
- Source: AllObjects.txt:2933660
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
- Source: AllObjects.txt:2931896
- Table field references:
  - ToPurchHeader -> Table 38 (Purchase Header).Language Code [Field 41, Code10]
  - FromPurchHeader -> Table 38 (Purchase Header).Language Code [Field 41, Code10]
  - FromPurchLine -> Table 39 (Purchase Line).Attached to Line No. [Field 80, Integer]
  - FromPurchLine -> Table 39 (Purchase Line).Prepayment Line [Field 123, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchHeader."Language Code", FromPurchHeader."Language Code", RecalculateLines, FromPurchLine."Attached to Line No.", FromPurchLine."Prepayment Line", RoundingLineInserted
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateLines AND NOT FromPurchLine."System-Created Entry"
- Source: AllObjects.txt:2931902
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).System-Created Entry [Field 101, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True
    - Unresolved incoming values: RecalculateLines, FromPurchLine."System-Created Entry"
  - Incoming path 2: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = False
    - Unresolved incoming values: RecalculateLines, FromPurchLine."System-Created Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine.Type = ToPurchLine.Type::Item
- Source: AllObjects.txt:2931913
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
- Source: AllObjects.txt:2931917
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
- Source: AllObjects.txt:2931926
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
- Source: AllObjects.txt:2931931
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
- Source: AllObjects.txt:2931942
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
- Source: AllObjects.txt:2931943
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
- Source: AllObjects.txt:2931944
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
- Source: AllObjects.txt:2931951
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
- Source: AllObjects.txt:2931956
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
- Source: AllObjects.txt:2931957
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
- Source: AllObjects.txt:2931975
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
- Source: AllObjects.txt:2931981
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
- Source: AllObjects.txt:2933420
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchRcptHeader."No." <> "Document No."
- Source: AllObjects.txt:2933422
- Table field references:
  - FromPurchRcptHeader -> Table 120 (Purch. Rcpt. Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromPurchRcptHeader."No."
  - Incoming path 2: IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromPurchRcptHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document No." <> OldDocNo
- Source: AllObjects.txt:2933432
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
- Source: AllObjects.txt:2933439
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
- Source: AllObjects.txt:2933443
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
- Source: AllObjects.txt:2933451
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2933444)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2933444)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2933444)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyLine
- Source: AllObjects.txt:2933458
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
- Source: AllObjects.txt:2933460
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
- Source: AllObjects.txt:2933464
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
- Source: AllObjects.txt:2933469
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
- Source: AllObjects.txt:2933471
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
- Source: AllObjects.txt:2933473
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
- Source: AllObjects.txt:2933476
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
- Source: AllObjects.txt:2933477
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
- Source: AllObjects.txt:2933906
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReturnShptHeader."No." <> "Document No."
- Source: AllObjects.txt:2933908
- Table field references:
  - FromReturnShptHeader -> Table 6650 (Return Shipment Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromReturnShptHeader."No."
  - Incoming path 2: IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromReturnShptHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document No." <> OldDocNo
- Source: AllObjects.txt:2933918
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
- Source: AllObjects.txt:2933925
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
- Source: AllObjects.txt:2933929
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
- Source: AllObjects.txt:2933937
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2933930)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2933930)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2933930)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyLine
- Source: AllObjects.txt:2933944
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
- Source: AllObjects.txt:2933946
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
- Source: AllObjects.txt:2933950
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
- Source: AllObjects.txt:2933955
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
- Source: AllObjects.txt:2933957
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
- Source: AllObjects.txt:2933960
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
- Source: AllObjects.txt:2933961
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
- Source: AllObjects.txt:2931653
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OnlyTest
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FIND('-')
- Source: AllObjects.txt:2931654
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OnlyTest) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.WarnPurchInvoicePmtDisc

IF condition: HideDialog
- Source: AllObjects.txt:2932156
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Type"::"Return Order",ToPurchHeader."Document Type"::"Credit Memo"])
- Source: AllObjects.txt:2932159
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
- Source: AllObjects.txt:2932166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = '')
- Source: AllObjects.txt:2932167
- Table field references:
  - VendLedgEntry.Pmt. Disc. Rcd.(LCY) Journal Batch Name: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: VendLedgEntry."Pmt. Disc. Rcd.(LCY)", VendLedgEntry."Journal Batch Name"
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: VendLedgEntry."Pmt. Disc. Rcd.(LCY)", VendLedgEntry."Journal Batch Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Type"::Invoice,ToPurchHeader."Document Type"::Order,            ToPurchHeader."Document Type"::Quote,ToPurchHeader."Document Type"::"Blanket Or…
- Source: AllObjects.txt:2932174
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
- Source: AllObjects.txt:2932183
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
- Source: AllObjects.txt:2932184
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
- Source: AllObjects.txt:6286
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

- `Codeunit 6620.CopyPurchDoc` → `Codeunit 415`: CALL edge targets an object/non-procedure graph node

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
- CALL edges targeting object nodes (for example Var.RUN) are reported as unresolved targets, not expanded into guessed procedures.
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

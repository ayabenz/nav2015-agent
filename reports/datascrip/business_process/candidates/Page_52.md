# NAV Business Process: Page 52

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 52`
- Maximum call depth: `5`
- Procedures discovered: `130`
- CALL edges: `169`
- Procedures with condition analysis: `130`
- Table metadata loaded: `273`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 130 |
| Call edges | 169 |
| Tables referenced | 261 |
| Unresolved call targets | 0 |
| Table usage DELETE | 10 |
| Table usage DELETEALL | 53 |
| Table usage INSERT | 105 |
| Table usage MODIFY | 83 |
| Table usage MODIFYALL | 16 |
| Table usage READ | 2334 |
| Table usage REF | 195 |
| Table usage RELATION | 225 |
| Table usage SOURCE | 7 |
| Table usage VALIDATE | 197 |
| Table usage VAR | 1353 |
| Table usage WRITE | 267 |
| Source effect commit | 6 |
| Source effect error | 50 |
| Source effect exit | 106 |
| Source effect message | 11 |
| Source effect object_run | 13 |
| Source effect record_calculation | 4 |
| Source effect record_filter | 166 |
| Source effect record_lookup | 48 |
| Source effect record_validation | 52 |
| Source effect record_write | 40 |

## 3. Procedure call paths

### Page 52.ApproveCalcInvDisc

- Depth: 0
- Call path: Page 52.ApproveCalcInvDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 52.BuyfromVendorNoOnAfterValidate

- Depth: 0
- Call path: Page 52.BuyfromVendorNoOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 52.PaytoVendorNoOnAfterValidate

- Depth: 0
- Call path: Page 52.PaytoVendorNoOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 52.Post

- Depth: 0
- Call path: Page 52.Post
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 52.PricesIncludingVATOnAfterValid

- Depth: 0
- Call path: Page 52.PricesIncludingVATOnAfterValid
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 52.PurchaserCodeOnAfterValidate

- Depth: 0
- Call path: Page 52.PurchaserCodeOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 52.SetDocNoVisible

- Depth: 0
- Call path: Page 52.SetDocNoVisible
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 52.SetExtDocNoMandatoryCondition

- Depth: 0
- Call path: Page 52.SetExtDocNoMandatoryCondition
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page52.txt:673` — `PurchasesPayablesSetup.GET;`

---

### Page 52.ShortcutDimension1CodeOnAfterV

- Depth: 0
- Call path: Page 52.ShortcutDimension1CodeOnAfterV
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 52.ShortcutDimension2CodeOnAfterV

- Depth: 0
- Call path: Page 52.ShortcutDimension2CodeOnAfterV
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 1400.PurchaseDocumentNoIsVisible

- Depth: 1
- Call path: Page 52.SetDocNoVisible → Codeunit 1400.PurchaseDocumentNoIsVisible
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (DocNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:47` — `EXIT(FALSE);`
- **exit** — IF (NOT NoSeries.GET(DocNoSeries)) THEN → IF (NOT NoSeries.GET(DocNoSeries)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:56` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:59` — `EXIT(ForceShowNoSeriesForDocNo(DocNoSeries));`

---

### Codeunit 228.PrintPurchHeader

- Depth: 1
- Call path: Page 52 → Codeunit 228.PrintPurchHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |
| Table 38 | READ | 2 |
| Table 39 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:187` — `PurchSetup.GET;`
- **record_filter** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:189` — `PurchLine.RESET;`
- **record_filter** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:190` — `PurchLine.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:191` — `PurchLine.SETRANGE("Document No.",PurchHeader."No.");`
- **record_lookup** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:192` — `PurchLine.FINDFIRST;`
- **record_lookup** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:194` — `PurchHeader.GET(PurchHeader."Document Type",PurchHeader."No.");`
- **commit** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:195` — `COMMIT;`

---

### Codeunit 415.PerformManualRelease

- Depth: 1
- Call path: Page 52 → Codeunit 415.PerformManualRelease
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 4 |
| Table 454 | READ | 7 |
| Table 38 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (PurchHeader."Shortcut Dimension 1 Code"='') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:224` — `ERROR('Department Code harus diisi');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:228-230` — `WITH PurchLine DO
        BEGIN
        PurchLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:231` — `PurchLine.SETFILTER("Document No.", PurchHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:232` — `PurchLine.SETFILTER(Type, '<>%1', PurchLine.Type::" ");`
- **error** — IF (PurchLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:234-240` — `REPEAT
            //AGC 3.31.21
            //IF (PurchLine.Amount = 0) AND (PurchLine."Return Reason Code" = '') THEN
            IF ((PurchLine.Type=PurchLine.Type::Item) AND (PurchLine.Quantity>0)) THEN
              IF PurchLine.Amount=0 THEN
                IF PurchLine."Return Reason Code" = '' THEN
                  ERROR(Text006)`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:249-251` — `WITH PurchHeader DO BEGIN
        IF ApprovalManagement.TestPurchasePrepayment(PurchHeader) THEN
          ERROR(STRSUBSTNO(Text004,"Document Type","No."));`
- **commit** — IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader)) THEN → IF (Status <> Status::"Pending Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:256` — `COMMIT;`
- **error** — IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:258` — `ERROR(STRSUBSTNO(Text005,"Document Type","No."));`
- **error** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::"Pending Approval" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:264` — `ERROR(Text002);`
- **object_run** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Released,Status::"Pending Prepayment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:266` — `CODEUNIT.RUN(CODEUNIT::"Release Purchase Document",PurchHeader);`
- **record_filter** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:270` — `ApprovalEntry.SETCURRENTKEY("Table ID","Document Type","Document No.","Sequence No.");`
- **record_filter** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:271` — `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Purchase Header");`
- **record_filter** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:272` — `ApprovalEntry.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:273` — `ApprovalEntry.SETRANGE("Document No.","No.");`
- **record_filter** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:274` — `ApprovalEntry.SETFILTER(Status,'<>%1&<>%2',ApprovalEntry.Status::Rejected,ApprovalEntry.Status::Canceled);`
- **object_run** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) THEN → IF (ApprovedOnly AND TestApprovalLimit(PurchHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:282` — `CODEUNIT.RUN(CODEUNIT::"Release Purchase Document",PurchHeader)`
- **error** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) THEN → IF (ApprovedOnly AND TestApprovalLimit(PurchHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:284` — `ERROR(Text002);`
- **error** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:286` — `ERROR(Text002);`
- **object_run** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:290` — `CODEUNIT.RUN(CODEUNIT::"Release Purchase Document",PurchHeader);`

---

### Codeunit 415.PerformManualReopen

- Depth: 1
- Call path: Page 52 → Codeunit 415.PerformManualReopen
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:298-302` — `WITH PurchHeader DO BEGIN
        IF ApprovalManagement.CheckApprPurchaseDocument(PurchHeader) THEN BEGIN
          CASE Status OF
            Status::"Pending Approval":
              ERROR(Text003);`

---

### Codeunit 439.CancelPurchaseApprovalRequest

- Depth: 1
- Call path: Page 52 → Codeunit 439.CancelPurchaseApprovalRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 454 | MODIFY | 1 |
| Table 452 | READ | 1 |
| Table 454 | READ | 7 |
| Table 38 | REF | 1 |
| Table 454 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN → IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:272` — `ERROR(Text004);`
- **record_filter** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:274-275` — `WITH PurchaseHeader DO BEGIN
          ApprovalEntry.SETCURRENTKEY("Table ID","Document Type","Document No.","Sequence No.");`
- **record_filter** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:276` — `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Purchase Header");`
- **record_filter** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:277` — `ApprovalEntry.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:278` — `ApprovalEntry.SETRANGE("Document No.","No.");`
- **record_filter** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:279` — `ApprovalEntry.SETFILTER(Status,'<>%1&<>%2',ApprovalEntry.Status::Rejected,ApprovalEntry.Status::Canceled);`
- **record_write** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN → IF (ApprovalEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:290` — `ApprovalEntry.MODIFY;`
- **message** — IF (ShowMessage) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:308` — `MESSAGE(Text002,PurchaseHeader."Document Type",PurchaseHeader."No.");`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:311` — `MESSAGE(Text130)`

---

### Codeunit 439.SendPurchaseApprovalRequest

- Depth: 1
- Call path: Page 52 → Codeunit 439.SendPurchaseApprovalRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 452 | READ | 1 |
| Table 464 | READ | 6 |
| Table 38 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:204-206` — `WITH PurchaseHeader DO BEGIN
        IF Status <> Status::Open THEN
          EXIT(FALSE);`
- **error** — IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:209` — `ERROR(Text004);`
- **error** — IF (NOT PurchLinesExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:212` — `ERROR(Text015,FORMAT("Document Type"),"No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:216` — `TemplateRec.SETCURRENTKEY("Table ID","Document Type",Enabled);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:217` — `TemplateRec.SETRANGE("Table ID",DATABASE::"Purchase Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:218` — `TemplateRec.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:219` — `TemplateRec.SETRANGE(Enabled,TRUE);`
- **error** — IF (TemplateRec.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:221-224` — `REPEAT
            IF TemplateRec."Limit Type" = TemplateRec."Limit Type"::"Credit Limits" THEN BEGIN
              ERROR(STRSUBSTNO(Text025,FORMAT(TemplateRec."Limit Type"),FORMAT("Document Type"),
                  "No."));`
- **error** — IF (TemplateRec.FIND('-')) ELSE → IF (NOT FindApproverPurchase(PurchaseHeader,ApprovalSetup,TemplateRec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:227` — `ERROR(Text010);`
- **message** — CASE (MessageType) = MessageType::AutomaticPrePayment → IF (TestPurchasePrepayment(PurchaseHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:234-238` — `MESSAGE(
                  UnpostedPrepaymentExistsMsg,
                  STRSUBSTNO(Text128,"Document Type","No."),
                  "Document Type",
                  "No.")`
- **message** — CASE (MessageType) = MessageType::AutomaticPrePayment → IF (TestPurchasePrepayment(PurchaseHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:240` — `MESSAGE(Text128,"Document Type","No.");`
- **message** — CASE (MessageType) = MessageType::AutomaticPayment → IF (TestPurchasePayment(PurchaseHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:243-247` — `MESSAGE(
                  UnpostedPaymentExistsMsg,
                  STRSUBSTNO(Text128,"Document Type","No."),
                  "Document Type",
                  "No.")`
- **message** — CASE (MessageType) = MessageType::AutomaticPayment → IF (TestPurchasePayment(PurchaseHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:249` — `MESSAGE(Text128,"Document Type","No.");`
- **message** — CASE (MessageType) = MessageType::AutomaticRelease (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:251` — `MESSAGE(Text003,"Document Type","No.");`
- **message** — CASE (MessageType) = MessageType::RequiresApproval (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:253` — `MESSAGE(Text001,"Document Type","No.");`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:256` — `ERROR(STRSUBSTNO(Text129,"Document Type"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:257` — `EXIT(TRUE);`

---

### Codeunit 5700.GetPurchasesFilter

- Depth: 1
- Call path: Page 52 → Codeunit 5700.GetPurchasesFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:44` — `EXIT(GetPurchasesFilter2(USERID));`

---

### Codeunit 66.ApplyDefaultInvoiceDiscount

- Depth: 1
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT ShouldRedistributeInvoiceDiscountAmount(PurchHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:40` — `EXIT;`
- **message** — IF (PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) THEN → IF (ShowSetToZeroMessage) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:47-51` — `MESSAGE(
            STRSUBSTNO(
              InvDiscSetToZeroMsg,
              PurchHeader.FIELDCAPTION("Invoice Discount Amount"),
              FORMAT(PreviousInvoiceDiscountAmount,0,AutoFormatManagement.AutoFormatTranslate(1,PurchHeader."Currency Code"))));`

---

### Codeunit 66.ResetRecalculateInvoiceDisc

- Depth: 1
- Call path: Page 52 → Codeunit 66.ResetRecalculateInvoiceDisc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | MODIFYALL | 1 |
| Table 39 | READ | 2 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:171` — `PurchLine.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:172` — `PurchLine.SETRANGE("Document No.",PurchHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:173` — `PurchLine.MODIFYALL("Recalculate Invoice Disc.",FALSE);`

---

### Page 511.GetParameter

- Depth: 1
- Call path: Page 52 → Page 511.GetParameter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (UseExchRate OR NOT FAUsed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page511.txt:202` — `EXIT(CurrencyFactor);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page511.txt:204` — `EXIT(0);`

---

### Page 511.SetParameter

- Depth: 1
- Call path: Page 52 → Page 511.SetParameter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 658.Setfilters

- Depth: 1
- Call path: Page 52 → Page 658.Setfilters
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 492.SetPurchHeader

- Depth: 1
- Call path: Page 52 → Report 492.SetPurchHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report492.txt:161` — `NewPurchHeader.TESTFIELD("No.");`

---

### Report 6698.SetPurchHeader

- Depth: 1
- Call path: Page 52 → Report 6698.SetPurchHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 6698.ShowDocument

- Depth: 1
- Call path: Page 52 → Report 6698.ShowDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |

**Source-level effects by branch**

- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report6698.txt:127` — `COMMIT;`

---

### Table 175.InsertPurchLines

- Depth: 1
- Call path: Page 52 → Table 175.InsertPurchLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 175 | READ | 3 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table175.txt:47` — `PurchHeader.TESTFIELD("No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table175.txt:48` — `PurchHeader.TESTFIELD("Buy-from Vendor No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table175.txt:51` — `StdVendPurchCode.SETRANGE("Vendor No.",PurchHeader."Buy-from Vendor No.");`

---

### Codeunit 1400.DeterminePurchaseSeriesNo

- Depth: 2
- Call path: Page 52.SetDocNoVisible → Codeunit 1400.PurchaseDocumentNoIsVisible → Codeunit 1400.DeterminePurchaseSeriesNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:91` — `PurchasesPayablesSetup.GET;`
- **exit** — CASE (DocType) = DocType::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:94` — `EXIT(PurchasesPayablesSetup."Quote Nos.");`
- **exit** — CASE (DocType) = DocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:96` — `EXIT(PurchasesPayablesSetup."Order Nos.");`
- **exit** — CASE (DocType) = DocType::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:98` — `EXIT(PurchasesPayablesSetup."Invoice Nos.");`
- **exit** — CASE (DocType) = DocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:100` — `EXIT(PurchasesPayablesSetup."Credit Memo Nos.");`
- **exit** — CASE (DocType) = DocType::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:102` — `EXIT(PurchasesPayablesSetup."Blanket Order Nos.");`
- **exit** — CASE (DocType) = DocType::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:104` — `EXIT(PurchasesPayablesSetup."Return Order Nos.");`

---

### Codeunit 1400.ForceShowNoSeriesForDocNo

- Depth: 2
- Call path: Page 52.SetDocNoVisible → Codeunit 1400.PurchaseDocumentNoIsVisible → Codeunit 1400.ForceShowNoSeriesForDocNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 1 |
| Table 310 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:116` — `NoSeries.GET(NoSeriesCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:118` — `NoSeriesRelationship.SETRANGE(Code,NoSeriesCode);`
- **exit** — IF (NOT NoSeriesRelationship.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:120` — `EXIT(TRUE);`
- **exit** — IF (NoSeries."Manual Nos." OR (NoSeries."Default Nos." = FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:123` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:125` — `EXIT(NoSeriesMgt.GetNextNo3(NoSeriesCode,SeriesDate,FALSE,TRUE) = '');`

---

### Codeunit 228.PrintReport

- Depth: 2
- Call path: Page 52 → Codeunit 228.PrintPurchHeader → Codeunit 228.PrintReport
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 77 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:54` — `ReportSelection.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:55` — `ReportSelection.SETRANGE(Usage,ReportUsage);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:56` — `ReportSelection.FIND('-');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:57-58` — `REPEAT
        ReportSelection.TESTFIELD("Report ID");`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"S.Ret.Rcpt.",
          ReportSelection.Usage::"S.Test" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:62` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,SalesHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"S.Work Order",
          ReportSelection.Usage::"P.Test" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:65` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,PurchHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"B.Recon.Test" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:67` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,BankAccRecon);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"SM.Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:69` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,ServiceHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"P.Return" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:71` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,InvtPeriod);`

---

### Codeunit 415.Reopen

- Depth: 2
- Call path: Page 52 → Codeunit 415.PerformManualReopen → Codeunit 415.Reopen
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

### Codeunit 415.TestApprovalLimit

- Depth: 2
- Call path: Page 52 → Codeunit 415.PerformManualRelease → Codeunit 415.TestApprovalLimit
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:333` — `UserSetup.GET(USERID);`
- **exit** — IF (UserSetup."Unlimited Purchase Approval") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:335` — `EXIT(TRUE);`
- **error** — IF (AppAmountLCY > UserSetup."Purchase Amount Approval Limit") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:338` — `ERROR(Text002);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit415.txt:340` — `EXIT(TRUE);`

---

### Codeunit 439.CheckApprPurchaseDocument

- Depth: 2
- Call path: Page 52 → Codeunit 415.PerformManualRelease → Codeunit 439.CheckApprPurchaseDocument
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 464 | READ | 6 |
| Table 38 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:336` — `ApprovalTemplate.SETCURRENTKEY("Table ID","Document Type",Enabled,"Department Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:339` — `ApprovalTemplate.SETRANGE("Table ID",DATABASE::"Purchase Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:340` — `ApprovalTemplate.SETRANGE("Document Type",PurchaseHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:341` — `ApprovalTemplate.SETRANGE(Enabled,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:343` — `ApprovalTemplate.SETRANGE("Department Code",PurchaseHeader."Shortcut Dimension 1 Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:345` — `EXIT(NOT ApprovalTemplate.ISEMPTY);`

---

### Codeunit 439.FindApproverPurchase

- Depth: 2
- Call path: Page 52 → Codeunit 439.SendPurchaseApprovalRequest → Codeunit 439.FindApproverPurchase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 41

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 25 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:641` — `AddApproversTemp.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:642` — `AddApproversTemp.DELETEALL;`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → IF (PurchaseHeader."Purchaser Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:650-651` — `ERROR(STRSUBSTNO(Text022,PurchaseHeader.FIELDCAPTION("Purchaser Code"),
                  FORMAT(PurchaseHeader."Document Type"),PurchaseHeader."No."));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:656` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:657` — `UserSetup.SETRANGE("Salespers./Purch. Code",PurchaseHeader."Purchaser Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:659-660` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                      UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Purchase Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR
                      (UserSetup."Purchase Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:670` — `UserSetup.RESET;`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Purchase Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR
                      (UserSetup."Purchase Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:671` — `UserSetup.SETCURRENTKEY("User ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Purchase Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR
                      (UserSetup."Purchase Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:672` — `UserSetup.SETRANGE("User ID",ApproverId);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Purchase Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR
                      (UserSetup."Purchase Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:673-675` — `REPEAT
                      IF NOT UserSetup.FINDFIRST THEN
                        ERROR(Text006,ApproverId);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Purchase Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR
                      (UserSetup."Purchase Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:680` — `UserSetup.SETRANGE("User ID",UserSetup."Approver ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:689` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:700` — `ERROR(GetQuoteErrorText(ApprovalTemplates,PurchaseHeader));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:702` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:703` — `UserSetup.SETRANGE("Salespers./Purch. Code",PurchaseHeader."Purchaser Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:705-706` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                      UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:707` — `UserSetup.RESET;`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:708` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:710` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup."Unlimited Request Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Request Amount Approval Limit") OR
                      (UserSetup."Request Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:720-721` — `REPEAT
                      UserSetup.SETRANGE("User ID",UserSetup."Approver ID");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:723` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:735` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:745` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:746` — `UserSetup.SETRANGE("Salespers./Purch. Code",PurchaseHeader."Purchaser Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:748-749` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                      UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:756` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:768` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:770` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:785` — `UserSetup.SETRANGE("User ID",ApproverId);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:787` — `ERROR(Text005,ApproverId);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:798` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:809` — `ERROR(GetQuoteErrorText(ApprovalTemplates,PurchaseHeader));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:811` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:813` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:824` — `UserSetup.SETRANGE("User ID",ApproverId);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:826` — `ERROR(Text005,ApproverId);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:837` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:855` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:868` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:876` — `ERROR(Text027);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:880` — `EXIT(TRUE);`

---

### Codeunit 439.FinishApprovalEntryPurchase

- Depth: 2
- Call path: Page 52 → Codeunit 439.SendPurchaseApprovalRequest → Codeunit 439.FinishApprovalEntryPurchase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | MODIFY | 1 |
| Table 38 | READ | 1 |
| Table 38 | REF | 1 |
| Table 38 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT IsOpenStatusSet) THEN → IF (DocReleased) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1711` — `PurchHeader.GET(PurchHeader."Document Type",PurchHeader."No.");`
- **record_write** — IF (DocReleased) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1724` — `PurchHeader.MODIFY(TRUE);`

---

### Codeunit 439.TestPurchasePayment

- Depth: 2
- Call path: Page 52 → Codeunit 415.PerformManualRelease → Codeunit 439.TestPurchasePayment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 122 | READ | 5 |
| Table 25 | READ | 5 |
| Table 312 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1586` — `PurchaseSetup.GET;`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1588` — `PurchaseInvHeader.SETCURRENTKEY("Prepayment Order No.","Prepayment Invoice");`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1589` — `PurchaseInvHeader.SETRANGE("Prepayment Order No.",PurchaseHeader."No.");`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1590` — `PurchaseInvHeader.SETRANGE("Prepayment Invoice",TRUE);`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN → IF (PurchaseInvHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1592-1593` — `REPEAT
            VendLedgerEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1594` — `VendLedgerEntry.SETRANGE("Document Type",VendLedgerEntry."Document Type"::Invoice);`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1595` — `VendLedgerEntry.SETRANGE("Document No.",PurchaseInvHeader."No.");`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1596` — `VendLedgerEntry.SETFILTER("Remaining Amt. (LCY)",'<>%1',0);`
- **exit** — IF (EntryFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1602` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1604` — `EXIT(FALSE);`

---

### Codeunit 439.TestPurchasePrepayment

- Depth: 2
- Call path: Page 52 → Codeunit 415.PerformManualRelease → Codeunit 439.TestPurchasePrepayment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1531` — `PurchaseLines.SETRANGE("Document Type",PurchaseHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1532` — `PurchaseLines.SETRANGE("Document No.",PurchaseHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1533` — `PurchaseLines.SETFILTER("Prepmt. Line Amount",'<>%1',0);`
- **exit** — IF (PurchaseLines.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1535-1537` — `REPEAT
          IF PurchaseLines."Prepmt. Amt. Inv." <> PurchaseLines."Prepmt. Line Amount" THEN
            EXIT(TRUE);`

---

### Codeunit 439.TestSetup

- Depth: 2
- Call path: Page 52 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 439.TestSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 452 | READ | 1 |

**Source-level effects by branch**

- **error** — IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1546` — `ERROR(Text004);`

---

### Codeunit 440.SendMail

- Depth: 2
- Call path: Page 52 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.SendPurchaseCancellationsMail

- Depth: 2
- Call path: Page 52 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendPurchaseCancellationsMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 45.AutoFormatTranslate

- Depth: 2
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 45.AutoFormatTranslate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Source-level effects by branch**

- **exit** — IF (AutoFormatType = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit45.txt:26` — `EXIT('');`
- **exit** — IF (NOT GetGLSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit45.txt:29` — `EXIT('');`
- **exit** — CASE (AutoFormatType) = 1 → IF (AutoFormatExpr = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit45.txt:35` — `EXIT(STRSUBSTNO(Text012,GLSetup."Amount Decimal Places"));`
- **exit** — CASE (AutoFormatType) = 1 → IF (GetCurrency(COPYSTR(AutoFormatExpr,1,10)) AND
               (Currency."Amount Decimal Places" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit45.txt:39` — `EXIT(STRSUBSTNO(Text012,Currency."Amount Decimal Places"));`
- **exit** — CASE (AutoFormatType) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit45.txt:40` — `EXIT(STRSUBSTNO(Text012,GLSetup."Amount Decimal Places"));`
- **exit** — CASE (AutoFormatType) = 2 → IF (AutoFormatExpr = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit45.txt:45` — `EXIT(STRSUBSTNO(Text012,GLSetup."Unit-Amount Decimal Places"));`
- **exit** — CASE (AutoFormatType) = 2 → IF (GetCurrency(COPYSTR(AutoFormatExpr,1,10)) AND
               (Currency."Unit-Amount Decimal Places" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit45.txt:49` — `EXIT(STRSUBSTNO(Text012,Currency."Unit-Amount Decimal Places"));`
- **exit** — CASE (AutoFormatType) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit45.txt:50` — `EXIT(STRSUBSTNO(Text012,GLSetup."Unit-Amount Decimal Places"));`
- **exit** — CASE (AutoFormatType) = 10 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit45.txt:53` — `EXIT('<Custom,' + AutoFormatExpr + '>');`

---

### Codeunit 5700.GetPurchasesFilter2

- Depth: 2
- Call path: Page 52 → Codeunit 5700.GetPurchasesFilter → Codeunit 5700.GetPurchasesFilter2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 79 | READ | 1 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotPurchUserSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:69` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:77` — `EXIT(PurchUserRespCenter);`

---

### Codeunit 66.ApplyInvDiscBasedOnAmt

- Depth: 2
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 2 |

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:64-66` — `WITH PurchHeader DO BEGIN
        IF NOT InvoiceDiscIsAllowed("Invoice Disc. Code") THEN
          ERROR(STRSUBSTNO(AmountInvDiscErr,FIELDCAPTION("Invoice Discount Amount")));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:68` — `PurchLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:69` — `PurchLine.SETRANGE("Document Type","Document Type");`
- **error** — IF ((InvDiscBaseAmount = 0) AND (InvoiceDiscountAmount > 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:76` — `ERROR(InvDiscBaseAmountIsZeroErr);`

---

### Codeunit 66.ApplyInvDiscBasedOnPct

- Depth: 2
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnPct
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:96-97` — `WITH PurchHeader DO BEGIN
        PurchLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:98` — `PurchLine.SETRANGE("Document Type","Document Type");`
- **object_run** — IF (PurchLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:100` — `CODEUNIT.RUN(CODEUNIT::"Purch.-Calc.Discount",PurchLine);`

---

### Codeunit 66.ShouldRedistributeInvoiceDiscountAmount

- Depth: 2
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ShouldRedistributeInvoiceDiscountAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |
| Table 38 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:148` — `PurchHeader.CALCFIELDS("Recalculate Invoice Disc.");`
- **exit** — IF (NOT PurchHeader."Recalculate Invoice Disc.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:151` — `EXIT(FALSE);`
- **exit** — IF ((PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) AND
         (PurchHeader."Invoice Discount Value" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:156` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:158` — `PurchPayablesSetup.GET;`
- **exit** — IF ((NOT PurchPayablesSetup."Calc. Inv. Discount") AND
         (PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::None)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:162` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:164` — `EXIT(TRUE);`

---

### Codeunit 6620.ShowPurchDoc

- Depth: 2
- Call path: Page 52 → Report 6698.ShowDocument → Codeunit 6620.ShowPurchDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:899-902` — `WITH ToPurchHeader DO
        CASE "Document Type" OF
          "Document Type"::Order:
            PAGE.RUN(PAGE::"Purchase Order",ToPurchHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:903-904` — `"Document Type"::Invoice:
            PAGE.RUN(PAGE::"Purchase Invoice",ToPurchHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:905-906` — `"Document Type"::"Return Order":
            PAGE.RUN(PAGE::"Purchase Return Order",ToPurchHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:907-908` — `"Document Type"::"Credit Memo":
            PAGE.RUN(PAGE::"Purchase Credit Memo",ToPurchHeader);`

---

### Page 1402.SetFieldsVisibility

- Depth: 2
- Call path: Page 52.SetDocNoVisible → Codeunit 1400.PurchaseDocumentNoIsVisible → Page 1402.SetFieldsVisibility
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 178.GetSelected

- Depth: 2
- Call path: Page 52 → Table 175.InsertPurchLines → Page 178.GetSelected
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 175.ApplyStdCodesToPurchaseLines

- Depth: 2
- Call path: Page 52 → Table 175.InsertPurchLines → Table 175.ApplyStdCodesToPurchaseLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | INSERT | 1 |
| Table 173 | READ | 1 |
| Table 174 | READ | 3 |
| Table 39 | READ | 2 |
| Table 4 | READ | 1 |
| Table 39 | VALIDATE | 7 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (PurchHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table175.txt:76` — `Currency.GET(PurchHeader."Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table175.txt:78` — `StdVendPurchCode.TESTFIELD(Code);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table175.txt:79` — `StdVendPurchCode.TESTFIELD("Vendor No.",PurchHeader."Buy-from Vendor No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table175.txt:80` — `StdPurchCode.GET(StdVendPurchCode.Code);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table175.txt:81` — `StdPurchCode.TESTFIELD("Currency Code",PurchHeader."Currency Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table175.txt:82` — `StdPurchLine.SETRANGE("Standard Purchase Code",StdVendPurchCode.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table175.txt:85` — `PurchLine.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table175.txt:86` — `PurchLine.SETRANGE("Document No.",PurchHeader."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table175.txt:97` — `PurchLine.VALIDATE(Type,StdPurchLine.Type);`
- **record_validation** — IF (StdPurchLine.Type = StdPurchLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table175.txt:99` — `PurchLine.VALIDATE("No.",StdPurchLine."No.");`
- **record_validation** — IF (StdPurchLine.Type = StdPurchLine.Type::" ") ELSE → IF (NOT StdPurchLine.EmptyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table175.txt:103` — `StdPurchLine.TESTFIELD("No.");`
- **record_validation** — IF (StdPurchLine.Type = StdPurchLine.Type::" ") ELSE → IF (NOT StdPurchLine.EmptyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table175.txt:104` — `PurchLine.VALIDATE("No.",StdPurchLine."No.");`
- **record_validation** — IF (StdPurchLine.Type = StdPurchLine.Type::" ") ELSE → IF (NOT StdPurchLine.EmptyLine) THEN → IF (StdPurchLine."Variant Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table175.txt:106` — `PurchLine.VALIDATE("Variant Code",StdPurchLine."Variant Code");`
- **record_validation** — IF (StdPurchLine.Type = StdPurchLine.Type::" ") ELSE → IF (NOT StdPurchLine.EmptyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table175.txt:107` — `PurchLine.VALIDATE(Quantity,StdPurchLine.Quantity);`
- **record_validation** — IF (StdPurchLine.Type = StdPurchLine.Type::" ") ELSE → IF (NOT StdPurchLine.EmptyLine) THEN → IF (StdPurchLine."Unit of Measure Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table175.txt:109` — `PurchLine.VALIDATE("Unit of Measure Code",StdPurchLine."Unit of Measure Code");`
- **record_validation** — IF (StdPurchLine.Type = StdPurchLine.Type::" ") ELSE → IF (NOT StdPurchLine.EmptyLine) THEN → IF ((StdPurchLine.Type = StdPurchLine.Type::"G/L Account") OR
                 (StdPurchLine.Type = StdPurchLine.Type::"Charge (Item)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table175.txt:114-117` — `PurchLine.VALIDATE(
                  "Direct Unit Cost",
                  ROUND(StdPurchLine."Amount Excl. VAT" *
                    (PurchLine."VAT %" / 100 * Factor + 1),Currency."Unit-Amount Rounding Precision"));`
- **record_write** — IF (StdPurchLine.InsertLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table175.txt:127` — `PurchLine.INSERT(TRUE);`

---

### Codeunit 396.GetNextNo3

- Depth: 3
- Call path: Page 52.SetDocNoVisible → Codeunit 1400.PurchaseDocumentNoIsVisible → Codeunit 1400.ForceShowNoSeriesForDocNo → Codeunit 396.GetNextNo3
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 309 | MODIFY | 1 |
| Table 308 | READ | 1 |
| Table 309 | READ | 3 |
| Table 309 | VALIDATE | 1 |
| Table 309 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:247` — `NoSeries.GET(NoSeriesCode);`
- **exit** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:251` — `EXIT('');`
- **record_filter** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:252` — `NoSeriesLine.SETRANGE("Starting Date");`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NOT NoSeriesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:254-256` — `ERROR(
              Text004,
              NoSeriesCode,SeriesDate);`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:257-259` — `ERROR(
            Text005,
            NoSeriesCode);`
- **exit** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:266` — `EXIT('');`
- **error** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:267-269` — `ERROR(
          Text006,
          NoSeries.Code,NoSeriesLine."Last Date Used");`
- **exit** — IF (NoSeriesLine."Last No. Used" = '') THEN → IF (NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:274` — `EXIT('');`
- **record_validation** — IF (NoSeriesLine."Last No. Used" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:275` — `NoSeriesLine.TESTFIELD("Starting No.");`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:286` — `EXIT('');`
- **error** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:287-289` — `ERROR(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:298` — `EXIT('');`
- **message** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:300-302` — `MESSAGE(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:304` — `NoSeriesLine.VALIDATE(Open);`
- **record_write** — IF (ModifySeries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:307` — `NoSeriesLine.MODIFY`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:310` — `EXIT(NoSeriesLine."Last No. Used");`

---

### Codeunit 400.AddCC

- Depth: 3
- Call path: Page 52 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendPurchaseCancellationsMail → Codeunit 400.AddCC
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Result <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:95` — `ERROR(Text003,Result);`

---

### Codeunit 400.AppendBody

- Depth: 3
- Call path: Page 52 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendPurchaseCancellationsMail → Codeunit 400.AppendBody
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Result <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:114` — `ERROR(Text003,Result);`

---

### Codeunit 400.CreateMessage

- Depth: 3
- Call path: Page 52 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendPurchaseCancellationsMail → Codeunit 400.CreateMessage
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 409 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:35` — `SMTPMailSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:36` — `SMTPMailSetup.TESTFIELD("SMTP Server");`

---

### Codeunit 400.Send

- Depth: 3
- Call path: Page 52 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendMail → Codeunit 400.Send
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT TrySend) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:75` — `ERROR(Text003,SendResult+' : '+RecipientList);`

---

### Codeunit 439.ApproveApprovalRequest

- Depth: 3
- Call path: Page 52 → Codeunit 439.SendPurchaseApprovalRequest → Codeunit 439.FinishApprovalEntryPurchase → Codeunit 439.ApproveApprovalRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 454 | MODIFY | 2 |
| Table 36 | READ | 3 |
| Table 38 | READ | 2 |
| Table 452 | READ | 1 |
| Table 454 | READ | 6 |
| Table 36 | REF | 3 |
| Table 454 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") THEN → IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) THEN → IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:952` — `EXIT(FALSE);`
- **record_write** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:956` — `ApprovalEntry.MODIFY;`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:957` — `NextApprovalEntry.SETCURRENTKEY("Table ID","Document Type","Document No.");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:958` — `NextApprovalEntry.SETRANGE("Table ID",ApprovalEntry."Table ID");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:959` — `NextApprovalEntry.SETRANGE("Document Type",ApprovalEntry."Document Type");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:960` — `NextApprovalEntry.SETRANGE("Document No.",ApprovalEntry."Document No.");`
- **record_filter** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:961` — `NextApprovalEntry.SETFILTER(Status,'%1|%2',NextApprovalEntry.Status::Created,NextApprovalEntry.Status::Open);`
- **exit** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (NextApprovalEntry.FINDFIRST) THEN → IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:964` — `EXIT(FALSE);`
- **record_write** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (NextApprovalEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:970` — `NextApprovalEntry.MODIFY;`
- **exit** — IF (ApprovalEntry."Table ID" <> 0) THEN → IF (NextApprovalEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:980` — `EXIT(FALSE);`
- **exit** — IF (ApprovalEntry."Table ID" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:988` — `EXIT(TRUE);`

---

### Codeunit 439.CalcPurchaseDocAmount

- Depth: 3
- Call path: Page 52 → Codeunit 415.PerformManualRelease → Codeunit 415.TestApprovalLimit → Codeunit 439.CalcPurchaseDocAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 439.CheckAddApprovers

- Depth: 3
- Call path: Page 52 → Codeunit 439.SendPurchaseApprovalRequest → Codeunit 439.FindApproverPurchase → Codeunit 439.CheckAddApprovers
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 464 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1317` — `AppTemplate.CALCFIELDS("Additional Approvers");`

---

### Codeunit 439.GetQuoteErrorText

- Depth: 3
- Call path: Page 52 → Codeunit 439.SendPurchaseApprovalRequest → Codeunit 439.FindApproverPurchase → Codeunit 439.GetQuoteErrorText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 439.MakePurchHeaderApprovalEntry

- Depth: 3
- Call path: Page 52 → Codeunit 439.SendPurchaseApprovalRequest → Codeunit 439.FindApproverPurchase → Codeunit 439.MakePurchHeaderApprovalEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | REF | 1 |

---

### Codeunit 439.PurchaseLines

- Depth: 3
- Call path: Page 52 → Codeunit 415.PerformManualRelease → Codeunit 439.TestPurchasePrepayment → Codeunit 439.PurchaseLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:625-627` — `REPEAT
            IF (Quantity <> 0) AND ("Line Amount" <> 0) THEN
              EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:630` — `EXIT(FALSE);`

---

### Codeunit 440.FillPurchaseTemplate

- Depth: 3
- Call path: Page 52 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendPurchaseCancellationsMail → Codeunit 440.FillPurchaseTemplate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.GetEmailAddress

- Depth: 3
- Call path: Page 52 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendPurchaseCancellationsMail → Codeunit 440.GetEmailAddress
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:563` — `UserSetup.GET(AppEntry."Sender ID");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:564` — `UserSetup.TESTFIELD("E-Mail");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:566` — `UserSetup.GET(AppEntry."Approver ID");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:567` — `UserSetup.TESTFIELD("E-Mail");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:569` — `UserSetup.GET(USERID);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:570` — `UserSetup.TESTFIELD("E-Mail");`

---

### Codeunit 440.SendPurchaseApprovalsMail

- Depth: 3
- Call path: Page 52 → Codeunit 439.SendPurchaseApprovalRequest → Codeunit 439.FinishApprovalEntryPurchase → Codeunit 440.SendPurchaseApprovalsMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.SetTemplate

- Depth: 3
- Call path: Page 52 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendPurchaseCancellationsMail → Codeunit 440.SetTemplate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 452 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:742` — `AppSetup.GET;`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:743` — `AppSetup.CALCFIELDS("Approval Template");`
- **error** — IF (NOT AppSetup."Approval Template".HASVALUE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:745` — `ERROR(Text040);`

---

### Codeunit 45.GetCurrency

- Depth: 3
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 45.AutoFormatTranslate → Codeunit 45.GetCurrency
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = Currency.Code) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit45.txt:73` — `EXIT(TRUE);`
- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit45.txt:77` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit45.txt:79` — `EXIT(Currency.GET(CurrencyCode));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit45.txt:79` — `EXIT(Currency.GET(CurrencyCode));`

---

### Codeunit 45.GetGLSetup

- Depth: 3
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 45.AutoFormatTranslate → Codeunit 45.GetGLSetup
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit45.txt:66` — `GLSetupRead := GLSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit45.txt:67` — `EXIT(GLSetupRead);`

---

### Codeunit 5772.Reopen

- Depth: 3
- Call path: Page 52 → Codeunit 415.PerformManualReopen → Codeunit 415.Reopen → Codeunit 5772.Reopen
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

### Codeunit 66.InvoiceDiscIsAllowed

- Depth: 3
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Codeunit 66.InvoiceDiscIsAllowed
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:188` — `PurchasesPayablesSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:189` — `EXIT(NOT (PurchasesPayablesSetup."Calc. Inv. Discount" AND VendorInvDiscRecExists(InvDiscCode)));`

---

### Table 174.EmptyLine

- Depth: 3
- Call path: Page 52 → Table 175.InsertPurchLines → Table 175.ApplyStdCodesToPurchaseLines → Table 174.EmptyLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table174.txt:187` — `EXIT(("No." = '') AND (Quantity = 0))`

---

### Table 174.InsertLine

- Depth: 3
- Call path: Page 52 → Table 175.InsertPurchLines → Table 175.ApplyStdCodesToPurchaseLines → Table 174.InsertLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table174.txt:192` — `EXIT((Type = Type::" ") OR (NOT EmptyLine));`

---

### Table 175.CombineDimensions

- Depth: 3
- Call path: Page 52 → Table 175.InsertPurchLines → Table 175.ApplyStdCodesToPurchaseLines → Table 175.CombineDimensions
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 175.GetNextLineNo

- Depth: 3
- Call path: Page 52 → Table 175.InsertPurchLines → Table 175.ApplyStdCodesToPurchaseLines → Table 175.GetNextLineNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table175.txt:156` — `PurchLine.SETRANGE("Document Type",PurchLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table175.txt:157` — `PurchLine.SETRANGE("Document No.",PurchLine."Document No.");`
- **exit** — IF (PurchLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table175.txt:159` — `EXIT(PurchLine."Line No." + 10000);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table175.txt:161` — `EXIT(10000);`

---

### Table 175.InsertExtendedText

- Depth: 3
- Call path: Page 52 → Table 175.InsertPurchLines → Table 175.ApplyStdCodesToPurchaseLines → Table 175.InsertExtendedText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 39.CalcVATAmountLines

- Depth: 3
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.CalcVATAmountLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 290 | DELETEALL | 1 |
| Table 290 | INSERT | 1 |
| Table 290 | MODIFY | 4 |
| Table 290 | READ | 2 |
| Table 4 | READ | 1 |
| Table 290 | WRITE | 6 |

**Source-level effects by branch**

- **record_lookup** — IF (PurchHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3916` — `Currency.GET(PurchHeader."Currency Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3918` — `VATAmountLine.DELETEALL;`
- **record_write** — IF (NOT VATAmountLine.GET(
                   "VAT Identifier","VAT Calculation Type","Tax Group Code","Use Tax","Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3943` — `VATAmountLine.INSERT;`
- **record_write** — CASE (QtyType) = QtyType::General (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3958` — `VATAmountLine.MODIFY;`
- **record_write** — CASE (QtyType) = QtyType::Invoicing (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4004` — `VATAmountLine.MODIFY;`
- **record_write** — CASE (QtyType) = QtyType::Shipping (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4028` — `VATAmountLine.MODIFY;`
- **record_write** — IF (RoundingLineInserted AND (TotalVATAmount <> 0)) THEN → IF (VATAmountLine.GET(PurchLine."VAT Identifier",PurchLine."VAT Calculation Type",
             PurchLine."Tax Group Code",PurchLine."Use Tax",PurchLine."Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4164` — `VATAmountLine.MODIFY;`

---

### Table 39.UpdateVATOnLines

- Depth: 3
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 290 | READ | 1 |
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (QtyType = QtyType::Shipping) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3761` — `EXIT;`
- **record_lookup** — IF (PurchHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3765` — `Currency.GET(PurchHeader."Currency Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3767` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3774-3776` — `REPEAT
            IF NOT ZeroAmountLine(QtyType) THEN BEGIN
              VATAmountLine.GET("VAT Identifier","VAT Calculation Type","Tax Group Code","Use Tax","Line Amount" >= 0);`
- **record_write** — IF (VATAmountLine.Modified) THEN → IF (NOT TempVATAmountLineRemainder.GET(
                     "VAT Identifier","VAT Calculation Type","Tax Group Code","Use Tax","Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3783` — `TempVATAmountLineRemainder.INSERT;`
- **record_write** — IF (VATAmountLine.Modified) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3897` — `TempVATAmountLineRemainder.MODIFY;`

---

### Table 4.InitRoundingPrecision

- Depth: 3
- Call path: Page 52 → Table 175.InsertPurchLines → Table 175.ApplyStdCodesToPurchaseLines → Table 4.InitRoundingPrecision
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

### Codeunit 378.InsertPurchExtText

- Depth: 4
- Call path: Page 52 → Table 175.InsertPurchLines → Table 175.ApplyStdCodesToPurchaseLines → Table 175.InsertExtendedText → Codeunit 378.InsertPurchExtText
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

- Depth: 4
- Call path: Page 52 → Table 175.InsertPurchLines → Table 175.ApplyStdCodesToPurchaseLines → Table 175.InsertExtendedText → Codeunit 378.PurchCheckIfAnyExtText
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

### Codeunit 396.IncrementNoText

- Depth: 4
- Call path: Page 52.SetDocNoVisible → Codeunit 1400.PurchaseDocumentNoIsVisible → Codeunit 1400.ForceShowNoSeriesForDocNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.SetNoSeriesLineFilter

- Depth: 4
- Call path: Page 52.SetDocNoVisible → Codeunit 1400.PurchaseDocumentNoIsVisible → Codeunit 1400.ForceShowNoSeriesForDocNo → Codeunit 396.GetNextNo3 → Codeunit 396.SetNoSeriesLineFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 309 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:343` — `NoSeriesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:344` — `NoSeriesLine.SETCURRENTKEY("Series Code","Starting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:345` — `NoSeriesLine.SETRANGE("Series Code",NoSeriesCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:346` — `NoSeriesLine.SETRANGE("Starting Date",0D,StartDate);`
- **record_filter** — IF (NoSeriesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:348` — `NoSeriesLine.SETRANGE("Starting Date",NoSeriesLine."Starting Date");`
- **record_filter** — IF (NoSeriesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:349` — `NoSeriesLine.SETRANGE(Open,TRUE);`

---

### Codeunit 397.FormatTextForHtml

- Depth: 4
- Call path: Page 52 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendPurchaseCancellationsMail → Codeunit 400.CreateMessage → Codeunit 397.FormatTextForHtml
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Text <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit397.txt:281` — `EXIT(String.Replace(FORMAT(Char13) + FORMAT(Char10),'<br />'));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit397.txt:284` — `EXIT('');`

---

### Codeunit 398.CalculateTax

- Depth: 4
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.CalcVATAmountLines → Codeunit 398.CalculateTax
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 319 | READ | 4 |
| Table 322 | READ | 9 |

**Source-level effects by branch**

- **exit** — IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR
         ((Amount = 0) AND (Quantity = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:46` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:55` — `TaxAreaLine.SETCURRENTKEY("Tax Area","Calculation Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:56` — `TaxAreaLine.SETRANGE("Tax Area",TaxAreaCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:66` — `TaxDetail.RESET;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:67` — `TaxDetail.SETRANGE("Tax Jurisdiction Code",TaxAreaLine."Tax Jurisdiction Code");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:69` — `TaxDetail.SETFILTER("Tax Group Code",'%1',TaxGroupCode)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:71` — `TaxDetail.SETFILTER("Tax Group Code",'%1|%2','',TaxGroupCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:73` — `TaxDetail.SETFILTER("Effective Date",'<=%1',WORKDATE)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:75` — `TaxDetail.SETFILTER("Effective Date",'<=%1',Date);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:76` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Sales Tax");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:94` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Excise Tax");`
- **error** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxOnTaxCalculated AND CalculationOrderViolation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:111-114` — `ERROR(
            Text000,
            TaxAreaLine.FIELDCAPTION("Calculation Order"),TaxArea.TABLECAPTION,TaxAreaLine."Tax Area",
            TaxDetail.FIELDCAPTION("Calculate Tax on Tax"),CalculationOrderViolation);`

---

### Codeunit 398.ReverseCalculateTax

- Depth: 4
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.CalcVATAmountLines → Codeunit 398.ReverseCalculateTax
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 319 | READ | 4 |
| Table 322 | READ | 9 |

**Source-level effects by branch**

- **exit** — IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR
         ((Amount = 0) AND (Quantity = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:140` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:149` — `TaxAreaLine.SETCURRENTKEY("Tax Area","Calculation Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:150` — `TaxAreaLine.SETRANGE("Tax Area",TaxAreaCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:164` — `TaxDetail.RESET;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:165` — `TaxDetail.SETRANGE("Tax Jurisdiction Code",TaxAreaLine."Tax Jurisdiction Code");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:167` — `TaxDetail.SETFILTER("Tax Group Code",'%1',TaxGroupCode)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:169` — `TaxDetail.SETFILTER("Tax Group Code",'%1|%2','',TaxGroupCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:171` — `TaxDetail.SETFILTER("Effective Date",'<=%1',WORKDATE)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:173` — `TaxDetail.SETFILTER("Effective Date",'<=%1',Date);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:174` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Sales Tax");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:266` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Excise Tax");`
- **error** — IF (TaxOnTaxCalculated AND CalculationOrderViolation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:286-289` — `ERROR(
            Text000,
            TaxAreaLine.FIELDCAPTION("Calculation Order"),TaxArea.TABLECAPTION,TaxAreaLine."Tax Area",
            TaxDetail.FIELDCAPTION("Calculate Tax on Tax"),CalculationOrderViolation);`

---

### Codeunit 400.CheckValidEmailAddresses

- Depth: 4
- Call path: Page 52 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendPurchaseCancellationsMail → Codeunit 400.AddCC → Codeunit 400.CheckValidEmailAddresses
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 400.TrySend

- Depth: 4
- Call path: Page 52 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendMail → Codeunit 400.Send → Codeunit 400.TrySend
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit400.txt:69` — `EXIT(SendResult = '');`

---

### Codeunit 408.GetCombinedDimensionSetID

- Depth: 4
- Call path: Page 52 → Table 175.InsertPurchLines → Table 175.ApplyStdCodesToPurchaseLines → Table 175.CombineDimensions → Codeunit 408.GetCombinedDimensionSetID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:175` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:176-178` — `FOR i := 1 TO 10 DO
        IF DimensionSetIDArr[i] <> 0 THEN BEGIN
          DimSetEntry.SETRANGE("Dimension Set ID",DimensionSetIDArr[i]);`
- **record_write** — IF (DimSetEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:180-182` — `REPEAT
              IF TempDimSetEntry.GET(0,DimSetEntry."Dimension Code") THEN
                TempDimSetEntry.DELETE;`
- **record_lookup** — IF (DimSetEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:180-182` — `REPEAT
              IF TempDimSetEntry.GET(0,DimSetEntry."Dimension Code") THEN
                TempDimSetEntry.DELETE;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:185` — `TempDimSetEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:192` — `EXIT(GetDimensionSetID(TempDimSetEntry));`

---

### Codeunit 439.InsertAddApprovers

- Depth: 4
- Call path: Page 52 → Codeunit 439.SendPurchaseApprovalRequest → Codeunit 439.FindApproverPurchase → Codeunit 439.CheckAddApprovers → Codeunit 439.InsertAddApprovers
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 465 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1294` — `AddApprovers.SETCURRENTKEY("Sequence No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1295` — `AddApprovers.SETRANGE("Approval Code",AppTemplate."Approval Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1296` — `AddApprovers.SETRANGE("Approval Type",AppTemplate."Approval Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1297` — `AddApprovers.SETRANGE("Document Type",AppTemplate."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1298` — `AddApprovers.SETRANGE("Limit Type",AppTemplate."Limit Type");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1302` — `AddApproversTemp.INSERT;`

---

### Codeunit 439.MakeApprovalEntry

- Depth: 4
- Call path: Page 52 → Codeunit 439.SendPurchaseApprovalRequest → Codeunit 439.FindApproverPurchase → Codeunit 439.MakePurchHeaderApprovalEntry → Codeunit 439.MakeApprovalEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.GetApprovalEntriesWebUri

- Depth: 4
- Call path: Page 52 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendPurchaseCancellationsMail → Codeunit 440.FillPurchaseTemplate → Codeunit 440.GetApprovalEntriesWebUri
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:853` — `EXIT(GETURL(CLIENTTYPE::Web,COMPANYNAME,OBJECTTYPE::Page,PAGE::"Approval Entries"));`

---

### Codeunit 440.GetApprovalEntriesWinUri

- Depth: 4
- Call path: Page 52 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendPurchaseCancellationsMail → Codeunit 440.FillPurchaseTemplate → Codeunit 440.GetApprovalEntriesWinUri
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit440.txt:846` — `EXIT(GETURL(CLIENTTYPE::Windows,COMPANYNAME,OBJECTTYPE::Page,PAGE::"Approval Entries"));`

---

### Codeunit 440.SendSalesApprovalsMail

- Depth: 4
- Call path: Page 52 → Codeunit 439.SendPurchaseApprovalRequest → Codeunit 439.FinishApprovalEntryPurchase → Codeunit 439.ApproveApprovalRequest → Codeunit 440.SendSalesApprovalsMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 66.VendorInvDiscRecExists

- Depth: 4
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Codeunit 66.InvoiceDiscIsAllowed → Codeunit 66.VendorInvDiscRecExists
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 24 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:180` — `VendorInvoiceDisc.SETRANGE(Code,InvDiscCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit66.txt:181` — `EXIT(NOT VendorInvoiceDisc.ISEMPTY);`

---

### Codeunit 90.GetPurchLines

- Depth: 4
- Call path: Page 52 → Codeunit 415.PerformManualRelease → Codeunit 415.TestApprovalLimit → Codeunit 439.CalcPurchaseDocAmount → Codeunit 90.GetPurchLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.SumPurchLinesTemp

- Depth: 4
- Call path: Page 52 → Codeunit 415.PerformManualRelease → Codeunit 415.TestApprovalLimit → Codeunit 439.CalcPurchaseDocAmount → Codeunit 90.SumPurchLinesTemp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 36.CheckCustomerCreated

- Depth: 4
- Call path: Page 52 → Codeunit 439.SendPurchaseApprovalRequest → Codeunit 439.FinishApprovalEntryPurchase → Codeunit 439.ApproveApprovalRequest → Table 36.CheckCustomerCreated
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5050 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:3267` — `EXIT(TRUE);`
- **exit** — IF (Prompt) THEN → IF (NOT CONFIRM(Text035,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:3271` — `EXIT(FALSE);`
- **record_lookup** — IF ("Sell-to Customer No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:3276` — `Cont.GET("Sell-to Contact No.");`
- **commit** — IF ("Sell-to Customer No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:3278` — `COMMIT;`
- **record_lookup** — IF ("Bill-to Customer No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:3285` — `Cont.GET("Bill-to Contact No.");`
- **commit** — IF ("Bill-to Customer No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table36.txt:3287` — `COMMIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table36.txt:3291` — `EXIT(("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> ''));`

---

### Table 39.CalcInvDiscToInvoice

- Depth: 4
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines → Table 39.CalcInvDiscToInvoice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 39.GetAbsMin

- Depth: 4
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.CalcVATAmountLines → Table 39.GetAbsMin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ABS(QtyHandled) < ABS(QtyToHandle)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4433` — `EXIT(QtyHandled);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4435` — `EXIT(QtyToHandle);`

---

### Table 39.GetLineAmountToHandle

- Depth: 4
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.CalcVATAmountLines → Table 39.GetLineAmountToHandle
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ("Line Discount %" = 100) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4525` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4530` — `EXIT(LineAmount - LineDiscAmount);`

---

### Table 39.GetVPGInvRoundAcc

- Depth: 4
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.CalcVATAmountLines → Table 39.GetVPGInvRoundAcc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 23 | READ | 1 |
| Table 93 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (PurchSetup."Invoice Rounding") THEN → IF (Vendor.GET(PurchHeader."Pay-to Vendor No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4779` — `VendorPostingGroup.GET(Vendor."Vendor Posting Group");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4781` — `EXIT(VendorPostingGroup."Invoice Rounding Account");`

---

### Table 39.InitOutstanding

- Depth: 4
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines → Table 39.InitOutstanding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 39.SetUpdateFromVAT

- Depth: 4
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines → Table 39.SetUpdateFromVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 39.UpdateItemChargeAssgnt

- Depth: 4
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines → Table 39.UpdateItemChargeAssgnt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5805 | MODIFY | 1 |
| Table 5805 | READ | 12 |
| Table 5805 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3540` — `ERROR(Text032,FIELDCAPTION("Quantity Invoiced"),FIELDCAPTION("Qty. Assigned"),FIELDCAPTION("Qty. to Assign"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3542` — `ItemChargeAssgntPurch.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3543` — `ItemChargeAssgntPurch.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3544` — `ItemChargeAssgntPurch.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3545` — `ItemChargeAssgntPurch.SETRANGE("Document Line No.","Line No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3546` — `ItemChargeAssgntPurch.CALCSUMS("Qty. to Assign");`
- **record_filter** — IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3549` — `ItemChargeAssgntPurch.SETFILTER("Qty. Assigned",'<>0');`
- **error** — IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) THEN → IF (ItemChargeAssgntPurch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3551-3552` — `ERROR(Text022,
            FIELDCAPTION("Unit Cost"));`
- **record_filter** — IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3553` — `ItemChargeAssgntPurch.SETRANGE("Qty. Assigned");`
- **record_filter** — IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3557` — `ItemChargeAssgntPurch.SETFILTER("Qty. Assigned",'<>0');`
- **error** — IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) THEN → IF (ItemChargeAssgntPurch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3559-3560` — `ERROR(Text022,
            FIELDCAPTION(Quantity));`
- **record_filter** — IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3561` — `ItemChargeAssgntPurch.SETRANGE("Qty. Assigned");`
- **record_write** — IF (ItemChargeAssgntPurch.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3586` — `ItemChargeAssgntPurch.MODIFY;`

---

### Table 39.UpdateUnitCost

- Depth: 4
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_validation** — IF (PurchHeader."Currency Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:2991` — `PurchHeader.TESTFIELD("Currency Factor");`
- **record_validation** — IF (PurchHeader."Currency Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3011` — `Currency.TESTFIELD("Unit-Amount Rounding Precision");`
- **record_validation** — IF (JobTaskIsSet AND NOT UpdateFromVAT AND NOT "Prepayment Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3018` — `JobJnlLine.VALIDATE("Unit Cost (LCY)","Unit Cost (LCY)");`

---

### Table 39.ZeroAmountLine

- Depth: 4
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.CalcVATAmountLines → Table 39.ZeroAmountLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — IF (Type = Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4732` — `EXIT(TRUE);`
- **exit** — IF (Quantity = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4734` — `EXIT(TRUE);`
- **exit** — IF ("Direct Unit Cost" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4736` — `EXIT(TRUE);`
- **exit** — IF (QtyType = QtyType::Invoicing) THEN → IF ("Qty. to Invoice" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4739` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4740` — `EXIT(FALSE);`

---

### Table 4.VATRoundingDirection

- Depth: 4
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.CalcVATAmountLines → Table 4.VATRoundingDirection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Nearest (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:353` — `EXIT('=');`
- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Up (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:355` — `EXIT('>');`
- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Down (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:357` — `EXIT('<');`

---

### Codeunit 378.DeletePurchLines

- Depth: 5
- Call path: Page 52 → Table 175.InsertPurchLines → Table 175.ApplyStdCodesToPurchaseLines → Table 175.InsertExtendedText → Codeunit 378.PurchCheckIfAnyExtText → Codeunit 378.DeletePurchLines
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

- Depth: 5
- Call path: Page 52 → Table 175.InsertPurchLines → Table 175.ApplyStdCodesToPurchaseLines → Table 175.InsertExtendedText → Codeunit 378.PurchCheckIfAnyExtText → Codeunit 378.ReadLines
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

### Codeunit 396.GetIntegerPos

- Depth: 5
- Call path: Page 52.SetDocNoVisible → Codeunit 1400.PurchaseDocumentNoIsVisible → Codeunit 1400.ForceShowNoSeriesForDocNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText → Codeunit 396.GetIntegerPos
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.ReplaceNoText

- Depth: 5
- Call path: Page 52.SetDocNoVisible → Codeunit 1400.PurchaseDocumentNoIsVisible → Codeunit 1400.ForceShowNoSeriesForDocNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText → Codeunit 396.ReplaceNoText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (STRLEN(StartNo) + STRLEN(ZeroNo) + STRLEN(NewNo) + STRLEN(EndNo) > 20) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:445-447` — `ERROR(
          Text010,
          No);`

---

### Codeunit 408.GetDimensionSetID

- Depth: 5
- Call path: Page 52 → Table 175.InsertPurchLines → Table 175.ApplyStdCodesToPurchaseLines → Table 175.CombineDimensions → Codeunit 408.GetCombinedDimensionSetID → Codeunit 408.GetDimensionSetID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:63` — `EXIT(DimSetEntry.GetDimensionSetID(DimSetEntry2));`

---

### Codeunit 408.GetGLSetup

- Depth: 5
- Call path: Page 52 → Table 175.InsertPurchLines → Table 175.ApplyStdCodesToPurchaseLines → Table 175.CombineDimensions → Codeunit 408.GetCombinedDimensionSetID → Codeunit 408.GetGLSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotGLSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:245` — `GLSetup.GET;`

---

### Codeunit 440.FillSalesTemplate

- Depth: 5
- Call path: Page 52 → Codeunit 439.SendPurchaseApprovalRequest → Codeunit 439.FinishApprovalEntryPurchase → Codeunit 439.ApproveApprovalRequest → Codeunit 440.SendSalesApprovalsMail → Codeunit 440.FillSalesTemplate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.CreatePrepmtLines

- Depth: 5
- Call path: Page 52 → Codeunit 415.PerformManualRelease → Codeunit 415.TestApprovalLimit → Codeunit 439.CalcPurchaseDocAmount → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | INSERT | 2 |
| Table 39 | MODIFY | 1 |
| Table 15 | READ | 1 |
| Table 252 | READ | 1 |
| Table 39 | READ | 4 |
| Table 123 | REF | 1 |
| Table 39 | VALIDATE | 7 |
| Table 39 | WRITE | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5257` — `EXIT;`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5306` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5307` — `GenPostingSetup.TESTFIELD("Purch. Prepayments Account");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5309` — `GLAcc.GET(GenPostingSetup."Purch. Prepayments Account");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5312` — `TempPrepmtPurchLine.SETRANGE("No.",GLAcc."No.");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5313` — `TempPrepmtPurchLine.SETRANGE("Job No.","Job No.");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5314` — `TempPrepmtPurchLine.SETRANGE("Dimension Set ID","Dimension Set ID");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5315` — `TempLineFound := TempPrepmtPurchLine.FINDFIRST;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5322-5323` — `TempPrepmtPurchLine.VALIDATE(
                  "Direct Unit Cost",TempPrepmtPurchLine."Direct Unit Cost" + "Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5324` — `TempPrepmtPurchLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5328` — `TempPrepmtPurchLine.MODIFY;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE → IF (CompleteFunctionality) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5336` — `TempPrepmtPurchLine.VALIDATE(Type,TempPrepmtPurchLine.Type::"G/L Account")`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5339` — `TempPrepmtPurchLine.VALIDATE("No.",GenPostingSetup."Purch. Prepayments Account");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5340` — `TempPrepmtPurchLine.VALIDATE(Quantity,-1);`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5344` — `TempPrepmtPurchLine.VALIDATE("Direct Unit Cost","Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5345` — `TempPrepmtPurchLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5357` — `TempPrepmtPurchLine.INSERT;`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5370` — `TempPrepmtPurchLine.INSERT;`

---

### Codeunit 90.MergePurchLines

- Depth: 5
- Call path: Page 52 → Codeunit 415.PerformManualRelease → Codeunit 415.TestApprovalLimit → Codeunit 439.CalcPurchaseDocAmount → Codeunit 90.GetPurchLines → Codeunit 90.MergePurchLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | INSERT | 2 |
| Table 39 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5694` — `MergedPurchLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5703` — `MergedPurchLine.INSERT;`

---

### Codeunit 90.SumPurchLines2

- Depth: 5
- Call path: Page 52 → Codeunit 415.PerformManualRelease → Codeunit 415.TestApprovalLimit → Codeunit 439.CalcPurchaseDocAmount → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | INSERT | 1 |
| Table 312 | READ | 1 |
| Table 39 | READ | 4 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3803` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3807` — `PurchSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3809` — `OldPurchLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3810` — `OldPurchLine.SETRANGE("Document No.","No.");`
- **record_write** — IF (InsertPurchLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3843` — `NewPurchLine.INSERT;`

---

### Codeunit 9520.CheckValidEmailAddresses

- Depth: 5
- Call path: Page 52 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendPurchaseCancellationsMail → Codeunit 400.AddCC → Codeunit 400.CheckValidEmailAddresses → Codeunit 9520.CheckValidEmailAddresses
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (Recipients = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9520.txt:112` — `ERROR(InvalidEmailAddressErr,Recipients);`

---

### Table 330.ExchangeAmtFCYToLCY

- Depth: 5
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 330.ExchangeAmtFCYToLCY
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

### Table 39.CalcTotalAmtToAssign

- Depth: 5
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines → Table 39.UpdateItemChargeAssgnt → Table 39.CalcTotalAmtToAssign
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 39.CreateTempJobJnlLine

- Depth: 5
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.CreateTempJobJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4543` — `JobJnlLine.VALIDATE("Job No.","Job No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4544` — `JobJnlLine.VALIDATE("Job Task No.","Job Task No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4545` — `JobJnlLine.VALIDATE("Posting Date",PurchHeader."Posting Date");`
- **record_validation** — IF (Type = Type::"G/L Account") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4548` — `JobJnlLine.VALIDATE(Type,JobJnlLine.Type::"G/L Account")`
- **record_validation** — IF (Type = Type::"G/L Account") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4550` — `JobJnlLine.VALIDATE(Type,JobJnlLine.Type::Item);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4551` — `JobJnlLine.VALIDATE("No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4552` — `JobJnlLine.VALIDATE(Quantity,Quantity);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4553` — `JobJnlLine.VALIDATE("Variant Code","Variant Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4554` — `JobJnlLine.VALIDATE("Unit of Measure Code","Unit of Measure Code");`
- **record_validation** — IF (NOT GetPrices) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4572` — `JobJnlLine.VALIDATE("Unit Price");`
- **record_validation** — IF (NOT GetPrices) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4574` — `JobJnlLine.VALIDATE("Unit Cost (LCY)","Unit Cost (LCY)");`

---

### Table 39.GetDate

- Depth: 5
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.GetDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (PurchHeader."Posting Date" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3357` — `EXIT(PurchHeader."Posting Date");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3358` — `EXIT(WORKDATE);`

---

### Table 39.GetGLSetup

- Depth: 5
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.GetGLSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4322` — `GLSetup.GET;`

---

### Table 39.GetItem

- Depth: 5
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> "No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:2939` — `Item.GET("No.");`

---

### Table 39.GetOverheadRateFCY

- Depth: 5
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.GetOverheadRateFCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4305-4307` — `EXIT(
        CurrExchRate.ExchangeAmtLCYToFCY(
          GetDate,"Currency Code","Overhead Rate" * QtyPerUOM,PurchHeader."Currency Factor"));`

---

### Table 39.GetPurchHeader

- Depth: 5
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.CalcVATAmountLines → Table 39.GetLineAmountToHandle → Table 39.GetPurchHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (("Document Type" <> PurchHeader."Document Type") OR ("Document No." <> PurchHeader."No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:2924` — `PurchHeader.GET("Document Type","Document No.");`
- **record_validation** — IF (("Document Type" <> PurchHeader."Document Type") OR ("Document No." <> PurchHeader."No.")) THEN → IF (PurchHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:2928` — `PurchHeader.TESTFIELD("Currency Factor");`
- **record_lookup** — IF (("Document Type" <> PurchHeader."Document Type") OR ("Document No." <> PurchHeader."No.")) THEN → IF (PurchHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:2929` — `Currency.GET(PurchHeader."Currency Code");`
- **record_validation** — IF (("Document Type" <> PurchHeader."Document Type") OR ("Document No." <> PurchHeader."No.")) THEN → IF (PurchHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:2930` — `Currency.TESTFIELD("Amount Rounding Precision");`

---

### Table 39.GetPurchSetup

- Depth: 5
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.CalcVATAmountLines → Table 39.GetVPGInvRoundAcc → Table 39.GetPurchSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT PurchSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4329` — `PurchSetup.GET;`

---

### Table 39.GetSKU

- Depth: 5
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.GetSKU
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
  - Evidence: `Table39.txt:3465` — `EXIT(TRUE);`
- **exit** — IF (SKU.GET("Location Code","No.","Variant Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3467` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3469` — `EXIT(FALSE);`

---

### Table 39.InitOutstandingAmount

- Depth: 5
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines → Table 39.InitOutstanding → Table 39.InitOutstandingAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 39.JobTaskIsSet

- Depth: 5
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.JobTaskIsSet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4535` — `EXIT(("Job No." <> '') AND ("Job Task No." <> '') AND (Type IN [Type::"G/L Account",Type::Item]));`

---

### Table 39.UpdateJobPrices

- Depth: 5
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.UpdateJobPrices
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 121 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ("Receipt No." = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4592` — `PurchRcptLine.GET("Receipt No.","Receipt Line No.");`

---

### Table 39.UpdateSalesCost

- Depth: 5
- Call path: Page 52 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.UpdateSalesCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | MODIFY | 1 |
| Table 37 | READ | 2 |
| Table 37 | VALIDATE | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — CASE (TRUE) = "Sales Order Line No." <> 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3257-3260` — `SalesOrderLine.GET(
            SalesOrderLine."Document Type"::Order,
            "Sales Order No.",
            "Sales Order Line No.");`
- **exit** — CASE (TRUE) = "Special Order Sales Line No." <> 0 → IF (NOT
               SalesOrderLine.GET(
                 SalesOrderLine."Document Type"::Order,
                 "Special Order Sales No.",
                 "Special Order Sales Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3270` — `EXIT;`
- **exit** — CASE (TRUE) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3273` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3277` — `SalesOrderLine.VALIDATE("Unit Cost (LCY)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3278` — `SalesOrderLine.MODIFY;`

---

### Table 5050.CreateCustomer

- Depth: 5
- Call path: Page 52 → Codeunit 439.SendPurchaseApprovalRequest → Codeunit 439.FinishApprovalEntryPurchase → Codeunit 439.ApproveApprovalRequest → Table 36.CheckCustomerCreated → Table 5050.CreateCustomer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | INSERT | 1 |
| Table 352 | INSERT | 1 |
| Table 5054 | INSERT | 1 |
| Table 18 | MODIFY | 2 |
| Table 18 | READ | 1 |
| Table 352 | READ | 4 |
| Table 5050 | READ | 1 |
| Table 5054 | READ | 3 |
| Table 5079 | READ | 1 |
| Table 5105 | READ | 1 |
| Table 18 | REF | 1 |
| Table 5105 | REF | 1 |
| Table 18 | VALIDATE | 1 |
| Table 352 | VALIDATE | 3 |
| Table 18 | WRITE | 3 |
| Table 352 | WRITE | 1 |
| Table 5054 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:901` — `RMSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:902` — `RMSetup.TESTFIELD("Bus. Rel. Code for Customers");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:904` — `ContBusRel.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:905` — `ContBusRel.SETRANGE("Contact No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:906` — `ContBusRel.SETRANGE("Link to Table",ContBusRel."Link to Table"::Customer);`
- **error** — IF (ContBusRel.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:908-910` — `ERROR(
          Text019,
          TABLECAPTION,"No.",ContBusRel.TABLECAPTION,ContBusRel."Link to Table",ContBusRel."No.");`
- **record_lookup** — IF (CustomerTemplate <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:913` — `CustTemplate.GET(CustomerTemplate);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:917` — `Cust.INSERT(TRUE);`
- **record_lookup** — IF (Type = Type::Company) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:923` — `ContComp.GET("Company No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:929` — `ContBusRel.INSERT(TRUE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:933` — `Cust.GET(ContBusRel."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:934` — `Cust.VALIDATE(Name,"Company Name");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:935` — `Cust.MODIFY;`
- **record_write** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:951` — `Cust.MODIFY;`
- **record_filter** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:953` — `DefaultDim.SETRANGE("Table ID",DATABASE::"Customer Template");`
- **record_filter** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:954` — `DefaultDim.SETRANGE("No.",CustTemplate.Code);`
- **record_validation** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:959` — `DefaultDim2.VALIDATE("Table ID",DATABASE::Customer);`
- **record_validation** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:961` — `DefaultDim2.VALIDATE("Dimension Code",DefaultDim."Dimension Code");`
- **record_validation** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:962` — `DefaultDim2.VALIDATE("Dimension Value Code",DefaultDim."Dimension Value Code");`
- **record_write** — IF (CustTemplate.Code <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5050.txt:964` — `DefaultDim2.INSERT(TRUE);`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5050.txt:970` — `MESSAGE(Text009,Cust.TABLECAPTION,Cust."No.");`

---

## 4. Condition-to-data lineage

### Page 52.BuyfromVendorNoOnAfterValidate

IF condition: GETFILTER("Buy-from Vendor No.") = xRec."Buy-from Vendor No."
- Source: Page52.txt:630
- Table field references:
  - xRec.Buy-from Vendor No.: unresolved (record_variable_not_found)
  - Rec -> Table 38 (Purchase Header).Buy-from Vendor No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Buy-from Vendor No." <> xRec."Buy-from Vendor No."
- Source: Page52.txt:631
- Table field references:
  - xRec.Buy-from Vendor No.: unresolved (record_variable_not_found)
  - Rec -> Table 38 (Purchase Header).Buy-from Vendor No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GETFILTER("Buy-from Vendor No.") = xRec."Buy-from Vendor No.") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 52.Post

IF condition: "Job Queue Status" = "Job Queue Status"::"Scheduled for Posting"
- Source: Page52.txt:618
- Table field references:
  - Rec -> Table 38 (Purchase Header).Job Queue Status [Field 160, Option]
- Option member: Job Queue Status::Scheduled for Posting - resolved; allowed values: [, Scheduled for Posting, Error, Posting]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1400.PurchaseDocumentNoIsVisible

IF condition: DocNo <> ''
- Source: Codeunit1400.txt:46
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries.GET(DocNoSeries)
- Source: Codeunit1400.txt:51
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo <> '') = True
    - DocNoSeries := DeterminePurchaseSeriesNo(DocType) (source line 49)
      - Upstream DocType has no tracked assignment on this path
  - Incoming path 2: IF (DocNo <> '') = False
    - DocNoSeries := DeterminePurchaseSeriesNo(DocType) (source line 49)
      - Upstream DocType has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries.GET(DocNoSeries)
- Source: Codeunit1400.txt:55
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo <> '') = True -> IF (NOT NoSeries.GET(DocNoSeries)) = True
    - DocNoSeries := DeterminePurchaseSeriesNo(DocType) (source line 54)
      - Upstream DocType has no tracked assignment on this path
  - Incoming path 2: IF (DocNo <> '') = False -> IF (NOT NoSeries.GET(DocNoSeries)) = True
    - DocNoSeries := DeterminePurchaseSeriesNo(DocType) (source line 54)
      - Upstream DocType has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 228.PrintPurchHeader

IF condition: PurchSetup."Calc. Inv. Discount"
- Source: Codeunit228.txt:188
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Calc. Inv. Discount [Field 20, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 415.PerformManualRelease

IF condition: PurchHeader."Shortcut Dimension 1 Code"=''
- Source: Codeunit415.txt:223
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Shortcut Dimension 1 Code [Field 29, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Shortcut Dimension 1 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine.FINDFIRST
- Source: Codeunit415.txt:233
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Shortcut Dimension 1 Code"='') = True
    - Unresolved incoming values: PurchLine.FINDFIRST
  - Incoming path 2: IF (PurchHeader."Shortcut Dimension 1 Code"='') = False
    - Unresolved incoming values: PurchLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader)
- Source: Codeunit415.txt:252
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Shortcut Dimension 1 Code"='') = True -> IF (PurchLine.FINDFIRST) = True
    - Unresolved incoming values: PurchHeader
  - Incoming path 2: IF (PurchHeader."Shortcut Dimension 1 Code"='') = False -> IF (PurchLine.FINDFIRST) = True
    - Unresolved incoming values: PurchHeader
  - Incoming path 3: IF (PurchHeader."Shortcut Dimension 1 Code"='') = True -> IF (PurchLine.FINDFIRST) = False
    - Unresolved incoming values: PurchHeader
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status <> Status::"Pending Prepayment"
- Source: Codeunit415.txt:253
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Shortcut Dimension 1 Code"='') = True -> IF (PurchLine.FINDFIRST) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader)) = True
    - Unresolved incoming values: Status
  - Incoming path 2: IF (PurchHeader."Shortcut Dimension 1 Code"='') = False -> IF (PurchLine.FINDFIRST) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader)) = True
    - Unresolved incoming values: Status
  - Incoming path 3: IF (PurchHeader."Shortcut Dimension 1 Code"='') = True -> IF (PurchLine.FINDFIRST) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader)) = True
    - Unresolved incoming values: Status
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)
- Source: Codeunit415.txt:261
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Shortcut Dimension 1 Code"='') = True -> IF (PurchLine.FINDFIRST) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True
    - Unresolved incoming values: PurchHeader
  - Incoming path 2: IF (PurchHeader."Shortcut Dimension 1 Code"='') = False -> IF (PurchLine.FINDFIRST) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True
    - Unresolved incoming values: PurchHeader
  - Incoming path 3: IF (PurchHeader."Shortcut Dimension 1 Code"='') = True -> IF (PurchLine.FINDFIRST) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True
    - Unresolved incoming values: PurchHeader
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Status
- Source: Codeunit415.txt:262
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry.FINDSET
- Source: Codeunit415.txt:275
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Shortcut Dimension 1 Code"='') = False -> IF (PurchLine.FINDFIRST) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader)) = False -> IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) = True -> CASE Status IN (Status::Open)
    - Unresolved incoming values: ApprovalEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovedOnly AND TestApprovalLimit(PurchHeader)
- Source: Codeunit415.txt:281
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Shortcut Dimension 1 Code"='') = False -> IF (PurchLine.FINDFIRST) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader)) = False -> IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) = True -> CASE Status IN (Status::Open) -> IF (ApprovalEntry.FINDSET) = True
    - Unresolved incoming values: ApprovedOnly, PurchHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.CancelPurchaseApprovalRequest

IF condition: PurchaseHeader.Status <> PurchaseHeader.Status::Released
- Source: Codeunit439.txt:270
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApprovalSetup.GET
- Source: Codeunit439.txt:271
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry.FIND('-')
- Source: Codeunit439.txt:281
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True
  - Incoming path 2: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
- Source: Codeunit439.txt:291
- Table field references:
  - ApprovalSetup.Cancellations AND ShowMessage AND SendMail: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True
    - Unresolved incoming values: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
  - Incoming path 2: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True
    - Unresolved incoming values: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MailCreated
- Source: Codeunit439.txt:297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True
    - MailCreated := TRUE (source line 293)
  - Incoming path 2: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True
    - MailCreated := TRUE (source line 293)
  - Incoming path 3: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False
    - Unresolved incoming values: MailCreated
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))
- Source: Codeunit439.txt:303
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True
    - Unresolved incoming values: ManualCancel, Status
  - Incoming path 2: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True
    - Unresolved incoming values: ManualCancel, Status
  - Incoming path 3: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False -> IF (MailCreated) = True
    - Unresolved incoming values: ManualCancel, Status
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowMessage
- Source: Codeunit439.txt:307
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - Incoming path 2: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - Incoming path 3: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - 18 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.SendPurchaseApprovalRequest

IF condition: NOT ApprovalSetup.GET
- Source: Codeunit439.txt:208
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PurchLinesExist
- Source: Codeunit439.txt:211
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = True
    - Unresolved incoming values: PurchLinesExist
  - Incoming path 2: IF (NOT ApprovalSetup.GET) = False
    - Unresolved incoming values: PurchLinesExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TemplateRec.FIND('-')
- Source: Codeunit439.txt:220
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = True -> IF (NOT PurchLinesExist) = True
  - Incoming path 2: IF (NOT ApprovalSetup.GET) = False -> IF (NOT PurchLinesExist) = True
  - Incoming path 3: IF (NOT ApprovalSetup.GET) = True -> IF (NOT PurchLinesExist) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FindApproverPurchase(PurchaseHeader,ApprovalSetup,TemplateRec)
- Source: Codeunit439.txt:226
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = True -> IF (NOT PurchLinesExist) = True -> IF (TemplateRec.FIND('-')) = False
    - Unresolved incoming values: PurchaseHeader, ApprovalSetup, TemplateRec
  - Incoming path 2: IF (NOT ApprovalSetup.GET) = False -> IF (NOT PurchLinesExist) = True -> IF (TemplateRec.FIND('-')) = False
    - Unresolved incoming values: PurchaseHeader, ApprovalSetup, TemplateRec
  - Incoming path 3: IF (NOT ApprovalSetup.GET) = True -> IF (NOT PurchLinesExist) = False -> IF (TemplateRec.FIND('-')) = False
    - Unresolved incoming values: PurchaseHeader, ApprovalSetup, TemplateRec
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: MessageType
- Source: Codeunit439.txt:231
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestPurchasePrepayment(PurchaseHeader)
- Source: Codeunit439.txt:233
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = False -> IF (NOT PurchLinesExist) = False -> IF (TemplateRec.FIND('-')) = False -> IF (NOT FindApproverPurchase(PurchaseHeader,ApprovalSetup,TemplateRec)) = False -> CASE MessageType IN (MessageType::AutomaticPrePayment)
    - Unresolved incoming values: PurchaseHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestPurchasePayment(PurchaseHeader)
- Source: Codeunit439.txt:242
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = False -> IF (NOT PurchLinesExist) = False -> IF (TemplateRec.FIND('-')) = False -> IF (NOT FindApproverPurchase(PurchaseHeader,ApprovalSetup,TemplateRec)) = False -> CASE MessageType IN (MessageType::AutomaticPayment)
    - Unresolved incoming values: PurchaseHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 66.ApplyDefaultInvoiceDiscount

IF condition: NOT ShouldRedistributeInvoiceDiscountAmount(PurchHeader)
- Source: Codeunit66.txt:39
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount
- Source: Codeunit66.txt:42
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Invoice Discount Calculation [Field 121, Option]
- Option member: Invoice Discount Calculation::Amount - unverified; allowed values: None, %, Amoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShouldRedistributeInvoiceDiscountAmount(PurchHeader)) = True
    - Unresolved incoming values: PurchHeader."Invoice Discount Calculation"
  - Incoming path 2: IF (NOT ShouldRedistributeInvoiceDiscountAmount(PurchHeader)) = False
    - Unresolved incoming values: PurchHeader."Invoice Discount Calculation"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowSetToZeroMessage
- Source: Codeunit66.txt:46
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShouldRedistributeInvoiceDiscountAmount(PurchHeader)) = True -> IF (PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) = True
    - Unresolved incoming values: ShowSetToZeroMessage
  - Incoming path 2: IF (NOT ShouldRedistributeInvoiceDiscountAmount(PurchHeader)) = False -> IF (PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) = True
    - Unresolved incoming values: ShowSetToZeroMessage
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 511.GetParameter

IF condition: UseExchRate OR NOT FAUsed
- Source: Page511.txt:201
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseExchRate, FAUsed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 658.Setfilters

IF condition: TableId <> 0
- Source: Page658.txt:277
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TableId
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentNo <> ''
- Source: Page658.txt:282
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TableId <> 0) = True
    - Unresolved incoming values: DocumentNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 6698.ShowDocument

IF condition: ToPurchHeader.FIND
- Source: Report6698.txt:128
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchHeader.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text001,TRUE,ToPurchHeader."Document Type",ToPurchHeader."No.")
- Source: Report6698.txt:129
- Table field references:
  - ToPurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
  - ToPurchHeader -> Table 38 (Purchase Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchHeader.FIND) = True
    - Unresolved incoming values: Text001, ToPurchHeader."Document Type", ToPurchHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 175.InsertPurchLines

IF condition: StdVendPurchCodes.RUNMODAL = ACTION::LookupOK
- Source: Table175.txt:56
- Table field references:
  - StdVendPurchCodes.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StdVendPurchCodes.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdVendPurchCode.FINDSET
- Source: Table175.txt:58
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (StdVendPurchCodes.RUNMODAL = ACTION::LookupOK) = True
    - Unresolved incoming values: StdVendPurchCode.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1400.DeterminePurchaseSeriesNo

CASE condition: DocType
- Source: Codeunit1400.txt:92
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1400.ForceShowNoSeriesForDocNo

IF condition: NOT NoSeriesRelationship.ISEMPTY
- Source: Codeunit1400.txt:119
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoSeriesRelationship.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries."Manual Nos." OR (NoSeries."Default Nos." = FALSE)
- Source: Codeunit1400.txt:122
- Table field references:
  - NoSeries -> Table 308 (No. Series).Manual Nos. [Field 4, Boolean]
  - NoSeries -> Table 308 (No. Series).Default Nos. [Field 3, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesRelationship.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Manual Nos.", NoSeries."Default Nos."
  - Incoming path 2: IF (NOT NoSeriesRelationship.ISEMPTY) = False
    - Unresolved incoming values: NoSeries."Manual Nos.", NoSeries."Default Nos."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 228.PrintReport

CASE condition: ReportUsage
- Source: Codeunit228.txt:59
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

### Codeunit 415.TestApprovalLimit

IF condition: UserSetup."Unlimited Purchase Approval"
- Source: Codeunit415.txt:334
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Purchase Approval [Field 15, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UserSetup."Unlimited Purchase Approval"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AppAmountLCY > UserSetup."Purchase Amount Approval Limit"
- Source: Codeunit415.txt:337
- Table field references:
  - UserSetup -> Table 91 (User Setup).Purchase Amount Approval Limit [Field 13, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserSetup."Unlimited Purchase Approval") = True
    - Unresolved incoming values: AppAmountLCY, UserSetup."Purchase Amount Approval Limit"
  - Incoming path 2: IF (UserSetup."Unlimited Purchase Approval") = False
    - AppAmountLCY := TotalPurchaseLineLCY.Amount (source line 332)
      - Upstream TotalPurchaseLineLCY.Amount has no tracked assignment on this path
    - Unresolved incoming values: UserSetup."Purchase Amount Approval Limit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.FindApproverPurchase

CASE condition: ApprovalTemplates."Approval Type"
- Source: Codeunit439.txt:646
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Approval Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader."Purchaser Code" = ''
- Source: Codeunit439.txt:649
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Purchaser Code [Field 43, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser")
    - Unresolved incoming values: PurchaseHeader."Purchaser Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ApprovalTemplates."Limit Type"
- Source: Codeunit439.txt:653
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Limit Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:658
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR                       (UserSetup."Purchase Amount Approval Limit" = 0))
- Source: Codeunit439.txt:666
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Purchase Approval [Field 15, Boolean]
  - UserSetup -> Table 91 (User Setup).Purchase Amount Approval Limit [Field 13, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Purchase Approval", ApprovalAmountLCY, UserSetup."Purchase Amount Approval Limit"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: UserSetup."Unlimited Purchase Approval", ApprovalAmountLCY, UserSetup."Purchase Amount Approval Limit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: Codeunit439.txt:690
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote
- Source: Codeunit439.txt:699
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Quote - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits")
    - Unresolved incoming values: PurchaseHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:704
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:709
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup."Request Amount Approval Limit") OR                       (UserSetup."Request Amount Approval Limit" = 0))
- Source: Codeunit439.txt:716
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Request Approval [Field 20, Boolean]
  - UserSetup -> Table 91 (User Setup).Request Amount Approval Limit [Field 19, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Request Approval", ApprovalAmountLCY, UserSetup."Request Amount Approval Limit"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Request Approval", ApprovalAmountLCY, UserSetup."Request Amount Approval Limit"
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Request Approval", ApprovalAmountLCY, UserSetup."Request Amount Approval Limit"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:722
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 3: IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: Codeunit439.txt:736
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:747
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: Codeunit439.txt:757
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:769
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver)
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ApprovalTemplates."Limit Type"
- Source: Codeunit439.txt:772
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Limit Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR                       (UserSetup."Purchase Amount Approval Limit" = 0))
- Source: Codeunit439.txt:779
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Purchase Approval [Field 15, Boolean]
  - UserSetup -> Table 91 (User Setup).Purchase Amount Approval Limit [Field 13, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits")
    - Unresolved incoming values: UserSetup."Unlimited Purchase Approval", ApprovalAmountLCY, UserSetup."Purchase Amount Approval Limit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:786
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: Codeunit439.txt:799
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = True -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote
- Source: Codeunit439.txt:808
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Quote - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits")
    - Unresolved incoming values: PurchaseHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:812
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup."Request Amount Approval Limit") OR                       (UserSetup."Request Amount Approval Limit" = 0))
- Source: Codeunit439.txt:818
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Request Approval [Field 20, Boolean]
  - UserSetup -> Table 91 (User Setup).Request Amount Approval Limit [Field 19, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Request Approval", ApprovalAmountLCY, UserSetup."Request Amount Approval Limit"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Request Approval", ApprovalAmountLCY, UserSetup."Request Amount Approval Limit"
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: UserSetup."Unlimited Request Approval", ApprovalAmountLCY, UserSetup."Request Amount Approval Limit"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:825
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: Codeunit439.txt:838
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApproverId = ''
- Source: Codeunit439.txt:848
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits")
    - ApproverId := UserSetup."Approver ID" (source line 847)
      - Upstream UserSetup."Approver ID" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: Codeunit439.txt:856
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (ApproverId = '') = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (ApproverId = '') = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: Codeunit439.txt:869
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ")
    - Unresolved incoming values: AddApproversTemp.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.FinishApprovalEntryPurchase

IF condition: FINDSET(TRUE,FALSE)
- Source: Codeunit439.txt:1691
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsOpenStatusSet
- Source: Codeunit439.txt:1697
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False
    - Unresolved incoming values: IsOpenStatusSet
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Approvals
- Source: Codeunit439.txt:1701
- Table field references:
  - ApprovalSetup -> Table 452 (Approval Setup).Approvals [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsOpenStatusSet
- Source: Codeunit439.txt:1706
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False
    - IsOpenStatusSet := TRUE (source line 1700)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocReleased
- Source: Codeunit439.txt:1710
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1709)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1709)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1709)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocReleased
- Source: Codeunit439.txt:1714
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1709)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1709)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1709)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Document Type" = PurchHeader."Document Type"::Order
- Source: Codeunit439.txt:1716
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True
    - Unresolved incoming values: PurchHeader."Document Type"
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True
    - Unresolved incoming values: PurchHeader."Document Type"
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True
    - Unresolved incoming values: PurchHeader."Document Type"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestPurchasePrepayment(PurchHeader)
- Source: Codeunit439.txt:1717
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True
    - Unresolved incoming values: PurchHeader
  - Incoming path 2: IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True
    - Unresolved incoming values: PurchHeader
  - Incoming path 3: IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True
    - Unresolved incoming values: PurchHeader
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestPurchasePayment(PurchHeader)
- Source: Codeunit439.txt:1720
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True -> IF (TestPurchasePrepayment(PurchHeader)) = False
    - Unresolved incoming values: PurchHeader
  - Incoming path 2: IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True -> IF (TestPurchasePrepayment(PurchHeader)) = False
    - Unresolved incoming values: PurchHeader
  - Incoming path 3: IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True -> IF (TestPurchasePrepayment(PurchHeader)) = False
    - Unresolved incoming values: PurchHeader
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestPurchasePayment

IF condition: PurchaseSetup."Check Prepmt. when Posting"
- Source: Codeunit439.txt:1587
- Table field references:
  - PurchaseSetup -> Table 312 (Purchases & Payables Setup).Check Prepmt. when Posting [Field 29, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseSetup."Check Prepmt. when Posting"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseInvHeader.FIND('-')
- Source: Codeunit439.txt:1591
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseSetup."Check Prepmt. when Posting") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgerEntry.FINDFIRST
- Source: Codeunit439.txt:1597
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseSetup."Check Prepmt. when Posting") = True -> IF (PurchaseInvHeader.FIND('-')) = True
    - Unresolved incoming values: VendLedgerEntry.FINDFIRST
  - Incoming path 2: IF (PurchaseSetup."Check Prepmt. when Posting") = True -> IF (PurchaseInvHeader.FIND('-')) = False
    - Unresolved incoming values: VendLedgerEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntryFound
- Source: Codeunit439.txt:1601
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseSetup."Check Prepmt. when Posting") = True -> IF (PurchaseInvHeader.FIND('-')) = True -> IF (VendLedgerEntry.FINDFIRST) = True
    - Unresolved incoming values: EntryFound
  - Incoming path 2: IF (PurchaseSetup."Check Prepmt. when Posting") = True -> IF (PurchaseInvHeader.FIND('-')) = False -> IF (VendLedgerEntry.FINDFIRST) = True
    - Unresolved incoming values: EntryFound
  - Incoming path 3: IF (PurchaseSetup."Check Prepmt. when Posting") = True -> IF (PurchaseInvHeader.FIND('-')) = True -> IF (VendLedgerEntry.FINDFIRST) = False
    - Unresolved incoming values: EntryFound
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestPurchasePrepayment

IF condition: PurchaseLines.FIND('-')
- Source: Codeunit439.txt:1534
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestSetup

IF condition: NOT ApprovalSetup.GET
- Source: Codeunit439.txt:1545
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SendPurchaseCancellationsMail

IF condition: MailCreated
- Source: Codeunit440.txt:196
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: MailCreated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Recipient <> SenderAddress
- Source: Codeunit440.txt:198
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True
    - Unresolved incoming values: Recipient, SenderAddress
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Recipient <> SenderAddress
- Source: Codeunit440.txt:206
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False
    - Unresolved incoming values: Recipient, SenderAddress
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InSReadChar = '%'
- Source: Codeunit440.txt:212
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InStreamTemplate.READTEXT(InSReadChar,1) <> 0
- Source: Codeunit440.txt:215
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False -> IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: Codeunit440.txt:216
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 3: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False
    - Unresolved incoming values: InSReadChar
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: Codeunit440.txt:221
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 3: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: I = 500
- Source: Codeunit440.txt:232
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = True
    - I := I + 1 (source line 231)
      - Depends on I assigned I + 1 at line 231
  - Incoming path 2: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = False
    - I := I + 1 (source line 231)
      - Depends on I assigned I + 1 at line 231
  - Incoming path 3: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 231)
      - Depends on I assigned I + 1 at line 231
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 45.AutoFormatTranslate

IF condition: AutoFormatType = 0
- Source: Codeunit45.txt:25
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AutoFormatType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GetGLSetup
- Source: Codeunit45.txt:28
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AutoFormatType = 0) = True
    - Unresolved incoming values: GetGLSetup
  - Incoming path 2: IF (AutoFormatType = 0) = False
    - Unresolved incoming values: GetGLSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AutoFormatType
- Source: Codeunit45.txt:31
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AutoFormatExpr = ''
- Source: Codeunit45.txt:34
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AutoFormatType = 0) = False -> IF (NOT GetGLSetup) = False -> CASE AutoFormatType IN (1)
    - Unresolved incoming values: AutoFormatExpr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetCurrency(COPYSTR(AutoFormatExpr,1,10)) AND                (Currency."Amount Decimal Places" <> '')
- Source: Codeunit45.txt:36
- Table field references:
  - Currency -> Table 4 (Currency).Amount Decimal Places [Field 17, Text5]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AutoFormatType = 0) = False -> IF (NOT GetGLSetup) = False -> CASE AutoFormatType IN (1) -> IF (AutoFormatExpr = '') = True
    - Unresolved incoming values: AutoFormatExpr, Currency."Amount Decimal Places"
  - Incoming path 2: IF (AutoFormatType = 0) = False -> IF (NOT GetGLSetup) = False -> CASE AutoFormatType IN (1) -> IF (AutoFormatExpr = '') = False
    - Unresolved incoming values: AutoFormatExpr, Currency."Amount Decimal Places"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AutoFormatExpr = ''
- Source: Codeunit45.txt:44
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AutoFormatType = 0) = False -> IF (NOT GetGLSetup) = False -> CASE AutoFormatType IN (2)
    - Unresolved incoming values: AutoFormatExpr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetCurrency(COPYSTR(AutoFormatExpr,1,10)) AND                (Currency."Unit-Amount Decimal Places" <> '')
- Source: Codeunit45.txt:46
- Table field references:
  - Currency -> Table 4 (Currency).Unit-Amount Decimal Places [Field 18, Text5]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AutoFormatType = 0) = False -> IF (NOT GetGLSetup) = False -> CASE AutoFormatType IN (2) -> IF (AutoFormatExpr = '') = True
    - Unresolved incoming values: AutoFormatExpr, Currency."Unit-Amount Decimal Places"
  - Incoming path 2: IF (AutoFormatType = 0) = False -> IF (NOT GetGLSetup) = False -> CASE AutoFormatType IN (2) -> IF (AutoFormatExpr = '') = False
    - Unresolved incoming values: AutoFormatExpr, Currency."Unit-Amount Decimal Places"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetPurchasesFilter2

IF condition: NOT HasGotPurchUserSetup
- Source: Codeunit5700.txt:68
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotPurchUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: Codeunit5700.txt:72
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotPurchUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Purchase Resp. Ctr. Filter" <> ''
- Source: Codeunit5700.txt:73
- Table field references:
  - UserSetup -> Table 91 (User Setup).Purchase Resp. Ctr. Filter [Field 5701, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotPurchUserSetup) = True -> IF (UserSetup.GET(UserCode) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."Purchase Resp. Ctr. Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 66.ApplyInvDiscBasedOnAmt

IF condition: (InvDiscBaseAmount = 0) AND (InvoiceDiscountAmount > 0)
- Source: Codeunit66.txt:75
- Assignment provenance: path_specific; symbolic only, not evaluated
    - InvDiscBaseAmount := TempVATAmountLine.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 73)
    - Unresolved incoming values: InvoiceDiscountAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 66.ApplyInvDiscBasedOnPct

IF condition: PurchLine.FINDFIRST
- Source: Codeunit66.txt:99
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 66.ShouldRedistributeInvoiceDiscountAmount

IF condition: NOT PurchHeader."Recalculate Invoice Disc."
- Source: Codeunit66.txt:150
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Recalculate Invoice Disc. [Field 56, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Recalculate Invoice Disc."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) AND          (PurchHeader."Invoice Discount Value" = 0)
- Source: Codeunit66.txt:153
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Invoice Discount Calculation [Field 121, Option]
  - PurchHeader -> Table 38 (Purchase Header).Invoice Discount Value [Field 122, Decimal]
- Option member: Invoice Discount Calculation::Amount - unverified; allowed values: None, %, Amoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchHeader."Recalculate Invoice Disc.") = True
    - Unresolved incoming values: PurchHeader."Invoice Discount Calculation", PurchHeader."Invoice Discount Value"
  - Incoming path 2: IF (NOT PurchHeader."Recalculate Invoice Disc.") = False
    - Unresolved incoming values: PurchHeader."Invoice Discount Calculation", PurchHeader."Invoice Discount Value"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT PurchPayablesSetup."Calc. Inv. Discount") AND          (PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::None)
- Source: Codeunit66.txt:159
- Table field references:
  - PurchPayablesSetup -> Table 312 (Purchases & Payables Setup).Calc. Inv. Discount [Field 20, Boolean]
  - PurchHeader -> Table 38 (Purchase Header).Invoice Discount Calculation [Field 121, Option]
- Option member: Invoice Discount Calculation::None - resolved; allowed values: None, %, Amoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchHeader."Recalculate Invoice Disc.") = True -> IF ((PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) A…) = True
    - Unresolved incoming values: PurchPayablesSetup."Calc. Inv. Discount", PurchHeader."Invoice Discount Calculation"
  - Incoming path 2: IF (NOT PurchHeader."Recalculate Invoice Disc.") = False -> IF ((PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) A…) = True
    - Unresolved incoming values: PurchPayablesSetup."Calc. Inv. Discount", PurchHeader."Invoice Discount Calculation"
  - Incoming path 3: IF (NOT PurchHeader."Recalculate Invoice Disc.") = True -> IF ((PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) A…) = False
    - Unresolved incoming values: PurchPayablesSetup."Calc. Inv. Discount", PurchHeader."Invoice Discount Calculation"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 175.ApplyStdCodesToPurchaseLines

IF condition: PurchHeader."Currency Code" = ''
- Source: Table175.txt:73
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: Table175.txt:87
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdPurchLine.FIND('-')
- Source: Table175.txt:93
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (PurchHeader."Prices Including VAT") = True
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (PurchHeader."Prices Including VAT") = True
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = True -> IF (PurchHeader."Prices Including VAT") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdPurchLine.Type = StdPurchLine.Type::" "
- Source: Table175.txt:98
- Table field references:
  - StdPurchLine -> Table 174 (Standard Purchase Line).Type [Field 3, Option]
- Option member: Type:: - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (StdPurchLine.FIND('-')) = True
    - Unresolved incoming values: StdPurchLine.Type
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (PurchHeader."Prices Including VAT") = True -> IF (StdPurchLine.FIND('-')) = True
    - Unresolved incoming values: StdPurchLine.Type
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = True -> IF (PurchHeader."Prices Including VAT") = False -> IF (StdPurchLine.FIND('-')) = True
    - Unresolved incoming values: StdPurchLine.Type
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT StdPurchLine.EmptyLine
- Source: Table175.txt:102
- Table field references:
  - StdPurchLine.EmptyLine: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (StdPurchLine.FIND('-')) = True -> IF (StdPurchLine.Type = StdPurchLine.Type::" ") = False
    - Unresolved incoming values: StdPurchLine.EmptyLine
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (PurchHeader."Prices Including VAT") = True -> IF (StdPurchLine.FIND('-')) = True -> IF (StdPurchLine.Type = StdPurchLine.Type::" ") = False
    - Unresolved incoming values: StdPurchLine.EmptyLine
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = True -> IF (PurchHeader."Prices Including VAT") = False -> IF (StdPurchLine.FIND('-')) = True -> IF (StdPurchLine.Type = StdPurchLine.Type::" ") = False
    - Unresolved incoming values: StdPurchLine.EmptyLine
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdPurchLine."Variant Code" <> ''
- Source: Table175.txt:105
- Table field references:
  - StdPurchLine -> Table 174 (Standard Purchase Line).Variant Code [Field 11, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (StdPurchLine.FIND('-')) = True -> IF (StdPurchLine.Type = StdPurchLine.Type::" ") = False -> IF (NOT StdPurchLine.EmptyLine) = True
    - Unresolved incoming values: StdPurchLine."Variant Code"
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (PurchHeader."Prices Including VAT") = True -> IF (StdPurchLine.FIND('-')) = True -> IF (StdPurchLine.Type = StdPurchLine.Type::" ") = False -> IF (NOT StdPurchLine.EmptyLine) = True
    - Unresolved incoming values: StdPurchLine."Variant Code"
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = True -> IF (PurchHeader."Prices Including VAT") = False -> IF (StdPurchLine.FIND('-')) = True -> IF (StdPurchLine.Type = StdPurchLine.Type::" ") = False -> IF (NOT StdPurchLine.EmptyLine) = True
    - Unresolved incoming values: StdPurchLine."Variant Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdPurchLine."Unit of Measure Code" <> ''
- Source: Table175.txt:108
- Table field references:
  - StdPurchLine -> Table 174 (Standard Purchase Line).Unit of Measure Code [Field 8, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (StdPurchLine.FIND('-')) = True -> IF (StdPurchLine.Type = StdPurchLine.Type::" ") = False -> IF (NOT StdPurchLine.EmptyLine) = True -> IF (StdPurchLine."Variant Code" <> '') = True
    - Unresolved incoming values: StdPurchLine."Unit of Measure Code"
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (PurchHeader."Prices Including VAT") = True -> IF (StdPurchLine.FIND('-')) = True -> IF (StdPurchLine.Type = StdPurchLine.Type::" ") = False -> IF (NOT StdPurchLine.EmptyLine) = True -> IF (StdPurchLine."Variant Code" <> '') = True
    - Unresolved incoming values: StdPurchLine."Unit of Measure Code"
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = True -> IF (PurchHeader."Prices Including VAT") = False -> IF (StdPurchLine.FIND('-')) = True -> IF (StdPurchLine.Type = StdPurchLine.Type::" ") = False -> IF (NOT StdPurchLine.EmptyLine) = True -> IF (StdPurchLine."Variant Code" <> '') = True
    - Unresolved incoming values: StdPurchLine."Unit of Measure Code"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (StdPurchLine.Type = StdPurchLine.Type::"G/L Account") OR                  (StdPurchLine.Type = StdPurchLine.Type::"Charge (Item)")
- Source: Table175.txt:111
- Table field references:
  - StdPurchLine -> Table 174 (Standard Purchase Line).Type [Field 3, Option]
- Option member: Type::G/L Account - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Option member: Type::Charge (Item) - unverified; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Prices Including VAT") = True -> IF (StdPurchLine.FIND('-')) = True -> IF (StdPurchLine.Type = StdPurchLine.Type::" ") = False -> IF (NOT StdPurchLine.EmptyLine) = True -> IF (StdPurchLine."Variant Code" <> '') = True -> IF (StdPurchLine."Unit of Measure Code" <> '') = True
    - Unresolved incoming values: StdPurchLine.Type
  - Incoming path 2: IF (PurchHeader."Prices Including VAT") = True -> IF (StdPurchLine.FIND('-')) = True -> IF (StdPurchLine.Type = StdPurchLine.Type::" ") = False -> IF (NOT StdPurchLine.EmptyLine) = True -> IF (StdPurchLine."Variant Code" <> '') = True -> IF (StdPurchLine."Unit of Measure Code" <> '') = True
    - Unresolved incoming values: StdPurchLine.Type
  - Incoming path 3: IF (PurchHeader."Prices Including VAT") = False -> IF (StdPurchLine.FIND('-')) = True -> IF (StdPurchLine.Type = StdPurchLine.Type::" ") = False -> IF (NOT StdPurchLine.EmptyLine) = True -> IF (StdPurchLine."Variant Code" <> '') = True -> IF (StdPurchLine."Unit of Measure Code" <> '') = True
    - Unresolved incoming values: StdPurchLine.Type
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdPurchLine.InsertLine
- Source: Table175.txt:125
- Table field references:
  - StdPurchLine.InsertLine: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (StdPurchLine.FIND('-')) = True -> IF (StdPurchLine.Type = StdPurchLine.Type::" ") = True
    - Unresolved incoming values: StdPurchLine.InsertLine
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (PurchHeader."Prices Including VAT") = True -> IF (StdPurchLine.FIND('-')) = True -> IF (StdPurchLine.Type = StdPurchLine.Type::" ") = True
    - Unresolved incoming values: StdPurchLine.InsertLine
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = True -> IF (PurchHeader."Prices Including VAT") = False -> IF (StdPurchLine.FIND('-')) = True -> IF (StdPurchLine.Type = StdPurchLine.Type::" ") = True
    - Unresolved incoming values: StdPurchLine.InsertLine
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.GetNextNo3

IF condition: SeriesDate = 0D
- Source: Codeunit396.txt:241
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SeriesDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries OR (LastNoSeriesLine."Series Code" = '')
- Source: Codeunit396.txt:244
- Table field references:
  - LastNoSeriesLine -> Table 309 (No. Series Line).Series Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
  - Incoming path 2: IF (SeriesDate = 0D) = False
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: Codeunit396.txt:245
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.FINDFIRST
- Source: Codeunit396.txt:249
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:250
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.ISEMPTY
- Source: Codeunit396.txt:253
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")
- Source: Codeunit396.txt:264
- Table field references:
  - NoSeries -> Table 308 (No. Series).Date Order [Field 5, Boolean]
  - NoSeriesLine -> Table 309 (No. Series Line).Last Date Used [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:265
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Last No. Used" = ''
- Source: Codeunit396.txt:272
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 2: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 3: IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')
- Source: Codeunit396.txt:273
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Starting No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - Incoming path 2: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - Incoming path 3: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Increment-by No." <= 1
- Source: Codeunit396.txt:278
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Increment-by No. [Field 7, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - Incoming path 2: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - Incoming path 3: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")
- Source: Codeunit396.txt:282
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 2: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 3: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:285
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND          (NoSeriesCode <> WarningNoSeriesCode) AND          (TryNoSeriesCode = …
- Source: Codeunit396.txt:291
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Warning No. [Field 6, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: Codeunit396.txt:306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.AddCC

IF condition: Result <> ''
- Source: Codeunit400.txt:94
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Result := Mail.AddCC(Recipients) (source line 93)
      - Upstream Recipients has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.AppendBody

IF condition: Result <> ''
- Source: Codeunit400.txt:113
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Result := Mail.AppendBody(BodyPart) (source line 112)
      - Upstream BodyPart has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.CreateMessage

IF condition: Recipients <> ''
- Source: Codeunit400.txt:32
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Recipients
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISNULL(Mail)
- Source: Codeunit400.txt:37
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Recipients <> '') = True
    - Unresolved incoming values: Mail
  - Incoming path 2: IF (Recipients <> '') = False
    - Unresolved incoming values: Mail
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HtmlFormatted
- Source: Codeunit400.txt:47
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Recipients <> '') = True -> IF (NOT ISNULL(Mail)) = True
    - Unresolved incoming values: HtmlFormatted
  - Incoming path 2: IF (Recipients <> '') = False -> IF (NOT ISNULL(Mail)) = True
    - Unresolved incoming values: HtmlFormatted
  - Incoming path 3: IF (Recipients <> '') = True -> IF (NOT ISNULL(Mail)) = False
    - Unresolved incoming values: HtmlFormatted
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 400.Send

IF condition: NOT TrySend
- Source: Codeunit400.txt:74
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrySend
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.ApproveApprovalRequest

IF condition: ApprovalEntry."Table ID" <> 0
- Source: Codeunit439.txt:948
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Table ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalEntry."Table ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry."Table ID" = DATABASE::"Sales Header"
- Source: Codeunit439.txt:949
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Table ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")
- Source: Codeunit439.txt:950
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - ApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesHeader.CheckCustomerCreated(TRUE)
- Source: Codeunit439.txt:951
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextApprovalEntry.FINDFIRST
- Source: Codeunit439.txt:962
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True
    - Unresolved incoming values: NextApprovalEntry.FINDFIRST
  - Incoming path 2: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False
    - Unresolved incoming values: NextApprovalEntry.FINDFIRST
  - Incoming path 3: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False
    - Unresolved incoming values: NextApprovalEntry.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextApprovalEntry.Status = NextApprovalEntry.Status::Open
- Source: Codeunit439.txt:963
- Table field references:
  - NextApprovalEntry -> Table 454 (Approval Entry).Status [Field 9, Option]
- Option member: Status::Open - resolved; allowed values: Created, Open, Canceled, Rejected, Approved
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True
    - Unresolved incoming values: NextApprovalEntry.Status
  - Incoming path 2: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True
    - Unresolved incoming values: NextApprovalEntry.Status
  - Incoming path 3: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True
    - Unresolved incoming values: NextApprovalEntry.Status
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.GET
- Source: Codeunit439.txt:971
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True
    - Unresolved incoming values: ApprovalSetup.GET
  - Incoming path 2: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True
    - Unresolved incoming values: ApprovalSetup.GET
  - Incoming path 3: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True
    - Unresolved incoming values: ApprovalSetup.GET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Approvals
- Source: Codeunit439.txt:972
- Table field references:
  - ApprovalSetup -> Table 452 (Approval Setup).Approvals [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
  - Incoming path 2: IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
  - Incoming path 3: IF (ApprovalEntry."Table ID" <> 0) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry."Table ID" = DATABASE::"Sales Header"
- Source: Codeunit439.txt:973
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Table ID [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - Incoming path 2: IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = True -> IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - Incoming path 3: IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")
- Source: Codeunit439.txt:974
- Table field references:
  - NextApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - NextApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - Incoming path 2: IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - Incoming path 3: IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")
- Source: Codeunit439.txt:977
- Table field references:
  - NextApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - NextApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = True -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - Incoming path 2: IF (NOT SalesHeader.CheckCustomerCreated(TRUE)) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - Incoming path 3: IF (SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")) = False -> IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: NextApprovalEntry."Document Type", NextApprovalEntry."Document No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry."Table ID" = DATABASE::"Sales Header"
- Source: Codeunit439.txt:982
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Table ID [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - Incoming path 2: IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - Incoming path 3: IF (NextApprovalEntry.FINDFIRST) = True -> IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True
    - Unresolved incoming values: ApprovalEntry."Table ID", DATABASE
  - 49 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")
- Source: Codeunit439.txt:983
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - ApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - Incoming path 2: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - Incoming path 3: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - 49 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader.GET(ApprovalEntry."Document Type",ApprovalEntry."Document No.")
- Source: Codeunit439.txt:986
- Table field references:
  - ApprovalEntry -> Table 454 (Approval Entry).Document Type [Field 2, Option]
  - ApprovalEntry -> Table 454 (Approval Entry).Document No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - Incoming path 2: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - Incoming path 3: IF (NextApprovalEntry.Status = NextApprovalEntry.Status::Open) = True -> IF (ApprovalSetup.GET) = True -> IF (ApprovalSetup.Approvals) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = True -> IF (SalesHeader.GET(NextApprovalEntry."Document Type",NextApprovalEntry."Document No.")) = True -> IF (ApprovalEntry."Table ID" = DATABASE::"Sales Header") = False
    - Unresolved incoming values: ApprovalEntry."Document Type", ApprovalEntry."Document No."
  - 49 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.CheckAddApprovers

IF condition: AppTemplate."Additional Approvers"
- Source: Codeunit439.txt:1318
- Table field references:
  - AppTemplate -> Table 464 (Approval Templates).Additional Approvers [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AppTemplate."Additional Approvers"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.PurchaseLines

IF condition: FINDSET
- Source: Codeunit439.txt:624
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.FillPurchaseTemplate

CASE condition: FieldNo
- Source: Codeunit440.txt:672
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CalledFrom
- Source: Codeunit440.txt:678
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalledFrom IN [CalledFrom::Approve,CalledFrom::Cancel,CalledFrom::Reject,CalledFrom::Delegate]
- Source: Codeunit440.txt:689
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNo IN ('4')
    - Unresolved incoming values: CalledFrom
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AppEntry."Limit Type" = AppEntry."Limit Type"::"Request Limits"
- Source: Codeunit440.txt:717
- Table field references:
  - AppEntry -> Table 454 (Approval Entry).Limit Type [Field 19, Option]
- Option member: Limit Type::Request Limits - resolved; allowed values: Approval Limits, Credit Limits, Request Limits, No Limits
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNo IN ('17')
    - Unresolved incoming values: AppEntry."Limit Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AppEntry."Limit Type" = AppEntry."Limit Type"::"Request Limits"
- Source: Codeunit440.txt:724
- Table field references:
  - AppEntry -> Table 454 (Approval Entry).Limit Type [Field 19, Option]
- Option member: Limit Type::Request Limits - resolved; allowed values: Approval Limits, Credit Limits, Request Limits, No Limits
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNo IN ('18')
    - Unresolved incoming values: AppEntry."Limit Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SendPurchaseApprovalsMail

IF condition: InSReadChar = '%'
- Source: Codeunit440.txt:112
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InStreamTemplate.READTEXT(InSReadChar,1) <> 0
- Source: Codeunit440.txt:115
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: Codeunit440.txt:116
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: Codeunit440.txt:121
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: I = 500
- Source: Codeunit440.txt:132
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 131)
      - Depends on I assigned I + 1 at line 131
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 131)
      - Depends on I assigned I + 1 at line 131
  - Incoming path 3: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = False
    - I := I + 1 (source line 131)
      - Depends on I assigned I + 1 at line 131
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SetTemplate

IF condition: NOT AppSetup."Approval Template".HASVALUE
- Source: Codeunit440.txt:744
- Table field references:
  - AppSetup -> Table 452 (Approval Setup).Approval Template [Field 13, BLOB]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NAVFIELDREF0.HASVALUE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 45.GetCurrency

IF condition: CurrencyCode = Currency.Code
- Source: Codeunit45.txt:72
- Table field references:
  - Currency -> Table 4 (Currency).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode, Currency.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode = ''
- Source: Codeunit45.txt:74
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = Currency.Code) = True
    - Unresolved incoming values: CurrencyCode
  - Incoming path 2: IF (CurrencyCode = Currency.Code) = False
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 45.GetGLSetup

IF condition: NOT GLSetupRead
- Source: Codeunit45.txt:65
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5772.Reopen

IF condition: WhseRqst.FIND('-')
- Source: Codeunit5772.txt:96
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 175.GetNextLineNo

IF condition: PurchLine.FINDLAST
- Source: Table175.txt:158
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 175.InsertExtendedText

IF condition: TransferExtendedText.PurchCheckIfAnyExtText(PurchLine,FALSE)
- Source: Table175.txt:150
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.CalcVATAmountLines

IF condition: PurchHeader."Currency Code" = ''
- Source: Table39.txt:3913
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Table39.txt:3923
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calculation Type"::"Sales Tax"]
- Source: Table39.txt:3928
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code","Use Tax","Line Amount" >= 0)
- Source: Table39.txt:3932
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: Table39.txt:3945
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table39.txt:3950
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment Line"
- Source: Table39.txt:3956
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General) -> IF ("Allow Invoice Disc.") = True
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General) -> IF ("Allow Invoice Disc.") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Table39.txt:3962
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Receipt No." = ''
- Source: Table39.txt:3965
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                …
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Return Shipment No." = ''
- Source: Table39.txt:3975
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND …
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table39.txt:3991
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Receipt No." = '') = True
  - Incoming path 2: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Receipt No." = '') = False
  - Incoming path 3: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND … -> IF ("Return Shipment No." = '') = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Invoice Discount Calculation" <> PurchHeader."Invoice Discount Calculation"::Amount
- Source: Table39.txt:3994
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Invoice Discount Calculation [Field 121, Option]
- Option member: Invoice Discount Calculation::Amount - unverified; allowed values: None, %, Amoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Receipt No." = '') = True -> IF ("Allow Invoice Disc.") = True
    - Unresolved incoming values: PurchHeader."Invoice Discount Calculation"
  - Incoming path 2: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Receipt No." = '') = False -> IF ("Allow Invoice Disc.") = True
    - Unresolved incoming values: PurchHeader."Invoice Discount Calculation"
  - Incoming path 3: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND … -> IF ("Return Shipment No." = '') = True -> IF ("Allow Invoice Disc.") = True
    - Unresolved incoming values: PurchHeader."Invoice Discount Calculation"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment Line"
- Source: Table39.txt:4002
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Receipt No." = '') = True -> IF ("Allow Invoice Disc.") = True -> IF (PurchHeader."Invoice Discount Calculation" <> PurchHeader."Invoice Discount Calculation"::Amount) = True
  - Incoming path 2: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Receipt No." = '') = False -> IF ("Allow Invoice Disc.") = True -> IF (PurchHeader."Invoice Discount Calculation" <> PurchHeader."Invoice Discount Calculation"::Amount) = True
  - Incoming path 3: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND … -> IF ("Return Shipment No." = '') = True -> IF ("Allow Invoice Disc.") = True -> IF (PurchHeader."Invoice Discount Calculation" <> PurchHeader."Invoice Discount Calculation"::Amount) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Table39.txt:4008
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table39.txt:4019
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment Line"
- Source: Table39.txt:4026
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True -> IF ("Allow Invoice Disc.") = True
  - Incoming path 2: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = False -> IF ("Allow Invoice Disc.") = True
  - Incoming path 3: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True -> IF ("Allow Invoice Disc.") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: Table39.txt:4045
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE 
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE 
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: Table39.txt:4046
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Table39.txt:4062
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Use Tax"
- Source: Table39.txt:4083
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: Table39.txt:4093
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax") -> IF ("Use Tax") = True
  - Incoming path 2: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax") -> IF ("Use Tax") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: Table39.txt:4100
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Table39.txt:4112
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT "Includes Prepayment"
- Source: Table39.txt:4115
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T… -> IF (Positive) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Use Tax"
- Source: Table39.txt:4133
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: Table39.txt:4140
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax") -> IF ("Use Tax") = True
  - Incoming path 2: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax") -> IF ("Use Tax") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted
- Source: Table39.txt:4151
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE  -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE  -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted AND (TotalVATAmount <> 0)
- Source: Table39.txt:4157
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 4152)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 4152
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 4152)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 4152
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 4152)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 4152
    - Unresolved incoming values: RoundingLineInserted
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine.GET(PurchLine."VAT Identifier",PurchLine."VAT Calculation Type",              PurchLine."Tax Group Code",PurchLine."Use Tax",PurchLine."Line Amount" >= 0)
- Source: Table39.txt:4158
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).VAT Identifier [Field 106, Code10]
  - PurchLine -> Table 39 (Purchase Line).VAT Calculation Type [Field 77, Option]
  - PurchLine -> Table 39 (Purchase Line).Tax Group Code [Field 87, Code10]
  - PurchLine -> Table 39 (Purchase Line).Use Tax [Field 88, Boolean]
  - PurchLine -> Table 39 (Purchase Line).Line Amount [Field 103, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE  -> IF (RoundingLineInserted AND (TotalVATAmount <> 0)) = True
    - Unresolved incoming values: PurchLine."VAT Identifier", PurchLine."VAT Calculation Type", PurchLine."Tax Group Code", PurchLine."Use Tax", PurchLine."Line Amount"
  - Incoming path 2: CASE  -> IF (RoundingLineInserted AND (TotalVATAmount <> 0)) = True
    - Unresolved incoming values: PurchLine."VAT Identifier", PurchLine."VAT Calculation Type", PurchLine."Tax Group Code", PurchLine."Use Tax", PurchLine."Line Amount"
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE  -> IF (RoundingLineInserted AND (TotalVATAmount <> 0)) = True
    - Unresolved incoming values: PurchLine."VAT Identifier", PurchLine."VAT Calculation Type", PurchLine."Tax Group Code", PurchLine."Use Tax", PurchLine."Line Amount"
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.UpdateVATOnLines

IF condition: QtyType = QtyType::Shipping
- Source: Table39.txt:3760
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" = ''
- Source: Table39.txt:3762
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False
    - Unresolved incoming values: PurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Table39.txt:3773
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (PurchHeader."Currency Code" = '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = False
    - Unresolved incoming values: FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine.Modified
- Source: Table39.txt:3777
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Modified [Field 12, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True
    - Unresolved incoming values: VATAmountLine.Modified
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True
    - Unresolved incoming values: VATAmountLine.Modified
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True
    - Unresolved incoming values: VATAmountLine.Modified
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","Tax Group Code","Use Tax","Line Amount" >= 0)
- Source: Table39.txt:3778
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table39.txt:3786
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True
    - Unresolved incoming values: QtyType
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table39.txt:3792
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)
- Source: Table39.txt:3793
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Inv. Disc. Base Amount [Field 7, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True
    - LineAmountToInvoice := "Line Amount" (source line 3787)
    - Unresolved incoming values: VATAmountLine."Inv. Disc. Base Amount"
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True
    - LineAmountToInvoice := "Line Amount" (source line 3787)
    - Unresolved incoming values: VATAmountLine."Inv. Disc. Base Amount"
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True
    - LineAmountToInvoice := "Line Amount" (source line 3787)
    - Unresolved incoming values: VATAmountLine."Inv. Disc. Base Amount"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table39.txt:3796
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = False
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = False
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = False
    - Unresolved incoming values: QtyType
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table39.txt:3812
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = True
    - Unresolved incoming values: QtyType
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table39.txt:3819
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: QtyType
  - Incoming path 2: CASE 
    - Unresolved incoming values: QtyType
  - Incoming path 3: CASE 
    - Unresolved incoming values: QtyType
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: Table39.txt:3820
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                        ("Line Amount" = 0)
- Source: Table39.txt:3821
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Line Amount [Field 6, Decimal]
  - VATAmountLine -> Table 290 (VAT Amount Line).Invoice Discount Amount [Field 8, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT"
- Source: Table39.txt:3846
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = False
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = False
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = False
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine."VAT Base" = 0
- Source: Table39.txt:3856
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).VAT Base [Field 2, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0
- Source: Table39.txt:3866
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Line Amount [Field 6, Decimal]
  - VATAmountLine -> Table 290 (VAT Amount Line).Invoice Discount Amount [Field 8, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = False
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = False
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = False
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineAmountToInvoice = 0
- Source: Table39.txt:3873
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = False -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = True -> CASE 
    - LineAmountToInvoice := "Line Amount" (source line 3787)
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = False -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = True -> CASE 
    - LineAmountToInvoice := "Line Amount" (source line 3787)
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = False -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = True -> CASE 
    - LineAmountToInvoice := "Line Amount" (source line 3787)
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table39.txt:3879
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyType
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ((Type = Type::"Charge (Item)") AND ("Quantity Invoiced" <> "Qty. Assigned"))
- Source: Table39.txt:3885
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 2: IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 3: IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE 
    - Unresolved incoming values: Type
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type = Type::"Charge (Item)"
- Source: Table39.txt:3889
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE  -> IF (NOT ((Type = Type::"Charge (Item)") AND ("Quantity Invoiced" <> "Qty. Assigned"))) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 2: CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE  -> IF (NOT ((Type = Type::"Charge (Item)") AND ("Quantity Invoiced" <> "Qty. Assigned"))) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 3: CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE  -> IF (NOT ((Type = Type::"Charge (Item)") AND ("Quantity Invoiced" <> "Qty. Assigned"))) = True -> CASE 
    - Unresolved incoming values: Type
  - 125 additional incoming paths omitted.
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

### Codeunit 396.SetNoSeriesLineFilter

IF condition: StartDate = 0D
- Source: Codeunit396.txt:341
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StartDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine.FINDLAST
- Source: Codeunit396.txt:347
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartDate = 0D) = True
    - Unresolved incoming values: NoSeriesLine.FINDLAST
  - Incoming path 2: IF (StartDate = 0D) = False
    - Unresolved incoming values: NoSeriesLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 397.FormatTextForHtml

IF condition: Text <> ''
- Source: Codeunit397.txt:277
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Text
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 398.CalculateTax

IF condition: NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity = 0))
- Source: Codeunit398.txt:43
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TaxLiable, TaxAreaCode, TaxGroupCode, Amount, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExchangeRate = 0
- Source: Codeunit398.txt:48
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True
    - Unresolved incoming values: ExchangeRate
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False
    - Unresolved incoming values: ExchangeRate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAreaLine.FIND('+')
- Source: Codeunit398.txt:57
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxGroupCode = ''
- Source: Codeunit398.txt:68
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: Codeunit398.txt:72
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:77
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: Codeunit398.txt:79
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Calculate Tax on Tax [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty." = 0)
- Source: Codeunit398.txt:83
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 80)
      - Depends on Amount assigned Amount / ExchangeFactor at line 53
      - Depends on TaxAmount assigned 0 at line 41
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:95
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty." = 0)
- Source: Codeunit398.txt:96
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF ((ABS(TaxBaseAmount) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amoun…) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxOnTaxCalculated AND CalculationOrderViolation
- Source: Codeunit398.txt:110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 398.ReverseCalculateTax

IF condition: NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity = 0))
- Source: Codeunit398.txt:137
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Amount := TotalAmount (source line 135)
      - Upstream TotalAmount has no tracked assignment on this path
    - Unresolved incoming values: TaxLiable, TaxAreaCode, TaxGroupCode, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExchangeRate = 0
- Source: Codeunit398.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True
    - Unresolved incoming values: ExchangeRate
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False
    - Unresolved incoming values: ExchangeRate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAreaLine.FIND('+')
- Source: Codeunit398.txt:155
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxGroupCode = ''
- Source: Codeunit398.txt:166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True
    - Unresolved incoming values: TaxGroupCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: Codeunit398.txt:170
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True
    - Unresolved incoming values: Date
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:175
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Maximum Amount/Qty." = 0
- Source: Codeunit398.txt:180
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: Codeunit398.txt:188
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Calculate Tax on Tax [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount
- Source: Codeunit398.txt:196
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty.", MaxTaxAmount
  - Incoming path 2: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty.", MaxTaxAmount
  - Incoming path 3: IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty.", MaxTaxAmount
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: Codeunit398.txt:205
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 201)
  - Incoming path 2: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 201)
  - Incoming path 3: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 201)
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: Codeunit398.txt:252
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Calculate Tax on Tax [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 2: CASE 
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 3: CASE 
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:267
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE 
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE 
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE 
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty." = 0)
- Source: Codeunit398.txt:268
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxOnTaxCalculated AND CalculationOrderViolation
- Source: Codeunit398.txt:285
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 2: IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 3: IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TotalAmount) < MaxTaxAmount
- Source: Codeunit398.txt:296
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TotalAmount, MaxTaxAmount
  - Incoming path 2: IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TotalAmount, MaxTaxAmount
  - Incoming path 3: IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TotalAmount, MaxTaxAmount
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAmount = 0
- Source: Codeunit398.txt:297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 2: IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 3: IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True
    - Unresolved incoming values: TotalAmount
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: Codeunit398.txt:309
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True -> IF (TotalAmount = 0) = True -> CASE  -> CASE 
    - Found := TRUE (source line 304)
  - Incoming path 2: CASE  -> CASE 
    - Found := TRUE (source line 304)
  - Incoming path 3: CASE  -> CASE 
    - Found := TRUE (source line 304)
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAmount = 0
- Source: Codeunit398.txt:310
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True -> IF (TotalAmount = 0) = True -> CASE  -> CASE  -> IF (NOT Found) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 2: CASE  -> CASE  -> IF (NOT Found) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 3: CASE  -> CASE  -> IF (NOT Found) = True
    - Unresolved incoming values: TotalAmount
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetCombinedDimensionSetID

IF condition: DimSetEntry.FINDSET
- Source: Codeunit408.txt:179
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[1] = TempDimSetEntry."Dimension Code"
- Source: Codeunit408.txt:186
- Table field references:
  - TempDimSetEntry -> Table 480 (Dimension Set Entry).Dimension Code [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry.FINDSET) = True
    - Unresolved incoming values: GLSetupShortcutDimCode, TempDimSetEntry."Dimension Code"
  - Incoming path 2: IF (DimSetEntry.FINDSET) = False
    - Unresolved incoming values: GLSetupShortcutDimCode, TempDimSetEntry."Dimension Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[2] = TempDimSetEntry."Dimension Code"
- Source: Codeunit408.txt:188
- Table field references:
  - TempDimSetEntry -> Table 480 (Dimension Set Entry).Dimension Code [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry.FINDSET) = True -> IF (GLSetupShortcutDimCode[1] = TempDimSetEntry."Dimension Code") = True
    - Unresolved incoming values: GLSetupShortcutDimCode, TempDimSetEntry."Dimension Code"
  - Incoming path 2: IF (DimSetEntry.FINDSET) = False -> IF (GLSetupShortcutDimCode[1] = TempDimSetEntry."Dimension Code") = True
    - Unresolved incoming values: GLSetupShortcutDimCode, TempDimSetEntry."Dimension Code"
  - Incoming path 3: IF (DimSetEntry.FINDSET) = True -> IF (GLSetupShortcutDimCode[1] = TempDimSetEntry."Dimension Code") = False
    - Unresolved incoming values: GLSetupShortcutDimCode, TempDimSetEntry."Dimension Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.InsertAddApprovers

IF condition: AddApprovers.FIND('-')
- Source: Codeunit439.txt:1299
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.MakeApprovalEntry

IF condition: FINDLAST
- Source: Codeunit439.txt:908
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApproverId = USERID
- Source: Codeunit439.txt:923
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDLAST) = True
    - Unresolved incoming values: ApproverId, USERID
  - Incoming path 2: IF (FINDLAST) = False
    - Unresolved incoming values: ApproverId, USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SendSalesApprovalsMail

IF condition: InSReadChar = '%'
- Source: Codeunit440.txt:70
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InStreamTemplate.READTEXT(InSReadChar,1) <> 0
- Source: Codeunit440.txt:73
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: Codeunit440.txt:74
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: Codeunit440.txt:79
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: I = 500
- Source: Codeunit440.txt:90
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 89)
      - Depends on I assigned I + 1 at line 89
  - Incoming path 2: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = False -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 89)
      - Depends on I assigned I + 1 at line 89
  - Incoming path 3: IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = False
    - I := I + 1 (source line 89)
      - Depends on I assigned I + 1 at line 89
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.GetPurchLines

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit90.txt:3764
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.SumPurchLinesTemp

IF condition: TotalPurchLine."VAT %" = 0
- Source: Codeunit90.txt:3789
- Table field references:
  - TotalPurchLine -> Table 39 (Purchase Line).VAT % [Field 25, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TotalPurchLine."VAT %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 36.CheckCustomerCreated

IF condition: ("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')
- Source: Table36.txt:3266
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Prompt
- Source: Table36.txt:3269
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True
    - Unresolved incoming values: Prompt
  - Incoming path 2: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = False
    - Unresolved incoming values: Prompt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text035,TRUE)
- Source: Table36.txt:3270
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True -> IF (Prompt) = True
    - Unresolved incoming values: Text035
  - Incoming path 2: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = False -> IF (Prompt) = True
    - Unresolved incoming values: Text035
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Sell-to Customer No." = ''
- Source: Table36.txt:3273
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = True
  - Incoming path 2: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = False -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = True
  - Incoming path 3: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bill-to Customer No." = ''
- Source: Table36.txt:3282
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = True -> IF ("Sell-to Customer No." = '') = True
  - Incoming path 2: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = False -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = True -> IF ("Sell-to Customer No." = '') = True
  - Incoming path 3: IF (("Bill-to Customer No." <> '') AND ("Sell-to Customer No." <> '')) = True -> IF (Prompt) = True -> IF (NOT CONFIRM(Text035,TRUE)) = False -> IF ("Sell-to Customer No." = '') = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.CalcInvDiscToInvoice

IF condition: Quantity = 0
- Source: Table39.txt:2868
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldInvDiscAmtToInv <> "Inv. Disc. Amount to Invoice"
- Source: Table39.txt:2877
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True
    - Unresolved incoming values: OldInvDiscAmtToInv
  - Incoming path 2: IF (Quantity = 0) = False
    - Unresolved incoming values: OldInvDiscAmtToInv
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetAbsMin

IF condition: ABS(QtyHandled) < ABS(QtyToHandle)
- Source: Table39.txt:4432
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyHandled, QtyToHandle
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetLineAmountToHandle

IF condition: "Line Discount %" = 100
- Source: Table39.txt:4524
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetVPGInvRoundAcc

IF condition: PurchSetup."Invoice Rounding"
- Source: Table39.txt:4777
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vendor.GET(PurchHeader."Pay-to Vendor No.")
- Source: Table39.txt:4778
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Pay-to Vendor No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchSetup."Invoice Rounding") = True
    - Unresolved incoming values: PurchHeader."Pay-to Vendor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.InitOutstanding

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Table39.txt:2727
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.UpdateItemChargeAssgnt

IF condition: ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))
- Source: Table39.txt:3539
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")
- Source: Table39.txt:3548
- Table field references:
  - xRec.Unit Cost: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True
    - Unresolved incoming values: CurrFieldNo, xRec."Unit Cost"
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False
    - Unresolved incoming values: CurrFieldNo, xRec."Unit Cost"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeAssgntPurch.FINDFIRST
- Source: Table39.txt:3550
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDFIRST
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)
- Source: Table39.txt:3556
- Table field references:
  - xRec.Quantity: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True
    - Unresolved incoming values: CurrFieldNo, Quantity, xRec.Quantity
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True
    - Unresolved incoming values: CurrFieldNo, Quantity, xRec.Quantity
  - Incoming path 3: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = False
    - Unresolved incoming values: CurrFieldNo, Quantity, xRec.Quantity
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeAssgntPurch.FINDFIRST
- Source: Table39.txt:3558
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDFIRST
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDFIRST
  - Incoming path 3: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = False -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDFIRST
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeAssgntPurch.FINDSET
- Source: Table39.txt:3564
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDSET
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDSET
  - Incoming path 3: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = False -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDSET
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: Table39.txt:3569
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 3: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = False -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity <> 0
- Source: Table39.txt:3571
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: Quantity
  - Incoming path 3: IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = False -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: Quantity
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeAssgntPurch."Unit Cost" <> ROUND(                  ("Line Amount" - "Inv. Discount Amount") / Quantity / ShareOfVAT,                  Currency."Unit-Amount Rounding Precision")
- Source: Table39.txt:3572
- Table field references:
  - ItemChargeAssgntPurch -> Table 5805 (Item Charge Assignment (Purch)).Unit Cost [Field 10, Decimal]
  - Currency -> Table 4 (Currency).Unit-Amount Rounding Precision [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True
    - ShareOfVAT := 1 + "VAT %" / 100 (source line 3570)
    - Unresolved incoming values: ItemChargeAssgntPurch."Unit Cost", Quantity, Currency."Unit-Amount Rounding Precision"
  - Incoming path 2: IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True
    - ShareOfVAT := 1 + "VAT %" / 100 (source line 3570)
    - Unresolved incoming values: ItemChargeAssgntPurch."Unit Cost", Quantity, Currency."Unit-Amount Rounding Precision"
  - Incoming path 3: IF (ItemChargeAssgntPurch.FINDFIRST) = False -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True
    - ShareOfVAT := 1 + "VAT %" / 100 (source line 3570)
    - Unresolved incoming values: ItemChargeAssgntPurch."Unit Cost", Quantity, Currency."Unit-Amount Rounding Precision"
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtyToAssign > 0
- Source: Table39.txt:3579
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True -> IF (ItemChargeAssgntPurch."Unit Cost" <> ROUND(                  ("Line Amount" - "Inv. Discount Amount…) = True
    - Unresolved incoming values: TotalQtyToAssign
  - Incoming path 2: IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True -> IF (ItemChargeAssgntPurch."Unit Cost" <> ROUND(                  ("Line Amount" - "Inv. Discount Amount…) = True
    - Unresolved incoming values: TotalQtyToAssign
  - Incoming path 3: IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True -> IF (ItemChargeAssgntPurch."Unit Cost" <> ROUND(                  ("Line Amount" - "Inv. Discount Amount…) = True
    - Unresolved incoming values: TotalQtyToAssign
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.UpdateUnitCost

IF condition: Quantity = 0
- Source: Table39.txt:2971
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT"
- Source: Table39.txt:2978
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True
  - Incoming path 2: IF (Quantity = 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: Table39.txt:2981
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: IF (Quantity = 0) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" <> ''
- Source: Table39.txt:2990
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 2: IF (Quantity = 0) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 3: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type = Type::Item) AND ("Prod. Order No." = '')
- Source: Table39.txt:2999
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF (Quantity = 0) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: Type
  - Incoming path 3: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (PurchHeader."Prices Including VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: Type
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::Standard
- Source: Table39.txt:3001
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Standard - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF (Quantity = 0) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (PurchHeader."Prices Including VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: Item."Costing Method"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetSKU
- Source: Table39.txt:3002
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True
    - Unresolved incoming values: GetSKU
  - Incoming path 2: IF (Quantity = 0) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True
    - Unresolved incoming values: GetSKU
  - Incoming path 3: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (PurchHeader."Prices Including VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True
    - Unresolved incoming values: GetSKU
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" <> ''
- Source: Table39.txt:3010
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True -> IF (GetSKU) = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 2: IF (Quantity = 0) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True -> IF (GetSKU) = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 3: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (PurchHeader."Prices Including VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True -> IF (GetSKU) = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskIsSet AND NOT UpdateFromVAT AND NOT "Prepayment Line"
- Source: Table39.txt:3016
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True -> IF (GetSKU) = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: JobTaskIsSet, UpdateFromVAT
  - Incoming path 2: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True -> IF (GetSKU) = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: JobTaskIsSet, UpdateFromVAT
  - Incoming path 3: IF (PurchHeader."Prices Including VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True -> IF (GetSKU) = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: JobTaskIsSet, UpdateFromVAT
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.ZeroAmountLine

IF condition: Type = Type::" "
- Source: Table39.txt:4731
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity = 0
- Source: Table39.txt:4733
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (Type = Type::" ") = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Direct Unit Cost" = 0
- Source: Table39.txt:4735
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True -> IF (Quantity = 0) = True
  - Incoming path 2: IF (Type = Type::" ") = False -> IF (Quantity = 0) = True
  - Incoming path 3: IF (Type = Type::" ") = True -> IF (Quantity = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::Invoicing
- Source: Table39.txt:4737
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True -> IF (Quantity = 0) = True -> IF ("Direct Unit Cost" = 0) = True
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (Type = Type::" ") = False -> IF (Quantity = 0) = True -> IF ("Direct Unit Cost" = 0) = True
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (Type = Type::" ") = True -> IF (Quantity = 0) = False -> IF ("Direct Unit Cost" = 0) = True
    - Unresolved incoming values: QtyType
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" = 0
- Source: Table39.txt:4738
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True -> IF (Quantity = 0) = True -> IF ("Direct Unit Cost" = 0) = True -> IF (QtyType = QtyType::Invoicing) = True
  - Incoming path 2: IF (Type = Type::" ") = False -> IF (Quantity = 0) = True -> IF ("Direct Unit Cost" = 0) = True -> IF (QtyType = QtyType::Invoicing) = True
  - Incoming path 3: IF (Type = Type::" ") = True -> IF (Quantity = 0) = False -> IF ("Direct Unit Cost" = 0) = True -> IF (QtyType = QtyType::Invoicing) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.VATRoundingDirection

CASE condition: "VAT Rounding Type"
- Source: Table4.txt:351
- Assignment provenance: no tracked prior explicit assignment found.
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

### Codeunit 396.GetIntegerPos

IF condition: No <> ''
- Source: Codeunit396.txt:468
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsDigit
- Source: Codeunit396.txt:472
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No <> '') = True
    - Unresolved incoming values: IsDigit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EndPos = 0
- Source: Codeunit396.txt:473
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No <> '') = True -> IF (IsDigit) = True
    - Unresolved incoming values: EndPos
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.ReplaceNoText

IF condition: StartPos > 1
- Source: Codeunit396.txt:434
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StartPos
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EndPos < STRLEN(No)
- Source: Codeunit396.txt:436
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True
    - Unresolved incoming values: EndPos, No
  - Incoming path 2: IF (StartPos > 1) = False
    - Unresolved incoming values: EndPos, No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FixedLength > OldLength
- Source: Codeunit396.txt:440
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = True
    - OldLength := EndPos - StartPos + 1 (source line 439)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(No)) = True
    - OldLength := EndPos - StartPos + 1 (source line 439)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = False
    - OldLength := EndPos - StartPos + 1 (source line 439)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldLength > NewLength
- Source: Codeunit396.txt:442
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 441)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 438)
      - Upstream NewNo has no tracked assignment on this path
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 441)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 438)
      - Upstream NewNo has no tracked assignment on this path
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = False -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 441)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 438)
      - Upstream NewNo has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(StartNo) + STRLEN(ZeroNo) + STRLEN(NewNo) + STRLEN(EndNo) > 20
- Source: Codeunit396.txt:444
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 443)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 443)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = False -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 443)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetGLSetup

IF condition: NOT HasGotGLSetup
- Source: Codeunit408.txt:244
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotGLSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.FillSalesTemplate

CASE condition: FieldNo
- Source: Codeunit440.txt:612
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CalledFrom
- Source: Codeunit440.txt:618
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalledFrom IN [CalledFrom::Approve,CalledFrom::Cancel,CalledFrom::Reject,CalledFrom::Delegate]
- Source: Codeunit440.txt:629
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNo IN ('4')
    - Unresolved incoming values: CalledFrom
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CreatePrepmtLines

IF condition: NOT FIND('+')
- Source: Codeunit90.txt:5256
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit90.txt:5261
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" <> 100
- Source: Codeunit90.txt:5270
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit90.txt:5271
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PrePmtTestRun
- Source: Codeunit90.txt:5296
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched
    - Unresolved incoming values: PrePmtTestRun
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt Amt to Deduct" <> 0
- Source: Codeunit90.txt:5302
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: Codeunit90.txt:5303
- Table field references:
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Bus. Posting Group [Field 1, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Prod. Posting Group [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Compress Prepayment"
- Source: Codeunit90.txt:5311
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Compress Prepayment [Field 136, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: PurchHeader."Compress Prepayment"
  - Incoming path 2: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: PurchHeader."Compress Prepayment"
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: PurchHeader."Compress Prepayment"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempLineFound
- Source: Codeunit90.txt:5317
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtPurchLine.FINDFIRST (source line 5315)
      - Upstream TempPrepmtPurchLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtPurchLine.FINDFIRST (source line 5315)
      - Upstream TempPrepmtPurchLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 3: IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtPurchLine.FINDFIRST (source line 5315)
      - Upstream TempPrepmtPurchLine.FINDFIRST has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" < TempPrepmtPurchLine."Prepayment %"
- Source: Codeunit90.txt:5326
- Table field references:
  - TempPrepmtPurchLine -> Table 39 (Purchase Line).Prepayment % [Field 109, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtPurchLine."Prepayment %"
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtPurchLine."Prepayment %"
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtPurchLine."Prepayment %"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CompleteFunctionality
- Source: Codeunit90.txt:5335
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempExtTextLine.FIND('-')
- Source: Codeunit90.txt:5362
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.MergePurchLines

IF condition: FIND('-')
- Source: Codeunit90.txt:5691
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit90.txt:5700
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
  - Incoming path 2: IF (FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.SumPurchLines2

IF condition: OldPurchLine.FINDSET
- Source: Codeunit90.txt:3812
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldPurchLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: Codeunit90.txt:3816
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Codeunit90.txt:3823
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLineQty <> 0
- Source: Codeunit90.txt:3831
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General)
    - Unresolved incoming values: PurchLineQty
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing)
    - Unresolved incoming values: PurchLineQty
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: PurchLineQty
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PurchLine.Amount <> 0) AND NOT RoundingLineInserted
- Source: Codeunit90.txt:3832
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True
    - Unresolved incoming values: PurchLine.Amount, RoundingLineInserted
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True
    - Unresolved incoming values: PurchLine.Amount, RoundingLineInserted
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True
    - Unresolved incoming values: PurchLine.Amount, RoundingLineInserted
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalPurchLine.Amount = 0
- Source: Codeunit90.txt:3833
- Table field references:
  - TotalPurchLine -> Table 39 (Purchase Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalPurchLine.Amount
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalPurchLine.Amount
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalPurchLine.Amount
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalPurchLine."VAT %" <> PurchLine."VAT %"
- Source: Codeunit90.txt:3836
- Table field references:
  - TotalPurchLine.VAT % VAT %: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = False
    - Unresolved incoming values: TotalPurchLine."VAT %", PurchLine."VAT %"
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = False
    - Unresolved incoming values: TotalPurchLine."VAT %", PurchLine."VAT %"
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = False
    - Unresolved incoming values: TotalPurchLine."VAT %", PurchLine."VAT %"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertPurchLine
- Source: Codeunit90.txt:3841
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True
    - Unresolved incoming values: InsertPurchLine
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True
    - Unresolved incoming values: InsertPurchLine
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True
    - Unresolved incoming values: InsertPurchLine
  - 47 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted
- Source: Codeunit90.txt:3845
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True
    - Unresolved incoming values: RoundingLineInserted
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastLineRetrieved AND PurchSetup."Invoice Rounding"
- Source: Codeunit90.txt:3850
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldPurchLine.NEXT = 0 (source line 3849)
      - Upstream OldPurchLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - Incoming path 2: CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldPurchLine.NEXT = 0 (source line 3849)
      - Upstream OldPurchLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldPurchLine.NEXT = 0 (source line 3849)
      - Upstream OldPurchLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 9520.CheckValidEmailAddresses

IF condition: Recipients = ''
- Source: Codeunit9520.txt:111
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Recipients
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

### Table 39.CalcTotalAmtToAssign

IF condition: PurchHeader."Prices Including VAT"
- Source: Table39.txt:4986
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.CreateTempJobJnlLine

IF condition: Type = Type::"G/L Account"
- Source: Table39.txt:4547
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GetPrices
- Source: Table39.txt:4556
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::"G/L Account") = True
    - Unresolved incoming values: GetPrices
  - Incoming path 2: IF (Type = Type::"G/L Account") = False
    - Unresolved incoming values: GetPrices
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xRec."Line No." <> 0
- Source: Table39.txt:4557
- Table field references:
  - xRec.Line No.: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::"G/L Account") = True -> IF (NOT GetPrices) = True
    - Unresolved incoming values: xRec."Line No."
  - Incoming path 2: IF (Type = Type::"G/L Account") = False -> IF (NOT GetPrices) = True
    - Unresolved incoming values: xRec."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetDate

IF condition: PurchHeader."Posting Date" <> 0D
- Source: Table39.txt:3356
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Posting Date [Field 20, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Posting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetGLSetup

IF condition: NOT GLSetupRead
- Source: Table39.txt:4321
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetItem

IF condition: Item."No." <> "No."
- Source: Table39.txt:2938
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetOverheadRateFCY

IF condition: "Prod. Order No." = ''
- Source: Table39.txt:4298
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetPurchHeader

IF condition: ("Document Type" <> PurchHeader."Document Type") OR ("Document No." <> PurchHeader."No.")
- Source: Table39.txt:2923
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
  - PurchHeader -> Table 38 (Purchase Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" = ''
- Source: Table39.txt:2925
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Document Type" <> PurchHeader."Document Type") OR ("Document No." <> PurchHeader."No.")) = True
    - Unresolved incoming values: PurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetPurchSetup

IF condition: NOT PurchSetupRead
- Source: Table39.txt:4328
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetSKU

IF condition: (SKU."Location Code" = "Location Code") AND          (SKU."Item No." = "No.") AND          (SKU."Variant Code" = "Variant Code")
- Source: Table39.txt:3461
- Table field references:
  - SKU -> Table 5700 (Stockkeeping Unit).Location Code [Field 3, Code10]
  - SKU -> Table 5700 (Stockkeeping Unit).Item No. [Field 1, Code20]
  - SKU -> Table 5700 (Stockkeeping Unit).Variant Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SKU."Location Code", SKU."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SKU.GET("Location Code","No.","Variant Code")
- Source: Table39.txt:3466
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SKU."Location Code" = "Location Code") AND          (SKU."Item No." = "No.") AND          (SKU."Va…) = True
  - Incoming path 2: IF ((SKU."Location Code" = "Location Code") AND          (SKU."Item No." = "No.") AND          (SKU."Va…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.InitOutstandingAmount

IF condition: Quantity = 0
- Source: Table39.txt:2746
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader.Status = PurchHeader.Status::Released
- Source: Table39.txt:2756
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False
    - Unresolved incoming values: PurchHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: Table39.txt:2759
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False -> IF (PurchHeader.Status = PurchHeader.Status::Released) = False
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax"
- Source: Table39.txt:2762
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False -> IF (PurchHeader.Status = PurchHeader.Status::Released) = False -> IF (PurchHeader."Prices Including VAT") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Use Tax"
- Source: Table39.txt:2763
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False -> IF (PurchHeader.Status = PurchHeader.Status::Released) = False -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Table39.txt:2784
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False -> IF (PurchHeader.Status = PurchHeader.Status::Released) = True
  - Incoming path 2: IF (Quantity = 0) = False -> IF (PurchHeader.Status = PurchHeader.Status::Released) = False -> IF (PurchHeader."Prices Including VAT") = True
  - Incoming path 3: IF (Quantity = 0) = False -> IF (PurchHeader.Status = PurchHeader.Status::Released) = False -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF ("Use Tax") = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.UpdateJobPrices

IF condition: "Receipt No." = ''
- Source: Table39.txt:4581
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.UpdateSalesCost

CASE condition: TRUE
- Source: Table39.txt:3254
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                SalesOrderLine.GET(                  SalesOrderLine."Document Type"::Order,                  "Special Order Sales No.",                  "Special Order Sales Line No.")
- Source: Table39.txt:3264
- Table field references:
  - SalesOrderLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ("Special Order Sales Line No." <> 0)
    - Unresolved incoming values: SalesOrderLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5050.CreateCustomer

IF condition: ContBusRel.FINDFIRST
- Source: Table5050.txt:907
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ContBusRel.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustomerTemplate <> ''
- Source: Table5050.txt:912
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ContBusRel.FINDFIRST) = True
    - Unresolved incoming values: CustomerTemplate
  - Incoming path 2: IF (ContBusRel.FINDFIRST) = False
    - Unresolved incoming values: CustomerTemplate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type = Type::Company
- Source: Table5050.txt:920
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF (ContBusRel.FINDFIRST) = False -> IF (CustomerTemplate <> '') = True
    - Unresolved incoming values: Type
  - Incoming path 3: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = False
    - Unresolved incoming values: Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustTemplate.Code <> ''
- Source: Table5050.txt:937
- Table field references:
  - CustTemplate -> Table 5105 (Customer Template).Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = True -> IF (Type = Type::Company) = True
    - Unresolved incoming values: CustTemplate.Code
  - Incoming path 2: IF (ContBusRel.FINDFIRST) = False -> IF (CustomerTemplate <> '') = True -> IF (Type = Type::Company) = True
    - Unresolved incoming values: CustTemplate.Code
  - Incoming path 3: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = False -> IF (Type = Type::Company) = True
    - Unresolved incoming values: CustTemplate.Code
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.FIND('-')
- Source: Table5050.txt:955
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = True -> IF (Type = Type::Company) = True -> IF (CustTemplate.Code <> '') = True
  - Incoming path 2: IF (ContBusRel.FINDFIRST) = False -> IF (CustomerTemplate <> '') = True -> IF (Type = Type::Company) = True -> IF (CustTemplate.Code <> '') = True
  - Incoming path 3: IF (ContBusRel.FINDFIRST) = True -> IF (CustomerTemplate <> '') = False -> IF (Type = Type::Company) = True -> IF (CustTemplate.Code <> '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 296 — Reminder Line | DELETE | 1 | 0 |
| Table 303 — Finance Charge Memo Line | DELETE | 1 | 0 |
| Table 352 — Default Dimension | DELETE | 1 | 0 |
| Table 37 — Sales Line | DELETE | 2 | 0 |
| Table 39 — Purchase Line | DELETE | 2 | 0 |
| Table 5050 — Contact | DELETE | 1 | 0 |
| Table 5902 — Service Line | DELETE | 1 | 0 |
| Table 904 — Assemble-to-Order Link | DELETE | 1 | 0 |
| Table 246 — Requisition Line | DELETEALL | 1 | 0 |
| Table 280 — Extended Text Line | DELETEALL | 1 | 0 |
| Table 290 — VAT Amount Line | DELETEALL | 1 | 0 |
| Table 330 — Currency Exchange Rate | DELETEALL | 1 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 7 | 0 |
| Table 352 — Default Dimension | DELETEALL | 1 | 0 |
| Table 37 — Sales Line | DELETEALL | 6 | 0 |
| Table 39 — Purchase Line | DELETEALL | 7 | 0 |
| Table 43 — Purch. Comment Line | DELETEALL | 2 | 0 |
| Table 44 — Sales Comment Line | DELETEALL | 1 | 0 |
| Table 454 — Approval Entry | DELETEALL | 1 | 0 |
| Table 455 — Approval Comment Line | DELETEALL | 1 | 0 |
| Table 456 — Posted Approval Entry | DELETEALL | 1 | 0 |
| Table 457 — Posted Approval Comment Line | DELETEALL | 1 | 0 |
| Table 480 — Dimension Set Entry | DELETEALL | 1 | 0 |
| Table 50004 — Proforma Inv. Line | DELETEALL | 1 | 1 |
| Table 5051 — Contact Alt. Address | DELETEALL | 1 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | DELETEALL | 1 | 0 |
| Table 5054 — Contact Business Relation | DELETEALL | 1 | 0 |
| Table 5056 — Contact Mailing Group | DELETEALL | 1 | 0 |
| Table 5058 — Contact Industry Group | DELETEALL | 1 | 0 |
| Table 5060 — Contact Web Source | DELETEALL | 1 | 0 |
| Table 5061 — Rlshp. Mgt. Comment Line | DELETEALL | 1 | 0 |
| Table 5067 — Contact Job Responsibility | DELETEALL | 1 | 0 |
| Table 5089 — Contact Profile Answer | DELETEALL | 1 | 0 |
| Table 5100 — Communication Method | DELETEALL | 1 | 0 |
| Table 5741 — Transfer Line | DELETEALL | 1 | 1 |
| Table 5765 — Warehouse Request | DELETEALL | 3 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | DELETEALL | 3 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | DELETEALL | 2 | 0 |
| Table 1022 — Job Planning Line Invoice | INSERT | 1 | 0 |
| Table 110 — Sales Shipment Header | INSERT | 1 | 0 |
| Table 111 — Sales Shipment Line | INSERT | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | INSERT | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | INSERT | 2 | 0 |
| Table 122 — Purch. Inv. Header | INSERT | 3 | 0 |
| Table 123 — Purch. Inv. Line | INSERT | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | INSERT | 3 | 0 |
| Table 125 — Purch. Cr. Memo Line | INSERT | 3 | 0 |
| Table 18 — Customer | INSERT | 1 | 0 |
| Table 23 — Vendor | INSERT | 1 | 0 |
| Table 246 — Requisition Line | INSERT | 1 | 0 |
| Table 270 — Bank Account | INSERT | 1 | 0 |
| Table 280 — Extended Text Line | INSERT | 1 | 0 |
| Table 290 — VAT Amount Line | INSERT | 1 | 0 |
| Table 296 — Reminder Line | INSERT | 1 | 0 |
| Table 303 — Finance Charge Memo Line | INSERT | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 1 | 0 |
| Table 337 — Reservation Entry | INSERT | 3 | 0 |
| Table 352 — Default Dimension | INSERT | 3 | 1 |
| Table 37 — Sales Line | INSERT | 10 | 0 |
| Table 38 — Purchase Header | INSERT | 1 | 0 |
| Table 39 — Purchase Line | INSERT | 15 | 0 |
| Table 43 — Purch. Comment Line | INSERT | 1 | 0 |
| Table 44 — Sales Comment Line | INSERT | 1 | 0 |
| Table 453 — Approval Code | INSERT | 1 | 0 |
| Table 454 — Approval Entry | INSERT | 1 | 0 |
| Table 455 — Approval Comment Line | INSERT | 1 | 0 |
| Table 456 — Posted Approval Entry | INSERT | 1 | 0 |
| Table 457 — Posted Approval Comment Line | INSERT | 1 | 0 |
| Table 458 — Overdue Notification Entry | INSERT | 1 | 0 |
| Table 464 — Approval Templates | INSERT | 14 | 0 |
| Table 480 — Dimension Set Entry | INSERT | 2 | 0 |
| Table 50004 — Proforma Inv. Line | INSERT | 1 | 1 |
| Table 5054 — Contact Business Relation | INSERT | 3 | 0 |
| Table 5741 — Transfer Line | INSERT | 1 | 1 |
| Table 5765 — Warehouse Request | INSERT | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | INSERT | 2 | 0 |
| Table 5902 — Service Line | INSERT | 1 | 0 |
| Table 5964 — Service Contract Line | INSERT | 1 | 0 |
| Table 6507 — Item Entry Relation | INSERT | 3 | 0 |
| Table 6508 — Value Entry Relation | INSERT | 1 | 0 |
| Table 6650 — Return Shipment Header | INSERT | 2 | 0 |
| Table 6651 — Return Shipment Line | INSERT | 2 | 0 |
| Table 901 — Assembly Line | INSERT | 1 | 0 |
| Table 904 — Assemble-to-Order Link | INSERT | 1 | 0 |
| Table 1003 — Job Planning Line | MODIFY | 1 | 0 |
| Table 122 — Purch. Inv. Header | MODIFY | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | MODIFY | 1 | 0 |
| Table 17 — G/L Entry | MODIFY | 1 | 1 |
| Table 18 — Customer | MODIFY | 4 | 1 |
| Table 23 — Vendor | MODIFY | 1 | 0 |
| Table 290 — VAT Amount Line | MODIFY | 4 | 0 |
| Table 309 — No. Series Line | MODIFY | 3 | 1 |
| Table 336 — Tracking Specification | MODIFY | 1 | 0 |
| Table 337 — Reservation Entry | MODIFY | 1 | 0 |
| Table 352 — Default Dimension | MODIFY | 2 | 1 |
| Table 36 — Sales Header | MODIFY | 7 | 0 |
| Table 37 — Sales Line | MODIFY | 14 | 0 |
| Table 38 — Purchase Header | MODIFY | 2 | 0 |
| Table 39 — Purchase Line | MODIFY | 9 | 0 |
| Table 420 — Handled IC Inbox Trans. | MODIFY | 1 | 0 |
| Table 454 — Approval Entry | MODIFY | 7 | 0 |
| Table 50003 — Proforma Inv. Header | MODIFY | 2 | 1 |
| Table 5050 — Contact | MODIFY | 1 | 0 |
| Table 5065 — Interaction Log Entry | MODIFY | 1 | 0 |
| Table 5080 — To-do | MODIFY | 1 | 0 |
| Table 5092 — Opportunity | MODIFY | 4 | 0 |
| Table 5740 — Transfer Header | MODIFY | 3 | 1 |
| Table 5741 — Transfer Line | MODIFY | 1 | 1 |
| Table 5765 — Warehouse Request | MODIFY | 2 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | MODIFY | 4 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | MODIFY | 1 | 0 |
| Table 6651 — Return Shipment Line | MODIFY | 1 | 0 |
| Table 900 — Assembly Header | MODIFY | 1 | 0 |
| Table 901 — Assembly Line | MODIFY | 1 | 0 |
| Table 36 — Sales Header | MODIFYALL | 1 | 0 |
| Table 37 — Sales Line | MODIFYALL | 3 | 0 |
| Table 39 — Purchase Line | MODIFYALL | 1 | 0 |
| Table 5065 — Interaction Log Entry | MODIFYALL | 3 | 0 |
| Table 5080 — To-do | MODIFYALL | 3 | 0 |
| Table 5092 — Opportunity | MODIFYALL | 3 | 0 |
| Table 5093 — Opportunity Entry | MODIFYALL | 2 | 0 |
| Table 1003 — Job Planning Line | READ | 12 | 0 |
| Table 110 — Sales Shipment Header | READ | 7 | 1 |
| Table 111 — Sales Shipment Line | READ | 9 | 0 |
| Table 112 — Sales Invoice Header | READ | 11 | 0 |
| Table 113 — Sales Invoice Line | READ | 9 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 5 | 0 |
| Table 115 — Sales Cr.Memo Line | READ | 9 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 6 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 20 | 0 |
| Table 122 — Purch. Inv. Header | READ | 15 | 0 |
| Table 123 — Purch. Inv. Line | READ | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 6 | 0 |
| Table 125 — Purch. Cr. Memo Line | READ | 3 | 0 |
| Table 13 — Salesperson/Purchaser | READ | 4 | 1 |
| Table 14 — Location | READ | 10 | 1 |
| Table 15 — G/L Account | READ | 19 | 1 |
| Table 156 — Resource | READ | 2 | 0 |
| Table 167 — Job | READ | 2 | 0 |
| Table 17 — G/L Entry | READ | 4 | 1 |
| Table 173 — Standard Purchase Code | READ | 5 | 0 |
| Table 174 — Standard Purchase Line | READ | 3 | 0 |
| Table 175 — Standard Vendor Purchase Code | READ | 3 | 0 |
| Table 18 — Customer | READ | 32 | 1 |
| Table 2000000120 — User | READ | 4 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 206 — Res. Journal Template | READ | 2 | 0 |
| Table 207 — Res. Journal Line | READ | 2 | 0 |
| Table 209 — Job Journal Template | READ | 2 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 49 | 0 |
| Table 210 — Job Journal Line | READ | 2 | 0 |
| Table 222 — Ship-to Address | READ | 2 | 0 |
| Table 225 — Post Code | READ | 2 | 1 |
| Table 23 — Vendor | READ | 13 | 1 |
| Table 230 — Source Code | READ | 1 | 0 |
| Table 232 — Gen. Journal Batch | READ | 1 | 0 |
| Table 233 — Item Journal Batch | READ | 1 | 0 |
| Table 236 — Res. Journal Batch | READ | 1 | 0 |
| Table 237 — Job Journal Batch | READ | 1 | 0 |
| Table 24 — Vendor Invoice Disc. | READ | 2 | 0 |
| Table 242 — Source Code Setup | READ | 4 | 0 |
| Table 246 — Requisition Line | READ | 5 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 35 | 0 |
| Table 252 — General Posting Setup | READ | 4 | 0 |
| Table 255 — VAT Statement Template | READ | 2 | 0 |
| Table 256 — VAT Statement Line | READ | 2 | 0 |
| Table 257 — VAT Statement Name | READ | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | READ | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | READ | 3 | 0 |
| Table 27 — Item | READ | 19 | 1 |
| Table 270 — Bank Account | READ | 2 | 0 |
| Table 273 — Bank Acc. Reconciliation | READ | 1 | 0 |
| Table 279 — Extended Text Header | READ | 52 | 0 |
| Table 280 — Extended Text Line | READ | 6 | 0 |
| Table 289 — Payment Method | READ | 1 | 0 |
| Table 290 — VAT Amount Line | READ | 3 | 0 |
| Table 295 — Reminder Header | READ | 1 | 0 |
| Table 296 — Reminder Line | READ | 6 | 0 |
| Table 3 — Payment Terms | READ | 5 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 302 — Finance Charge Memo Header | READ | 1 | 0 |
| Table 303 — Finance Charge Memo Line | READ | 6 | 0 |
| Table 308 — No. Series | READ | 21 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 10 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 35 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 14 | 1 |
| Table 313 — Inventory Setup | READ | 7 | 1 |
| Table 319 — Tax Area Line | READ | 12 | 0 |
| Table 32 — Item Ledger Entry | READ | 44 | 1 |
| Table 322 — Tax Detail | READ | 27 | 0 |
| Table 323 — VAT Business Posting Group | READ | 6 | 1 |
| Table 325 — VAT Posting Setup | READ | 9 | 1 |
| Table 330 — Currency Exchange Rate | READ | 1 | 0 |
| Table 336 — Tracking Specification | READ | 2 | 0 |
| Table 337 — Reservation Entry | READ | 52 | 0 |
| Table 339 — Item Application Entry | READ | 10 | 0 |
| Table 349 — Dimension Value | READ | 4 | 1 |
| Table 351 — Dimension Value Combination | READ | 1 | 0 |
| Table 352 — Default Dimension | READ | 36 | 1 |
| Table 36 — Sales Header | READ | 58 | 1 |
| Table 37 — Sales Line | READ | 223 | 1 |
| Table 38 — Purchase Header | READ | 41 | 0 |
| Table 39 — Purchase Line | READ | 289 | 1 |
| Table 4 — Currency | READ | 12 | 0 |
| Table 409 — SMTP Mail Setup | READ | 2 | 0 |
| Table 410 — IC G/L Account | READ | 2 | 0 |
| Table 413 — IC Partner | READ | 4 | 0 |
| Table 420 — Handled IC Inbox Trans. | READ | 6 | 0 |
| Table 43 — Purch. Comment Line | READ | 14 | 0 |
| Table 436 — IC Inbox Purchase Header | READ | 6 | 0 |
| Table 44 — Sales Comment Line | READ | 6 | 0 |
| Table 452 — Approval Setup | READ | 15 | 0 |
| Table 453 — Approval Code | READ | 3 | 0 |
| Table 454 — Approval Entry | READ | 75 | 0 |
| Table 455 — Approval Comment Line | READ | 30 | 0 |
| Table 456 — Posted Approval Entry | READ | 3 | 0 |
| Table 457 — Posted Approval Comment Line | READ | 3 | 0 |
| Table 464 — Approval Templates | READ | 29 | 0 |
| Table 465 — Additional Approvers | READ | 7 | 0 |
| Table 480 — Dimension Set Entry | READ | 39 | 1 |
| Table 50004 — Proforma Inv. Line | READ | 6 | 1 |
| Table 50022 — KPC Zone | READ | 4 | 1 |
| Table 5050 — Contact | READ | 48 | 0 |
| Table 5051 — Contact Alt. Address | READ | 2 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | READ | 12 | 0 |
| Table 5054 — Contact Business Relation | READ | 61 | 0 |
| Table 5056 — Contact Mailing Group | READ | 1 | 0 |
| Table 5058 — Contact Industry Group | READ | 1 | 0 |
| Table 5060 — Contact Web Source | READ | 1 | 0 |
| Table 5061 — Rlshp. Mgt. Comment Line | READ | 3 | 0 |
| Table 5065 — Interaction Log Entry | READ | 17 | 0 |
| Table 5067 — Contact Job Responsibility | READ | 1 | 0 |
| Table 5069 — Salutation Formula | READ | 1 | 0 |
| Table 5077 — Segment Line | READ | 6 | 0 |
| Table 5079 — Marketing Setup | READ | 13 | 0 |
| Table 5080 — To-do | READ | 22 | 0 |
| Table 5089 — Contact Profile Answer | READ | 1 | 0 |
| Table 5092 — Opportunity | READ | 28 | 0 |
| Table 5093 — Opportunity Entry | READ | 6 | 0 |
| Table 5100 — Communication Method | READ | 1 | 0 |
| Table 5105 — Customer Template | READ | 10 | 0 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5600 — Fixed Asset | READ | 5 | 0 |
| Table 5603 — FA Setup | READ | 2 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5619 — FA Journal Template | READ | 2 | 0 |
| Table 5620 — FA Journal Batch | READ | 1 | 0 |
| Table 5621 — FA Journal Line | READ | 2 | 0 |
| Table 5633 — Insurance Journal Template | READ | 2 | 0 |
| Table 5634 — Insurance Journal Batch | READ | 1 | 0 |
| Table 5635 — Insurance Journal Line | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5714 — Responsibility Center | READ | 7 | 1 |
| Table 5717 — Item Cross Reference | READ | 12 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 7 | 1 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 1 |
| Table 5747 — Transfer Receipt Line | READ | 8 | 1 |
| Table 5765 — Warehouse Request | READ | 27 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 5 | 0 |
| Table 5769 — Warehouse Setup | READ | 3 | 1 |
| Table 5790 — Shipping Agent Services | READ | 1 | 0 |
| Table 5800 — Item Charge | READ | 2 | 0 |
| Table 5802 — Value Entry | READ | 8 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 67 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 22 | 0 |
| Table 5814 — Inventory Period | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 3 | 0 |
| Table 5902 — Service Line | READ | 11 | 0 |
| Table 5905 — Service Cost | READ | 2 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 5940 — Service Item | READ | 1 | 0 |
| Table 5964 — Service Contract Line | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 2 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 6650 — Return Shipment Header | READ | 6 | 0 |
| Table 6651 — Return Shipment Line | READ | 15 | 0 |
| Table 6660 — Return Receipt Header | READ | 3 | 0 |
| Table 6661 — Return Receipt Line | READ | 8 | 0 |
| Table 7 — Standard Text | READ | 2 | 0 |
| Table 7301 — Warehouse Employee | READ | 6 | 1 |
| Table 7309 — Warehouse Journal Template | READ | 2 | 0 |
| Table 7310 — Warehouse Journal Batch | READ | 1 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 2 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 26 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 19 | 0 |
| Table 7601 — Base Calendar Change | READ | 4 | 1 |
| Table 77 — Report Selections | READ | 3 | 0 |
| Table 79 — Company Information | READ | 5 | 1 |
| Table 80 — Gen. Journal Template | READ | 2 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 81 — Gen. Journal Line | READ | 2 | 0 |
| Table 82 — Item Journal Template | READ | 2 | 0 |
| Table 829 — DO Payment Trans. Log Entry | READ | 4 | 0 |
| Table 83 — Item Journal Line | READ | 2 | 0 |
| Table 9 — Country/Region | READ | 2 | 1 |
| Table 900 — Assembly Header | READ | 2 | 0 |
| Table 901 — Assembly Line | READ | 8 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 6 | 0 |
| Table 91 — User Setup | READ | 80 | 1 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 92 — Customer Posting Group | READ | 2 | 1 |
| Table 93 — Vendor Posting Group | READ | 3 | 0 |
| Table 98 — General Ledger Setup | READ | 12 | 0 |
| Table 99 — Item Vendor | READ | 2 | 0 |
| Table 99000754 — Work Center | READ | 1 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 2 | 0 |
| Table 113 — Sales Invoice Line | REF | 1 | 0 |
| Table 115 — Sales Cr.Memo Line | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 1 | 0 |
| Table 122 — Purch. Inv. Header | REF | 1 | 0 |
| Table 123 — Purch. Inv. Line | REF | 2 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 11 | 1 |
| Table 15 — G/L Account | REF | 8 | 0 |
| Table 152 — Resource Group | REF | 1 | 0 |
| Table 156 — Resource | REF | 5 | 0 |
| Table 167 — Job | REF | 13 | 0 |
| Table 18 — Customer | REF | 9 | 0 |
| Table 23 — Vendor | REF | 5 | 0 |
| Table 27 — Item | REF | 5 | 0 |
| Table 270 — Bank Account | REF | 2 | 0 |
| Table 36 — Sales Header | REF | 15 | 0 |
| Table 360 — Dimension Buffer | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 8 | 0 |
| Table 38 — Purchase Header | REF | 12 | 0 |
| Table 39 — Purchase Line | REF | 24 | 0 |
| Table 413 — IC Partner | REF | 2 | 0 |
| Table 5050 — Contact | REF | 2 | 0 |
| Table 5071 — Campaign | REF | 9 | 0 |
| Table 5105 — Customer Template | REF | 8 | 0 |
| Table 5200 — Employee | REF | 1 | 0 |
| Table 5600 — Fixed Asset | REF | 3 | 0 |
| Table 5628 — Insurance | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 15 | 0 |
| Table 5723 — Product Group | REF | 1 | 1 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5800 — Item Charge | REF | 2 | 0 |
| Table 5903 — Service Order Type | REF | 1 | 0 |
| Table 5904 — Service Item Group | REF | 1 | 0 |
| Table 5905 — Service Cost | REF | 1 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5965 — Service Contract Header | REF | 1 | 0 |
| Table 5968 — Service Contract Template | REF | 1 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6651 — Return Shipment Line | REF | 1 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 849 — Cash Flow Manual Revenue | REF | 1 | 0 |
| Table 850 — Cash Flow Manual Expense | REF | 1 | 0 |
| Table 99000754 — Work Center | REF | 7 | 0 |
| Table 10 — Shipment Method | RELATION | 1 | 0 |
| Table 1001 — Job Task | RELATION | 1 | 0 |
| Table 110 — Sales Shipment Header | RELATION | 1 | 0 |
| Table 112 — Sales Invoice Header | RELATION | 2 | 0 |
| Table 114 — Sales Cr.Memo Header | RELATION | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | RELATION | 1 | 0 |
| Table 130 — Incoming Document | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 9 | 0 |
| Table 15 — G/L Account | RELATION | 14 | 0 |
| Table 156 — Resource | RELATION | 1 | 0 |
| Table 167 — Job | RELATION | 3 | 0 |
| Table 173 — Standard Purchase Code | RELATION | 2 | 0 |
| Table 18 — Customer | RELATION | 9 | 0 |
| Table 2000000006 — Company | RELATION | 1 | 0 |
| Table 204 — Unit of Measure | RELATION | 2 | 0 |
| Table 222 — Ship-to Address | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 10 | 0 |
| Table 23 — Vendor | RELATION | 4 | 0 |
| Table 231 — Reason Code | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 2 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 258 — Transaction Type | RELATION | 2 | 0 |
| Table 259 — Transport Method | RELATION | 2 | 0 |
| Table 27 — Item | RELATION | 19 | 0 |
| Table 270 — Bank Account | RELATION | 1 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 2 | 0 |
| Table 284 — Area | RELATION | 2 | 0 |
| Table 285 — Transaction Specification | RELATION | 2 | 0 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 8 | 0 |
| Table 318 — Tax Area | RELATION | 3 | 0 |
| Table 321 — Tax Group | RELATION | 2 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 2 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 1 | 0 |
| Table 340 — Customer Discount Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 11 | 0 |
| Table 349 — Dimension Value | RELATION | 11 | 0 |
| Table 36 — Sales Header | RELATION | 2 | 0 |
| Table 37 — Sales Line | RELATION | 2 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 5 | 0 |
| Table 413 — IC Partner | RELATION | 3 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 3 | 0 |
| Table 5050 — Contact | RELATION | 8 | 0 |
| Table 5068 — Salutation | RELATION | 1 | 0 |
| Table 5070 — Organizational Level | RELATION | 1 | 0 |
| Table 5071 — Campaign | RELATION | 2 | 0 |
| Table 5083 — Team | RELATION | 1 | 0 |
| Table 5090 — Sales Cycle | RELATION | 1 | 0 |
| Table 5091 — Sales Cycle Stage | RELATION | 1 | 0 |
| Table 5092 — Opportunity | RELATION | 2 | 0 |
| Table 5094 — Close Opportunity Code | RELATION | 1 | 0 |
| Table 5105 — Customer Template | RELATION | 2 | 0 |
| Table 5401 — Item Variant | RELATION | 2 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 3 | 0 |
| Table 5405 — Production Order | RELATION | 1 | 0 |
| Table 5406 — Prod. Order Line | RELATION | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 3 | 0 |
| Table 5606 — FA Posting Group | RELATION | 1 | 0 |
| Table 5611 — Depreciation Book | RELATION | 2 | 0 |
| Table 5626 — Maintenance | RELATION | 1 | 0 |
| Table 5628 — Insurance | RELATION | 1 | 0 |
| Table 5714 — Responsibility Center | RELATION | 2 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 0 |
| Table 5723 — Product Group | RELATION | 1 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 1 | 0 |
| Table 5800 — Item Charge | RELATION | 2 | 0 |
| Table 6 — Customer Price Group | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 5 | 1 |
| Table 6660 — Return Receipt Header | RELATION | 1 | 0 |
| Table 7 — Standard Text | RELATION | 2 | 0 |
| Table 7302 — Bin Content | RELATION | 2 | 0 |
| Table 7354 — Bin | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 2 | 0 |
| Table 827 — DO Payment Credit Card | RELATION | 1 | 0 |
| Table 91 — User Setup | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 99000754 — Work Center | RELATION | 1 | 0 |
| Table 99000763 — Routing Header | RELATION | 1 | 0 |
| Table 175 — Standard Vendor Purchase Code | SOURCE | 1 | 0 |
| Table 312 — Purchases & Payables Setup | SOURCE | 1 | 0 |
| Table 38 — Purchase Header | SOURCE | 3 | 0 |
| Table 39 — Purchase Line | SOURCE | 1 | 0 |
| Table 454 — Approval Entry | SOURCE | 1 | 0 |
| Table 18 — Customer | VALIDATE | 1 | 0 |
| Table 309 — No. Series Line | VALIDATE | 2 | 1 |
| Table 352 — Default Dimension | VALIDATE | 8 | 0 |
| Table 37 — Sales Line | VALIDATE | 63 | 0 |
| Table 38 — Purchase Header | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 50 | 0 |
| Table 50004 — Proforma Inv. Line | VALIDATE | 28 | 1 |
| Table 5050 — Contact | VALIDATE | 1 | 0 |
| Table 5092 — Opportunity | VALIDATE | 1 | 0 |
| Table 5740 — Transfer Header | VALIDATE | 28 | 1 |
| Table 5741 — Transfer Line | VALIDATE | 2 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | VALIDATE | 1 | 0 |
| Table 900 — Assembly Header | VALIDATE | 1 | 0 |
| Table 901 — Assembly Line | VALIDATE | 10 | 0 |
| Table 1003 — Job Planning Line | VAR | 4 | 0 |
| Table 1022 — Job Planning Line Invoice | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 9 | 0 |
| Table 111 — Sales Shipment Line | VAR | 10 | 0 |
| Table 112 — Sales Invoice Header | VAR | 8 | 0 |
| Table 113 — Sales Invoice Line | VAR | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 6 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 7 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 14 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 11 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 4 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 9 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 3 | 0 |
| Table 13 — Salesperson/Purchaser | VAR | 1 | 1 |
| Table 130 — Incoming Document | VAR | 2 | 0 |
| Table 14 — Location | VAR | 7 | 0 |
| Table 15 — G/L Account | VAR | 13 | 0 |
| Table 156 — Resource | VAR | 1 | 0 |
| Table 167 — Job | VAR | 2 | 0 |
| Table 17 — G/L Entry | VAR | 1 | 0 |
| Table 173 — Standard Purchase Code | VAR | 5 | 0 |
| Table 174 — Standard Purchase Line | VAR | 2 | 0 |
| Table 175 — Standard Vendor Purchase Code | VAR | 4 | 0 |
| Table 18 — Customer | VAR | 21 | 0 |
| Table 2000000120 — User | VAR | 2 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 206 — Res. Journal Template | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 2 | 0 |
| Table 209 — Job Journal Template | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 8 | 0 |
| Table 210 — Job Journal Line | VAR | 2 | 0 |
| Table 222 — Ship-to Address | VAR | 2 | 0 |
| Table 225 — Post Code | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 10 | 1 |
| Table 230 — Source Code | VAR | 1 | 0 |
| Table 232 — Gen. Journal Batch | VAR | 1 | 0 |
| Table 233 — Item Journal Batch | VAR | 1 | 0 |
| Table 236 — Res. Journal Batch | VAR | 1 | 0 |
| Table 237 — Job Journal Batch | VAR | 1 | 0 |
| Table 24 — Vendor Invoice Disc. | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 3 | 0 |
| Table 246 — Requisition Line | VAR | 1 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 7 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 2 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 3 | 0 |
| Table 255 — VAT Statement Template | VAR | 1 | 0 |
| Table 256 — VAT Statement Line | VAR | 2 | 0 |
| Table 257 — VAT Statement Name | VAR | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | VAR | 2 | 0 |
| Table 27 — Item | VAR | 16 | 1 |
| Table 270 — Bank Account | VAR | 3 | 0 |
| Table 273 — Bank Acc. Reconciliation | VAR | 2 | 0 |
| Table 279 — Extended Text Header | VAR | 7 | 0 |
| Table 280 — Extended Text Line | VAR | 1 | 0 |
| Table 289 — Payment Method | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | VAR | 3 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 296 — Reminder Line | VAR | 5 | 0 |
| Table 3 — Payment Terms | VAR | 5 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 302 — Finance Charge Memo Header | VAR | 1 | 0 |
| Table 303 — Finance Charge Memo Line | VAR | 5 | 0 |
| Table 308 — No. Series | VAR | 7 | 0 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 2 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 10 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 12 | 1 |
| Table 313 — Inventory Setup | VAR | 5 | 1 |
| Table 318 — Tax Area | VAR | 1 | 0 |
| Table 319 — Tax Area Line | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 25 | 0 |
| Table 322 — Tax Detail | VAR | 2 | 0 |
| Table 323 — VAT Business Posting Group | VAR | 1 | 1 |
| Table 325 — VAT Posting Setup | VAR | 7 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 7 | 0 |
| Table 336 — Tracking Specification | VAR | 9 | 0 |
| Table 337 — Reservation Entry | VAR | 10 | 0 |
| Table 339 — Item Application Entry | VAR | 6 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 351 — Dimension Value Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 5 | 0 |
| Table 36 — Sales Header | VAR | 98 | 0 |
| Table 37 — Sales Line | VAR | 100 | 0 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 118 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 173 | 0 |
| Table 4 — Currency | VAR | 13 | 0 |
| Table 409 — SMTP Mail Setup | VAR | 3 | 0 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 3 | 0 |
| Table 420 — Handled IC Inbox Trans. | VAR | 1 | 0 |
| Table 43 — Purch. Comment Line | VAR | 4 | 0 |
| Table 436 — IC Inbox Purchase Header | VAR | 1 | 0 |
| Table 44 — Sales Comment Line | VAR | 4 | 0 |
| Table 452 — Approval Setup | VAR | 19 | 0 |
| Table 453 — Approval Code | VAR | 3 | 0 |
| Table 454 — Approval Entry | VAR | 40 | 0 |
| Table 455 — Approval Comment Line | VAR | 8 | 0 |
| Table 456 — Posted Approval Entry | VAR | 2 | 0 |
| Table 457 — Posted Approval Comment Line | VAR | 2 | 0 |
| Table 458 — Overdue Notification Entry | VAR | 1 | 0 |
| Table 464 — Approval Templates | VAR | 15 | 0 |
| Table 465 — Additional Approvers | VAR | 1 | 0 |
| Table 472 — Job Queue Entry | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 5 | 1 |
| Table 49 — Invoice Post. Buffer | VAR | 1 | 0 |
| Table 50003 — Proforma Inv. Header | VAR | 7 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 4 | 1 |
| Table 50022 — KPC Zone | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 23 | 0 |
| Table 5051 — Contact Alt. Address | VAR | 2 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | VAR | 3 | 0 |
| Table 5054 — Contact Business Relation | VAR | 13 | 0 |
| Table 5056 — Contact Mailing Group | VAR | 1 | 0 |
| Table 5058 — Contact Industry Group | VAR | 1 | 0 |
| Table 5060 — Contact Web Source | VAR | 1 | 0 |
| Table 5061 — Rlshp. Mgt. Comment Line | VAR | 1 | 0 |
| Table 5065 — Interaction Log Entry | VAR | 3 | 0 |
| Table 5067 — Contact Job Responsibility | VAR | 1 | 0 |
| Table 5069 — Salutation Formula | VAR | 1 | 0 |
| Table 5077 — Segment Line | VAR | 2 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5080 — To-do | VAR | 3 | 0 |
| Table 5089 — Contact Profile Answer | VAR | 1 | 0 |
| Table 5092 — Opportunity | VAR | 7 | 0 |
| Table 5093 — Opportunity Entry | VAR | 1 | 0 |
| Table 5100 — Communication Method | VAR | 3 | 0 |
| Table 5105 — Customer Template | VAR | 7 | 0 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 3 | 0 |
| Table 5603 — FA Setup | VAR | 2 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5619 — FA Journal Template | VAR | 1 | 0 |
| Table 5620 — FA Journal Batch | VAR | 1 | 0 |
| Table 5621 — FA Journal Line | VAR | 2 | 0 |
| Table 5633 — Insurance Journal Template | VAR | 1 | 0 |
| Table 5634 — Insurance Journal Batch | VAR | 1 | 0 |
| Table 5635 — Insurance Journal Line | VAR | 2 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5714 — Responsibility Center | VAR | 5 | 1 |
| Table 5717 — Item Cross Reference | VAR | 4 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 5 | 1 |
| Table 5741 — Transfer Line | VAR | 3 | 1 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 1 |
| Table 5747 — Transfer Receipt Line | VAR | 3 | 1 |
| Table 5765 — Warehouse Request | VAR | 4 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 3 | 1 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5800 — Item Charge | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 3 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 11 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 6 | 0 |
| Table 5814 — Inventory Period | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 3 | 0 |
| Table 5902 — Service Line | VAR | 6 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 5964 — Service Contract Line | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 3 | 0 |
| Table 6502 — Item Tracking Code | VAR | 1 | 0 |
| Table 6507 — Item Entry Relation | VAR | 4 | 0 |
| Table 6508 — Value Entry Relation | VAR | 1 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 8 | 0 |
| Table 6651 — Return Shipment Line | VAR | 8 | 0 |
| Table 6660 — Return Receipt Header | VAR | 5 | 0 |
| Table 6661 — Return Receipt Line | VAR | 6 | 0 |
| Table 7 — Standard Text | VAR | 2 | 0 |
| Table 7301 — Warehouse Employee | VAR | 2 | 1 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7310 — Warehouse Journal Batch | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 3 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 2 | 0 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 2 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7601 — Base Calendar Change | VAR | 1 | 1 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 780 — Certificate of Supply | VAR | 2 | 0 |
| Table 79 — Company Information | VAR | 2 | 0 |
| Table 80 — Gen. Journal Template | VAR | 1 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 6 | 0 |
| Table 82 — Item Journal Template | VAR | 1 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 2 | 0 |
| Table 829 — DO Payment Trans. Log Entry | VAR | 6 | 0 |
| Table 83 — Item Journal Line | VAR | 10 | 0 |
| Table 9 — Country/Region | VAR | 2 | 1 |
| Table 900 — Assembly Header | VAR | 14 | 0 |
| Table 901 — Assembly Line | VAR | 6 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 7 | 0 |
| Table 91 — User Setup | VAR | 22 | 1 |
| Table 910 — Posted Assembly Header | VAR | 5 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 92 — Customer Posting Group | VAR | 2 | 0 |
| Table 93 — Vendor Posting Group | VAR | 3 | 0 |
| Table 9500 — Email Item | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 9 | 0 |
| Table 99 — Item Vendor | VAR | 2 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 1003 — Job Planning Line | WRITE | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | WRITE | 1 | 0 |
| Table 110 — Sales Shipment Header | WRITE | 1 | 0 |
| Table 111 — Sales Shipment Line | WRITE | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | WRITE | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | WRITE | 2 | 0 |
| Table 122 — Purch. Inv. Header | WRITE | 4 | 0 |
| Table 123 — Purch. Inv. Line | WRITE | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | WRITE | 4 | 0 |
| Table 125 — Purch. Cr. Memo Line | WRITE | 3 | 0 |
| Table 17 — G/L Entry | WRITE | 1 | 1 |
| Table 18 — Customer | WRITE | 5 | 1 |
| Table 23 — Vendor | WRITE | 2 | 0 |
| Table 246 — Requisition Line | WRITE | 2 | 0 |
| Table 270 — Bank Account | WRITE | 1 | 0 |
| Table 280 — Extended Text Line | WRITE | 2 | 0 |
| Table 290 — VAT Amount Line | WRITE | 6 | 0 |
| Table 296 — Reminder Line | WRITE | 2 | 0 |
| Table 303 — Finance Charge Memo Line | WRITE | 2 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 2 | 0 |
| Table 337 — Reservation Entry | WRITE | 11 | 0 |
| Table 352 — Default Dimension | WRITE | 7 | 1 |
| Table 36 — Sales Header | WRITE | 8 | 0 |
| Table 37 — Sales Line | WRITE | 35 | 0 |
| Table 38 — Purchase Header | WRITE | 3 | 0 |
| Table 39 — Purchase Line | WRITE | 34 | 0 |
| Table 420 — Handled IC Inbox Trans. | WRITE | 1 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 3 | 0 |
| Table 44 — Sales Comment Line | WRITE | 2 | 0 |
| Table 453 — Approval Code | WRITE | 1 | 0 |
| Table 454 — Approval Entry | WRITE | 9 | 0 |
| Table 455 — Approval Comment Line | WRITE | 2 | 0 |
| Table 456 — Posted Approval Entry | WRITE | 2 | 0 |
| Table 457 — Posted Approval Comment Line | WRITE | 2 | 0 |
| Table 458 — Overdue Notification Entry | WRITE | 1 | 0 |
| Table 464 — Approval Templates | WRITE | 14 | 0 |
| Table 480 — Dimension Set Entry | WRITE | 3 | 0 |
| Table 50003 — Proforma Inv. Header | WRITE | 2 | 1 |
| Table 50004 — Proforma Inv. Line | WRITE | 2 | 1 |
| Table 5050 — Contact | WRITE | 2 | 0 |
| Table 5051 — Contact Alt. Address | WRITE | 1 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | WRITE | 1 | 0 |
| Table 5054 — Contact Business Relation | WRITE | 4 | 0 |
| Table 5056 — Contact Mailing Group | WRITE | 1 | 0 |
| Table 5058 — Contact Industry Group | WRITE | 1 | 0 |
| Table 5060 — Contact Web Source | WRITE | 1 | 0 |
| Table 5061 — Rlshp. Mgt. Comment Line | WRITE | 1 | 0 |
| Table 5065 — Interaction Log Entry | WRITE | 4 | 0 |
| Table 5067 — Contact Job Responsibility | WRITE | 1 | 0 |
| Table 5080 — To-do | WRITE | 4 | 0 |
| Table 5089 — Contact Profile Answer | WRITE | 1 | 0 |
| Table 5092 — Opportunity | WRITE | 7 | 0 |
| Table 5093 — Opportunity Entry | WRITE | 2 | 0 |
| Table 5100 — Communication Method | WRITE | 1 | 0 |
| Table 5740 — Transfer Header | WRITE | 3 | 1 |
| Table 5741 — Transfer Line | WRITE | 3 | 1 |
| Table 5765 — Warehouse Request | WRITE | 6 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | WRITE | 7 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 5 | 0 |
| Table 5902 — Service Line | WRITE | 2 | 0 |
| Table 5964 — Service Contract Line | WRITE | 1 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 3 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6650 — Return Shipment Header | WRITE | 2 | 0 |
| Table 6651 — Return Shipment Line | WRITE | 3 | 0 |
| Table 900 — Assembly Header | WRITE | 1 | 0 |
| Table 901 — Assembly Line | WRITE | 2 | 0 |
| Table 904 — Assemble-to-Order Link | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 1400.ForceShowNoSeriesForDocNo | STANDARD_UNCHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 228.PrintPurchHeader | MODIFIED_STANDARD | Codeunit 228.PrintReport | CHANGED |
| Codeunit 400.CheckValidEmailAddresses | MODIFIED_STANDARD | Codeunit 9520.CheckValidEmailAddresses | STANDARD_UNCHANGED |
| Codeunit 400.CreateMessage | CHANGED | Codeunit 397.FormatTextForHtml | STANDARD_UNCHANGED |
| Codeunit 400.CreateMessage | CHANGED | Codeunit 400.CheckValidEmailAddresses | MODIFIED_STANDARD |
| Codeunit 400.Send | CHANGED | Codeunit 400.TrySend | MODIFIED_STANDARD |
| Codeunit 415.PerformManualRelease | CHANGED | Codeunit 415.TestApprovalLimit | MODIFIED_STANDARD |
| Codeunit 415.PerformManualRelease | CHANGED | Codeunit 439.TestPurchasePayment | MODIFIED_STANDARD |
| Codeunit 415.PerformManualRelease | CHANGED | Codeunit 439.TestPurchasePrepayment | MODIFIED_STANDARD |
| Codeunit 415.PerformManualReopen | MODIFIED_STANDARD | Codeunit 415.Reopen | CHANGED |
| Codeunit 415.PerformManualReopen | MODIFIED_STANDARD | Codeunit 439.CheckApprPurchaseDocument | CHANGED |
| Codeunit 415.Reopen | CHANGED | Codeunit 5772.Reopen | STANDARD_UNCHANGED |
| Codeunit 439.ApproveApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendPurchaseApprovalsMail | STANDARD_UNCHANGED |
| Codeunit 439.ApproveApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendSalesApprovalsMail | STANDARD_UNCHANGED |
| Codeunit 439.CancelPurchaseApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendMail | STANDARD_UNCHANGED |
| Codeunit 439.CancelPurchaseApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendPurchaseCancellationsMail | STANDARD_UNCHANGED |
| Codeunit 439.FinishApprovalEntryPurchase | MODIFIED_STANDARD | Codeunit 440.SendPurchaseApprovalsMail | STANDARD_UNCHANGED |
| Codeunit 440.SendMail | STANDARD_UNCHANGED | Codeunit 400.Send | CHANGED |
| Codeunit 440.SendPurchaseApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 440.SendPurchaseApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 440.SendPurchaseApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.Send | CHANGED |
| Codeunit 440.SendPurchaseCancellationsMail | STANDARD_UNCHANGED | Codeunit 400.AddCC | MODIFIED_STANDARD |
| Codeunit 440.SendPurchaseCancellationsMail | STANDARD_UNCHANGED | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 440.SendPurchaseCancellationsMail | STANDARD_UNCHANGED | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 440.SendSalesApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.AppendBody | MODIFIED_STANDARD |
| Codeunit 440.SendSalesApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.CreateMessage | CHANGED |
| Codeunit 440.SendSalesApprovalsMail | STANDARD_UNCHANGED | Codeunit 400.Send | CHANGED |
| Codeunit 66.ApplyInvDiscBasedOnAmt | STANDARD_UNCHANGED | Table 39.CalcVATAmountLines | MODIFIED_STANDARD |
| Codeunit 66.ApplyInvDiscBasedOnAmt | STANDARD_UNCHANGED | Table 39.UpdateVATOnLines | MODIFIED_STANDARD |
| Page 52.SetDocNoVisible | MODIFIED_STANDARD | Codeunit 1400.PurchaseDocumentNoIsVisible | STANDARD_UNCHANGED |
| Report 6698.ShowDocument | STANDARD_UNCHANGED | Codeunit 6620.ShowPurchDoc | MODIFIED_STANDARD |
| Table 175.CombineDimensions | STANDARD_UNCHANGED | Codeunit 408.GetCombinedDimensionSetID | MODIFIED_STANDARD |
| Table 36.CheckCustomerCreated | MODIFIED_STANDARD | Table 5050.CreateCustomer | STANDARD_UNCHANGED |
| Table 39.CalcVATAmountLines | MODIFIED_STANDARD | Codeunit 398.CalculateTax | STANDARD_UNCHANGED |
| Table 39.CalcVATAmountLines | MODIFIED_STANDARD | Codeunit 398.ReverseCalculateTax | STANDARD_UNCHANGED |
| Table 39.CalcVATAmountLines | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Table 39.CalcVATAmountLines | MODIFIED_STANDARD | Table 4.VATRoundingDirection | STANDARD_UNCHANGED |
| Table 39.GetPurchHeader | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Table 39.InitOutstandingAmount | MODIFIED_STANDARD | Codeunit 398.CalculateTax | STANDARD_UNCHANGED |
| Table 39.UpdateVATOnLines | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |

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

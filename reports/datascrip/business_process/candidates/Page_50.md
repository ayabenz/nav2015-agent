# NAV Business Process: Page 50

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 50`
- Maximum call depth: `2`
- Procedures discovered: `78`
- CALL edges: `87`
- Procedures with condition analysis: `78`
- Table metadata loaded: `180`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 78 |
| Call edges | 87 |
| Tables referenced | 186 |
| Unresolved call targets | 7 |
| Table usage READ | 1677 |
| Table usage REF | 144 |
| Table usage RELATION | 2 |
| Table usage SOURCE | 18 |
| Table usage VAR | 1273 |
| Table usage WRITE | 266 |
| Source effect commit | 7 |
| Source effect confirmation | 2 |
| Source effect error | 47 |
| Source effect exit | 54 |
| Source effect message | 11 |
| Source effect object_run | 15 |
| Source effect record_calculation | 1 |
| Source effect record_filter | 148 |
| Source effect record_lookup | 34 |
| Source effect record_validation | 20 |
| Source effect record_write | 17 |

## 3. Procedure call paths

### Page 50.ApproveCalcInvDisc

- Depth: 0
- Call path: Page 50.ApproveCalcInvDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 50.BuyfromVendorNoOnAfterValidate

- Depth: 0
- Call path: Page 50.BuyfromVendorNoOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 50.PaytoVendorNoOnAfterValidate

- Depth: 0
- Call path: Page 50.PaytoVendorNoOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 50.Post

- Depth: 0
- Call path: Page 50.Post
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 50.Prepayment37OnAfterValidate

- Depth: 0
- Call path: Page 50.Prepayment37OnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 50.PricesIncludingVATOnAfterValid

- Depth: 0
- Call path: Page 50.PricesIncludingVATOnAfterValid
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 50.PurchaserCodeOnAfterValidate

- Depth: 0
- Call path: Page 50.PurchaserCodeOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 50.SetDocNoVisible

- Depth: 0
- Call path: Page 50.SetDocNoVisible
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 50.SetExtDocNoMandatoryCondition

- Depth: 0
- Call path: Page 50.SetExtDocNoMandatoryCondition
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
  - Evidence: `AllObjects.txt:3070952` — `PurchasesPayablesSetup.GET;`

---

### Page 50.ShortcutDimension1CodeOnAfterV

- Depth: 0
- Call path: Page 50.ShortcutDimension1CodeOnAfterV
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 50.ShortcutDimension2CodeOnAfterV

- Depth: 0
- Call path: Page 50.ShortcutDimension2CodeOnAfterV
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 1400.PurchaseDocumentNoIsVisible

- Depth: 1
- Call path: Page 50.SetDocNoVisible → Codeunit 1400.PurchaseDocumentNoIsVisible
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
  - Evidence: `AllObjects.txt:2853597` — `EXIT(FALSE);`
- **exit** — IF (NOT NoSeries.GET(DocNoSeries)) THEN → IF (NOT NoSeries.GET(DocNoSeries)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853606` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853609` — `EXIT(ForceShowNoSeriesForDocNo(DocNoSeries));`

---

### Codeunit 228.PrintPurchHeader

- Depth: 1
- Call path: Page 50 → Codeunit 228.PrintPurchHeader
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
  - Evidence: `AllObjects.txt:2784327` — `PurchSetup.GET;`
- **record_filter** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784329` — `PurchLine.RESET;`
- **record_filter** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784330` — `PurchLine.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784331` — `PurchLine.SETRANGE("Document No.",PurchHeader."No.");`
- **record_lookup** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784332` — `PurchLine.FINDFIRST;`
- **record_lookup** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784334` — `PurchHeader.GET(PurchHeader."Document Type",PurchHeader."No.");`
- **commit** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784335` — `COMMIT;`

---

### Codeunit 228.PrintPurchHeaderPrepmt

- Depth: 1
- Call path: Page 50 → Codeunit 228.PrintPurchHeaderPrepmt
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |

---

### Codeunit 229.PrintPurchHeader

- Depth: 1
- Call path: Page 50 → Codeunit 229.PrintPurchHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |
| Table 38 | READ | 2 |
| Table 39 | READ | 3 |
| Table 77 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784553` — `PurchHeader.SETRANGE("No.",PurchHeader."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784554` — `PurchSetup.GET;`
- **record_filter** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784556` — `PurchLine.RESET;`
- **record_filter** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784557` — `PurchLine.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784558` — `PurchLine.SETRANGE("Document No.",PurchHeader."No.");`
- **record_lookup** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784559` — `PurchLine.FINDFIRST;`
- **record_lookup** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784561` — `PurchHeader.GET(PurchHeader."Document Type",PurchHeader."No.");`
- **commit** — IF (PurchSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784562` — `COMMIT;`
- **record_filter** — CASE (PurchHeader."Document Type") = PurchHeader."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784566` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"P.Quote");`
- **record_filter** — CASE (PurchHeader."Document Type") = PurchHeader."Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784568` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"P.Blanket");`
- **record_filter** — CASE (PurchHeader."Document Type") = PurchHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784570` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"P.Order");`
- **record_filter** — CASE (PurchHeader."Document Type") = PurchHeader."Document Type"::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784572` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"SM.Contract Quote");`
- **exit** — CASE (PurchHeader."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784574` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784576` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784577` — `ReportSelection.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784578-2784580` — `REPEAT
        REPORT.RUNMODAL(ReportSelection."Report ID",TRUE,FALSE,PurchHeader)
      UNTIL ReportSelection.NEXT = 0;`

---

### Codeunit 415.PerformManualRelease

- Depth: 1
- Call path: Page 50 → Codeunit 415.PerformManualRelease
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
  - Evidence: `AllObjects.txt:2802825` — `ERROR('Department Code harus diisi');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802829-2802831` — `WITH PurchLine DO
        BEGIN
        PurchLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802832` — `PurchLine.SETFILTER("Document No.", PurchHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802833` — `PurchLine.SETFILTER(Type, '<>%1', PurchLine.Type::" ");`
- **error** — IF (PurchLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802835-2802841` — `REPEAT
            //AGC 3.31.21
            //IF (PurchLine.Amount = 0) AND (PurchLine."Return Reason Code" = '') THEN
            IF ((PurchLine.Type=PurchLine.Type::Item) AND (PurchLine.Quantity>0)) THEN
              IF PurchLine.Amount=0 THEN
                IF PurchLine."Return Reason Code" = '' THEN
                  ERROR(Text006)`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802850-2802852` — `WITH PurchHeader DO BEGIN
        IF ApprovalManagement.TestPurchasePrepayment(PurchHeader) THEN
          ERROR(STRSUBSTNO(Text004,"Document Type","No."));`
- **commit** — IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader)) THEN → IF (Status <> Status::"Pending Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802857` — `COMMIT;`
- **error** — IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802859` — `ERROR(STRSUBSTNO(Text005,"Document Type","No."));`
- **error** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::"Pending Approval" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802865` — `ERROR(Text002);`
- **object_run** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Released,Status::"Pending Prepayment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802867` — `CODEUNIT.RUN(CODEUNIT::"Release Purchase Document",PurchHeader);`
- **record_filter** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802871` — `ApprovalEntry.SETCURRENTKEY("Table ID","Document Type","Document No.","Sequence No.");`
- **record_filter** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802872` — `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Purchase Header");`
- **record_filter** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802873` — `ApprovalEntry.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802874` — `ApprovalEntry.SETRANGE("Document No.","No.");`
- **record_filter** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802875` — `ApprovalEntry.SETFILTER(Status,'<>%1&<>%2',ApprovalEntry.Status::Rejected,ApprovalEntry.Status::Canceled);`
- **object_run** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) THEN → IF (ApprovedOnly AND TestApprovalLimit(PurchHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802883` — `CODEUNIT.RUN(CODEUNIT::"Release Purchase Document",PurchHeader)`
- **error** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) THEN → IF (ApprovedOnly AND TestApprovalLimit(PurchHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802885` — `ERROR(Text002);`
- **error** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802887` — `ERROR(Text002);`
- **object_run** — IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802891` — `CODEUNIT.RUN(CODEUNIT::"Release Purchase Document",PurchHeader);`

---

### Codeunit 415.PerformManualReopen

- Depth: 1
- Call path: Page 50 → Codeunit 415.PerformManualReopen
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802899-2802903` — `WITH PurchHeader DO BEGIN
        IF ApprovalManagement.CheckApprPurchaseDocument(PurchHeader) THEN BEGIN
          CASE Status OF
            Status::"Pending Approval":
              ERROR(Text003);`

---

### Codeunit 415.SendEmailPORelease

- Depth: 1
- Call path: Page 50 → Codeunit 415.SendEmailPORelease
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 23 | READ | 2 |
| Table 5714 | READ | 2 |
| Table 9 | READ | 1 |
| Table 91 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — IF ((PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802965` — `RespCenter.RESET;`
- **record_filter** — IF ((PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802966` — `RespCenter.SETFILTER(RespCenter.Code, PurchHdr."Responsibility Center");`
- **record_filter** — IF ((PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')) ELSE → IF (RespCenter.FINDFIRST) THEN → IF (RespCenter."Approval PO") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802971` — `Vendor.SETRANGE("No.",PurchHdr."Buy-from Vendor No.");`
- **record_lookup** — IF ((PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')) ELSE → IF (RespCenter.FINDFIRST) THEN → IF (RespCenter."Approval PO") THEN → IF (Vendor.FINDFIRST) THEN → IF (Vendor."Not Include Approval PO"=FALSE) THEN → IF (PurchHdr."Document Type" = PurchHdr."Document Type"::Order) THEN → IF (UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'')) THEN → IF ((PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code")) AND (Country."Default User (Purchase)" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802982` — `UserSetup1.GET(Country."Default User (Purchase)");`
- **record_lookup** — IF ((PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')) ELSE → IF (RespCenter.FINDFIRST) THEN → IF (RespCenter."Approval PO") THEN → IF (Vendor.FINDFIRST) THEN → IF (Vendor."Not Include Approval PO"=FALSE) THEN → IF (PurchHdr."Document Type" = PurchHdr."Document Type"::Order) THEN → IF (UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'')) THEN → IF ((PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code")) AND (Country."Default User (Purchase)" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802983` — `UserSetup2.GET(PurchHdr."User FRONT ID");`
- **error** — IF ((PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')) ELSE → IF (RespCenter.FINDFIRST) THEN → IF (RespCenter."Approval PO") THEN → IF (Vendor.FINDFIRST) THEN → IF (Vendor."Not Include Approval PO"=FALSE) THEN → IF (PurchHdr."Document Type" = PurchHdr."Document Type"::Order) THEN → IF (UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'')) THEN → IF ((PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code")) AND (Country."Default User (Purchase)" <> '')) THEN → IF (UserSetup1."E-Mail" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802985` — `ERROR('Email untuk user setup %1 harus diisi',UserSetup1."User ID")`
- **error** — IF ((PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')) ELSE → IF (RespCenter.FINDFIRST) THEN → IF (RespCenter."Approval PO") THEN → IF (Vendor.FINDFIRST) THEN → IF (Vendor."Not Include Approval PO"=FALSE) THEN → IF (PurchHdr."Document Type" = PurchHdr."Document Type"::Order) THEN → IF (UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'')) THEN → IF ((PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code")) AND (Country."Default User (Purchase)" <> '')) THEN → IF (UserSetup1."E-Mail" = '') ELSE → IF (UserSetup2."E-Mail" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802988` — `ERROR('Email untuk user setup %1 harus diisi',UserSetup2."User ID")`
- **record_lookup** — IF ((PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')) ELSE → IF (RespCenter.FINDFIRST) THEN → IF (RespCenter."Approval PO") THEN → IF (Vendor.FINDFIRST) THEN → IF (Vendor."Not Include Approval PO"=FALSE) THEN → IF (PurchHdr."Document Type" = PurchHdr."Document Type"::Order) THEN → IF (UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'')) THEN → IF ((PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code")) AND (Country."Default User (Purchase)" <> '')) ELSE → IF (PurchSetup."Default User Purchaser" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2803001` — `UserSetup1.GET(PurchSetup."Default User Purchaser");`
- **record_lookup** — IF ((PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')) ELSE → IF (RespCenter.FINDFIRST) THEN → IF (RespCenter."Approval PO") THEN → IF (Vendor.FINDFIRST) THEN → IF (Vendor."Not Include Approval PO"=FALSE) THEN → IF (PurchHdr."Document Type" = PurchHdr."Document Type"::Order) THEN → IF (UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'')) THEN → IF ((PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code")) AND (Country."Default User (Purchase)" <> '')) ELSE → IF (PurchSetup."Default User Purchaser" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2803002` — `UserSetup2.GET(PurchHdr."User FRONT ID");`
- **error** — IF ((PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')) ELSE → IF (RespCenter.FINDFIRST) THEN → IF (RespCenter."Approval PO") THEN → IF (Vendor.FINDFIRST) THEN → IF (Vendor."Not Include Approval PO"=FALSE) THEN → IF (PurchHdr."Document Type" = PurchHdr."Document Type"::Order) THEN → IF (UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'')) THEN → IF ((PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code")) AND (Country."Default User (Purchase)" <> '')) ELSE → IF (PurchSetup."Default User Purchaser" <> '') THEN → IF (UserSetup1."E-Mail" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2803004` — `ERROR('Email untuk user setup %1 harus diisi',UserSetup1."User ID")`
- **error** — IF ((PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')) ELSE → IF (RespCenter.FINDFIRST) THEN → IF (RespCenter."Approval PO") THEN → IF (Vendor.FINDFIRST) THEN → IF (Vendor."Not Include Approval PO"=FALSE) THEN → IF (PurchHdr."Document Type" = PurchHdr."Document Type"::Order) THEN → IF (UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'')) THEN → IF ((PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code")) AND (Country."Default User (Purchase)" <> '')) ELSE → IF (PurchSetup."Default User Purchaser" <> '') THEN → IF (UserSetup1."E-Mail" = '') ELSE → IF (UserSetup2."E-Mail" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2803007` — `ERROR('Email untuk user setup %1 harus diisi',UserSetup2."User ID")`

---

### Codeunit 427.SendPurchDoc

- Depth: 1
- Call path: Page 50 → Codeunit 427.SendPurchDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 413 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809684` — `PurchHeader.TESTFIELD("Send IC Document");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809685` — `ICPartner.GET(PurchHeader."Buy-from IC Partner Code");`
- **exit** — IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") THEN → IF (Post) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809688` — `EXIT`
- **error** — IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") THEN → IF (Post) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809690` — `ERROR(Text002,ICPartner.TABLECAPTION,ICPartner.Code,ICPartner.FIELDCAPTION("Inbox Type"),ICPartner."Inbox Type");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809691` — `ICPartner.TESTFIELD(Blocked,FALSE);`

---

### Codeunit 439.CancelPurchaseApprovalRequest

- Depth: 1
- Call path: Page 50 → Codeunit 439.CancelPurchaseApprovalRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 452 | READ | 1 |
| Table 454 | READ | 7 |
| Table 38 | REF | 1 |
| Table 454 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN → IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814236` — `ERROR(Text004);`
- **record_filter** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814238-2814239` — `WITH PurchaseHeader DO BEGIN
          ApprovalEntry.SETCURRENTKEY("Table ID","Document Type","Document No.","Sequence No.");`
- **record_filter** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814240` — `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Purchase Header");`
- **record_filter** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814241` — `ApprovalEntry.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814242` — `ApprovalEntry.SETRANGE("Document No.","No.");`
- **record_filter** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814243` — `ApprovalEntry.SETFILTER(Status,'<>%1&<>%2',ApprovalEntry.Status::Rejected,ApprovalEntry.Status::Canceled);`
- **record_write** — IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) THEN → IF (ApprovalEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814254` — `ApprovalEntry.MODIFY;`
- **message** — IF (ShowMessage) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814272` — `MESSAGE(Text002,PurchaseHeader."Document Type",PurchaseHeader."No.");`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814275` — `MESSAGE(Text130)`

---

### Codeunit 439.PrePostApprovalCheck

- Depth: 1
- Call path: Page 50 → Codeunit 439.PrePostApprovalCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (SalesHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815056` — `EXIT(PrePostApprovalCheckSales(SalesHeader));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815057` — `EXIT(PrePostApprovalCheckPurch(PurchaseHeader));`

---

### Codeunit 439.SendPurchaseApprovalRequest

- Depth: 1
- Call path: Page 50 → Codeunit 439.SendPurchaseApprovalRequest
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
  - Evidence: `AllObjects.txt:2814168-2814170` — `WITH PurchaseHeader DO BEGIN
        IF Status <> Status::Open THEN
          EXIT(FALSE);`
- **error** — IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814173` — `ERROR(Text004);`
- **error** — IF (NOT PurchLinesExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814176` — `ERROR(Text015,FORMAT("Document Type"),"No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814180` — `TemplateRec.SETCURRENTKEY("Table ID","Document Type",Enabled);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814181` — `TemplateRec.SETRANGE("Table ID",DATABASE::"Purchase Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814182` — `TemplateRec.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814183` — `TemplateRec.SETRANGE(Enabled,TRUE);`
- **error** — IF (TemplateRec.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814185-2814188` — `REPEAT
            IF TemplateRec."Limit Type" = TemplateRec."Limit Type"::"Credit Limits" THEN BEGIN
              ERROR(STRSUBSTNO(Text025,FORMAT(TemplateRec."Limit Type"),FORMAT("Document Type"),
                  "No."));`
- **error** — IF (TemplateRec.FIND('-')) ELSE → IF (NOT FindApproverPurchase(PurchaseHeader,ApprovalSetup,TemplateRec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814191` — `ERROR(Text010);`
- **message** — CASE (MessageType) = MessageType::AutomaticPrePayment → IF (TestPurchasePrepayment(PurchaseHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814198-2814202` — `MESSAGE(
                  UnpostedPrepaymentExistsMsg,
                  STRSUBSTNO(Text128,"Document Type","No."),
                  "Document Type",
                  "No.")`
- **message** — CASE (MessageType) = MessageType::AutomaticPrePayment → IF (TestPurchasePrepayment(PurchaseHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814204` — `MESSAGE(Text128,"Document Type","No.");`
- **message** — CASE (MessageType) = MessageType::AutomaticPayment → IF (TestPurchasePayment(PurchaseHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814207-2814211` — `MESSAGE(
                  UnpostedPaymentExistsMsg,
                  STRSUBSTNO(Text128,"Document Type","No."),
                  "Document Type",
                  "No.")`
- **message** — CASE (MessageType) = MessageType::AutomaticPayment → IF (TestPurchasePayment(PurchaseHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814213` — `MESSAGE(Text128,"Document Type","No.");`
- **message** — CASE (MessageType) = MessageType::AutomaticRelease (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814215` — `MESSAGE(Text003,"Document Type","No.");`
- **message** — CASE (MessageType) = MessageType::RequiresApproval (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814217` — `MESSAGE(Text001,"Document Type","No.");`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814220` — `ERROR(STRSUBSTNO(Text129,"Document Type"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814221` — `EXIT(TRUE);`

---

### Codeunit 445.PostPrepmtCrMemoYN

- Depth: 1
- Call path: Page 50 → Codeunit 445.PostPrepmtCrMemoYN
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **confirmation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2820072-2820074` — `WITH PurchHeader DO BEGIN
        IF NOT CONFIRM(Text001,FALSE,"Document Type","No.") THEN
          EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2820072-2820074` — `WITH PurchHeader DO BEGIN
        IF NOT CONFIRM(Text001,FALSE,"Document Type","No.") THEN
          EXIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2820081` — `COMMIT;`

---

### Codeunit 445.PostPrepmtInvoiceYN

- Depth: 1
- Call path: Page 50 → Codeunit 445.PostPrepmtInvoiceYN
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **confirmation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2820052-2820054` — `WITH PurchHeader DO BEGIN
        IF NOT CONFIRM(Text000,FALSE,"Document Type","No.") THEN
          EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2820052-2820054` — `WITH PurchHeader DO BEGIN
        IF NOT CONFIRM(Text000,FALSE,"Document Type","No.") THEN
          EXIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2820061` — `COMMIT;`

---

### Codeunit 50104.SendApprove

- Depth: 1
- Call path: Page 50 → Codeunit 50104.SendApprove
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |
| Table 50041 | READ | 3 |
| Table 9 | READ | 1 |
| Table 91 | READ | 3 |
| Table 38 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988895` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988896` — `UrutanApprv.SETRANGE("Responsibility Center",PurchHdr."Responsibility Center");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988897` — `UrutanApprv.SETRANGE("Country Code",PurchHdr."Buy-from Country/Region Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988898` — `UrutanApprv.FINDFIRST;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988901` — `UserSetup.GET(UPPERCASE(USERID));`
- **error** — IF (UserSetup."E-Mail"='') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988903` — `ERROR('setup alamat email anda belum diisi');`
- **record_lookup** — IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND
        (Country."Default User (Purchase)"<>'')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988906` — `Usersetup1.GET(Country."Default User (Purchase)");`
- **error** — IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND
        (Country."Default User (Purchase)"<>'')) THEN → IF (STRPOS(Usersetup1."E-Mail",UserSetup."E-Mail")=0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988908` — `ERROR('anda tidak berhak minta tanda tangan');`
- **record_lookup** — IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND
        (Country."Default User (Purchase)"<>'')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988910` — `PurchSetup.GET;`
- **record_lookup** — IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND
        (Country."Default User (Purchase)"<>'')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988911` — `Usersetup1.GET(PurchSetup."Default User Purchaser");`
- **error** — IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND
        (Country."Default User (Purchase)"<>'')) ELSE → IF (STRPOS(Usersetup1."E-Mail",UserSetup."E-Mail")=0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988913` — `ERROR('anda tidak berhak minta tanda tangan');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988920` — `PurchHdr.MODIFY;`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988921` — `MESSAGE('Anda sudah meminta tanda tangan');`

---

### Codeunit 50104.UpdatePurchCommReqApprv

- Depth: 1
- Call path: Page 50 → Codeunit 50104.UpdatePurchCommReqApprv
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 43 | READ | 3 |
| Table 43 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989175` — `PurchCommLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989176` — `PurchCommLine.SETRANGE(PurchCommLine."Document Type", PurchHeader."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989177` — `PurchCommLine.SETFILTER(PurchCommLine."No.", PurchHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989181` — `PurchCommLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989189` — `PurchCommLine.INSERT;`

---

### Codeunit 5063.ArchivePurchDocument

- Depth: 1
- Call path: Page 50 → Codeunit 5063.ArchivePurchDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **message** — IF (CONFIRM(
           Text007,TRUE,PurchHeader."Document Type",
           PurchHeader."No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2856777` — `MESSAGE(Text001,PurchHeader."No.");`

---

### Codeunit 5700.GetPurchasesFilter

- Depth: 1
- Call path: Page 50 → Codeunit 5700.GetPurchasesFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881327` — `EXIT(GetPurchasesFilter2(USERID));`

---

### Codeunit 5702.GetSpecialOrders

- Depth: 1
- Call path: Page 50 → Codeunit 5702.GetSpecialOrders
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 24

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 23 | READ | 1 |
| Table 36 | READ | 3 |
| Table 37 | READ | 9 |
| Table 39 | READ | 6 |
| Table 5404 | READ | 1 |
| Table 36 | WRITE | 1 |
| Table 37 | WRITE | 1 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882418` — `SalesHeader.SETCURRENTKEY("Document Type","Sell-to Customer No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882419` — `SalesHeader.SETRANGE("Document Type",SalesHeader."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882420` — `SalesHeader.SETRANGE("Sell-to Customer No.","Sell-to Customer No.");`
- **exit** — IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR
           (SalesHeader."No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882424` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882426` — `SalesHeader.TESTFIELD("Document Type",SalesHeader."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882439` — `PurchLine.SETRANGE("Document Type",PurchLine."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882440` — `PurchLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882446` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882447` — `SalesLine.SETRANGE("Document Type",SalesLine."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882448` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882449` — `SalesLine.SETRANGE("Special Order",TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882450` — `SalesLine.SETFILTER("Outstanding Quantity",'<>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882451` — `SalesLine.SETRANGE(Type,SalesLine.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882452` — `SalesLine.SETFILTER("No.",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882453` — `SalesLine.SETRANGE("Special Order Purch. Line No.",0);`
- **error** — IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882456-2882462` — `REPEAT
            IF (SalesLine.Type = SalesLine.Type::Item) AND ItemUnitOfMeasure.GET(SalesLine."No.",SalesLine."Unit of Measure Code") THEN
              IF SalesLine."Qty. per Unit of Measure" <> ItemUnitOfMeasure."Qty. per Unit of Measure" THEN
                ERROR(Text001,
                  SalesLine."Unit of Measure Code",
                  SalesLine."Qty. per Unit of Measure",
                  ItemUnitOfMeasure."Qty. per Unit of Measure");`
- **record_lookup** — IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882456-2882462` — `REPEAT
            IF (SalesLine.Type = SalesLine.Type::Item) AND ItemUnitOfMeasure.GET(SalesLine."No.",SalesLine."Unit of Measure Code") THEN
              IF SalesLine."Qty. per Unit of Measure" <> ItemUnitOfMeasure."Qty. per Unit of Measure" THEN
                ERROR(Text001,
                  SalesLine."Unit of Measure Code",
                  SalesLine."Qty. per Unit of Measure",
                  ItemUnitOfMeasure."Qty. per Unit of Measure");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882472` — `PurchLine.INSERT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882476` — `SalesLine.VALIDATE("Unit Cost (LCY)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882479` — `SalesLine.MODIFY;`
- **record_filter** — IF (TransferExtendedText.PurchCheckIfAnyExtText(PurchLine,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882482` — `PurchLine2.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (TransferExtendedText.PurchCheckIfAnyExtText(PurchLine,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882483` — `PurchLine2.SETRANGE("Document No.","No.");`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882490-2882492` — `ERROR(
            Text000,
            SalesHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2882495` — `SalesHeader.MODIFY;`

---

### Codeunit 5751.CreateFromPurchOrder

- Depth: 1
- Call path: Page 50 → Codeunit 5751.CreateFromPurchOrder
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 6 |
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886567` — `WhseRqst.SETRANGE(Type,WhseRqst.Type::Inbound);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886568` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Purchase Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886569` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886570` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886571` — `WhseRqst.SETRANGE("Document Status",WhseRqst."Document Status"::Released);`
- **object_run** — IF (WhseRqst.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886579` — `PAGE.RUN(PAGE::"Warehouse Receipt",WhseRcptHeader);`

---

### Codeunit 66.ApplyDefaultInvoiceDiscount

- Depth: 1
- Call path: Page 50 → Codeunit 66.ApplyDefaultInvoiceDiscount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT ShouldRedistributeInvoiceDiscountAmount(PurchHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764079` — `EXIT;`
- **message** — IF (PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) THEN → IF (ShowSetToZeroMessage) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764086-2764090` — `MESSAGE(
            STRSUBSTNO(
              InvDiscSetToZeroMsg,
              PurchHeader.FIELDCAPTION("Invoice Discount Amount"),
              FORMAT(PreviousInvoiceDiscountAmount,0,AutoFormatManagement.AutoFormatTranslate(1,PurchHeader."Currency Code"))));`

---

### Codeunit 66.ResetRecalculateInvoiceDisc

- Depth: 1
- Call path: Page 50 → Codeunit 66.ResetRecalculateInvoiceDisc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 2 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764210` — `PurchLine.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764211` — `PurchLine.SETRANGE("Document No.",PurchHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764212` — `PurchLine.MODIFYALL("Recalculate Invoice Disc.",FALSE);`

---

### Page 511.GetParameter

- Depth: 1
- Call path: Page 50 → Page 511.GetParameter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (UseExchRate OR NOT FAUsed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3143754` — `EXIT(CurrencyFactor);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3143756` — `EXIT(0);`

---

### Page 511.SetParameter

- Depth: 1
- Call path: Page 50 → Page 511.SetParameter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 658.Setfilters

- Depth: 1
- Call path: Page 50 → Page 658.Setfilters
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 492.SetPurchHeader

- Depth: 1
- Call path: Page 50 → Report 492.SetPurchHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:890705` — `NewPurchHeader.TESTFIELD("No.");`

---

### Report 6698.SetPurchHeader

- Depth: 1
- Call path: Page 50 → Report 6698.SetPurchHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 6698.ShowDocument

- Depth: 1
- Call path: Page 50 → Report 6698.ShowDocument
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
  - Evidence: `AllObjects.txt:1712139` — `COMMIT;`

---

### Table 175.InsertPurchLines

- Depth: 1
- Call path: Page 50 → Table 175.InsertPurchLines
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
  - Evidence: `AllObjects.txt:49693` — `PurchHeader.TESTFIELD("No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49694` — `PurchHeader.TESTFIELD("Buy-from Vendor No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49697` — `StdVendPurchCode.SETRANGE("Vendor No.",PurchHeader."Buy-from Vendor No.");`

---

### XMLport 50051.GetDocNo

- Depth: 1
- Call path: Page 50 → XMLport 50051.GetDocNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50052.GetDocNo

- Depth: 1
- Call path: Page 50 → XMLport 50052.GetDocNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 1400.DeterminePurchaseSeriesNo

- Depth: 2
- Call path: Page 50.SetDocNoVisible → Codeunit 1400.PurchaseDocumentNoIsVisible → Codeunit 1400.DeterminePurchaseSeriesNo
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
  - Evidence: `AllObjects.txt:2853641` — `PurchasesPayablesSetup.GET;`
- **exit** — CASE (DocType) = DocType::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853644` — `EXIT(PurchasesPayablesSetup."Quote Nos.");`
- **exit** — CASE (DocType) = DocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853646` — `EXIT(PurchasesPayablesSetup."Order Nos.");`
- **exit** — CASE (DocType) = DocType::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853648` — `EXIT(PurchasesPayablesSetup."Invoice Nos.");`
- **exit** — CASE (DocType) = DocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853650` — `EXIT(PurchasesPayablesSetup."Credit Memo Nos.");`
- **exit** — CASE (DocType) = DocType::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853652` — `EXIT(PurchasesPayablesSetup."Blanket Order Nos.");`
- **exit** — CASE (DocType) = DocType::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853654` — `EXIT(PurchasesPayablesSetup."Return Order Nos.");`

---

### Codeunit 1400.ForceShowNoSeriesForDocNo

- Depth: 2
- Call path: Page 50.SetDocNoVisible → Codeunit 1400.PurchaseDocumentNoIsVisible → Codeunit 1400.ForceShowNoSeriesForDocNo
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
  - Evidence: `AllObjects.txt:2853666` — `NoSeries.GET(NoSeriesCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853668` — `NoSeriesRelationship.SETRANGE(Code,NoSeriesCode);`
- **exit** — IF (NOT NoSeriesRelationship.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853670` — `EXIT(TRUE);`
- **exit** — IF (NoSeries."Manual Nos." OR (NoSeries."Default Nos." = FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853673` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2853675` — `EXIT(NoSeriesMgt.GetNextNo3(NoSeriesCode,SeriesDate,FALSE,TRUE) = '');`

---

### Codeunit 228.PrintReport

- Depth: 2
- Call path: Page 50 → Codeunit 228.PrintPurchHeader → Codeunit 228.PrintReport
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
  - Evidence: `AllObjects.txt:2784194` — `ReportSelection.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784195` — `ReportSelection.SETRANGE(Usage,ReportUsage);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784196` — `ReportSelection.FIND('-');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784197-2784198` — `REPEAT
        ReportSelection.TESTFIELD("Report ID");`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"S.Ret.Rcpt.",
          ReportSelection.Usage::"S.Test" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784202` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,SalesHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"S.Work Order",
          ReportSelection.Usage::"P.Test" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784205` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,PurchHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"B.Recon.Test" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784207` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,BankAccRecon);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"SM.Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784209` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,ServiceHeader);`
- **object_run** — CASE (ReportUsage) = ReportSelection.Usage::"P.Return" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2784211` — `REPORT.RUN(ReportSelection."Report ID",TRUE,FALSE,InvtPeriod);`

---

### Codeunit 378.InsertPurchExtText

- Depth: 2
- Call path: Page 50 → Codeunit 5702.GetSpecialOrders → Codeunit 378.InsertPurchExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 3 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794933` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794934` — `ToPurchLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794935` — `ToPurchLine.SETRANGE("Document Type",PurchLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794936` — `ToPurchLine.SETRANGE("Document No.",PurchLine."Document No.");`
- **error** — IF (ToPurchLine.FIND('>')) THEN → IF (LineSpacing = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794943` — `ERROR(Text000);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794949` — `TmpExtTextLine.RESET;`
- **record_write** — IF (TmpExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794959` — `ToPurchLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794963` — `TmpExtTextLine.DELETEALL;`

---

### Codeunit 378.PurchCheckIfAnyExtText

- Depth: 2
- Call path: Page 50 → Codeunit 5702.GetSpecialOrders → Codeunit 378.PurchCheckIfAnyExtText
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
  - Evidence: `AllObjects.txt:2794768` — `PurchLine.TESTFIELD("Document No.");`
- **record_lookup** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794769` — `PurchHeader.GET(PurchLine."Document Type",PurchLine."Document No.");`
- **record_filter** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794770` — `ExtTextHeader.SETRANGE("Table Name",PurchLine.Type);`
- **record_filter** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794771` — `ExtTextHeader.SETRANGE("No.",PurchLine."No.");`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794774` — `ExtTextHeader.SETRANGE("Purchase Quote",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794776` — `ExtTextHeader.SETRANGE("Purchase Blanket Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794778` — `ExtTextHeader.SETRANGE("Purchase Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794780` — `ExtTextHeader.SETRANGE("Purchase Invoice",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794782` — `ExtTextHeader.SETRANGE("Purchase Return Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794784` — `ExtTextHeader.SETRANGE("Purchase Credit Memo",TRUE);`
- **exit** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794786` — `EXIT(ReadLines(ExtTextHeader,PurchHeader."Document Date",PurchHeader."Language Code"));`

---

### Codeunit 415.Reopen

- Depth: 2
- Call path: Page 50 → Codeunit 415.PerformManualReopen → Codeunit 415.Reopen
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

### Codeunit 415.TestApprovalLimit

- Depth: 2
- Call path: Page 50 → Codeunit 415.PerformManualRelease → Codeunit 415.TestApprovalLimit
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
  - Evidence: `AllObjects.txt:2802934` — `UserSetup.GET(USERID);`
- **exit** — IF (UserSetup."Unlimited Purchase Approval") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802936` — `EXIT(TRUE);`
- **error** — IF (AppAmountLCY > UserSetup."Purchase Amount Approval Limit") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802939` — `ERROR(Text002);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802941` — `EXIT(TRUE);`

---

### Codeunit 427.CreateOutboxPurchDocTrans

- Depth: 2
- Call path: Page 50 → Codeunit 427.SendPurchDoc → Codeunit 427.CreateOutboxPurchDocTrans
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 23 | READ | 1 |
| Table 39 | READ | 4 |
| Table 428 | REF | 1 |
| Table 429 | REF | 1 |
| Table 38 | WRITE | 1 |
| Table 414 | WRITE | 1 |
| Table 428 | WRITE | 1 |
| Table 98 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809982` — `GLSetup.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2809983` — `Vendor.GET(PurchHeader."Buy-from Vendor No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2810007` — `OutboxTransaction.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2810017-2810018` — `WITH ICOutBoxPurchLine DO BEGIN
        PurchLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2810019` — `PurchLine.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2810020` — `PurchLine.SETRANGE("Document No.",PurchHeader."No.");`
- **record_write** — IF (LinesCreated) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2810050` — `ICOutBoxPurchHeader.INSERT;`
- **record_write** — IF (LinesCreated) THEN → IF (NOT Post) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2810053` — `PurchHeader.MODIFY;`

---

### Codeunit 439.CheckApprPurchaseDocument

- Depth: 2
- Call path: Page 50 → Codeunit 415.PerformManualRelease → Codeunit 439.CheckApprPurchaseDocument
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
  - Evidence: `AllObjects.txt:2814300` — `ApprovalTemplate.SETCURRENTKEY("Table ID","Document Type",Enabled,"Department Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814303` — `ApprovalTemplate.SETRANGE("Table ID",DATABASE::"Purchase Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814304` — `ApprovalTemplate.SETRANGE("Document Type",PurchaseHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814305` — `ApprovalTemplate.SETRANGE(Enabled,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814307` — `ApprovalTemplate.SETRANGE("Department Code",PurchaseHeader."Shortcut Dimension 1 Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814309` — `EXIT(NOT ApprovalTemplate.ISEMPTY);`

---

### Codeunit 439.FindApproverPurchase

- Depth: 2
- Call path: Page 50 → Codeunit 439.SendPurchaseApprovalRequest → Codeunit 439.FindApproverPurchase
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
  - Evidence: `AllObjects.txt:2814605` — `AddApproversTemp.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814606` — `AddApproversTemp.DELETEALL;`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → IF (PurchaseHeader."Purchaser Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814614-2814615` — `ERROR(STRSUBSTNO(Text022,PurchaseHeader.FIELDCAPTION("Purchaser Code"),
                  FORMAT(PurchaseHeader."Document Type"),PurchaseHeader."No."));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814620` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814621` — `UserSetup.SETRANGE("Salespers./Purch. Code",PurchaseHeader."Purchaser Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814623-2814624` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                      UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Purchase Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR
                      (UserSetup."Purchase Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814634` — `UserSetup.RESET;`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Purchase Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR
                      (UserSetup."Purchase Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814635` — `UserSetup.SETCURRENTKEY("User ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Purchase Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR
                      (UserSetup."Purchase Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814636` — `UserSetup.SETRANGE("User ID",ApproverId);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Purchase Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR
                      (UserSetup."Purchase Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814637-2814639` — `REPEAT
                      IF NOT UserSetup.FINDFIRST THEN
                        ERROR(Text006,ApproverId);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Purchase Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR
                      (UserSetup."Purchase Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814644` — `UserSetup.SETRANGE("User ID",UserSetup."Approver ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814653` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814664` — `ERROR(GetQuoteErrorText(ApprovalTemplates,PurchaseHeader));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814666` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814667` — `UserSetup.SETRANGE("Salespers./Purch. Code",PurchaseHeader."Purchaser Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814669-2814670` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                      UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814671` — `UserSetup.RESET;`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814672` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814674` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup."Unlimited Request Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Request Amount Approval Limit") OR
                      (UserSetup."Request Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814684-2814685` — `REPEAT
                      UserSetup.SETRANGE("User ID",UserSetup."Approver ID");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814687` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814699` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814709` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814710` — `UserSetup.SETRANGE("Salespers./Purch. Code",PurchaseHeader."Purchaser Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814712-2814713` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                      UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814720` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814732` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814734` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814749` — `UserSetup.SETRANGE("User ID",ApproverId);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814751` — `ERROR(Text005,ApproverId);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814762` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814773` — `ERROR(GetQuoteErrorText(ApprovalTemplates,PurchaseHeader));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814775` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814777` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814788` — `UserSetup.SETRANGE("User ID",ApproverId);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814790` — `ERROR(Text005,ApproverId);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814801` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814819` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814832` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814840` — `ERROR(Text027);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2814844` — `EXIT(TRUE);`

---

### Codeunit 439.FinishApprovalEntryPurchase

- Depth: 2
- Call path: Page 50 → Codeunit 439.SendPurchaseApprovalRequest → Codeunit 439.FinishApprovalEntryPurchase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |
| Table 38 | REF | 1 |
| Table 38 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT IsOpenStatusSet) THEN → IF (DocReleased) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815675` — `PurchHeader.GET(PurchHeader."Document Type",PurchHeader."No.");`
- **record_write** — IF (DocReleased) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815688` — `PurchHeader.MODIFY(TRUE);`

---

### Codeunit 439.PrePostApprovalCheckPurch

- Depth: 2
- Call path: Page 50 → Codeunit 439.PrePostApprovalCheck → Codeunit 439.PrePostApprovalCheckPurch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT CheckApprPurchaseDocument(PurchaseHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815072` — `EXIT(TRUE);`
- **error** — IF (NOT (PurchaseHeader.Status IN [PurchaseHeader.Status::Released,PurchaseHeader.Status::"Pending Prepayment"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815074` — `ERROR(Text013,PurchaseHeader."Document Type",PurchaseHeader."No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815075` — `EXIT(TRUE);`

---

### Codeunit 439.PrePostApprovalCheckSales

- Depth: 2
- Call path: Page 50 → Codeunit 439.PrePostApprovalCheck → Codeunit 439.PrePostApprovalCheckSales
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT CheckApprSalesDocument(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815063` — `EXIT(TRUE);`
- **error** — IF (NOT (SalesHeader.Status IN [SalesHeader.Status::Released,SalesHeader.Status::"Pending Prepayment"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815065` — `ERROR(Text013,SalesHeader."Document Type",SalesHeader."No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815066` — `EXIT(TRUE);`

---

### Codeunit 439.TestPurchasePayment

- Depth: 2
- Call path: Page 50 → Codeunit 415.PerformManualRelease → Codeunit 439.TestPurchasePayment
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
  - Evidence: `AllObjects.txt:2815550` — `PurchaseSetup.GET;`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815552` — `PurchaseInvHeader.SETCURRENTKEY("Prepayment Order No.","Prepayment Invoice");`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815553` — `PurchaseInvHeader.SETRANGE("Prepayment Order No.",PurchaseHeader."No.");`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815554` — `PurchaseInvHeader.SETRANGE("Prepayment Invoice",TRUE);`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN → IF (PurchaseInvHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815556-2815557` — `REPEAT
            VendLedgerEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815558` — `VendLedgerEntry.SETRANGE("Document Type",VendLedgerEntry."Document Type"::Invoice);`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815559` — `VendLedgerEntry.SETRANGE("Document No.",PurchaseInvHeader."No.");`
- **record_filter** — IF (PurchaseSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815560` — `VendLedgerEntry.SETFILTER("Remaining Amt. (LCY)",'<>%1',0);`
- **exit** — IF (EntryFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815566` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815568` — `EXIT(FALSE);`

---

### Codeunit 439.TestPurchasePrepayment

- Depth: 2
- Call path: Page 50 → Codeunit 415.PerformManualRelease → Codeunit 439.TestPurchasePrepayment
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
  - Evidence: `AllObjects.txt:2815495` — `PurchaseLines.SETRANGE("Document Type",PurchaseHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815496` — `PurchaseLines.SETRANGE("Document No.",PurchaseHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815497` — `PurchaseLines.SETFILTER("Prepmt. Line Amount",'<>%1',0);`
- **exit** — IF (PurchaseLines.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2815499-2815501` — `REPEAT
          IF PurchaseLines."Prepmt. Amt. Inv." <> PurchaseLines."Prepmt. Line Amount" THEN
            EXIT(TRUE);`

---

### Codeunit 439.TestSetup

- Depth: 2
- Call path: Page 50 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 439.TestSetup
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
  - Evidence: `AllObjects.txt:2815510` — `ERROR(Text004);`

---

### Codeunit 440.SendMail

- Depth: 2
- Call path: Page 50 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.SendPurchaseCancellationsMail

- Depth: 2
- Call path: Page 50 → Codeunit 439.CancelPurchaseApprovalRequest → Codeunit 440.SendPurchaseCancellationsMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.CreditMemo

- Depth: 2
- Call path: Page 50 → Codeunit 445.PostPrepmtCrMemoYN → Codeunit 444.CreditMemo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.Invoice

- Depth: 2
- Call path: Page 50 → Codeunit 445.PostPrepmtInvoiceYN → Codeunit 444.Invoice
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 445.GetReport

- Depth: 2
- Call path: Page 50 → Codeunit 445.PostPrepmtCrMemoYN → Codeunit 445.GetReport
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 122 | READ | 1 |
| Table 124 | READ | 1 |

---

### Codeunit 45.AutoFormatTranslate

- Depth: 2
- Call path: Page 50 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 45.AutoFormatTranslate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Source-level effects by branch**

- **exit** — IF (AutoFormatType = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762196` — `EXIT('');`
- **exit** — IF (NOT GetGLSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762199` — `EXIT('');`
- **exit** — CASE (AutoFormatType) = 1 → IF (AutoFormatExpr = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762205` — `EXIT(STRSUBSTNO(Text012,GLSetup."Amount Decimal Places"));`
- **exit** — CASE (AutoFormatType) = 1 → IF (GetCurrency(COPYSTR(AutoFormatExpr,1,10)) AND
               (Currency."Amount Decimal Places" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762209` — `EXIT(STRSUBSTNO(Text012,Currency."Amount Decimal Places"));`
- **exit** — CASE (AutoFormatType) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762210` — `EXIT(STRSUBSTNO(Text012,GLSetup."Amount Decimal Places"));`
- **exit** — CASE (AutoFormatType) = 2 → IF (AutoFormatExpr = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762215` — `EXIT(STRSUBSTNO(Text012,GLSetup."Unit-Amount Decimal Places"));`
- **exit** — CASE (AutoFormatType) = 2 → IF (GetCurrency(COPYSTR(AutoFormatExpr,1,10)) AND
               (Currency."Unit-Amount Decimal Places" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762219` — `EXIT(STRSUBSTNO(Text012,Currency."Unit-Amount Decimal Places"));`
- **exit** — CASE (AutoFormatType) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762220` — `EXIT(STRSUBSTNO(Text012,GLSetup."Unit-Amount Decimal Places"));`
- **exit** — CASE (AutoFormatType) = 10 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762223` — `EXIT('<Custom,' + AutoFormatExpr + '>');`

---

### Codeunit 50104.KirimEmail

- Depth: 2
- Call path: Page 50 → Codeunit 50104.SendApprove → Codeunit 50104.KirimEmail
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |
| Table 50041 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988966` — `PurchHeader.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988967` — `PurchHeader.GET(PurchHeader."Document Type"::Order,NoPO);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988969` — `UrutanApprv.SETFILTER(UrutanApprv."User ID",Useriden);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988970` — `UrutanApprv.FINDFIRST;`

---

### Codeunit 50104.KirimEmailPORelease

- Depth: 2
- Call path: Page 50 → Codeunit 415.SendEmailPORelease → Codeunit 50104.KirimEmailPORelease
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989088` — `PurchHeader.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989089` — `PurchHeader.GET(PurchHeader."Document Type"::Order,NoPO);`

---

### Codeunit 50107.BlockStocktakePurchaseHeader

- Depth: 2
- Call path: Page 50 → Codeunit 5751.CreateFromPurchOrder → Codeunit 50107.BlockStocktakePurchaseHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 13 |
| Table 50063 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989685` — `PurchaseLine.RESET;`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989686` — `PurchaseLine.SETRANGE("Document No.", PurchaseHeader."No.");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989687` — `PurchaseLine.SETRANGE("Document Type", PurchaseHeader."Document Type");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989688` — `PurchaseLine.SETRANGE(Type, PurchaseLine.Type::Item);`
- **exit** — IF ((PurchaseHeader."No." <> '')) THEN → IF (NOT PurchaseLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989690` — `EXIT;`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989692` — `tblStocktake.RESET;`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989693` — `tblStocktake.SETFILTER("Start Date", '<=%1', CURRENTDATETIME);`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989694` — `tblStocktake.SETFILTER("End Date", '>=%1', CURRENTDATETIME);`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document Type"::Invoice]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989697` — `tblStocktake.SETFILTER("Jenis Transaksi", 'IN|ALL')`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document Type"::Invoice]) ELSE → IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."Document Type"::"Return Order"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989699` — `tblStocktake.SETFILTER("Jenis Transaksi", 'OUT|ALL');`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (tblStocktake.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989702-2989703` — `REPEAT
            PurchaseLine.SETRANGE("Item Category Code");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989704` — `PurchaseLine.SETRANGE("Product Group Code");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989705` — `PurchaseLine.SETRANGE("No.");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989707` — `PurchaseLine.SETFILTER("Location Code", tblStocktake."Location Code");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989711` — `PurchaseLine.SETFILTER("Item Category Code", tblStocktake."Item Category Code")`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989713` — `PurchaseLine.SETFILTER("Product Group Code", tblStocktake."Product Group Code")`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989715` — `PurchaseLine.SETFILTER("No.", tblStocktake."Item No.");`
- **error** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF (PurchaseLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989717` — `ERROR(Text001, FORMAT(PurchaseLine."No."));`

---

### Codeunit 5063.StorePurchDocument

- Depth: 2
- Call path: Page 50 → Codeunit 5063.ArchivePurchDocument → Codeunit 5063.StorePurchDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 4 |
| Table 38 | REF | 1 |
| Table 5109 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2856834` — `PurchHeaderArchive.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2856840` — `PurchLine.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2856841` — `PurchLine.SETRANGE("Document No.",PurchHeader."No.");`

---

### Codeunit 5700.GetPurchasesFilter2

- Depth: 2
- Call path: Page 50 → Codeunit 5700.GetPurchasesFilter → Codeunit 5700.GetPurchasesFilter2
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
  - Evidence: `AllObjects.txt:2881352` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881360` — `EXIT(PurchUserRespCenter);`

---

### Codeunit 5751.GetRequireReceiveRqst

- Depth: 2
- Call path: Page 50 → Codeunit 5751.CreateFromPurchOrder → Codeunit 5751.GetRequireReceiveRqst
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — IF (WhseRqst.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886676` — `WhseRqst.SETFILTER("Location Code",LocationCode);`

---

### Codeunit 66.ApplyInvDiscBasedOnAmt

- Depth: 2
- Call path: Page 50 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnAmt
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
  - Evidence: `AllObjects.txt:2764103-2764105` — `WITH PurchHeader DO BEGIN
        IF NOT InvoiceDiscIsAllowed("Invoice Disc. Code") THEN
          ERROR(STRSUBSTNO(AmountInvDiscErr,FIELDCAPTION("Invoice Discount Amount")));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764107` — `PurchLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764108` — `PurchLine.SETRANGE("Document Type","Document Type");`
- **error** — IF ((InvDiscBaseAmount = 0) AND (InvoiceDiscountAmount > 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764115` — `ERROR(InvDiscBaseAmountIsZeroErr);`

---

### Codeunit 66.ApplyInvDiscBasedOnPct

- Depth: 2
- Call path: Page 50 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ApplyInvDiscBasedOnPct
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
  - Evidence: `AllObjects.txt:2764135-2764136` — `WITH PurchHeader DO BEGIN
        PurchLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764137` — `PurchLine.SETRANGE("Document Type","Document Type");`
- **object_run** — IF (PurchLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764139` — `CODEUNIT.RUN(CODEUNIT::"Purch.-Calc.Discount",PurchLine);`

---

### Codeunit 66.ShouldRedistributeInvoiceDiscountAmount

- Depth: 2
- Call path: Page 50 → Codeunit 66.ApplyDefaultInvoiceDiscount → Codeunit 66.ShouldRedistributeInvoiceDiscountAmount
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
  - Evidence: `AllObjects.txt:2764187` — `PurchHeader.CALCFIELDS("Recalculate Invoice Disc.");`
- **exit** — IF (NOT PurchHeader."Recalculate Invoice Disc.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764190` — `EXIT(FALSE);`
- **exit** — IF ((PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) AND
         (PurchHeader."Invoice Discount Value" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764195` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764197` — `PurchPayablesSetup.GET;`
- **exit** — IF ((NOT PurchPayablesSetup."Calc. Inv. Discount") AND
         (PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::None)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764201` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764203` — `EXIT(TRUE);`

---

### Codeunit 6620.ShowPurchDoc

- Depth: 2
- Call path: Page 50 → Report 6698.ShowDocument → Codeunit 6620.ShowPurchDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931546-2931549` — `WITH ToPurchHeader DO
        CASE "Document Type" OF
          "Document Type"::Order:
            PAGE.RUN(PAGE::"Purchase Order",ToPurchHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931550-2931551` — `"Document Type"::Invoice:
            PAGE.RUN(PAGE::"Purchase Invoice",ToPurchHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931552-2931553` — `"Document Type"::"Return Order":
            PAGE.RUN(PAGE::"Purchase Return Order",ToPurchHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931554-2931555` — `"Document Type"::"Credit Memo":
            PAGE.RUN(PAGE::"Purchase Credit Memo",ToPurchHeader);`

---

### Codeunit 6620.TransfldsFromSalesToPurchLine

- Depth: 2
- Call path: Page 50 → Codeunit 5702.GetSpecialOrders → Codeunit 6620.TransfldsFromSalesToPurchLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 1402.SetFieldsVisibility

- Depth: 2
- Call path: Page 50.SetDocNoVisible → Codeunit 1400.PurchaseDocumentNoIsVisible → Page 1402.SetFieldsVisibility
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 178.GetSelected

- Depth: 2
- Call path: Page 50 → Table 175.InsertPurchLines → Page 178.GetSelected
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 5753.GetLastReceiptHeader

- Depth: 2
- Call path: Page 50 → Codeunit 5751.CreateFromPurchOrder → Report 5753.GetLastReceiptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 175.ApplyStdCodesToPurchaseLines

- Depth: 2
- Call path: Page 50 → Table 175.InsertPurchLines → Table 175.ApplyStdCodesToPurchaseLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 173 | READ | 1 |
| Table 174 | READ | 3 |
| Table 39 | READ | 2 |
| Table 4 | READ | 1 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (PurchHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49722` — `Currency.GET(PurchHeader."Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49724` — `StdVendPurchCode.TESTFIELD(Code);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49725` — `StdVendPurchCode.TESTFIELD("Vendor No.",PurchHeader."Buy-from Vendor No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49726` — `StdPurchCode.GET(StdVendPurchCode.Code);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49727` — `StdPurchCode.TESTFIELD("Currency Code",PurchHeader."Currency Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49728` — `StdPurchLine.SETRANGE("Standard Purchase Code",StdVendPurchCode.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49731` — `PurchLine.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49732` — `PurchLine.SETRANGE("Document No.",PurchHeader."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49743` — `PurchLine.VALIDATE(Type,StdPurchLine.Type);`
- **record_validation** — IF (StdPurchLine.Type = StdPurchLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49745` — `PurchLine.VALIDATE("No.",StdPurchLine."No.");`
- **record_validation** — IF (StdPurchLine.Type = StdPurchLine.Type::" ") ELSE → IF (NOT StdPurchLine.EmptyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49749` — `StdPurchLine.TESTFIELD("No.");`
- **record_validation** — IF (StdPurchLine.Type = StdPurchLine.Type::" ") ELSE → IF (NOT StdPurchLine.EmptyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49750` — `PurchLine.VALIDATE("No.",StdPurchLine."No.");`
- **record_validation** — IF (StdPurchLine.Type = StdPurchLine.Type::" ") ELSE → IF (NOT StdPurchLine.EmptyLine) THEN → IF (StdPurchLine."Variant Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49752` — `PurchLine.VALIDATE("Variant Code",StdPurchLine."Variant Code");`
- **record_validation** — IF (StdPurchLine.Type = StdPurchLine.Type::" ") ELSE → IF (NOT StdPurchLine.EmptyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49753` — `PurchLine.VALIDATE(Quantity,StdPurchLine.Quantity);`
- **record_validation** — IF (StdPurchLine.Type = StdPurchLine.Type::" ") ELSE → IF (NOT StdPurchLine.EmptyLine) THEN → IF (StdPurchLine."Unit of Measure Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49755` — `PurchLine.VALIDATE("Unit of Measure Code",StdPurchLine."Unit of Measure Code");`
- **record_validation** — IF (StdPurchLine.Type = StdPurchLine.Type::" ") ELSE → IF (NOT StdPurchLine.EmptyLine) THEN → IF ((StdPurchLine.Type = StdPurchLine.Type::"G/L Account") OR
                 (StdPurchLine.Type = StdPurchLine.Type::"Charge (Item)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49760-49763` — `PurchLine.VALIDATE(
                  "Direct Unit Cost",
                  ROUND(StdPurchLine."Amount Excl. VAT" *
                    (PurchLine."VAT %" / 100 * Factor + 1),Currency."Unit-Amount Rounding Precision"));`
- **record_write** — IF (StdPurchLine.InsertLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:49773` — `PurchLine.INSERT(TRUE);`

---

## 4. Condition-to-data lineage

### Page 50.BuyfromVendorNoOnAfterValidate

IF condition: GETFILTER("Buy-from Vendor No.") = xRec."Buy-from Vendor No."
- Source: AllObjects.txt:3070904
- Table field references:
  - xRec.Buy-from Vendor No.: unresolved (record_variable_not_found)
  - Rec -> Table 38 (Purchase Header).Buy-from Vendor No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Buy-from Vendor No." <> xRec."Buy-from Vendor No."
- Source: AllObjects.txt:3070905
- Table field references:
  - xRec.Buy-from Vendor No.: unresolved (record_variable_not_found)
  - Rec -> Table 38 (Purchase Header).Buy-from Vendor No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GETFILTER("Buy-from Vendor No.") = xRec."Buy-from Vendor No.") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 50.Post

IF condition: "Job Queue Status" = "Job Queue Status"::"Scheduled for Posting"
- Source: AllObjects.txt:3070892
- Table field references:
  - Rec -> Table 38 (Purchase Header).Job Queue Status [Field 160, Option]
- Option member: Job Queue Status::Scheduled for Posting - resolved; allowed values: [, Scheduled for Posting, Error, Posting]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1400.PurchaseDocumentNoIsVisible

IF condition: DocNo <> ''
- Source: AllObjects.txt:2853596
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries.GET(DocNoSeries)
- Source: AllObjects.txt:2853601
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo <> '') = True
    - DocNoSeries := DeterminePurchaseSeriesNo(DocType) (source line 2853599)
      - Upstream DocType has no tracked assignment on this path
  - Incoming path 2: IF (DocNo <> '') = False
    - DocNoSeries := DeterminePurchaseSeriesNo(DocType) (source line 2853599)
      - Upstream DocType has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries.GET(DocNoSeries)
- Source: AllObjects.txt:2853605
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo <> '') = True -> IF (NOT NoSeries.GET(DocNoSeries)) = True
    - DocNoSeries := DeterminePurchaseSeriesNo(DocType) (source line 2853604)
      - Upstream DocType has no tracked assignment on this path
  - Incoming path 2: IF (DocNo <> '') = False -> IF (NOT NoSeries.GET(DocNoSeries)) = True
    - DocNoSeries := DeterminePurchaseSeriesNo(DocType) (source line 2853604)
      - Upstream DocType has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 228.PrintPurchHeader

IF condition: PurchSetup."Calc. Inv. Discount"
- Source: AllObjects.txt:2784328
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Calc. Inv. Discount [Field 20, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 229.PrintPurchHeader

IF condition: PurchSetup."Calc. Inv. Discount"
- Source: AllObjects.txt:2784555
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Calc. Inv. Discount [Field 20, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PurchHeader."Document Type"
- Source: AllObjects.txt:2784564
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 415.PerformManualRelease

IF condition: PurchHeader."Shortcut Dimension 1 Code"=''
- Source: AllObjects.txt:2802824
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Shortcut Dimension 1 Code [Field 29, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Shortcut Dimension 1 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine.FINDFIRST
- Source: AllObjects.txt:2802834
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Shortcut Dimension 1 Code"='') = True
    - Unresolved incoming values: PurchLine.FINDFIRST
  - Incoming path 2: IF (PurchHeader."Shortcut Dimension 1 Code"='') = False
    - Unresolved incoming values: PurchLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader)
- Source: AllObjects.txt:2802853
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
- Source: AllObjects.txt:2802854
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
- Source: AllObjects.txt:2802862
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
- Source: AllObjects.txt:2802863
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry.FINDSET
- Source: AllObjects.txt:2802876
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Shortcut Dimension 1 Code"='') = False -> IF (PurchLine.FINDFIRST) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader)) = False -> IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) = True -> CASE Status IN (Status::Open)
    - Unresolved incoming values: ApprovalEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovedOnly AND TestApprovalLimit(PurchHeader)
- Source: AllObjects.txt:2802882
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Shortcut Dimension 1 Code"='') = False -> IF (PurchLine.FINDFIRST) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestPurchasePayment(PurchHeader)) = False -> IF (ApprovalManagement.CheckApprPurchaseDocument(PurchHeader)) = True -> CASE Status IN (Status::Open) -> IF (ApprovalEntry.FINDSET) = True
    - Unresolved incoming values: ApprovedOnly, PurchHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 415.SendEmailPORelease

IF condition: (PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')
- Source: AllObjects.txt:2802960
- Table field references:
  - PurchHdr -> Table 38 (Purchase Header).Responsibility Center [Field 5700, Code10]
  - PurchHdr -> Table 38 (Purchase Header).Buy-from Vendor No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHdr."Responsibility Center", PurchHdr."Buy-from Vendor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RespCenter.FINDFIRST
- Source: AllObjects.txt:2802967
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')) = False
    - Unresolved incoming values: RespCenter.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RespCenter."Approval PO"
- Source: AllObjects.txt:2802969
- Table field references:
  - RespCenter -> Table 5714 (Responsibility Center).Approval PO [Field 50056, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')) = False -> IF (RespCenter.FINDFIRST) = True
    - Unresolved incoming values: RespCenter."Approval PO"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vendor.FINDFIRST
- Source: AllObjects.txt:2802972
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')) = False -> IF (RespCenter.FINDFIRST) = True -> IF (RespCenter."Approval PO") = True
    - Unresolved incoming values: Vendor.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vendor."Not Include Approval PO"=FALSE
- Source: AllObjects.txt:2802973
- Table field references:
  - Vendor -> Table 23 (Vendor).Not Include Approval PO [Field 50053, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')) = False -> IF (RespCenter.FINDFIRST) = True -> IF (RespCenter."Approval PO") = True -> IF (Vendor.FINDFIRST) = True
    - Unresolved incoming values: Vendor."Not Include Approval PO"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHdr."Document Type" = PurchHdr."Document Type"::Order
- Source: AllObjects.txt:2802977
- Table field references:
  - PurchHdr -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')) = False -> IF (RespCenter.FINDFIRST) = True -> IF (RespCenter."Approval PO") = True -> IF (Vendor.FINDFIRST) = True -> IF (Vendor."Not Include Approval PO"=FALSE) = True
    - Unresolved incoming values: PurchHdr."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'')
- Source: AllObjects.txt:2802979
- Table field references:
  - UserSetup -> Table 91 (User Setup).E-Mail [Field 17, Text250]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchHdr."Responsibility Center"='DIVISI III') AND (PurchHdr."Buy-from Vendor No."='101')) = False -> IF (RespCenter.FINDFIRST) = True -> IF (RespCenter."Approval PO") = True -> IF (Vendor.FINDFIRST) = True -> IF (Vendor."Not Include Approval PO"=FALSE) = True -> IF (PurchHdr."Document Type" = PurchHdr."Document Type"::Order) = True
    - Unresolved incoming values: USERID, UserSetup."E-Mail"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code")) AND (Country."Default User (Purchase)" <> '')
- Source: AllObjects.txt:2802980
- Table field references:
  - PurchHdr -> Table 38 (Purchase Header).Pay-to Country/Region Code [Field 87, Code10]
  - Country -> Table 9 (Country/Region).Default User (Purchase) [Field 50001, Code50]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RespCenter.FINDFIRST) = True -> IF (RespCenter."Approval PO") = True -> IF (Vendor.FINDFIRST) = True -> IF (Vendor."Not Include Approval PO"=FALSE) = True -> IF (PurchHdr."Document Type" = PurchHdr."Document Type"::Order) = True -> IF (UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'')) = True
    - Unresolved incoming values: PurchHdr."Pay-to Country/Region Code", Country."Default User (Purchase)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup1."E-Mail" = ''
- Source: AllObjects.txt:2802984
- Table field references:
  - UserSetup1 -> Table 91 (User Setup).E-Mail [Field 17, Text250]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RespCenter."Approval PO") = True -> IF (Vendor.FINDFIRST) = True -> IF (Vendor."Not Include Approval PO"=FALSE) = True -> IF (PurchHdr."Document Type" = PurchHdr."Document Type"::Order) = True -> IF (UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'')) = True -> IF ((PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code…) = True
    - Unresolved incoming values: UserSetup1."E-Mail"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup2."E-Mail" = ''
- Source: AllObjects.txt:2802987
- Table field references:
  - UserSetup2 -> Table 91 (User Setup).E-Mail [Field 17, Text250]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Vendor.FINDFIRST) = True -> IF (Vendor."Not Include Approval PO"=FALSE) = True -> IF (PurchHdr."Document Type" = PurchHdr."Document Type"::Order) = True -> IF (UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'')) = True -> IF ((PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code…) = True -> IF (UserSetup1."E-Mail" = '') = False
    - Unresolved incoming values: UserSetup2."E-Mail"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRPOS(UserSetup."E-Mail",';') <> 0
- Source: AllObjects.txt:2802991
- Table field references:
  - UserSetup -> Table 91 (User Setup).E-Mail [Field 17, Text250]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Vendor."Not Include Approval PO"=FALSE) = True -> IF (PurchHdr."Document Type" = PurchHdr."Document Type"::Order) = True -> IF (UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'')) = True -> IF ((PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code…) = True -> IF (UserSetup1."E-Mail" = '') = False -> IF (UserSetup2."E-Mail" = '') = False
    - Unresolved incoming values: UserSetup."E-Mail"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchSetup."Default User Purchaser" <> ''
- Source: AllObjects.txt:2802999
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Default User Purchaser [Field 50053, Code50]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RespCenter."Approval PO") = True -> IF (Vendor.FINDFIRST) = True -> IF (Vendor."Not Include Approval PO"=FALSE) = True -> IF (PurchHdr."Document Type" = PurchHdr."Document Type"::Order) = True -> IF (UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'')) = True -> IF ((PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code…) = False
    - Unresolved incoming values: PurchSetup."Default User Purchaser"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup1."E-Mail" = ''
- Source: AllObjects.txt:2803003
- Table field references:
  - UserSetup1 -> Table 91 (User Setup).E-Mail [Field 17, Text250]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Vendor.FINDFIRST) = True -> IF (Vendor."Not Include Approval PO"=FALSE) = True -> IF (PurchHdr."Document Type" = PurchHdr."Document Type"::Order) = True -> IF (UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'')) = True -> IF ((PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code…) = False -> IF (PurchSetup."Default User Purchaser" <> '') = True
    - Unresolved incoming values: UserSetup1."E-Mail"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup2."E-Mail" = ''
- Source: AllObjects.txt:2803006
- Table field references:
  - UserSetup2 -> Table 91 (User Setup).E-Mail [Field 17, Text250]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Vendor."Not Include Approval PO"=FALSE) = True -> IF (PurchHdr."Document Type" = PurchHdr."Document Type"::Order) = True -> IF (UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'')) = True -> IF ((PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code…) = False -> IF (PurchSetup."Default User Purchaser" <> '') = True -> IF (UserSetup1."E-Mail" = '') = False
    - Unresolved incoming values: UserSetup2."E-Mail"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRPOS(UserSetup."E-Mail",';') <> 0
- Source: AllObjects.txt:2803010
- Table field references:
  - UserSetup -> Table 91 (User Setup).E-Mail [Field 17, Text250]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHdr."Document Type" = PurchHdr."Document Type"::Order) = True -> IF (UserSetup.GET(USERID) AND (UserSetup."E-Mail"<>'')) = True -> IF ((PurchHdr."Pay-to Country/Region Code" <> '') AND (Country.GET(PurchHdr."Pay-to Country/Region Code…) = False -> IF (PurchSetup."Default User Purchaser" <> '') = True -> IF (UserSetup1."E-Mail" = '') = False -> IF (UserSetup2."E-Mail" = '') = False
    - Unresolved incoming values: UserSetup."E-Mail"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 427.SendPurchDoc

IF condition: ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer"
- Source: AllObjects.txt:2809686
- Table field references:
  - ICPartner -> Table 413 (IC Partner).Inbox Type [Field 4, Option]
- Option member: Inbox Type::No IC Transfer - resolved; allowed values: File Location, Database, E-Mail, No IC Transfer
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ICPartner."Inbox Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Post
- Source: AllObjects.txt:2809687
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") = True
    - Unresolved incoming values: Post
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Post
- Source: AllObjects.txt:2809692
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") = True -> IF (Post) = True
    - Unresolved incoming values: Post
  - Incoming path 2: IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") = True -> IF (Post) = False
    - Unresolved incoming values: Post
  - Incoming path 3: IF (ICPartner."Inbox Type" = ICPartner."Inbox Type"::"No IC Transfer") = False
    - Unresolved incoming values: Post
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.CancelPurchaseApprovalRequest

IF condition: PurchaseHeader.Status <> PurchaseHeader.Status::Released
- Source: AllObjects.txt:2814234
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApprovalSetup.GET
- Source: AllObjects.txt:2814235
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry.FIND('-')
- Source: AllObjects.txt:2814245
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True
  - Incoming path 2: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
- Source: AllObjects.txt:2814255
- Table field references:
  - ApprovalSetup.Cancellations AND ShowMessage AND SendMail: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True
    - Unresolved incoming values: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
  - Incoming path 2: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True
    - Unresolved incoming values: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MailCreated
- Source: AllObjects.txt:2814261
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True
    - MailCreated := TRUE (source line 2814257)
  - Incoming path 2: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True
    - MailCreated := TRUE (source line 2814257)
  - Incoming path 3: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False
    - Unresolved incoming values: MailCreated
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))
- Source: AllObjects.txt:2814267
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
- Source: AllObjects.txt:2814271
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - Incoming path 2: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - Incoming path 3: IF (PurchaseHeader.Status <> PurchaseHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - 18 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.PrePostApprovalCheck

IF condition: SalesHeader."No." <> ''
- Source: AllObjects.txt:2815055
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.SendPurchaseApprovalRequest

IF condition: NOT ApprovalSetup.GET
- Source: AllObjects.txt:2814172
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PurchLinesExist
- Source: AllObjects.txt:2814175
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = True
    - Unresolved incoming values: PurchLinesExist
  - Incoming path 2: IF (NOT ApprovalSetup.GET) = False
    - Unresolved incoming values: PurchLinesExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TemplateRec.FIND('-')
- Source: AllObjects.txt:2814184
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = True -> IF (NOT PurchLinesExist) = True
  - Incoming path 2: IF (NOT ApprovalSetup.GET) = False -> IF (NOT PurchLinesExist) = True
  - Incoming path 3: IF (NOT ApprovalSetup.GET) = True -> IF (NOT PurchLinesExist) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FindApproverPurchase(PurchaseHeader,ApprovalSetup,TemplateRec)
- Source: AllObjects.txt:2814190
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
- Source: AllObjects.txt:2814195
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestPurchasePrepayment(PurchaseHeader)
- Source: AllObjects.txt:2814197
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = False -> IF (NOT PurchLinesExist) = False -> IF (TemplateRec.FIND('-')) = False -> IF (NOT FindApproverPurchase(PurchaseHeader,ApprovalSetup,TemplateRec)) = False -> CASE MessageType IN (MessageType::AutomaticPrePayment)
    - Unresolved incoming values: PurchaseHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestPurchasePayment(PurchaseHeader)
- Source: AllObjects.txt:2814206
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = False -> IF (NOT PurchLinesExist) = False -> IF (TemplateRec.FIND('-')) = False -> IF (NOT FindApproverPurchase(PurchaseHeader,ApprovalSetup,TemplateRec)) = False -> CASE MessageType IN (MessageType::AutomaticPayment)
    - Unresolved incoming values: PurchaseHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 445.PostPrepmtCrMemoYN

IF condition: Print
- Source: AllObjects.txt:2820078
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Print
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 445.PostPrepmtInvoiceYN

IF condition: Print
- Source: AllObjects.txt:2820058
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Print
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50104.SendApprove

IF condition: NOT CONFIRM('Apakah anda mau meminta tanda tangan?')
- Source: AllObjects.txt:2988894
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."E-Mail"=''
- Source: AllObjects.txt:2988902
- Table field references:
  - UserSetup -> Table 91 (User Setup).E-Mail [Field 17, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True
    - Unresolved incoming values: UserSetup."E-Mail"
  - Incoming path 2: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = False
    - Unresolved incoming values: UserSetup."E-Mail"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Code")) AND         (Country."Default User (Purchase)"<>'')
- Source: AllObjects.txt:2988904
- Table field references:
  - PurchHdr -> Table 38 (Purchase Header).Buy-from Country/Region Code [Field 90, Code10]
  - Country -> Table 9 (Country/Region).Default User (Purchase) [Field 50001, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True -> IF (UserSetup."E-Mail"='') = True
    - Unresolved incoming values: PurchHdr."Buy-from Country/Region Code", Country."Default User (Purchase)"
  - Incoming path 2: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = False -> IF (UserSetup."E-Mail"='') = True
    - Unresolved incoming values: PurchHdr."Buy-from Country/Region Code", Country."Default User (Purchase)"
  - Incoming path 3: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True -> IF (UserSetup."E-Mail"='') = False
    - Unresolved incoming values: PurchHdr."Buy-from Country/Region Code", Country."Default User (Purchase)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRPOS(Usersetup1."E-Mail",UserSetup."E-Mail")=0
- Source: AllObjects.txt:2988907
- Table field references:
  - Usersetup1 -> Table 91 (User Setup).E-Mail [Field 17, Text250]
  - UserSetup -> Table 91 (User Setup).E-Mail [Field 17, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True -> IF (UserSetup."E-Mail"='') = True -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = True
    - Unresolved incoming values: Usersetup1."E-Mail", UserSetup."E-Mail"
  - Incoming path 2: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = False -> IF (UserSetup."E-Mail"='') = True -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = True
    - Unresolved incoming values: Usersetup1."E-Mail", UserSetup."E-Mail"
  - Incoming path 3: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True -> IF (UserSetup."E-Mail"='') = False -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = True
    - Unresolved incoming values: Usersetup1."E-Mail", UserSetup."E-Mail"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRPOS(Usersetup1."E-Mail",UserSetup."E-Mail")=0
- Source: AllObjects.txt:2988912
- Table field references:
  - Usersetup1 -> Table 91 (User Setup).E-Mail [Field 17, Text250]
  - UserSetup -> Table 91 (User Setup).E-Mail [Field 17, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True -> IF (UserSetup."E-Mail"='') = True -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = False
    - Unresolved incoming values: Usersetup1."E-Mail", UserSetup."E-Mail"
  - Incoming path 2: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = False -> IF (UserSetup."E-Mail"='') = True -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = False
    - Unresolved incoming values: Usersetup1."E-Mail", UserSetup."E-Mail"
  - Incoming path 3: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True -> IF (UserSetup."E-Mail"='') = False -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = False
    - Unresolved incoming values: Usersetup1."E-Mail", UserSetup."E-Mail"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRPOS(UserSetup."E-Mail",';')<>0
- Source: AllObjects.txt:2988915
- Table field references:
  - UserSetup -> Table 91 (User Setup).E-Mail [Field 17, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True -> IF (UserSetup."E-Mail"='') = True -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = True -> IF (STRPOS(Usersetup1."E-Mail",UserSetup."E-Mail")=0) = True
    - Unresolved incoming values: UserSetup."E-Mail"
  - Incoming path 2: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = False -> IF (UserSetup."E-Mail"='') = True -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = True -> IF (STRPOS(Usersetup1."E-Mail",UserSetup."E-Mail")=0) = True
    - Unresolved incoming values: UserSetup."E-Mail"
  - Incoming path 3: IF (NOT CONFIRM('Apakah anda mau meminta tanda tangan?')) = True -> IF (UserSetup."E-Mail"='') = False -> IF ((PurchHdr."Buy-from Country/Region Code"<>'') AND (Country.GET(PurchHdr."Buy-from Country/Region Co…) = True -> IF (STRPOS(Usersetup1."E-Mail",UserSetup."E-Mail")=0) = True
    - Unresolved incoming values: UserSetup."E-Mail"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50104.UpdatePurchCommReqApprv

IF condition: PurchCommLine.FINDLAST
- Source: AllObjects.txt:2989178
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchCommLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5063.ArchivePurchDocument

IF condition: CONFIRM(            Text007,TRUE,PurchHeader."Document Type",            PurchHeader."No.")
- Source: AllObjects.txt:2856772
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
  - PurchHeader -> Table 38 (Purchase Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Text007, PurchHeader."Document Type", PurchHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5702.GetSpecialOrders

IF condition: (PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No." = '')
- Source: AllObjects.txt:2882421
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PAGE, SalesHeader, ACTION, SalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Ship-to Code" <> ''
- Source: AllObjects.txt:2882428
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No.…) = True
  - Incoming path 2: IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No.…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SpecialOrderExists(SalesHeader)
- Source: AllObjects.txt:2882430
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No.…) = True -> IF ("Ship-to Code" <> '') = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No.…) = False -> IF ("Ship-to Code" <> '') = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 3: IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No.…) = True -> IF ("Ship-to Code" <> '') = False
    - Unresolved incoming values: SalesHeader
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vendor.GET("Buy-from Vendor No.")
- Source: AllObjects.txt:2882433
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No.…) = True -> IF ("Ship-to Code" <> '') = True -> IF (SpecialOrderExists(SalesHeader)) = True
  - Incoming path 2: IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No.…) = False -> IF ("Ship-to Code" <> '') = True -> IF (SpecialOrderExists(SalesHeader)) = True
  - Incoming path 3: IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No.…) = True -> IF ("Ship-to Code" <> '') = False -> IF (SpecialOrderExists(SalesHeader)) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine.FINDLAST
- Source: AllObjects.txt:2882441
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No.…) = True -> IF ("Ship-to Code" <> '') = True -> IF (SpecialOrderExists(SalesHeader)) = True -> IF (Vendor.GET("Buy-from Vendor No.")) = True
    - Unresolved incoming values: PurchLine.FINDLAST
  - Incoming path 2: IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No.…) = False -> IF ("Ship-to Code" <> '') = True -> IF (SpecialOrderExists(SalesHeader)) = True -> IF (Vendor.GET("Buy-from Vendor No.")) = True
    - Unresolved incoming values: PurchLine.FINDLAST
  - Incoming path 3: IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No.…) = True -> IF ("Ship-to Code" <> '') = False -> IF (SpecialOrderExists(SalesHeader)) = True -> IF (Vendor.GET("Buy-from Vendor No.")) = True
    - Unresolved incoming values: PurchLine.FINDLAST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDSET
- Source: AllObjects.txt:2882455
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No.…) = True -> IF ("Ship-to Code" <> '') = True -> IF (SpecialOrderExists(SalesHeader)) = True -> IF (Vendor.GET("Buy-from Vendor No.")) = True -> IF (PurchLine.FINDLAST) = True
    - Unresolved incoming values: SalesLine.FINDSET
  - Incoming path 2: IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No.…) = False -> IF ("Ship-to Code" <> '') = True -> IF (SpecialOrderExists(SalesHeader)) = True -> IF (Vendor.GET("Buy-from Vendor No.")) = True -> IF (PurchLine.FINDLAST) = True
    - Unresolved incoming values: SalesLine.FINDSET
  - Incoming path 3: IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No.…) = True -> IF ("Ship-to Code" <> '') = False -> IF (SpecialOrderExists(SalesHeader)) = True -> IF (Vendor.GET("Buy-from Vendor No.")) = True -> IF (PurchLine.FINDLAST) = True
    - Unresolved incoming values: SalesLine.FINDSET
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferExtendedText.PurchCheckIfAnyExtText(PurchLine,TRUE)
- Source: AllObjects.txt:2882480
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No.…) = True -> IF ("Ship-to Code" <> '') = True -> IF (SpecialOrderExists(SalesHeader)) = True -> IF (Vendor.GET("Buy-from Vendor No.")) = True -> IF (PurchLine.FINDLAST) = True -> IF (SalesLine.FINDSET) = True
    - Unresolved incoming values: PurchLine
  - Incoming path 2: IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No.…) = False -> IF ("Ship-to Code" <> '') = True -> IF (SpecialOrderExists(SalesHeader)) = True -> IF (Vendor.GET("Buy-from Vendor No.")) = True -> IF (PurchLine.FINDLAST) = True -> IF (SalesLine.FINDSET) = True
    - Unresolved incoming values: PurchLine
  - Incoming path 3: IF ((PAGE.RUNMODAL(PAGE::"Sales List",SalesHeader) <> ACTION::LookupOK) OR            (SalesHeader."No.…) = True -> IF ("Ship-to Code" <> '') = False -> IF (SpecialOrderExists(SalesHeader)) = True -> IF (Vendor.GET("Buy-from Vendor No.")) = True -> IF (PurchLine.FINDLAST) = True -> IF (SalesLine.FINDSET) = True
    - Unresolved incoming values: PurchLine
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine2.FINDLAST
- Source: AllObjects.txt:2882484
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Ship-to Code" <> '') = True -> IF (SpecialOrderExists(SalesHeader)) = True -> IF (Vendor.GET("Buy-from Vendor No.")) = True -> IF (PurchLine.FINDLAST) = True -> IF (SalesLine.FINDSET) = True -> IF (TransferExtendedText.PurchCheckIfAnyExtText(PurchLine,TRUE)) = True
    - Unresolved incoming values: PurchLine2.FINDLAST
  - Incoming path 2: IF ("Ship-to Code" <> '') = True -> IF (SpecialOrderExists(SalesHeader)) = True -> IF (Vendor.GET("Buy-from Vendor No.")) = True -> IF (PurchLine.FINDLAST) = True -> IF (SalesLine.FINDSET) = True -> IF (TransferExtendedText.PurchCheckIfAnyExtText(PurchLine,TRUE)) = True
    - Unresolved incoming values: PurchLine2.FINDLAST
  - Incoming path 3: IF ("Ship-to Code" <> '') = False -> IF (SpecialOrderExists(SalesHeader)) = True -> IF (Vendor.GET("Buy-from Vendor No.")) = True -> IF (PurchLine.FINDLAST) = True -> IF (SalesLine.FINDSET) = True -> IF (TransferExtendedText.PurchCheckIfAnyExtText(PurchLine,TRUE)) = True
    - Unresolved incoming values: PurchLine2.FINDLAST
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5751.CreateFromPurchOrder

IF condition: WhseRqst.FINDFIRST
- Source: AllObjects.txt:2886574
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 66.ApplyDefaultInvoiceDiscount

IF condition: NOT ShouldRedistributeInvoiceDiscountAmount(PurchHeader)
- Source: AllObjects.txt:2764078
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount
- Source: AllObjects.txt:2764081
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
- Source: AllObjects.txt:2764085
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShouldRedistributeInvoiceDiscountAmount(PurchHeader)) = True -> IF (PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) = True
    - Unresolved incoming values: ShowSetToZeroMessage
  - Incoming path 2: IF (NOT ShouldRedistributeInvoiceDiscountAmount(PurchHeader)) = False -> IF (PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) = True
    - Unresolved incoming values: ShowSetToZeroMessage
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 511.GetParameter

IF condition: UseExchRate OR NOT FAUsed
- Source: AllObjects.txt:3143753
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseExchRate, FAUsed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 658.Setfilters

IF condition: TableId <> 0
- Source: AllObjects.txt:3161148
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TableId
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentNo <> ''
- Source: AllObjects.txt:3161153
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TableId <> 0) = True
    - Unresolved incoming values: DocumentNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 6698.ShowDocument

IF condition: ToPurchHeader.FIND
- Source: AllObjects.txt:1712140
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchHeader.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text001,TRUE,ToPurchHeader."Document Type",ToPurchHeader."No.")
- Source: AllObjects.txt:1712141
- Table field references:
  - ToPurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
  - ToPurchHeader -> Table 38 (Purchase Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchHeader.FIND) = True
    - Unresolved incoming values: Text001, ToPurchHeader."Document Type", ToPurchHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 175.InsertPurchLines

IF condition: StdVendPurchCodes.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:49702
- Table field references:
  - StdVendPurchCodes.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StdVendPurchCodes.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdVendPurchCode.FINDSET
- Source: AllObjects.txt:49704
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (StdVendPurchCodes.RUNMODAL = ACTION::LookupOK) = True
    - Unresolved incoming values: StdVendPurchCode.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1400.DeterminePurchaseSeriesNo

CASE condition: DocType
- Source: AllObjects.txt:2853642
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1400.ForceShowNoSeriesForDocNo

IF condition: NOT NoSeriesRelationship.ISEMPTY
- Source: AllObjects.txt:2853669
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoSeriesRelationship.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries."Manual Nos." OR (NoSeries."Default Nos." = FALSE)
- Source: AllObjects.txt:2853672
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
- Source: AllObjects.txt:2784199
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.InsertPurchExtText

IF condition: ToPurchLine.FIND('>')
- Source: AllObjects.txt:2794938
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineSpacing = 0
- Source: AllObjects.txt:2794942
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.FIND('>')) = True
    - LineSpacing := (ToPurchLine."Line No." - PurchLine."Line No.") DIV           (1 + TmpExtTextLine.COUNT) (source line 2794939)
      - Upstream ToPurchLine."Line No." has no tracked assignment on this path
      - Upstream PurchLine."Line No." has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TmpExtTextLine.FIND('-')
- Source: AllObjects.txt:2794950
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True
  - Incoming path 2: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = False
  - Incoming path 3: IF (ToPurchLine.FIND('>')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.PurchCheckIfAnyExtText

IF condition: PurchLine."Line No." <> 0
- Source: AllObjects.txt:2794744
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Unconditionally
- Source: AllObjects.txt:2794749
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." <> 0) = True
    - Unresolved incoming values: Unconditionally
  - Incoming path 2: IF (PurchLine."Line No." <> 0) = False
    - Unresolved incoming values: Unconditionally
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PurchLine.Type
- Source: AllObjects.txt:2794752
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.GET(PurchLine."No.")
- Source: AllObjects.txt:2794757
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE PurchLine.Type IN (PurchLine.Type::"G/L Account")
    - Unresolved incoming values: PurchLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET(PurchLine."No.")
- Source: AllObjects.txt:2794762
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE PurchLine.Type IN (PurchLine.Type::Item)
    - Unresolved incoming values: PurchLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AutoText
- Source: AllObjects.txt:2794767
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." <> 0) = True -> IF (Unconditionally) = True
    - AutoText := TRUE (source line 2794750)
  - Incoming path 2: IF (PurchLine."Line No." <> 0) = False -> IF (Unconditionally) = True
    - AutoText := TRUE (source line 2794750)
  - Incoming path 3: IF (PurchLine."Line No." <> 0) = True -> IF (Unconditionally) = False -> CASE PurchLine.Type IN (PurchLine.Type::" ")
    - AutoText := TRUE (source line 2794754)
  - 11 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PurchLine."Document Type"
- Source: AllObjects.txt:2794772
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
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

### Codeunit 415.TestApprovalLimit

IF condition: UserSetup."Unlimited Purchase Approval"
- Source: AllObjects.txt:2802935
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Purchase Approval [Field 15, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UserSetup."Unlimited Purchase Approval"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AppAmountLCY > UserSetup."Purchase Amount Approval Limit"
- Source: AllObjects.txt:2802938
- Table field references:
  - UserSetup -> Table 91 (User Setup).Purchase Amount Approval Limit [Field 13, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserSetup."Unlimited Purchase Approval") = True
    - Unresolved incoming values: AppAmountLCY, UserSetup."Purchase Amount Approval Limit"
  - Incoming path 2: IF (UserSetup."Unlimited Purchase Approval") = False
    - Unresolved incoming values: AppAmountLCY, UserSetup."Purchase Amount Approval Limit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 427.CreateOutboxPurchDocTrans

CASE condition: "Document Type"
- Source: AllObjects.txt:2809990
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rejection
- Source: AllObjects.txt:2810003
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::Order)
    - Unresolved incoming values: Rejection
  - Incoming path 2: CASE "Document Type" IN ("Document Type"::Invoice)
    - Unresolved incoming values: Rejection
  - Incoming path 3: CASE "Document Type" IN ("Document Type"::"Credit Memo")
    - Unresolved incoming values: Rejection
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ICOutBoxPurchHeader."Currency Code" = ''
- Source: AllObjects.txt:2810013
- Table field references:
  - ICOutBoxPurchHeader -> Table 428 (IC Outbox Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::Order) -> IF (Rejection) = True
    - Unresolved incoming values: ICOutBoxPurchHeader."Currency Code"
  - Incoming path 2: CASE "Document Type" IN ("Document Type"::Invoice) -> IF (Rejection) = True
    - Unresolved incoming values: ICOutBoxPurchHeader."Currency Code"
  - Incoming path 3: CASE "Document Type" IN ("Document Type"::"Credit Memo") -> IF (Rejection) = True
    - Unresolved incoming values: ICOutBoxPurchHeader."Currency Code"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine.FIND('-')
- Source: AllObjects.txt:2810021
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::Order) -> IF (Rejection) = True -> IF (ICOutBoxPurchHeader."Currency Code" = '') = True
  - Incoming path 2: CASE "Document Type" IN ("Document Type"::Invoice) -> IF (Rejection) = True -> IF (ICOutBoxPurchHeader."Currency Code" = '') = True
  - Incoming path 3: CASE "Document Type" IN ("Document Type"::"Credit Memo") -> IF (Rejection) = True -> IF (ICOutBoxPurchHeader."Currency Code" = '') = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PurchLine."Document Type"
- Source: AllObjects.txt:2810025
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine.Type = PurchLine.Type::" "
- Source: AllObjects.txt:2810042
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type:: - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE "Document Type" IN ("Document Type"::Order) -> IF (Rejection) = True -> IF (ICOutBoxPurchHeader."Currency Code" = '') = True -> IF (PurchLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: PurchLine.Type
  - Incoming path 2: CASE "Document Type" IN ("Document Type"::Order) -> IF (Rejection) = True -> IF (ICOutBoxPurchHeader."Currency Code" = '') = True -> IF (PurchLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: PurchLine.Type
  - Incoming path 3: CASE 
    - Unresolved incoming values: PurchLine.Type
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: INSERT(TRUE)
- Source: AllObjects.txt:2810044
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Rejection) = True -> IF (ICOutBoxPurchHeader."Currency Code" = '') = True -> IF (PurchLine.FIND('-')) = True -> CASE  -> IF (PurchLine.Type = PurchLine.Type::" ") = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LinesCreated
- Source: AllObjects.txt:2810049
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - LinesCreated := TRUE (source line 2810045)
  - Incoming path 2: CASE  -> IF (INSERT(TRUE)) = True -> CASE 
    - LinesCreated := TRUE (source line 2810045)
  - Incoming path 3: CASE 
    - LinesCreated := TRUE (source line 2810045)
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Post
- Source: AllObjects.txt:2810051
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (LinesCreated) = True
    - Unresolved incoming values: Post
  - Incoming path 2: CASE  -> IF (INSERT(TRUE)) = True -> CASE  -> IF (LinesCreated) = True
    - Unresolved incoming values: Post
  - Incoming path 3: CASE  -> IF (LinesCreated) = True
    - Unresolved incoming values: Post
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.FindApproverPurchase

CASE condition: ApprovalTemplates."Approval Type"
- Source: AllObjects.txt:2814610
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Approval Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader."Purchaser Code" = ''
- Source: AllObjects.txt:2814613
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Purchaser Code [Field 43, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser")
    - Unresolved incoming values: PurchaseHeader."Purchaser Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ApprovalTemplates."Limit Type"
- Source: AllObjects.txt:2814617
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Limit Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814622
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR                       (UserSetup."Purchase Amount Approval Limit" = 0))
- Source: AllObjects.txt:2814630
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
- Source: AllObjects.txt:2814654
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
- Source: AllObjects.txt:2814663
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Quote - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits")
    - Unresolved incoming values: PurchaseHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814668
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814673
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
- Source: AllObjects.txt:2814680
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
- Source: AllObjects.txt:2814686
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
- Source: AllObjects.txt:2814700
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
- Source: AllObjects.txt:2814711
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814721
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (PurchaseHeader."Purchaser Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814733
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver)
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ApprovalTemplates."Limit Type"
- Source: AllObjects.txt:2814736
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Limit Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetup."Purchase Amount Approval Limit") OR                       (UserSetup."Purchase Amount Approval Limit" = 0))
- Source: AllObjects.txt:2814743
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Purchase Approval [Field 15, Boolean]
  - UserSetup -> Table 91 (User Setup).Purchase Amount Approval Limit [Field 13, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits")
    - Unresolved incoming values: UserSetup."Unlimited Purchase Approval", ApprovalAmountLCY, UserSetup."Purchase Amount Approval Limit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814750
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup."Unlimited Purchase Approval" AND                      ((ApprovalAmountLCY > UserSetu…) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814763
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
- Source: AllObjects.txt:2814772
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Quote - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits")
    - Unresolved incoming values: PurchaseHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: AllObjects.txt:2814776
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Request Limits") -> IF (PurchaseHeader."Document Type" <> PurchaseHeader."Document Type"::Quote) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Request Approval" AND                      ((ApprovalAmountLCY > UserSetup."Request Amount Approval Limit") OR                       (UserSetup."Request Amount Approval Limit" = 0))
- Source: AllObjects.txt:2814782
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
- Source: AllObjects.txt:2814789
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
- Source: AllObjects.txt:2814802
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
- Source: AllObjects.txt:2814812
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits")
    - ApproverId := UserSetup."Approver ID" (source line 2814811)
      - Upstream UserSetup."Approver ID" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814820
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (ApproverId = '') = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> IF (NOT UserSetup.FINDFIRST) = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (ApproverId = '') = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: AllObjects.txt:2814833
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ")
    - Unresolved incoming values: AddApproversTemp.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.FinishApprovalEntryPurchase

IF condition: FINDSET(TRUE,FALSE)
- Source: AllObjects.txt:2815655
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsOpenStatusSet
- Source: AllObjects.txt:2815661
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False
    - Unresolved incoming values: IsOpenStatusSet
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Approvals
- Source: AllObjects.txt:2815665
- Table field references:
  - ApprovalSetup -> Table 452 (Approval Setup).Approvals [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsOpenStatusSet
- Source: AllObjects.txt:2815670
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False
    - IsOpenStatusSet := TRUE (source line 2815664)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocReleased
- Source: AllObjects.txt:2815674
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815673)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815673)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815673)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocReleased
- Source: AllObjects.txt:2815678
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815673)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815673)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 2815673)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Document Type" = PurchHeader."Document Type"::Order
- Source: AllObjects.txt:2815680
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
- Source: AllObjects.txt:2815681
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
- Source: AllObjects.txt:2815684
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True -> IF (TestPurchasePrepayment(PurchHeader)) = False
    - Unresolved incoming values: PurchHeader
  - Incoming path 2: IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True -> IF (TestPurchasePrepayment(PurchHeader)) = False
    - Unresolved incoming values: PurchHeader
  - Incoming path 3: IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True -> IF (TestPurchasePrepayment(PurchHeader)) = False
    - Unresolved incoming values: PurchHeader
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.PrePostApprovalCheckPurch

IF condition: NOT CheckApprPurchaseDocument(PurchaseHeader)
- Source: AllObjects.txt:2815071
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (PurchaseHeader.Status IN [PurchaseHeader.Status::Released,PurchaseHeader.Status::"Pending Prepayment"])
- Source: AllObjects.txt:2815073
- Table field references:
  - PurchaseHeader.Status IN: unresolved (field_not_found)
  - PurchaseHeader -> Table 38 (Purchase Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Option member: Status::Pending Prepayment - unverified; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckApprPurchaseDocument(PurchaseHeader)) = True
    - Unresolved incoming values: PurchaseHeader.Status IN, PurchaseHeader.Status
  - Incoming path 2: IF (NOT CheckApprPurchaseDocument(PurchaseHeader)) = False
    - Unresolved incoming values: PurchaseHeader.Status IN, PurchaseHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.PrePostApprovalCheckSales

IF condition: NOT CheckApprSalesDocument(SalesHeader)
- Source: AllObjects.txt:2815062
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SalesHeader.Status IN [SalesHeader.Status::Released,SalesHeader.Status::"Pending Prepayment"])
- Source: AllObjects.txt:2815064
- Table field references:
  - SalesHeader.Status IN: unresolved (field_not_found)
  - SalesHeader -> Table 36 (Sales Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Option member: Status::Pending Prepayment - unverified; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckApprSalesDocument(SalesHeader)) = True
    - Unresolved incoming values: SalesHeader.Status IN, SalesHeader.Status
  - Incoming path 2: IF (NOT CheckApprSalesDocument(SalesHeader)) = False
    - Unresolved incoming values: SalesHeader.Status IN, SalesHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestPurchasePayment

IF condition: PurchaseSetup."Check Prepmt. when Posting"
- Source: AllObjects.txt:2815551
- Table field references:
  - PurchaseSetup -> Table 312 (Purchases & Payables Setup).Check Prepmt. when Posting [Field 29, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseSetup."Check Prepmt. when Posting"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseInvHeader.FIND('-')
- Source: AllObjects.txt:2815555
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseSetup."Check Prepmt. when Posting") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgerEntry.FINDFIRST
- Source: AllObjects.txt:2815561
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseSetup."Check Prepmt. when Posting") = True -> IF (PurchaseInvHeader.FIND('-')) = True
    - Unresolved incoming values: VendLedgerEntry.FINDFIRST
  - Incoming path 2: IF (PurchaseSetup."Check Prepmt. when Posting") = True -> IF (PurchaseInvHeader.FIND('-')) = False
    - Unresolved incoming values: VendLedgerEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntryFound
- Source: AllObjects.txt:2815565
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
- Source: AllObjects.txt:2815498
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestSetup

IF condition: NOT ApprovalSetup.GET
- Source: AllObjects.txt:2815509
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SendPurchaseCancellationsMail

IF condition: MailCreated
- Source: AllObjects.txt:2815911
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: MailCreated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Recipient <> SenderAddress
- Source: AllObjects.txt:2815913
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True
    - Unresolved incoming values: Recipient, SenderAddress
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Recipient <> SenderAddress
- Source: AllObjects.txt:2815921
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False
    - Unresolved incoming values: Recipient, SenderAddress
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InSReadChar = '%'
- Source: AllObjects.txt:2815927
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InStreamTemplate.READTEXT(InSReadChar,1) <> 0
- Source: AllObjects.txt:2815930
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False -> IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: AllObjects.txt:2815931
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
- Source: AllObjects.txt:2815936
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
- Source: AllObjects.txt:2815947
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = True
    - I := I + 1 (source line 2815946)
      - Depends on I assigned I + 1 at line 2815946
  - Incoming path 2: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = False
    - I := I + 1 (source line 2815946)
      - Depends on I assigned I + 1 at line 2815946
  - Incoming path 3: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 2815946)
      - Depends on I assigned I + 1 at line 2815946
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 45.AutoFormatTranslate

IF condition: AutoFormatType = 0
- Source: AllObjects.txt:2762195
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AutoFormatType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GetGLSetup
- Source: AllObjects.txt:2762198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AutoFormatType = 0) = True
    - Unresolved incoming values: GetGLSetup
  - Incoming path 2: IF (AutoFormatType = 0) = False
    - Unresolved incoming values: GetGLSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AutoFormatType
- Source: AllObjects.txt:2762201
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AutoFormatExpr = ''
- Source: AllObjects.txt:2762204
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AutoFormatType = 0) = False -> IF (NOT GetGLSetup) = False -> CASE AutoFormatType IN (1)
    - Unresolved incoming values: AutoFormatExpr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetCurrency(COPYSTR(AutoFormatExpr,1,10)) AND                (Currency."Amount Decimal Places" <> '')
- Source: AllObjects.txt:2762206
- Table field references:
  - Currency -> Table 4 (Currency).Amount Decimal Places [Field 17, Text5]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AutoFormatType = 0) = False -> IF (NOT GetGLSetup) = False -> CASE AutoFormatType IN (1) -> IF (AutoFormatExpr = '') = True
    - Unresolved incoming values: AutoFormatExpr, Currency."Amount Decimal Places"
  - Incoming path 2: IF (AutoFormatType = 0) = False -> IF (NOT GetGLSetup) = False -> CASE AutoFormatType IN (1) -> IF (AutoFormatExpr = '') = False
    - Unresolved incoming values: AutoFormatExpr, Currency."Amount Decimal Places"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AutoFormatExpr = ''
- Source: AllObjects.txt:2762214
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AutoFormatType = 0) = False -> IF (NOT GetGLSetup) = False -> CASE AutoFormatType IN (2)
    - Unresolved incoming values: AutoFormatExpr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetCurrency(COPYSTR(AutoFormatExpr,1,10)) AND                (Currency."Unit-Amount Decimal Places" <> '')
- Source: AllObjects.txt:2762216
- Table field references:
  - Currency -> Table 4 (Currency).Unit-Amount Decimal Places [Field 18, Text5]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AutoFormatType = 0) = False -> IF (NOT GetGLSetup) = False -> CASE AutoFormatType IN (2) -> IF (AutoFormatExpr = '') = True
    - Unresolved incoming values: AutoFormatExpr, Currency."Unit-Amount Decimal Places"
  - Incoming path 2: IF (AutoFormatType = 0) = False -> IF (NOT GetGLSetup) = False -> CASE AutoFormatType IN (2) -> IF (AutoFormatExpr = '') = False
    - Unresolved incoming values: AutoFormatExpr, Currency."Unit-Amount Decimal Places"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50107.BlockStocktakePurchaseHeader

IF condition: (PurchaseHeader."No." <> '')
- Source: AllObjects.txt:2989683
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PurchaseLine.FINDFIRST
- Source: AllObjects.txt:2989690
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True
    - Unresolved incoming values: PurchaseLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document Type"::Invoice]
- Source: AllObjects.txt:2989696
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True
    - Unresolved incoming values: PurchaseHeader."Document Type"
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False
    - Unresolved incoming values: PurchaseHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."Document Type"::"Return Order"]
- Source: AllObjects.txt:2989698
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False
    - Unresolved incoming values: PurchaseHeader."Document Type"
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False
    - Unresolved incoming values: PurchaseHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblStocktake.FINDFIRST
- Source: AllObjects.txt:2989701
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - Incoming path 3: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))
- Source: AllObjects.txt:2989708
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item Category Code [Field 1, Text250]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Product Group Code [Field 2, Text250]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item No. [Field 3, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - Incoming path 3: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')
- Source: AllObjects.txt:2989710
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item Category Code [Field 1, Text250]
- Option member: Block Type::Item Category - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - Incoming path 3: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')
- Source: AllObjects.txt:2989712
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Product Group Code [Field 2, Text250]
- Option member: Block Type::Product Group - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - Incoming path 3: IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')
- Source: AllObjects.txt:2989714
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item No. [Field 3, Text250]
- Option member: Block Type::Item - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - Incoming path 2: IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - Incoming path 3: IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseLine.FINDFIRST
- Source: AllObjects.txt:2989716
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: PurchaseLine.FINDFIRST
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: PurchaseLine.FINDFIRST
  - Incoming path 3: IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: PurchaseLine.FINDFIRST
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5063.StorePurchDocument

IF condition: PurchLine.FINDSET
- Source: AllObjects.txt:2856842
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetPurchasesFilter2

IF condition: NOT HasGotPurchUserSetup
- Source: AllObjects.txt:2881351
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotPurchUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: AllObjects.txt:2881355
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotPurchUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Purchase Resp. Ctr. Filter" <> ''
- Source: AllObjects.txt:2881356
- Table field references:
  - UserSetup -> Table 91 (User Setup).Purchase Resp. Ctr. Filter [Field 5701, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotPurchUserSetup) = True -> IF (UserSetup.GET(UserCode) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."Purchase Resp. Ctr. Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5751.GetRequireReceiveRqst

IF condition: WhseRqst.FINDSET
- Source: AllObjects.txt:2886669
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationCode <> ''
- Source: AllObjects.txt:2886674
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseRqst.FINDSET) = True
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 66.ApplyInvDiscBasedOnAmt

IF condition: (InvDiscBaseAmount = 0) AND (InvoiceDiscountAmount > 0)
- Source: AllObjects.txt:2764114
- Assignment provenance: path_specific; symbolic only, not evaluated
    - InvDiscBaseAmount := TempVATAmountLine.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 2764112)
    - Unresolved incoming values: InvoiceDiscountAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 66.ApplyInvDiscBasedOnPct

IF condition: PurchLine.FINDFIRST
- Source: AllObjects.txt:2764138
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 66.ShouldRedistributeInvoiceDiscountAmount

IF condition: NOT PurchHeader."Recalculate Invoice Disc."
- Source: AllObjects.txt:2764189
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Recalculate Invoice Disc. [Field 56, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Recalculate Invoice Disc."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) AND          (PurchHeader."Invoice Discount Value" = 0)
- Source: AllObjects.txt:2764192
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
- Source: AllObjects.txt:2764198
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

### Codeunit 6620.TransfldsFromSalesToPurchLine

IF condition: (Type = Type::Item) AND ("No." <> '')
- Source: AllObjects.txt:2931606
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLine."Document Type" = FromSalesLine."Document Type"::"Return Order") AND            ("Document Type" = "Document Type"::"Return Order")
- Source: AllObjects.txt:2931610
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Type = Type::Item) AND ("No." <> '')) = True
    - Unresolved incoming values: FromSalesLine."Document Type"
  - Incoming path 2: IF ((Type = Type::Item) AND ("No." <> '')) = False
    - Unresolved incoming values: FromSalesLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 175.ApplyStdCodesToPurchaseLines

IF condition: PurchHeader."Currency Code" = ''
- Source: AllObjects.txt:49719
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: AllObjects.txt:49733
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdPurchLine.FIND('-')
- Source: AllObjects.txt:49739
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (PurchHeader."Prices Including VAT") = True
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (PurchHeader."Prices Including VAT") = True
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = True -> IF (PurchHeader."Prices Including VAT") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdPurchLine.Type = StdPurchLine.Type::" "
- Source: AllObjects.txt:49744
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
- Source: AllObjects.txt:49748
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
- Source: AllObjects.txt:49751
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
- Source: AllObjects.txt:49754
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
- Source: AllObjects.txt:49757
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
- Source: AllObjects.txt:49771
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 3 | 0 |
| Table 110 — Sales Shipment Header | READ | 6 | 0 |
| Table 111 — Sales Shipment Line | READ | 8 | 0 |
| Table 112 — Sales Invoice Header | READ | 11 | 0 |
| Table 113 — Sales Invoice Line | READ | 13 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 3 | 0 |
| Table 115 — Sales Cr.Memo Line | READ | 13 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 6 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 2 | 0 |
| Table 122 — Purch. Inv. Header | READ | 12 | 0 |
| Table 123 — Purch. Inv. Line | READ | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 7 | 0 |
| Table 125 — Purch. Cr. Memo Line | READ | 3 | 0 |
| Table 14 — Location | READ | 4 | 0 |
| Table 15 — G/L Account | READ | 11 | 1 |
| Table 156 — Resource | READ | 2 | 0 |
| Table 173 — Standard Purchase Code | READ | 2 | 0 |
| Table 174 — Standard Purchase Line | READ | 3 | 0 |
| Table 175 — Standard Vendor Purchase Code | READ | 3 | 0 |
| Table 18 — Customer | READ | 16 | 1 |
| Table 2000000120 — User | READ | 2 | 0 |
| Table 206 — Res. Journal Template | READ | 2 | 0 |
| Table 207 — Res. Journal Line | READ | 2 | 0 |
| Table 209 — Job Journal Template | READ | 2 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 21 | 0 |
| Table 210 — Job Journal Line | READ | 2 | 0 |
| Table 23 — Vendor | READ | 11 | 1 |
| Table 232 — Gen. Journal Batch | READ | 1 | 0 |
| Table 233 — Item Journal Batch | READ | 1 | 0 |
| Table 236 — Res. Journal Batch | READ | 1 | 0 |
| Table 237 — Job Journal Batch | READ | 1 | 0 |
| Table 24 — Vendor Invoice Disc. | READ | 2 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 23 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 255 — VAT Statement Template | READ | 2 | 0 |
| Table 256 — VAT Statement Line | READ | 2 | 0 |
| Table 257 — VAT Statement Name | READ | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | READ | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | READ | 3 | 0 |
| Table 27 — Item | READ | 22 | 1 |
| Table 273 — Bank Acc. Reconciliation | READ | 1 | 0 |
| Table 275 — Bank Account Statement | READ | 1 | 0 |
| Table 279 — Extended Text Header | READ | 52 | 0 |
| Table 280 — Extended Text Line | READ | 6 | 0 |
| Table 290 — VAT Amount Line | READ | 2 | 0 |
| Table 295 — Reminder Header | READ | 1 | 0 |
| Table 296 — Reminder Line | READ | 6 | 0 |
| Table 3 — Payment Terms | READ | 3 | 0 |
| Table 302 — Finance Charge Memo Header | READ | 1 | 0 |
| Table 303 — Finance Charge Memo Line | READ | 6 | 0 |
| Table 308 — No. Series | READ | 5 | 0 |
| Table 310 — No. Series Relationship | READ | 2 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 10 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 14 | 1 |
| Table 313 — Inventory Setup | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 27 | 1 |
| Table 325 — VAT Posting Setup | READ | 4 | 1 |
| Table 337 — Reservation Entry | READ | 36 | 0 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 349 — Dimension Value | READ | 4 | 1 |
| Table 36 — Sales Header | READ | 28 | 1 |
| Table 37 — Sales Line | READ | 114 | 1 |
| Table 38 — Purchase Header | READ | 42 | 1 |
| Table 39 — Purchase Line | READ | 139 | 1 |
| Table 4 — Currency | READ | 6 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 21 | 0 |
| Table 415 — IC Outbox Jnl. Line | READ | 3 | 0 |
| Table 417 — Handled IC Outbox Jnl. Line | READ | 4 | 0 |
| Table 418 — IC Inbox Transaction | READ | 1 | 0 |
| Table 419 — IC Inbox Jnl. Line | READ | 5 | 0 |
| Table 420 — Handled IC Inbox Trans. | READ | 1 | 0 |
| Table 421 — Handled IC Inbox Jnl. Line | READ | 4 | 0 |
| Table 423 — IC Inbox/Outbox Jnl. Line Dim. | READ | 23 | 0 |
| Table 424 — IC Comment Line | READ | 16 | 0 |
| Table 426 — IC Outbox Sales Header | READ | 3 | 0 |
| Table 427 — IC Outbox Sales Line | READ | 5 | 0 |
| Table 428 — IC Outbox Purchase Header | READ | 3 | 0 |
| Table 429 — IC Outbox Purchase Line | READ | 5 | 0 |
| Table 43 — Purch. Comment Line | READ | 24 | 1 |
| Table 430 — Handled IC Outbox Sales Header | READ | 1 | 0 |
| Table 431 — Handled IC Outbox Sales Line | READ | 5 | 0 |
| Table 432 — Handled IC Outbox Purch. Hdr | READ | 1 | 0 |
| Table 433 — Handled IC Outbox Purch. Line | READ | 5 | 0 |
| Table 434 — IC Inbox Sales Header | READ | 1 | 0 |
| Table 435 — IC Inbox Sales Line | READ | 5 | 0 |
| Table 436 — IC Inbox Purchase Header | READ | 1 | 0 |
| Table 437 — IC Inbox Purchase Line | READ | 5 | 0 |
| Table 438 — Handled IC Inbox Sales Header | READ | 1 | 0 |
| Table 439 — Handled IC Inbox Sales Line | READ | 5 | 0 |
| Table 44 — Sales Comment Line | READ | 13 | 1 |
| Table 440 — Handled IC Inbox Purch. Header | READ | 1 | 0 |
| Table 441 — Handled IC Inbox Purch. Line | READ | 5 | 0 |
| Table 442 — IC Document Dimension | READ | 48 | 0 |
| Table 452 — Approval Setup | READ | 15 | 0 |
| Table 453 — Approval Code | READ | 3 | 0 |
| Table 454 — Approval Entry | READ | 65 | 0 |
| Table 455 — Approval Comment Line | READ | 30 | 0 |
| Table 456 — Posted Approval Entry | READ | 3 | 0 |
| Table 457 — Posted Approval Comment Line | READ | 3 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | READ | 12 | 0 |
| Table 464 — Approval Templates | READ | 29 | 0 |
| Table 465 — Additional Approvers | READ | 7 | 0 |
| Table 480 — Dimension Set Entry | READ | 3 | 0 |
| Table 50004 — Proforma Inv. Line | READ | 6 | 1 |
| Table 50022 — KPC Zone | READ | 4 | 1 |
| Table 50041 — Urutan Approval | READ | 27 | 1 |
| Table 50063 — Setting Blocked Stocktake | READ | 22 | 1 |
| Table 5107 — Sales Header Archive | READ | 13 | 0 |
| Table 5108 — Sales Line Archive | READ | 6 | 0 |
| Table 5109 — Purchase Header Archive | READ | 13 | 0 |
| Table 5126 — Sales Comment Line Archive | READ | 6 | 0 |
| Table 5401 — Item Variant | READ | 2 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5619 — FA Journal Template | READ | 2 | 0 |
| Table 5620 — FA Journal Batch | READ | 1 | 0 |
| Table 5621 — FA Journal Line | READ | 2 | 0 |
| Table 5633 — Insurance Journal Template | READ | 2 | 0 |
| Table 5634 — Insurance Journal Batch | READ | 1 | 0 |
| Table 5635 — Insurance Journal Line | READ | 2 | 0 |
| Table 5714 — Responsibility Center | READ | 7 | 1 |
| Table 5717 — Item Cross Reference | READ | 54 | 0 |
| Table 5740 — Transfer Header | READ | 3 | 1 |
| Table 5741 — Transfer Line | READ | 22 | 1 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 1 |
| Table 5747 — Transfer Receipt Line | READ | 7 | 1 |
| Table 5748 — Inventory Comment Line | READ | 4 | 1 |
| Table 5765 — Warehouse Request | READ | 29 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 4 | 1 |
| Table 5771 — Warehouse Source Filter | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 8 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 6 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 9 | 0 |
| Table 5814 — Inventory Period | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 5 | 0 |
| Table 5902 — Service Line | READ | 14 | 0 |
| Table 5905 — Service Cost | READ | 2 | 0 |
| Table 5940 — Service Item | READ | 1 | 0 |
| Table 5964 — Service Contract Line | READ | 12 | 0 |
| Table 5965 — Service Contract Header | READ | 1 | 0 |
| Table 6650 — Return Shipment Header | READ | 6 | 0 |
| Table 6651 — Return Shipment Line | READ | 2 | 0 |
| Table 6660 — Return Receipt Header | READ | 3 | 0 |
| Table 6661 — Return Receipt Line | READ | 7 | 0 |
| Table 7301 — Warehouse Employee | READ | 7 | 1 |
| Table 7309 — Warehouse Journal Template | READ | 2 | 0 |
| Table 7310 — Warehouse Journal Batch | READ | 1 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 2 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 3 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 5 | 1 |
| Table 7320 — Warehouse Shipment Header | READ | 1 | 0 |
| Table 7324 — Whse. Put-away Request | READ | 2 | 0 |
| Table 77 — Report Selections | READ | 66 | 0 |
| Table 79 — Company Information | READ | 5 | 1 |
| Table 80 — Gen. Journal Template | READ | 2 | 0 |
| Table 81 — Gen. Journal Line | READ | 2 | 0 |
| Table 82 — Item Journal Template | READ | 2 | 0 |
| Table 83 — Item Journal Line | READ | 2 | 0 |
| Table 9 — Country/Region | READ | 4 | 1 |
| Table 900 — Assembly Header | READ | 2 | 0 |
| Table 901 — Assembly Line | READ | 8 | 0 |
| Table 91 — User Setup | READ | 84 | 1 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 92 — Customer Posting Group | READ | 3 | 1 |
| Table 93 — Vendor Posting Group | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 9 | 0 |
| Table 99 — Item Vendor | READ | 4 | 0 |
| Table 113 — Sales Invoice Line | REF | 1 | 0 |
| Table 115 — Sales Cr.Memo Line | REF | 1 | 0 |
| Table 122 — Purch. Inv. Header | REF | 2 | 0 |
| Table 123 — Purch. Inv. Line | REF | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 3 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 3 | 0 |
| Table 15 — G/L Account | REF | 1 | 0 |
| Table 167 — Job | REF | 3 | 0 |
| Table 18 — Customer | REF | 1 | 0 |
| Table 23 — Vendor | REF | 3 | 0 |
| Table 36 — Sales Header | REF | 15 | 0 |
| Table 37 — Sales Line | REF | 7 | 1 |
| Table 38 — Purchase Header | REF | 13 | 0 |
| Table 39 — Purchase Line | REF | 5 | 1 |
| Table 415 — IC Outbox Jnl. Line | REF | 5 | 0 |
| Table 417 — Handled IC Outbox Jnl. Line | REF | 2 | 0 |
| Table 419 — IC Inbox Jnl. Line | REF | 3 | 0 |
| Table 421 — Handled IC Inbox Jnl. Line | REF | 1 | 0 |
| Table 426 — IC Outbox Sales Header | REF | 6 | 0 |
| Table 427 — IC Outbox Sales Line | REF | 6 | 0 |
| Table 428 — IC Outbox Purchase Header | REF | 4 | 0 |
| Table 429 — IC Outbox Purchase Line | REF | 4 | 0 |
| Table 430 — Handled IC Outbox Sales Header | REF | 2 | 0 |
| Table 431 — Handled IC Outbox Sales Line | REF | 2 | 0 |
| Table 432 — Handled IC Outbox Purch. Hdr | REF | 2 | 0 |
| Table 433 — Handled IC Outbox Purch. Line | REF | 2 | 0 |
| Table 434 — IC Inbox Sales Header | REF | 3 | 0 |
| Table 435 — IC Inbox Sales Line | REF | 4 | 0 |
| Table 436 — IC Inbox Purchase Header | REF | 3 | 0 |
| Table 437 — IC Inbox Purchase Line | REF | 4 | 0 |
| Table 438 — Handled IC Inbox Sales Header | REF | 3 | 0 |
| Table 439 — Handled IC Inbox Sales Line | REF | 3 | 0 |
| Table 440 — Handled IC Inbox Purch. Header | REF | 3 | 0 |
| Table 441 — Handled IC Inbox Purch. Line | REF | 3 | 0 |
| Table 5071 — Campaign | REF | 3 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 4 | 0 |
| Table 5741 — Transfer Line | REF | 5 | 1 |
| Table 5902 — Service Line | REF | 1 | 0 |
| Table 99000754 — Work Center | REF | 2 | 0 |
| Table 173 — Standard Purchase Code | RELATION | 1 | 0 |
| Table 23 — Vendor | RELATION | 1 | 0 |
| Table 175 — Standard Vendor Purchase Code | SOURCE | 1 | 0 |
| Table 312 — Purchases & Payables Setup | SOURCE | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 1 | 0 |
| Table 37 — Sales Line | SOURCE | 1 | 0 |
| Table 38 — Purchase Header | SOURCE | 4 | 1 |
| Table 39 — Purchase Line | SOURCE | 4 | 1 |
| Table 454 — Approval Entry | SOURCE | 1 | 0 |
| Table 5740 — Transfer Header | SOURCE | 1 | 0 |
| Table 5741 — Transfer Line | SOURCE | 1 | 0 |
| Table 5765 — Warehouse Request | SOURCE | 1 | 0 |
| Table 5900 — Service Header | SOURCE | 1 | 0 |
| Table 5902 — Service Line | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 6 | 0 |
| Table 111 — Sales Shipment Line | VAR | 6 | 0 |
| Table 112 — Sales Invoice Header | VAR | 7 | 0 |
| Table 113 — Sales Invoice Line | VAR | 6 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 5 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 6 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 4 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 5 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 8 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 5 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 8 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 4 | 0 |
| Table 14 — Location | VAR | 3 | 0 |
| Table 15 — G/L Account | VAR | 6 | 0 |
| Table 156 — Resource | VAR | 1 | 0 |
| Table 173 — Standard Purchase Code | VAR | 2 | 0 |
| Table 174 — Standard Purchase Line | VAR | 2 | 0 |
| Table 175 — Standard Vendor Purchase Code | VAR | 4 | 0 |
| Table 18 — Customer | VAR | 12 | 0 |
| Table 2000000120 — User | VAR | 1 | 0 |
| Table 206 — Res. Journal Template | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 2 | 0 |
| Table 209 — Job Journal Template | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 4 | 0 |
| Table 210 — Job Journal Line | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 8 | 1 |
| Table 232 — Gen. Journal Batch | VAR | 1 | 0 |
| Table 233 — Item Journal Batch | VAR | 1 | 0 |
| Table 236 — Res. Journal Batch | VAR | 1 | 0 |
| Table 237 — Job Journal Batch | VAR | 1 | 0 |
| Table 24 — Vendor Invoice Disc. | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 4 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 255 — VAT Statement Template | VAR | 1 | 0 |
| Table 256 — VAT Statement Line | VAR | 2 | 0 |
| Table 257 — VAT Statement Name | VAR | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | VAR | 2 | 0 |
| Table 27 — Item | VAR | 15 | 1 |
| Table 273 — Bank Acc. Reconciliation | VAR | 2 | 0 |
| Table 275 — Bank Account Statement | VAR | 1 | 0 |
| Table 279 — Extended Text Header | VAR | 7 | 0 |
| Table 280 — Extended Text Line | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | VAR | 4 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 296 — Reminder Line | VAR | 5 | 0 |
| Table 3 — Payment Terms | VAR | 4 | 0 |
| Table 302 — Finance Charge Memo Header | VAR | 1 | 0 |
| Table 303 — Finance Charge Memo Line | VAR | 5 | 0 |
| Table 308 — No. Series | VAR | 3 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 7 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 14 | 1 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 20 | 0 |
| Table 325 — VAT Posting Setup | VAR | 4 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 4 | 0 |
| Table 336 — Tracking Specification | VAR | 2 | 0 |
| Table 337 — Reservation Entry | VAR | 2 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 107 | 1 |
| Table 37 — Sales Line | VAR | 91 | 1 |
| Table 38 — Purchase Header | VAR | 155 | 1 |
| Table 39 — Purchase Line | VAR | 113 | 1 |
| Table 4 — Currency | VAR | 12 | 0 |
| Table 410 — IC G/L Account | VAR | 1 | 0 |
| Table 413 — IC Partner | VAR | 14 | 0 |
| Table 414 — IC Outbox Transaction | VAR | 9 | 0 |
| Table 415 — IC Outbox Jnl. Line | VAR | 5 | 0 |
| Table 416 — Handled IC Outbox Trans. | VAR | 5 | 0 |
| Table 417 — Handled IC Outbox Jnl. Line | VAR | 2 | 0 |
| Table 418 — IC Inbox Transaction | VAR | 11 | 0 |
| Table 419 — IC Inbox Jnl. Line | VAR | 5 | 0 |
| Table 420 — Handled IC Inbox Trans. | VAR | 6 | 0 |
| Table 421 — Handled IC Inbox Jnl. Line | VAR | 3 | 0 |
| Table 423 — IC Inbox/Outbox Jnl. Line Dim. | VAR | 8 | 0 |
| Table 424 — IC Comment Line | VAR | 7 | 0 |
| Table 426 — IC Outbox Sales Header | VAR | 8 | 0 |
| Table 427 — IC Outbox Sales Line | VAR | 8 | 0 |
| Table 428 — IC Outbox Purchase Header | VAR | 5 | 0 |
| Table 429 — IC Outbox Purchase Line | VAR | 5 | 0 |
| Table 43 — Purch. Comment Line | VAR | 8 | 1 |
| Table 430 — Handled IC Outbox Sales Header | VAR | 2 | 0 |
| Table 431 — Handled IC Outbox Sales Line | VAR | 2 | 0 |
| Table 432 — Handled IC Outbox Purch. Hdr | VAR | 2 | 0 |
| Table 433 — Handled IC Outbox Purch. Line | VAR | 2 | 0 |
| Table 434 — IC Inbox Sales Header | VAR | 4 | 0 |
| Table 435 — IC Inbox Sales Line | VAR | 6 | 0 |
| Table 436 — IC Inbox Purchase Header | VAR | 4 | 0 |
| Table 437 — IC Inbox Purchase Line | VAR | 6 | 0 |
| Table 438 — Handled IC Inbox Sales Header | VAR | 3 | 0 |
| Table 439 — Handled IC Inbox Sales Line | VAR | 3 | 0 |
| Table 44 — Sales Comment Line | VAR | 3 | 1 |
| Table 440 — Handled IC Inbox Purch. Header | VAR | 3 | 0 |
| Table 441 — Handled IC Inbox Purch. Line | VAR | 3 | 0 |
| Table 442 — IC Document Dimension | VAR | 19 | 0 |
| Table 452 — Approval Setup | VAR | 19 | 0 |
| Table 453 — Approval Code | VAR | 3 | 0 |
| Table 454 — Approval Entry | VAR | 38 | 0 |
| Table 455 — Approval Comment Line | VAR | 8 | 0 |
| Table 456 — Posted Approval Entry | VAR | 2 | 0 |
| Table 457 — Posted Approval Comment Line | VAR | 2 | 0 |
| Table 458 — Overdue Notification Entry | VAR | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | VAR | 25 | 0 |
| Table 464 — Approval Templates | VAR | 15 | 0 |
| Table 465 — Additional Approvers | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 3 | 1 |
| Table 50003 — Proforma Inv. Header | VAR | 7 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 4 | 1 |
| Table 50022 — KPC Zone | VAR | 1 | 1 |
| Table 50041 — Urutan Approval | VAR | 1 | 1 |
| Table 50063 — Setting Blocked Stocktake | VAR | 4 | 1 |
| Table 5107 — Sales Header Archive | VAR | 6 | 0 |
| Table 5108 — Sales Line Archive | VAR | 2 | 0 |
| Table 5109 — Purchase Header Archive | VAR | 5 | 0 |
| Table 5110 — Purchase Line Archive | VAR | 1 | 0 |
| Table 5125 — Purch. Comment Line Archive | VAR | 1 | 0 |
| Table 5126 — Sales Comment Line Archive | VAR | 2 | 0 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5619 — FA Journal Template | VAR | 1 | 0 |
| Table 5620 — FA Journal Batch | VAR | 1 | 0 |
| Table 5621 — FA Journal Line | VAR | 2 | 0 |
| Table 5633 — Insurance Journal Template | VAR | 1 | 0 |
| Table 5634 — Insurance Journal Batch | VAR | 1 | 0 |
| Table 5635 — Insurance Journal Line | VAR | 2 | 0 |
| Table 5714 — Responsibility Center | VAR | 4 | 1 |
| Table 5717 — Item Cross Reference | VAR | 13 | 0 |
| Table 5740 — Transfer Header | VAR | 9 | 1 |
| Table 5741 — Transfer Line | VAR | 4 | 1 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 1 |
| Table 5747 — Transfer Receipt Line | VAR | 1 | 1 |
| Table 5748 — Inventory Comment Line | VAR | 1 | 1 |
| Table 5765 — Warehouse Request | VAR | 5 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 1 | 1 |
| Table 5771 — Warehouse Source Filter | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 2 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 2 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 3 | 0 |
| Table 5814 — Inventory Period | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 4 | 0 |
| Table 5902 — Service Line | VAR | 7 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 5964 — Service Contract Line | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 4 | 0 |
| Table 6650 — Return Shipment Header | VAR | 4 | 0 |
| Table 6651 — Return Shipment Line | VAR | 5 | 0 |
| Table 6660 — Return Receipt Header | VAR | 5 | 0 |
| Table 6661 — Return Receipt Line | VAR | 4 | 0 |
| Table 7301 — Warehouse Employee | VAR | 2 | 1 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7310 — Warehouse Journal Batch | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 2 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 9 | 1 |
| Table 7317 — Warehouse Receipt Line | VAR | 2 | 1 |
| Table 7320 — Warehouse Shipment Header | VAR | 3 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 1 | 0 |
| Table 7324 — Whse. Put-away Request | VAR | 1 | 0 |
| Table 77 — Report Selections | VAR | 15 | 0 |
| Table 79 — Company Information | VAR | 2 | 0 |
| Table 80 — Gen. Journal Template | VAR | 2 | 0 |
| Table 81 — Gen. Journal Line | VAR | 7 | 0 |
| Table 82 — Item Journal Template | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 2 | 0 |
| Table 9 — Country/Region | VAR | 3 | 1 |
| Table 900 — Assembly Header | VAR | 14 | 0 |
| Table 901 — Assembly Line | VAR | 6 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 3 | 0 |
| Table 91 — User Setup | VAR | 23 | 1 |
| Table 910 — Posted Assembly Header | VAR | 5 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 92 — Customer Posting Group | VAR | 3 | 0 |
| Table 93 — Vendor Posting Group | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 7 | 0 |
| Table 99 — Item Vendor | VAR | 5 | 0 |
| Table 1003 — Job Planning Line | WRITE | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | WRITE | 1 | 0 |
| Table 122 — Purch. Inv. Header | WRITE | 1 | 0 |
| Table 123 — Purch. Inv. Line | WRITE | 2 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | WRITE | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | WRITE | 2 | 0 |
| Table 280 — Extended Text Line | WRITE | 2 | 0 |
| Table 290 — VAT Amount Line | WRITE | 3 | 0 |
| Table 296 — Reminder Line | WRITE | 2 | 0 |
| Table 303 — Finance Charge Memo Line | WRITE | 2 | 0 |
| Table 337 — Reservation Entry | WRITE | 7 | 0 |
| Table 36 — Sales Header | WRITE | 9 | 0 |
| Table 37 — Sales Line | WRITE | 21 | 0 |
| Table 38 — Purchase Header | WRITE | 12 | 1 |
| Table 39 — Purchase Line | WRITE | 25 | 0 |
| Table 414 — IC Outbox Transaction | WRITE | 8 | 0 |
| Table 415 — IC Outbox Jnl. Line | WRITE | 5 | 0 |
| Table 416 — Handled IC Outbox Trans. | WRITE | 4 | 0 |
| Table 417 — Handled IC Outbox Jnl. Line | WRITE | 1 | 0 |
| Table 418 — IC Inbox Transaction | WRITE | 2 | 0 |
| Table 419 — IC Inbox Jnl. Line | WRITE | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | WRITE | 4 | 0 |
| Table 421 — Handled IC Inbox Jnl. Line | WRITE | 2 | 0 |
| Table 423 — IC Inbox/Outbox Jnl. Line Dim. | WRITE | 6 | 0 |
| Table 424 — IC Comment Line | WRITE | 5 | 0 |
| Table 426 — IC Outbox Sales Header | WRITE | 6 | 0 |
| Table 427 — IC Outbox Sales Line | WRITE | 3 | 0 |
| Table 428 — IC Outbox Purchase Header | WRITE | 4 | 0 |
| Table 429 — IC Outbox Purchase Line | WRITE | 3 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 6 | 1 |
| Table 430 — Handled IC Outbox Sales Header | WRITE | 2 | 0 |
| Table 431 — Handled IC Outbox Sales Line | WRITE | 2 | 0 |
| Table 432 — Handled IC Outbox Purch. Hdr | WRITE | 2 | 0 |
| Table 433 — Handled IC Outbox Purch. Line | WRITE | 2 | 0 |
| Table 434 — IC Inbox Sales Header | WRITE | 2 | 0 |
| Table 435 — IC Inbox Sales Line | WRITE | 2 | 0 |
| Table 436 — IC Inbox Purchase Header | WRITE | 2 | 0 |
| Table 437 — IC Inbox Purchase Line | WRITE | 2 | 0 |
| Table 438 — Handled IC Inbox Sales Header | WRITE | 3 | 0 |
| Table 439 — Handled IC Inbox Sales Line | WRITE | 3 | 0 |
| Table 44 — Sales Comment Line | WRITE | 2 | 0 |
| Table 440 — Handled IC Inbox Purch. Header | WRITE | 3 | 0 |
| Table 441 — Handled IC Inbox Purch. Line | WRITE | 3 | 0 |
| Table 442 — IC Document Dimension | WRITE | 10 | 0 |
| Table 453 — Approval Code | WRITE | 1 | 0 |
| Table 454 — Approval Entry | WRITE | 9 | 0 |
| Table 455 — Approval Comment Line | WRITE | 2 | 0 |
| Table 456 — Posted Approval Entry | WRITE | 2 | 0 |
| Table 457 — Posted Approval Comment Line | WRITE | 2 | 0 |
| Table 458 — Overdue Notification Entry | WRITE | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | WRITE | 4 | 0 |
| Table 464 — Approval Templates | WRITE | 14 | 0 |
| Table 50003 — Proforma Inv. Header | WRITE | 2 | 1 |
| Table 50004 — Proforma Inv. Line | WRITE | 2 | 1 |
| Table 5107 — Sales Header Archive | WRITE | 1 | 0 |
| Table 5109 — Purchase Header Archive | WRITE | 1 | 0 |
| Table 5125 — Purch. Comment Line Archive | WRITE | 1 | 0 |
| Table 5126 — Sales Comment Line Archive | WRITE | 1 | 0 |
| Table 5717 — Item Cross Reference | WRITE | 3 | 0 |
| Table 5740 — Transfer Header | WRITE | 3 | 1 |
| Table 5741 — Transfer Line | WRITE | 3 | 1 |
| Table 5770 — Warehouse Comment Line | WRITE | 4 | 1 |
| Table 5902 — Service Line | WRITE | 2 | 0 |
| Table 5964 — Service Contract Line | WRITE | 1 | 0 |
| Table 7316 — Warehouse Receipt Header | WRITE | 4 | 1 |
| Table 7320 — Warehouse Shipment Header | WRITE | 4 | 1 |
| Table 901 — Assembly Line | WRITE | 2 | 0 |
| Table 98 — General Ledger Setup | WRITE | 5 | 0 |

## 6. Unresolved call targets

- `Codeunit 228.PrintPurchHeader` → `Codeunit 70`: CALL edge targets an object/non-procedure graph node
- `Codeunit 229.PrintPurchHeader` → `Codeunit 70`: CALL edge targets an object/non-procedure graph node
- `Codeunit 427.SendPurchDoc` → `Codeunit 414`: CALL edge targets an object/non-procedure graph node
- `Codeunit 427.SendPurchDoc` → `Codeunit 415`: CALL edge targets an object/non-procedure graph node
- `Page 50` → `Page 658`: CALL edge targets an object/non-procedure graph node
- `Page 50` → `XMLport 50051`: CALL edge targets an object/non-procedure graph node
- `Page 50` → `XMLport 50052`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 228.PrintPurchHeader | MODIFIED_STANDARD | Codeunit 228.PrintReport | CHANGED |
| Codeunit 415.PerformManualRelease | CHANGED | Codeunit 415.TestApprovalLimit | MODIFIED_STANDARD |
| Codeunit 415.PerformManualRelease | CHANGED | Codeunit 439.TestPurchasePayment | MODIFIED_STANDARD |
| Codeunit 415.PerformManualRelease | CHANGED | Codeunit 439.TestPurchasePrepayment | MODIFIED_STANDARD |
| Codeunit 415.PerformManualReopen | MODIFIED_STANDARD | Codeunit 415.Reopen | CHANGED |
| Codeunit 415.PerformManualReopen | MODIFIED_STANDARD | Codeunit 439.CheckApprPurchaseDocument | CHANGED |
| Codeunit 415.SendEmailPORelease | ADDED | Codeunit 50104.KirimEmailPORelease | CUSTOM |
| Codeunit 439.CancelPurchaseApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendMail | STANDARD_UNCHANGED |
| Codeunit 439.CancelPurchaseApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendPurchaseCancellationsMail | STANDARD_UNCHANGED |
| Codeunit 439.PrePostApprovalCheckPurch | MODIFIED_STANDARD | Codeunit 439.CheckApprPurchaseDocument | CHANGED |
| Codeunit 5702.GetSpecialOrders | STANDARD_UNCHANGED | Codeunit 6620.TransfldsFromSalesToPurchLine | MODIFIED_STANDARD |
| Codeunit 5751.CreateFromPurchOrder | CHANGED | Codeunit 50107.BlockStocktakePurchaseHeader | CUSTOM |
| Codeunit 5751.CreateFromPurchOrder | CHANGED | Codeunit 5751.GetRequireReceiveRqst | MODIFIED_STANDARD |
| Codeunit 5751.CreateFromPurchOrder | CHANGED | Report 5753.GetLastReceiptHeader | MODIFIED_STANDARD |
| Page 50.SetDocNoVisible | MODIFIED_STANDARD | Codeunit 1400.PurchaseDocumentNoIsVisible | STANDARD_UNCHANGED |
| Report 6698.ShowDocument | STANDARD_UNCHANGED | Codeunit 6620.ShowPurchDoc | MODIFIED_STANDARD |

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

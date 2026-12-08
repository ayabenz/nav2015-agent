# NAV Business Process: Page 44

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 44`
- Maximum call depth: `2`
- Procedures discovered: `52`
- CALL edges: `60`
- Procedures with condition analysis: `52`
- Table metadata loaded: `114`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 52 |
| Call edges | 60 |
| Tables referenced | 118 |
| Unresolved call targets | 0 |
| Table usage READ | 851 |
| Table usage REF | 32 |
| Table usage RELATION | 7 |
| Table usage SOURCE | 7 |
| Table usage VAR | 720 |
| Table usage WRITE | 90 |
| Source effect commit | 4 |
| Source effect confirmation | 1 |
| Source effect error | 33 |
| Source effect exit | 46 |
| Source effect message | 9 |
| Source effect object_run | 14 |
| Source effect record_calculation | 3 |
| Source effect record_filter | 75 |
| Source effect record_lookup | 18 |
| Source effect record_validation | 15 |
| Source effect record_write | 5 |

## 3. Procedure call paths

### Page 44.ApproveCalcInvDisc

- Depth: 0
- Call path: Page 44.ApproveCalcInvDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 44.BilltoCustomerNoOnAfterValidat

- Depth: 0
- Call path: Page 44.BilltoCustomerNoOnAfterValidat
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 44.CheckDimensionSalesLine

- Depth: 0
- Call path: Page 44.CheckDimensionSalesLine
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) THEN → IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page44.txt:770-772` — `REPEAT
              BEGIN
                DimSetEntry.RESET;`
- **record_filter** — IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page44.txt:773` — `DimSetEntry.SETRANGE("Dimension Set ID", "Dimension Set ID");`
- **error** — IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page44.txt:775-779` — `REPEAT
                    BEGIN
                      IF DimSetEntry."Dimension Code" = 'DEPARTMENT' THEN
                        IF DimSetEntry."Dimension Value Code" <> Rec."Shortcut Dimension 1 Code" THEN
                          ERROR(Text001, Rec."Shortcut Dimension 1 Code", DimSetEntry."Dimension Value Code");`
- **error** — IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) THEN → IF (DimSetEntry."Dimension Code" = 'PRODUCTGROUP') THEN → IF (DimSetEntry."Dimension Value Code" <> "Product Group Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page44.txt:783` — `ERROR(Text002, "Product Group Code", DimSetEntry."Dimension Value Code");`
- **error** — IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) THEN → IF (DimSetEntry."Dimension Code" = 'SLSPERSON') THEN → IF (DimSetEntry."Dimension Value Code" <> Rec."Salesperson Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page44.txt:787` — `ERROR(Text003, Rec."Salesperson Code", DimSetEntry."Dimension Value Code");`

---

### Page 44.Post

- Depth: 0
- Call path: Page 44.Post
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 44.PricesIncludingVATOnAfterValid

- Depth: 0
- Call path: Page 44.PricesIncludingVATOnAfterValid
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 44.SalespersonCodeOnAfterValidate

- Depth: 0
- Call path: Page 44.SalespersonCodeOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 44.SelltoCustomerNoOnAfterValidat

- Depth: 0
- Call path: Page 44.SelltoCustomerNoOnAfterValidat
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 44.SetDocNoVisible

- Depth: 0
- Call path: Page 44.SetDocNoVisible
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 44.SetExtDocNoMandatoryCondition

- Depth: 0
- Call path: Page 44.SetExtDocNoMandatoryCondition
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page44.txt:748` — `SalesReceivablesSetup.GET;`

---

### Page 44.ShortcutDimension1CodeOnAfterV

- Depth: 0
- Call path: Page 44.ShortcutDimension1CodeOnAfterV
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 44.ShortcutDimension2CodeOnAfterV

- Depth: 0
- Call path: Page 44.ShortcutDimension2CodeOnAfterV
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 1400.SalesDocumentNoIsVisible

- Depth: 1
- Call path: Page 44.SetDocNoVisible → Codeunit 1400.SalesDocumentNoIsVisible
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
  - Evidence: `Codeunit1400.txt:25` — `EXIT(FALSE);`
- **exit** — IF (NOT NoSeries.GET(DocNoSeries)) THEN → IF (NOT NoSeries.GET(DocNoSeries)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:34` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:37` — `EXIT(ForceShowNoSeriesForDocNo(DocNoSeries));`

---

### Codeunit 228.PrintSalesHeader

- Depth: 1
- Call path: Page 44 → Codeunit 228.PrintSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 36 | READ | 2 |
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:163` — `SalesSetup.GET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:165` — `SalesLine.RESET;`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:166` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:167` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:168` — `SalesLine.FINDFIRST;`
- **record_lookup** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:170` — `SalesHeader.GET(SalesHeader."Document Type",SalesHeader."No.");`
- **commit** — IF (SalesSetup."Calc. Inv. Discount") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit228.txt:171` — `COMMIT;`

---

### Codeunit 414.PerformManualRelease

- Depth: 1
- Call path: Page 44 → Codeunit 414.PerformManualRelease
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |
| Table 454 | READ | 7 |
| Table 36 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:234-239` — `WITH SalesHeader DO BEGIN
        //T32.2
        IF "End User Information" = '' THEN
          IF  "Responsibility Center" IN ['MAS JKT','KPC DAERAH'] THEN
          BEGIN
            SlsLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:240` — `SlsLine.SETRANGE(SlsLine."Document Type", "Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:241` — `SlsLine.SETFILTER(SlsLine."Document No.", "No.");`
- **error** — IF (SlsLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:243-245` — `REPEAT
                IF COPYSTR(SlsLine."Item Category Code",1,3) = '103' THEN
                  ERROR('End User Information must be filled');`
- **error** — IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:250` — `ERROR(STRSUBSTNO(Text004,"Document Type","No."));`
- **commit** — IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) THEN → IF (Status <> Status::"Pending Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:255` — `COMMIT;`
- **error** — IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:257` — `ERROR(STRSUBSTNO(Text005,"Document Type","No."));`
- **error** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::"Pending Approval" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:263` — `ERROR(Text002);`
- **object_run** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Released,Status::"Pending Prepayment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:265` — `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader);`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:269` — `ApprovalEntry.SETCURRENTKEY("Table ID","Document Type","Document No.","Sequence No.");`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:270` — `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:271` — `ApprovalEntry.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:272` — `ApprovalEntry.SETRANGE("Document No.","No.");`
- **record_filter** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:273` — `ApprovalEntry.SETFILTER(Status,'<>%1&<>%2',ApprovalEntry.Status::Rejected,ApprovalEntry.Status::Canceled);`
- **object_run** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) THEN → IF (ApprovedOnly AND TestApprovalLimit(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:283` — `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader)`
- **error** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) THEN → IF (ApprovedOnly AND TestApprovalLimit(SalesHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:286` — `ERROR(Text002);`
- **error** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) THEN → CASE (Status) = Status::Open → IF (ApprovalEntry.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:288` — `ERROR(Text002);`
- **object_run** — IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:295` — `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader);`

---

### Codeunit 414.PerformManualReopen

- Depth: 1
- Call path: Page 44 → Codeunit 414.PerformManualReopen
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:304-308` — `WITH SalesHeader DO BEGIN
        IF ApprovalManagement.CheckApprSalesDocument(SalesHeader) THEN BEGIN
          CASE Status OF
            Status::"Pending Approval":
              ERROR(Text003);`

---

### Codeunit 439.CancelSalesApprovalRequest

- Depth: 1
- Call path: Page 44 → Codeunit 439.CancelSalesApprovalRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 452 | READ | 1 |
| Table 454 | READ | 7 |
| Table 36 | REF | 1 |
| Table 454 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN → IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:155` — `ERROR(Text004);`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:157-158` — `WITH SalesHeader DO BEGIN
          ApprovalEntry.SETCURRENTKEY("Table ID","Document Type","Document No.","Sequence No.");`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:159` — `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:160` — `ApprovalEntry.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:161` — `ApprovalEntry.SETRANGE("Document No.","No.");`
- **record_filter** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:162` — `ApprovalEntry.SETFILTER(Status,'<>%1&<>%2',ApprovalEntry.Status::Rejected,ApprovalEntry.Status::Canceled);`
- **record_write** — IF (SalesHeader.Status <> SalesHeader.Status::Released) THEN → IF (ApprovalEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:173` — `ApprovalEntry.MODIFY;`
- **message** — IF (ShowMessage) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:191` — `MESSAGE(Text002,SalesHeader."Document Type",SalesHeader."No.");`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:194` — `MESSAGE(Text130);`

---

### Codeunit 439.SendSalesApprovalRequest

- Depth: 1
- Call path: Page 44 → Codeunit 439.SendSalesApprovalRequest
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 452 | READ | 1 |
| Table 464 | READ | 7 |
| Table 36 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:86-88` — `WITH SalesHeader DO BEGIN
        IF Status <> Status::Open THEN
          EXIT(FALSE);`
- **error** — IF (NOT ApprovalSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:91` — `ERROR(Text004);`
- **error** — IF (NOT SalesLinesExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:94` — `ERROR(Text015,FORMAT("Document Type"),"No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:99` — `TemplateRec.SETCURRENTKEY("Table ID","Document Type",Enabled,"Department Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:102` — `TemplateRec.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:103` — `TemplateRec.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:104` — `TemplateRec.SETRANGE(Enabled,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:106` — `TemplateRec.SETRANGE(TemplateRec."Department Code","Shortcut Dimension 1 Code");`
- **error** — IF (TemplateRec.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:109-111` — `REPEAT
            IF NOT FindApproverSales(SalesHeader,ApprovalSetup,TemplateRec) THEN
              ERROR(Text010);`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticPrePayment → IF (TestSalesPrepayment(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:117-121` — `MESSAGE(
                  UnpostedPrepaymentExistsMsg,
                  STRSUBSTNO(Text128,"Document Type","No."),
                  "Document Type",
                  "No.")`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticPrePayment → IF (TestSalesPrepayment(SalesHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:123` — `MESSAGE(Text128,"Document Type","No.");`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticPayment → IF (TestSalesPayment(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:126-130` — `MESSAGE(
                  UnpostedPaymentExistsMsg,
                  STRSUBSTNO(Text128,"Document Type","No."),
                  "Document Type",
                  "No.")`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticPayment → IF (TestSalesPayment(SalesHeader)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:132` — `MESSAGE(Text128,"Document Type","No.");`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::AutomaticRelease (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:134` — `MESSAGE(Text003,"Document Type","No.");`
- **message** — IF (TemplateRec.FIND('-')) THEN → CASE (MessageType) = MessageType::RequiresApproval (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:136` — `MESSAGE(Text001,"Document Type","No.");`
- **error** — IF (TemplateRec.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:139` — `ERROR(STRSUBSTNO(Text129,"Document Type"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:140` — `EXIT(TRUE);`

---

### Codeunit 56.ApplyDefaultInvoiceDiscount

- Depth: 1
- Call path: Page 44 → Codeunit 56.ApplyDefaultInvoiceDiscount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT ShouldRedistributeInvoiceDiscountAmount(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:41` — `EXIT;`
- **message** — IF (SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::Amount) THEN → IF (ShowSetToZeroMessage) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:48-52` — `MESSAGE(
            STRSUBSTNO(
              InvDiscSetToZeroMsg,
              SalesHeader.FIELDCAPTION("Invoice Discount Amount"),
              FORMAT(PreviousInvoiceDiscountAmount,0,AutoFormatManagement.AutoFormatTranslate(1,SalesHeader."Currency Code"))));`

---

### Codeunit 56.ResetRecalculateInvoiceDisc

- Depth: 1
- Call path: Page 44 → Codeunit 56.ResetRecalculateInvoiceDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 2 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:172` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:173` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:174` — `SalesLine.MODIFYALL("Recalculate Invoice Disc.",FALSE);`

---

### Codeunit 5700.GetSalesFilter

- Depth: 1
- Call path: Page 44 → Codeunit 5700.GetSalesFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:39` — `EXIT(GetSalesFilter2(USERID));`

---

### Codeunit 82.PostAndEmail

- Depth: 1
- Call path: Page 44 → Codeunit 82.PostAndEmail
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 511.GetParameter

- Depth: 1
- Call path: Page 44 → Page 511.GetParameter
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
- Call path: Page 44 → Page 511.SetParameter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 658.Setfilters

- Depth: 1
- Call path: Page 44 → Page 658.Setfilters
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 292.SetSalesHeader

- Depth: 1
- Call path: Page 44 → Report 292.SetSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report292.txt:162` — `NewSalesHeader.TESTFIELD("No.");`

---

### Report 6699.SetSalesHeader

- Depth: 1
- Call path: Page 44 → Report 6699.SetSalesHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 6699.ShowDocument

- Depth: 1
- Call path: Page 44 → Report 6699.ShowDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |

**Source-level effects by branch**

- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report6699.txt:127` — `COMMIT;`

---

### Table 172.InsertSalesLines

- Depth: 1
- Call path: Page 44 → Table 172.InsertSalesLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 172 | READ | 3 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:81` — `SalesHeader.TESTFIELD("No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:82` — `SalesHeader.TESTFIELD("Sell-to Customer No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:85` — `StdCustSalesCode.SETRANGE("Customer No.",SalesHeader."Sell-to Customer No.");`

---

### Codeunit 1400.DetermineSalesSeriesNo

- Depth: 2
- Call path: Page 44.SetDocNoVisible → Codeunit 1400.SalesDocumentNoIsVisible → Codeunit 1400.DetermineSalesSeriesNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:66` — `SalesReceivablesSetup.GET;`
- **exit** — CASE (DocType) = DocType::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:69` — `EXIT(SalesReceivablesSetup."Quote Nos.");`
- **exit** — CASE (DocType) = DocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:71` — `EXIT(SalesReceivablesSetup."Order Nos.");`
- **exit** — CASE (DocType) = DocType::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:73` — `EXIT(SalesReceivablesSetup."Invoice Nos.");`
- **exit** — CASE (DocType) = DocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:75` — `EXIT(SalesReceivablesSetup."Credit Memo Nos.");`
- **exit** — CASE (DocType) = DocType::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:77` — `EXIT(SalesReceivablesSetup."Blanket Order Nos.");`
- **exit** — CASE (DocType) = DocType::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:79` — `EXIT(SalesReceivablesSetup."Return Order Nos.");`
- **exit** — CASE (DocType) = DocType::Reminder (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:81` — `EXIT(SalesReceivablesSetup."Reminder Nos.");`
- **exit** — CASE (DocType) = DocType::FinChMemo (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit1400.txt:83` — `EXIT(SalesReceivablesSetup."Fin. Chrg. Memo Nos.");`

---

### Codeunit 1400.ForceShowNoSeriesForDocNo

- Depth: 2
- Call path: Page 44.SetDocNoVisible → Codeunit 1400.SalesDocumentNoIsVisible → Codeunit 1400.ForceShowNoSeriesForDocNo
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
- Call path: Page 44 → Codeunit 228.PrintSalesHeader → Codeunit 228.PrintReport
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

### Codeunit 414.CheckSO

- Depth: 2
- Call path: Page 44 → Codeunit 414.PerformManualRelease → Codeunit 414.CheckSO
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 3 |

**Source-level effects by branch**

- **confirmation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:383-387` — `WITH SalesHeader DO BEGIN
        //----- 27 Juli 2018 HSL---------
        IF "Document Type" = "Document Type"::"Return Order" THEN
          IF CONFIRM('Apakah RSO ini memiliki COS Pengganti ?') THEN BEGIN
            SalesHeader1.SETRANGE(SalesHeader1."Document Type",SalesHeader1."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:383-387` — `WITH SalesHeader DO BEGIN
        //----- 27 Juli 2018 HSL---------
        IF "Document Type" = "Document Type"::"Return Order" THEN
          IF CONFIRM('Apakah RSO ini memiliki COS Pengganti ?') THEN BEGIN
            SalesHeader1.SETRANGE(SalesHeader1."Document Type",SalesHeader1."Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:388` — `SalesHeader1.SETRANGE(SalesHeader1."Responsibility Center","Responsibility Center");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:391` — `SalesHeader1.SETRANGE(SalesHeader1."Ex.Faktur Pengganti",TRUE);`
- **exit** — IF (PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:395` — `EXIT;`

---

### Codeunit 414.Reopen

- Depth: 2
- Call path: Page 44 → Codeunit 414.PerformManualReopen → Codeunit 414.Reopen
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

### Codeunit 414.TestApprovalLimit

- Depth: 2
- Call path: Page 44 → Codeunit 414.PerformManualRelease → Codeunit 414.TestApprovalLimit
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
  - Evidence: `Codeunit414.txt:339` — `UserSetup.GET(USERID);`
- **exit** — IF (UserSetup."Unlimited Sales Approval") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:341` — `EXIT(TRUE);`
- **error** — IF (AppAmountLCY > UserSetup."Sales Amount Approval Limit") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:344` — `ERROR(Text002);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit414.txt:346` — `EXIT(TRUE);`

---

### Codeunit 439.CheckApprSalesDocument

- Depth: 2
- Call path: Page 44 → Codeunit 414.PerformManualRelease → Codeunit 439.CheckApprSalesDocument
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 464 | READ | 6 |
| Table 36 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:319` — `ApprovalTemplate.SETCURRENTKEY("Table ID","Document Type",Enabled,"Department Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:322` — `ApprovalTemplate.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:323` — `ApprovalTemplate.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:324` — `ApprovalTemplate.SETRANGE(Enabled,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:326` — `ApprovalTemplate.SETRANGE("Department Code",SalesHeader."Shortcut Dimension 1 Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:328` — `EXIT(NOT ApprovalTemplate.ISEMPTY);`

---

### Codeunit 439.FindApproverSales

- Depth: 2
- Call path: Page 44 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FindApproverSales
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 42

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 3 |
| Table 464 | READ | 2 |
| Table 91 | READ | 21 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:375` — `AddApproversTemp.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:376` — `AddApproversTemp.DELETEALL;`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → IF (SalesHeader."Salesperson Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:384-385` — `ERROR(STRSUBSTNO(Text022,SalesHeader.FIELDCAPTION("Salesperson Code"),
                  FORMAT(SalesHeader."Document Type"),SalesHeader."No."));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:391` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:392` — `UserSetup.SETRANGE("Salespers./Purch. Code",SalesHeader."Salesperson Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:394-395` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                      UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:406` — `UserSetup.RESET;`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:407` — `UserSetup.SETCURRENTKEY("User ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:408` — `UserSetup.SETRANGE("User ID",ApproverId);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:409-411` — `REPEAT
                      IF NOT UserSetup.FINDFIRST THEN
                        ERROR(Text006,ApproverId);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                     ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                      (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:416` — `UserSetup.SETRANGE("User ID",UserSetup."Approver ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:426` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_lookup** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:437` — `Cust.GET(SalesHeader."Bill-to Customer No.");`
- **record_calculation** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:438` — `ApprovalTemplates.CALCFIELDS("Additional Approvers");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF (NOT ApprovalTemplates."Additional Approvers") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:440` — `ERROR(Text023);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:449` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:450` — `UserSetup.SETRANGE("Salespers./Purch. Code",SalesHeader."Salesperson Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:452-453` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                        UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:459` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:469` — `ERROR(STRSUBSTNO(Text024,FORMAT(ApprovalTemplates."Limit Type")));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:473` — `UserSetup.SETCURRENTKEY("Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:474` — `UserSetup.SETRANGE("Salespers./Purch. Code",SalesHeader."Salesperson Code");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:476-477` — `ERROR(Text008,UserSetup."User ID",UserSetup.FIELDCAPTION("Salespers./Purch. Code"),
                      UserSetup."Salespers./Purch. Code");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser" → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:485` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:501` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:503` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup."Unlimited Sales Approval" AND
                   ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR
                    (UserSetup."Sales Amount Approval Limit" = 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:512-513` — `REPEAT
                    UserSetup.SETRANGE("User ID",UserSetup."Approver ID");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:515` — `ERROR(Text005,UserSetup."Approver ID");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Approval Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:527` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **record_lookup** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:538` — `Cust.GET(SalesHeader."Bill-to Customer No.");`
- **record_calculation** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:540` — `ApprovalTemplates.CALCFIELDS("Additional Approvers");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF (NOT ApprovalTemplates."Additional Approvers") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:542` — `ERROR(Text023);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:551` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:553` — `ERROR(Text005,USERID);`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Credit Limits" → IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:559` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"Request Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:569` — `ERROR(STRSUBSTNO(Text024,FORMAT(ApprovalTemplates."Limit Type")));`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:573` — `UserSetup.SETRANGE("User ID",USERID);`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::Approver → CASE (ApprovalTemplates."Limit Type") = ApprovalTemplates."Limit Type"::"No Limits" → IF (NOT UserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:575` — `ERROR(Text005,USERID);`
- **record_lookup** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:588` — `Cust.GET(SalesHeader."Bill-to Customer No.");`
- **record_filter** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " → IF (NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:600` — `AddApproversTemp.SETCURRENTKEY("Sequence No.");`
- **error** — CASE (ApprovalTemplates."Approval Type") = ApprovalTemplates."Approval Type"::" " → IF (NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:608` — `ERROR(Text027);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:613` — `EXIT(TRUE);`

---

### Codeunit 439.FinishApprovalEntrySales

- Depth: 2
- Call path: Page 44 → Codeunit 439.SendSalesApprovalRequest → Codeunit 439.FinishApprovalEntrySales
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 36 | REF | 1 |
| Table 36 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT IsOpenStatusSet) THEN → IF (DocReleased) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1659` — `SalesHeader.GET(SalesHeader."Document Type",SalesHeader."No.");`
- **record_write** — IF (DocReleased) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1672` — `SalesHeader.MODIFY(TRUE);`

---

### Codeunit 439.TestSalesPayment

- Depth: 2
- Call path: Page 44 → Codeunit 414.PerformManualRelease → Codeunit 439.TestSalesPayment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 112 | READ | 5 |
| Table 21 | READ | 5 |
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1557` — `SalesSetup.GET;`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1559` — `SalesInvHeader.SETCURRENTKEY("Prepayment Order No.","Prepayment Invoice");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1560` — `SalesInvHeader.SETRANGE("Prepayment Order No.",SalesHeader."No.");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1561` — `SalesInvHeader.SETRANGE("Prepayment Invoice",TRUE);`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN → IF (SalesInvHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1563-1564` — `REPEAT
            CustLedgerEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1565` — `CustLedgerEntry.SETRANGE("Document Type",CustLedgerEntry."Document Type"::Invoice);`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1566` — `CustLedgerEntry.SETRANGE("Document No.",SalesInvHeader."No.");`
- **record_filter** — IF (SalesSetup."Check Prepmt. when Posting") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1567` — `CustLedgerEntry.SETFILTER("Remaining Amt. (LCY)",'<>%1',0);`
- **exit** — IF (EntryFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1573` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1575` — `EXIT(FALSE);`

---

### Codeunit 439.TestSalesPrepayment

- Depth: 2
- Call path: Page 44 → Codeunit 414.PerformManualRelease → Codeunit 439.TestSalesPrepayment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1517` — `SalesLines.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1518` — `SalesLines.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1519` — `SalesLines.SETFILTER("Prepmt. Line Amount",'<>%1',0);`
- **exit** — IF (SalesLines.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1521-1523` — `REPEAT
          IF SalesLines."Prepmt. Amt. Inv." <> SalesLines."Prepmt. Line Amount" THEN
            EXIT(TRUE);`

---

### Codeunit 439.TestSetup

- Depth: 2
- Call path: Page 44 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 439.TestSetup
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
- Call path: Page 44 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 440.SendSalesCancellationsMail

- Depth: 2
- Call path: Page 44 → Codeunit 439.CancelSalesApprovalRequest → Codeunit 440.SendSalesCancellationsMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 45.AutoFormatTranslate

- Depth: 2
- Call path: Page 44 → Codeunit 56.ApplyDefaultInvoiceDiscount → Codeunit 45.AutoFormatTranslate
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

### Codeunit 56.ApplyInvDiscBasedOnAmt

- Depth: 2
- Call path: Page 44 → Codeunit 56.ApplyDefaultInvoiceDiscount → Codeunit 56.ApplyInvDiscBasedOnAmt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 2 |

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:65-67` — `WITH SalesHeader DO BEGIN
        IF NOT InvoiceDiscIsAllowed("Invoice Disc. Code") THEN
          ERROR(STRSUBSTNO(AmountInvDiscErr,FIELDCAPTION("Invoice Discount Amount")));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:69` — `SalesLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:70` — `SalesLine.SETRANGE("Document Type","Document Type");`
- **error** — IF ((InvDiscBaseAmount = 0) AND (InvoiceDiscountAmount > 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:77` — `ERROR(InvDiscBaseAmountIsZeroErr);`

---

### Codeunit 56.ApplyInvDiscBasedOnPct

- Depth: 2
- Call path: Page 44 → Codeunit 56.ApplyDefaultInvoiceDiscount → Codeunit 56.ApplyInvDiscBasedOnPct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:97-98` — `WITH SalesHeader DO BEGIN
        SalesLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:99` — `SalesLine.SETRANGE("Document Type","Document Type");`
- **object_run** — IF (SalesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:101` — `CODEUNIT.RUN(CODEUNIT::"Sales-Calc. Discount",SalesLine);`

---

### Codeunit 56.ShouldRedistributeInvoiceDiscountAmount

- Depth: 2
- Call path: Page 44 → Codeunit 56.ApplyDefaultInvoiceDiscount → Codeunit 56.ShouldRedistributeInvoiceDiscountAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 36 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:149` — `SalesHeader.CALCFIELDS("Recalculate Invoice Disc.");`
- **exit** — IF (NOT SalesHeader."Recalculate Invoice Disc.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:152` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:154` — `SalesReceivablesSetup.GET;`
- **exit** — IF ((SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::Amount) AND
         (SalesHeader."Invoice Discount Value" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:158` — `EXIT(FALSE);`
- **exit** — IF ((NOT SalesReceivablesSetup."Calc. Inv. Discount") AND
         (SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::None)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:163` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit56.txt:165` — `EXIT(TRUE);`

---

### Codeunit 5700.GetSalesFilter2

- Depth: 2
- Call path: Page 44 → Codeunit 5700.GetSalesFilter → Codeunit 5700.GetSalesFilter2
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

- **record_lookup** — IF (NOT HasGotSalesUserSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:55` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:63` — `EXIT(SalesUserRespCenter);`

---

### Codeunit 6620.ShowSalesDoc

- Depth: 2
- Call path: Page 44 → Report 6699.ShowDocument → Codeunit 6620.ShowSalesDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:884-887` — `WITH ToSalesHeader DO
        CASE "Document Type" OF
          "Document Type"::Order:
            PAGE.RUN(PAGE::"Sales Order",ToSalesHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:888-889` — `"Document Type"::Invoice:
            PAGE.RUN(PAGE::"Sales Invoice",ToSalesHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:890-891` — `"Document Type"::"Return Order":
            PAGE.RUN(PAGE::"Sales Return Order",ToSalesHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:892-893` — `"Document Type"::"Credit Memo":
            PAGE.RUN(PAGE::"Sales Credit Memo",ToSalesHeader);`

---

### Codeunit 82.Code

- Depth: 2
- Call path: Page 44 → Codeunit 82.PostAndEmail → Codeunit 82.Code
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Selection = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:55` — `EXIT;`
- **exit** — IF (Selection = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:63` — `EXIT;`
- **exit** — IF (NOT CONFIRM(ConfirmationMessage,FALSE,"Document Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:69` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:74` — `SalesSetup.GET;`
- **object_run** — IF (SalesSetup."Post & Print with Job Queue" AND NOT SendReportAsEmail) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:78` — `CODEUNIT.RUN(CODEUNIT::"Sales-Post",SalesHeader);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit82.txt:81` — `COMMIT;`

---

### Page 1401.SetFieldsVisibility

- Depth: 2
- Call path: Page 44.SetDocNoVisible → Codeunit 1400.SalesDocumentNoIsVisible → Page 1401.SetFieldsVisibility
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 173.GetSelected

- Depth: 2
- Call path: Page 44 → Table 172.InsertSalesLines → Page 173.GetSelected
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 172.ApplyStdCodesToSalesLines

- Depth: 2
- Call path: Page 44 → Table 172.InsertSalesLines → Table 172.ApplyStdCodesToSalesLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 170 | READ | 1 |
| Table 171 | READ | 3 |
| Table 37 | READ | 2 |
| Table 4 | READ | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:110` — `Currency.GET(SalesHeader."Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:112` — `StdCustSalesCode.TESTFIELD(Code);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:113` — `StdCustSalesCode.TESTFIELD("Customer No.",SalesHeader."Sell-to Customer No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:114` — `StdSalesCode.GET(StdCustSalesCode.Code);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:115` — `StdSalesCode.TESTFIELD("Currency Code",SalesHeader."Currency Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:116` — `StdSalesLine.SETRANGE("Standard Sales Code",StdCustSalesCode.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:119` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:120` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table172.txt:131` — `SalesLine.VALIDATE(Type,StdSalesLine.Type);`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:133` — `SalesLine.VALIDATE("No.",StdSalesLine."No.");`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:137` — `StdSalesLine.TESTFIELD("No.");`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:138` — `SalesLine.VALIDATE("No.",StdSalesLine."No.");`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN → IF (StdSalesLine."Variant Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:140` — `SalesLine.VALIDATE("Variant Code",StdSalesLine."Variant Code");`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:141` — `SalesLine.VALIDATE(Quantity,StdSalesLine.Quantity);`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN → IF (StdSalesLine."Unit of Measure Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:143` — `SalesLine.VALIDATE("Unit of Measure Code",StdSalesLine."Unit of Measure Code");`
- **record_validation** — IF (StdSalesLine.Type = StdSalesLine.Type::" ") ELSE → IF (NOT StdSalesLine.EmptyLine) THEN → IF ((StdSalesLine.Type = StdSalesLine.Type::"G/L Account") OR
                 (StdSalesLine.Type = StdSalesLine.Type::"Charge (Item)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:148-151` — `SalesLine.VALIDATE(
                  "Unit Price",
                  ROUND(StdSalesLine."Amount Excl. VAT" *
                    (SalesLine."VAT %" / 100 * Factor + 1),Currency."Unit-Amount Rounding Precision"));`
- **record_write** — IF (StdSalesLine.InsertLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table172.txt:161` — `SalesLine.INSERT(TRUE);`

---

## 4. Condition-to-data lineage

### Page 44.CheckDimensionSalesLine

IF condition: USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']
- Source: Page44.txt:761
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Page44.txt:769
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) = True
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: Page44.txt:774
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 2: IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) = True -> IF (FINDFIRST) = False
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry."Dimension Code" = 'PRODUCTGROUP'
- Source: Page44.txt:781
- Table field references:
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Code [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) = True -> IF (FINDFIRST) = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimSetEntry."Dimension Code"
  - Incoming path 2: IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) = True -> IF (FINDFIRST) = False -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimSetEntry."Dimension Code"
  - Incoming path 3: IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) = True -> IF (FINDFIRST) = True -> IF (DimSetEntry.FINDFIRST) = False
    - Unresolved incoming values: DimSetEntry."Dimension Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry."Dimension Value Code" <> "Product Group Code"
- Source: Page44.txt:782
- Table field references:
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) = True -> IF (FINDFIRST) = True -> IF (DimSetEntry.FINDFIRST) = True -> IF (DimSetEntry."Dimension Code" = 'PRODUCTGROUP') = True
    - Unresolved incoming values: DimSetEntry."Dimension Value Code"
  - Incoming path 2: IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) = True -> IF (FINDFIRST) = False -> IF (DimSetEntry.FINDFIRST) = True -> IF (DimSetEntry."Dimension Code" = 'PRODUCTGROUP') = True
    - Unresolved incoming values: DimSetEntry."Dimension Value Code"
  - Incoming path 3: IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) = True -> IF (FINDFIRST) = True -> IF (DimSetEntry.FINDFIRST) = False -> IF (DimSetEntry."Dimension Code" = 'PRODUCTGROUP') = True
    - Unresolved incoming values: DimSetEntry."Dimension Value Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry."Dimension Code" = 'SLSPERSON'
- Source: Page44.txt:785
- Table field references:
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Code [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) = True -> IF (FINDFIRST) = True -> IF (DimSetEntry.FINDFIRST) = True -> IF (DimSetEntry."Dimension Code" = 'PRODUCTGROUP') = True -> IF (DimSetEntry."Dimension Value Code" <> "Product Group Code") = True
    - Unresolved incoming values: DimSetEntry."Dimension Code"
  - Incoming path 2: IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) = True -> IF (FINDFIRST) = False -> IF (DimSetEntry.FINDFIRST) = True -> IF (DimSetEntry."Dimension Code" = 'PRODUCTGROUP') = True -> IF (DimSetEntry."Dimension Value Code" <> "Product Group Code") = True
    - Unresolved incoming values: DimSetEntry."Dimension Code"
  - Incoming path 3: IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) = True -> IF (FINDFIRST) = True -> IF (DimSetEntry.FINDFIRST) = False -> IF (DimSetEntry."Dimension Code" = 'PRODUCTGROUP') = True -> IF (DimSetEntry."Dimension Value Code" <> "Product Group Code") = True
    - Unresolved incoming values: DimSetEntry."Dimension Code"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry."Dimension Value Code" <> Rec."Salesperson Code"
- Source: Page44.txt:786
- Table field references:
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
  - Rec -> Table 36 (Sales Header).Salesperson Code [Field 43, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) = True -> IF (FINDFIRST) = True -> IF (DimSetEntry.FINDFIRST) = True -> IF (DimSetEntry."Dimension Code" = 'PRODUCTGROUP') = True -> IF (DimSetEntry."Dimension Value Code" <> "Product Group Code") = True -> IF (DimSetEntry."Dimension Code" = 'SLSPERSON') = True
    - Unresolved incoming values: DimSetEntry."Dimension Value Code", Rec."Salesperson Code"
  - Incoming path 2: IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) = True -> IF (FINDFIRST) = False -> IF (DimSetEntry.FINDFIRST) = True -> IF (DimSetEntry."Dimension Code" = 'PRODUCTGROUP') = True -> IF (DimSetEntry."Dimension Value Code" <> "Product Group Code") = True -> IF (DimSetEntry."Dimension Code" = 'SLSPERSON') = True
    - Unresolved incoming values: DimSetEntry."Dimension Value Code", Rec."Salesperson Code"
  - Incoming path 3: IF (USERID IN ['DATASCRIP\BENNY_AZIZ','DATASCRIP\TEGUH_FAJAR']) = True -> IF (FINDFIRST) = True -> IF (DimSetEntry.FINDFIRST) = False -> IF (DimSetEntry."Dimension Code" = 'PRODUCTGROUP') = True -> IF (DimSetEntry."Dimension Value Code" <> "Product Group Code") = True -> IF (DimSetEntry."Dimension Code" = 'SLSPERSON') = True
    - Unresolved incoming values: DimSetEntry."Dimension Value Code", Rec."Salesperson Code"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 44.Post

IF condition: "Job Queue Status" = "Job Queue Status"::"Scheduled for Posting"
- Source: Page44.txt:693
- Table field references:
  - Rec -> Table 36 (Sales Header).Job Queue Status [Field 160, Option]
- Option member: Job Queue Status::Scheduled for Posting - resolved; allowed values: [, Scheduled for Posting, Error, Posting]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 44.SelltoCustomerNoOnAfterValidat

IF condition: GETFILTER("Sell-to Customer No.") = xRec."Sell-to Customer No."
- Source: Page44.txt:705
- Table field references:
  - xRec.Sell-to Customer No.: unresolved (record_variable_not_found)
  - Rec -> Table 36 (Sales Header).Sell-to Customer No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Sell-to Customer No." <> xRec."Sell-to Customer No."
- Source: Page44.txt:706
- Table field references:
  - xRec.Sell-to Customer No.: unresolved (record_variable_not_found)
  - Rec -> Table 36 (Sales Header).Sell-to Customer No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GETFILTER("Sell-to Customer No.") = xRec."Sell-to Customer No.") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1400.SalesDocumentNoIsVisible

IF condition: DocNo <> ''
- Source: Codeunit1400.txt:24
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries.GET(DocNoSeries)
- Source: Codeunit1400.txt:29
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo <> '') = True
    - DocNoSeries := DetermineSalesSeriesNo(DocType) (source line 27)
      - Upstream DocType has no tracked assignment on this path
  - Incoming path 2: IF (DocNo <> '') = False
    - DocNoSeries := DetermineSalesSeriesNo(DocType) (source line 27)
      - Upstream DocType has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries.GET(DocNoSeries)
- Source: Codeunit1400.txt:33
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo <> '') = True -> IF (NOT NoSeries.GET(DocNoSeries)) = True
    - DocNoSeries := DetermineSalesSeriesNo(DocType) (source line 32)
      - Upstream DocType has no tracked assignment on this path
  - Incoming path 2: IF (DocNo <> '') = False -> IF (NOT NoSeries.GET(DocNoSeries)) = True
    - DocNoSeries := DetermineSalesSeriesNo(DocType) (source line 32)
      - Upstream DocType has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 228.PrintSalesHeader

IF condition: SalesSetup."Calc. Inv. Discount"
- Source: Codeunit228.txt:164
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Calc. Inv. Discount [Field 24, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Calc. Inv. Discount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.PerformManualRelease

IF condition: SlsLine.FIND('-')
- Source: Codeunit414.txt:242
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalManagement.TestSalesPrepayment(SalesHeader)
- Source: Codeunit414.txt:249
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (SlsLine.FIND('-')) = False
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)
- Source: Codeunit414.txt:251
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 3: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False
    - Unresolved incoming values: SalesHeader
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status <> Status::"Pending Prepayment"
- Source: Codeunit414.txt:252
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True
    - Unresolved incoming values: Status
  - Incoming path 2: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True
    - Unresolved incoming values: Status
  - Incoming path 3: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True
    - Unresolved incoming values: Status
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalManagement.CheckApprSalesDocument(SalesHeader)
- Source: Codeunit414.txt:260
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 3: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True
    - Unresolved incoming values: SalesHeader
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Status
- Source: Codeunit414.txt:261
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry.FINDSET
- Source: Codeunit414.txt:274
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = False -> IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) = True -> CASE Status IN (Status::Open)
    - Unresolved incoming values: ApprovalEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovedOnly AND TestApprovalLimit(SalesHeader)
- Source: Codeunit414.txt:280
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = False -> IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) = True -> CASE Status IN (Status::Open) -> IF (ApprovalEntry.FINDSET) = True
    - Unresolved incoming values: ApprovedOnly, SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status<>Status::Released
- Source: Codeunit414.txt:293
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True -> IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) = False
    - Unresolved incoming values: Status
  - Incoming path 2: IF (SlsLine.FIND('-')) = False -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = True -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True -> IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) = False
    - Unresolved incoming values: Status
  - Incoming path 3: IF (SlsLine.FIND('-')) = True -> IF (ApprovalManagement.TestSalesPrepayment(SalesHeader)) = False -> IF (("Document Type" = "Document Type"::Order) AND ApprovalManagement.TestSalesPayment(SalesHeader)) = True -> IF (Status <> Status::"Pending Prepayment") = True -> IF (ApprovalManagement.CheckApprSalesDocument(SalesHeader)) = False
    - Unresolved incoming values: Status
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.CancelSalesApprovalRequest

IF condition: SalesHeader.Status <> SalesHeader.Status::Released
- Source: Codeunit439.txt:153
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApprovalSetup.GET
- Source: Codeunit439.txt:154
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalEntry.FIND('-')
- Source: Codeunit439.txt:164
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
- Source: Codeunit439.txt:174
- Table field references:
  - ApprovalSetup.Cancellations AND ShowMessage AND SendMail: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True
    - Unresolved incoming values: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True
    - Unresolved incoming values: ApprovalSetup.Cancellations AND ShowMessage AND SendMail
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MailCreated
- Source: Codeunit439.txt:180
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True
    - MailCreated := TRUE (source line 176)
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True
    - MailCreated := TRUE (source line 176)
  - Incoming path 3: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False
    - Unresolved incoming values: MailCreated
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))
- Source: Codeunit439.txt:186
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True
    - Unresolved incoming values: ManualCancel, Status
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True
    - Unresolved incoming values: ManualCancel, Status
  - Incoming path 3: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False -> IF (MailCreated) = True
    - Unresolved incoming values: ManualCancel, Status
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowMessage
- Source: Codeunit439.txt:190
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - Incoming path 2: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = False -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = True -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - Incoming path 3: IF (SalesHeader.Status <> SalesHeader.Status::Released) = True -> IF (NOT ApprovalSetup.GET) = True -> IF (ApprovalEntry.FIND('-')) = True -> IF (ApprovalSetup.Cancellations AND ShowMessage AND SendMail) = False -> IF (MailCreated) = True -> IF (ManualCancel OR (NOT ManualCancel AND NOT (Status = Status::Released))) = True
    - Unresolved incoming values: ShowMessage
  - 18 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.SendSalesApprovalRequest

IF condition: NOT ApprovalSetup.GET
- Source: Codeunit439.txt:90
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLinesExist
- Source: Codeunit439.txt:93
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = True
    - Unresolved incoming values: SalesLinesExist
  - Incoming path 2: IF (NOT ApprovalSetup.GET) = False
    - Unresolved incoming values: SalesLinesExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TemplateRec.FIND('-')
- Source: Codeunit439.txt:108
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = True -> IF (NOT SalesLinesExist) = True
  - Incoming path 2: IF (NOT ApprovalSetup.GET) = False -> IF (NOT SalesLinesExist) = True
  - Incoming path 3: IF (NOT ApprovalSetup.GET) = True -> IF (NOT SalesLinesExist) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: MessageType
- Source: Codeunit439.txt:114
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestSalesPrepayment(SalesHeader)
- Source: Codeunit439.txt:116
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = False -> IF (NOT SalesLinesExist) = False -> IF (TemplateRec.FIND('-')) = True -> CASE MessageType IN (MessageType::AutomaticPrePayment)
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestSalesPayment(SalesHeader)
- Source: Codeunit439.txt:125
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalSetup.GET) = False -> IF (NOT SalesLinesExist) = False -> IF (TemplateRec.FIND('-')) = True -> CASE MessageType IN (MessageType::AutomaticPayment)
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 56.ApplyDefaultInvoiceDiscount

IF condition: NOT ShouldRedistributeInvoiceDiscountAmount(SalesHeader)
- Source: Codeunit56.txt:40
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::Amount
- Source: Codeunit56.txt:43
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Invoice Discount Calculation [Field 121, Option]
- Option member: Invoice Discount Calculation::Amount - unverified; allowed values: None, %, Amoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShouldRedistributeInvoiceDiscountAmount(SalesHeader)) = True
    - Unresolved incoming values: SalesHeader."Invoice Discount Calculation"
  - Incoming path 2: IF (NOT ShouldRedistributeInvoiceDiscountAmount(SalesHeader)) = False
    - Unresolved incoming values: SalesHeader."Invoice Discount Calculation"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowSetToZeroMessage
- Source: Codeunit56.txt:47
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShouldRedistributeInvoiceDiscountAmount(SalesHeader)) = True -> IF (SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::Amount) = True
    - Unresolved incoming values: ShowSetToZeroMessage
  - Incoming path 2: IF (NOT ShouldRedistributeInvoiceDiscountAmount(SalesHeader)) = False -> IF (SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::Amount) = True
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

### Report 6699.ShowDocument

IF condition: ToSalesHeader.FIND
- Source: Report6699.txt:128
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text001,TRUE,ToSalesHeader."Document Type",ToSalesHeader."No.")
- Source: Report6699.txt:129
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - ToSalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesHeader.FIND) = True
    - Unresolved incoming values: Text001, ToSalesHeader."Document Type", ToSalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 172.InsertSalesLines

IF condition: StdCustSalesCodes.RUNMODAL = ACTION::LookupOK
- Source: Table172.txt:90
- Table field references:
  - StdCustSalesCodes.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StdCustSalesCodes.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdCustSalesCode.FINDSET
- Source: Table172.txt:92
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (StdCustSalesCodes.RUNMODAL = ACTION::LookupOK) = True
    - Unresolved incoming values: StdCustSalesCode.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 1400.DetermineSalesSeriesNo

CASE condition: DocType
- Source: Codeunit1400.txt:67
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

### Codeunit 414.CheckSO

IF condition: PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK
- Source: Codeunit414.txt:392
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PAGE, SalesHeader1, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Flag
- Source: Codeunit414.txt:399
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK) = True
    - Flag := TRUE (source line 393)
  - Incoming path 2: IF (PAGE.RUNMODAL(PAGE::"Sales Order List",SalesHeader1)=ACTION::LookupOK) = False
    - Unresolved incoming values: Flag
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

### Codeunit 414.TestApprovalLimit

IF condition: UserSetup."Unlimited Sales Approval"
- Source: Codeunit414.txt:340
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Sales Approval [Field 14, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UserSetup."Unlimited Sales Approval"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AppAmountLCY > UserSetup."Sales Amount Approval Limit"
- Source: Codeunit414.txt:343
- Table field references:
  - UserSetup -> Table 91 (User Setup).Sales Amount Approval Limit [Field 12, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserSetup."Unlimited Sales Approval") = True
    - Unresolved incoming values: AppAmountLCY, UserSetup."Sales Amount Approval Limit"
  - Incoming path 2: IF (UserSetup."Unlimited Sales Approval") = False
    - Unresolved incoming values: AppAmountLCY, UserSetup."Sales Amount Approval Limit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.FindApproverSales

CASE condition: ApprovalTemplates."Approval Type"
- Source: Codeunit439.txt:380
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Approval Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Salesperson Code" = ''
- Source: Codeunit439.txt:383
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Salesperson Code [Field 43, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser")
    - Unresolved incoming values: SalesHeader."Salesperson Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ApprovalTemplates."Limit Type"
- Source: Codeunit439.txt:387
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Limit Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:393
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Sales Approval" AND                      ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR                       (UserSetup."Sales Amount Approval Limit" = 0))
- Source: Codeunit439.txt:402
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Sales Approval [Field 14, Boolean]
  - UserSetup -> Table 91 (User Setup).Sales Amount Approval Limit [Field 12, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Sales Approval", ApprovalAmountLCY, UserSetup."Sales Amount Approval Limit"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: UserSetup."Unlimited Sales Approval", ApprovalAmountLCY, UserSetup."Sales Amount Approval Limit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: Codeunit439.txt:427
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                      ((ApprovalAmountLCY > UserSetup."…) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup."Unlimited Sales Approval" AND                      ((ApprovalAmountLCY > UserSetup."…) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                      ((ApprovalAmountLCY > UserSetup."…) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApprovalTemplates."Additional Approvers"
- Source: Codeunit439.txt:439
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Additional Approvers [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits")
    - Unresolved incoming values: ApprovalTemplates."Additional Approvers"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)
- Source: Codeunit439.txt:443
- Table field references:
  - Cust -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True
    - Unresolved incoming values: AboveCreditLimitAmountLCY, Cust."Credit Limit (LCY)"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False
    - Unresolved incoming values: AboveCreditLimitAmountLCY, Cust."Credit Limit (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:451
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: Codeunit439.txt:460
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:475
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: Codeunit439.txt:486
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::"Sales Pers./Purchaser") -> IF (SalesHeader."Salesperson Code" = '') = False -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ApprovalTemplates."Limit Type"
- Source: Codeunit439.txt:497
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Limit Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:502
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sales Amount Approval Limit") OR                     (UserSetup."Sales Amount Approval Limit" = 0))
- Source: Codeunit439.txt:508
- Table field references:
  - UserSetup -> Table 91 (User Setup).Unlimited Sales Approval [Field 14, Boolean]
  - UserSetup -> Table 91 (User Setup).Sales Amount Approval Limit [Field 12, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserSetup."Unlimited Sales Approval", ApprovalAmountLCY, UserSetup."Sales Amount Approval Limit"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: UserSetup."Unlimited Sales Approval", ApprovalAmountLCY, UserSetup."Sales Amount Approval Limit"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:514
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: Codeunit439.txt:528
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = False -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = True -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Approval Limits") -> IF (NOT UserSetup.FINDFIRST) = True -> IF (NOT UserSetup."Unlimited Sales Approval" AND                    ((ApprovalAmountLCY > UserSetup."Sa…) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApprovalTemplates."Additional Approvers"
- Source: Codeunit439.txt:541
- Table field references:
  - ApprovalTemplates -> Table 464 (Approval Templates).Additional Approvers [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits")
    - Unresolved incoming values: ApprovalTemplates."Additional Approvers"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)
- Source: Codeunit439.txt:545
- Table field references:
  - Cust -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True
    - Unresolved incoming values: AboveCreditLimitAmountLCY, Cust."Credit Limit (LCY)"
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False
    - Unresolved incoming values: AboveCreditLimitAmountLCY, Cust."Credit Limit (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:552
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: Codeunit439.txt:560
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = False -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"Credit Limits") -> IF (NOT ApprovalTemplates."Additional Approvers") = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT UserSetup.FINDFIRST) = False
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetup.FINDFIRST
- Source: Codeunit439.txt:574
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits")
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApproverId = ''
- Source: Codeunit439.txt:577
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = True
    - ApproverId := UserSetup."Approver ID" (source line 576)
      - Upstream UserSetup."Approver ID" has no tracked assignment on this path
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::Approver) -> CASE ApprovalTemplates."Limit Type" IN (ApprovalTemplates."Limit Type"::"No Limits") -> IF (NOT UserSetup.FINDFIRST) = False
    - ApproverId := UserSetup."Approver ID" (source line 576)
      - Upstream UserSetup."Approver ID" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCreditLimits(ApprovalTemplates)
- Source: Codeunit439.txt:589
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ")
    - Unresolved incoming values: ApprovalTemplates
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)
- Source: Codeunit439.txt:590
- Table field references:
  - Cust -> Table 18 (Customer).Credit Limit (LCY) [Field 20, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True
    - AboveCreditLimitAmountLCY := CheckCreditLimit(SalesHeader) (source line 586)
      - Upstream SalesHeader has no tracked assignment on this path
    - Unresolved incoming values: Cust."Credit Limit (LCY)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries
- Source: Codeunit439.txt:598
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = True
    - Unresolved incoming values: ApprovalTemplates, InsertEntries
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False
    - InsertEntries := TRUE (source line 596)
    - Unresolved incoming values: ApprovalTemplates
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = False
    - InsertEntries := FALSE (source line 587)
    - Unresolved incoming values: ApprovalTemplates
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddApproversTemp.FINDSET
- Source: Codeunit439.txt:601
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = True -> IF (NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 2: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = True -> IF ((AboveCreditLimitAmountLCY > 0) OR (Cust."Credit Limit (LCY)" = 0)) = False -> IF (NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
  - Incoming path 3: CASE ApprovalTemplates."Approval Type" IN (ApprovalTemplates."Approval Type"::" ") -> IF (IsCreditLimits(ApprovalTemplates)) = False -> IF (NOT IsCreditLimits(ApprovalTemplates) OR InsertEntries) = True
    - Unresolved incoming values: AddApproversTemp.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.FinishApprovalEntrySales

IF condition: FINDSET(TRUE,FALSE)
- Source: Codeunit439.txt:1639
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsOpenStatusSet
- Source: Codeunit439.txt:1645
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False
    - Unresolved incoming values: IsOpenStatusSet
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApprovalSetup.Approvals
- Source: Codeunit439.txt:1649
- Table field references:
  - ApprovalSetup -> Table 452 (Approval Setup).Approvals [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True
    - Unresolved incoming values: ApprovalSetup.Approvals
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsOpenStatusSet
- Source: Codeunit439.txt:1654
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True
    - Unresolved incoming values: IsOpenStatusSet
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False
    - IsOpenStatusSet := TRUE (source line 1648)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocReleased
- Source: Codeunit439.txt:1658
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1657)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1657)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1657)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocReleased
- Source: Codeunit439.txt:1662
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1657)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1657)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True
    - DocReleased := ApproveApprovalRequest(ApprovalEntry) (source line 1657)
      - Upstream ApprovalEntry has no tracked assignment on this path
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::Order
- Source: Codeunit439.txt:1664
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF (FINDSET(TRUE,FALSE)) = False -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 3: IF (FINDSET(TRUE,FALSE)) = True -> IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestSalesPrepayment(SalesHeader)
- Source: Codeunit439.txt:1665
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 3: IF (NOT IsOpenStatusSet) = True -> IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesHeader
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestSalesPayment(SalesHeader)
- Source: Codeunit439.txt:1668
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (TestSalesPrepayment(SalesHeader)) = False
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (ApprovalSetup.Approvals) = True -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (TestSalesPrepayment(SalesHeader)) = False
    - Unresolved incoming values: SalesHeader
  - Incoming path 3: IF (ApprovalSetup.Approvals) = False -> IF (NOT IsOpenStatusSet) = True -> IF (DocReleased) = True -> IF (DocReleased) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (TestSalesPrepayment(SalesHeader)) = False
    - Unresolved incoming values: SalesHeader
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestSalesPayment

IF condition: SalesSetup."Check Prepmt. when Posting"
- Source: Codeunit439.txt:1558
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Check Prepmt. when Posting [Field 32, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Check Prepmt. when Posting"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesInvHeader.FIND('-')
- Source: Codeunit439.txt:1562
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Check Prepmt. when Posting") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgerEntry.FINDFIRST
- Source: Codeunit439.txt:1568
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = True
    - Unresolved incoming values: CustLedgerEntry.FINDFIRST
  - Incoming path 2: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = False
    - Unresolved incoming values: CustLedgerEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntryFound
- Source: Codeunit439.txt:1572
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = True -> IF (CustLedgerEntry.FINDFIRST) = True
    - Unresolved incoming values: EntryFound
  - Incoming path 2: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = False -> IF (CustLedgerEntry.FINDFIRST) = True
    - Unresolved incoming values: EntryFound
  - Incoming path 3: IF (SalesSetup."Check Prepmt. when Posting") = True -> IF (SalesInvHeader.FIND('-')) = True -> IF (CustLedgerEntry.FINDFIRST) = False
    - Unresolved incoming values: EntryFound
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestSalesPrepayment

IF condition: SalesLines.FIND('-')
- Source: Codeunit439.txt:1520
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.TestSetup

IF condition: NOT ApprovalSetup.GET
- Source: Codeunit439.txt:1545
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 440.SendSalesCancellationsMail

IF condition: MailCreated
- Source: Codeunit440.txt:145
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: MailCreated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Recipient <> SenderAddress
- Source: Codeunit440.txt:147
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True
    - Unresolved incoming values: Recipient, SenderAddress
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Recipient <> SenderAddress
- Source: Codeunit440.txt:155
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False
    - Unresolved incoming values: Recipient, SenderAddress
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InSReadChar = '%'
- Source: Codeunit440.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InStreamTemplate.READTEXT(InSReadChar,1) <> 0
- Source: Codeunit440.txt:165
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
  - Incoming path 2: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = False -> IF (InSReadChar = '%') = True
    - Unresolved incoming values: InSReadChar
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InSReadChar >= '0') AND (InSReadChar <= '9')
- Source: Codeunit440.txt:166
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
- Source: Codeunit440.txt:171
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
- Source: Codeunit440.txt:182
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = True
    - I := I + 1 (source line 181)
      - Depends on I assigned I + 1 at line 181
  - Incoming path 2: IF (MailCreated) = True -> IF (Recipient <> SenderAddress) = False
    - I := I + 1 (source line 181)
      - Depends on I assigned I + 1 at line 181
  - Incoming path 3: IF (MailCreated) = False -> IF (Recipient <> SenderAddress) = True -> IF (InSReadChar = '%') = True -> IF (InStreamTemplate.READTEXT(InSReadChar,1) <> 0) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True -> IF ((InSReadChar >= '0') AND (InSReadChar <= '9')) = True
    - I := I + 1 (source line 181)
      - Depends on I assigned I + 1 at line 181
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

### Codeunit 56.ApplyInvDiscBasedOnAmt

IF condition: (InvDiscBaseAmount = 0) AND (InvoiceDiscountAmount > 0)
- Source: Codeunit56.txt:76
- Assignment provenance: path_specific; symbolic only, not evaluated
    - InvDiscBaseAmount := TempVATAmountLine.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 74)
    - Unresolved incoming values: InvoiceDiscountAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 56.ApplyInvDiscBasedOnPct

IF condition: SalesLine.FINDFIRST
- Source: Codeunit56.txt:100
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 56.ShouldRedistributeInvoiceDiscountAmount

IF condition: NOT SalesHeader."Recalculate Invoice Disc."
- Source: Codeunit56.txt:151
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Recalculate Invoice Disc. [Field 56, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Recalculate Invoice Disc."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::Amount) AND          (SalesHeader."Invoice Discount Value" = 0)
- Source: Codeunit56.txt:155
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Invoice Discount Calculation [Field 121, Option]
  - SalesHeader -> Table 36 (Sales Header).Invoice Discount Value [Field 122, Decimal]
- Option member: Invoice Discount Calculation::Amount - unverified; allowed values: None, %, Amoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesHeader."Recalculate Invoice Disc.") = True
    - Unresolved incoming values: SalesHeader."Invoice Discount Calculation", SalesHeader."Invoice Discount Value"
  - Incoming path 2: IF (NOT SalesHeader."Recalculate Invoice Disc.") = False
    - Unresolved incoming values: SalesHeader."Invoice Discount Calculation", SalesHeader."Invoice Discount Value"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT SalesReceivablesSetup."Calc. Inv. Discount") AND          (SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::None)
- Source: Codeunit56.txt:160
- Table field references:
  - SalesReceivablesSetup -> Table 311 (Sales & Receivables Setup).Calc. Inv. Discount [Field 24, Boolean]
  - SalesHeader -> Table 36 (Sales Header).Invoice Discount Calculation [Field 121, Option]
- Option member: Invoice Discount Calculation::None - resolved; allowed values: None, %, Amoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesHeader."Recalculate Invoice Disc.") = True -> IF ((SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::Amount) A…) = True
    - Unresolved incoming values: SalesReceivablesSetup."Calc. Inv. Discount", SalesHeader."Invoice Discount Calculation"
  - Incoming path 2: IF (NOT SalesHeader."Recalculate Invoice Disc.") = False -> IF ((SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::Amount) A…) = True
    - Unresolved incoming values: SalesReceivablesSetup."Calc. Inv. Discount", SalesHeader."Invoice Discount Calculation"
  - Incoming path 3: IF (NOT SalesHeader."Recalculate Invoice Disc.") = True -> IF ((SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::Amount) A…) = False
    - Unresolved incoming values: SalesReceivablesSetup."Calc. Inv. Discount", SalesHeader."Invoice Discount Calculation"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetSalesFilter2

IF condition: NOT HasGotSalesUserSetup
- Source: Codeunit5700.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotSalesUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: Codeunit5700.txt:58
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotSalesUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Sales Resp. Ctr. Filter" <> ''
- Source: Codeunit5700.txt:59
- Table field references:
  - UserSetup -> Table 91 (User Setup).Sales Resp. Ctr. Filter [Field 5700, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotSalesUserSetup) = True -> IF (UserSetup.GET(UserCode) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."Sales Resp. Ctr. Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 82.Code

IF condition: Selection = 0
- Source: Codeunit82.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Selection
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Selection = 0
- Source: Codeunit82.txt:62
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Selection = 0) = True
    - Unresolved incoming values: Selection
  - Incoming path 2: IF (Selection = 0) = False
    - Unresolved incoming values: Selection
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(ConfirmationMessage,FALSE,"Document Type")
- Source: Codeunit82.txt:68
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Selection = 0) = True -> IF (Selection = 0) = True
    - Unresolved incoming values: ConfirmationMessage
  - Incoming path 2: IF (Selection = 0) = False -> IF (Selection = 0) = True
    - Unresolved incoming values: ConfirmationMessage
  - Incoming path 3: IF (Selection = 0) = True -> IF (Selection = 0) = False
    - Unresolved incoming values: ConfirmationMessage
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Post & Print with Job Queue" AND NOT SendReportAsEmail
- Source: Codeunit82.txt:75
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Post & Print with Job Queue [Field 41, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Selection = 0) = True -> IF (Selection = 0) = True -> IF (NOT CONFIRM(ConfirmationMessage,FALSE,"Document Type")) = True
    - Unresolved incoming values: SalesSetup."Post & Print with Job Queue", SendReportAsEmail
  - Incoming path 2: IF (Selection = 0) = False -> IF (Selection = 0) = True -> IF (NOT CONFIRM(ConfirmationMessage,FALSE,"Document Type")) = True
    - Unresolved incoming values: SalesSetup."Post & Print with Job Queue", SendReportAsEmail
  - Incoming path 3: IF (Selection = 0) = True -> IF (Selection = 0) = False -> IF (NOT CONFIRM(ConfirmationMessage,FALSE,"Document Type")) = True
    - Unresolved incoming values: SalesSetup."Post & Print with Job Queue", SendReportAsEmail
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 172.ApplyStdCodesToSalesLines

IF condition: SalesHeader."Currency Code" = ''
- Source: Table172.txt:107
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Table172.txt:121
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdSalesLine.FIND('-')
- Source: Table172.txt:127
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = True
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (SalesHeader."Prices Including VAT") = True
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdSalesLine.Type = StdSalesLine.Type::" "
- Source: Table172.txt:132
- Table field references:
  - StdSalesLine -> Table 171 (Standard Sales Line).Type [Field 3, Option]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True
    - Unresolved incoming values: StdSalesLine.Type
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True
    - Unresolved incoming values: StdSalesLine.Type
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = False -> IF (StdSalesLine.FIND('-')) = True
    - Unresolved incoming values: StdSalesLine.Type
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT StdSalesLine.EmptyLine
- Source: Table172.txt:136
- Table field references:
  - StdSalesLine.EmptyLine: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False
    - Unresolved incoming values: StdSalesLine.EmptyLine
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False
    - Unresolved incoming values: StdSalesLine.EmptyLine
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = False -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False
    - Unresolved incoming values: StdSalesLine.EmptyLine
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdSalesLine."Variant Code" <> ''
- Source: Table172.txt:139
- Table field references:
  - StdSalesLine -> Table 171 (Standard Sales Line).Variant Code [Field 11, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True
    - Unresolved incoming values: StdSalesLine."Variant Code"
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True
    - Unresolved incoming values: StdSalesLine."Variant Code"
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = False -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True
    - Unresolved incoming values: StdSalesLine."Variant Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdSalesLine."Unit of Measure Code" <> ''
- Source: Table172.txt:142
- Table field references:
  - StdSalesLine -> Table 171 (Standard Sales Line).Unit of Measure Code [Field 8, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True -> IF (StdSalesLine."Variant Code" <> '') = True
    - Unresolved incoming values: StdSalesLine."Unit of Measure Code"
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True -> IF (StdSalesLine."Variant Code" <> '') = True
    - Unresolved incoming values: StdSalesLine."Unit of Measure Code"
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = False -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True -> IF (StdSalesLine."Variant Code" <> '') = True
    - Unresolved incoming values: StdSalesLine."Unit of Measure Code"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (StdSalesLine.Type = StdSalesLine.Type::"G/L Account") OR                  (StdSalesLine.Type = StdSalesLine.Type::"Charge (Item)")
- Source: Table172.txt:145
- Table field references:
  - StdSalesLine -> Table 171 (Standard Sales Line).Type [Field 3, Option]
- Option member: Type::G/L Account - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Option member: Type::Charge (Item) - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True -> IF (StdSalesLine."Variant Code" <> '') = True -> IF (StdSalesLine."Unit of Measure Code" <> '') = True
    - Unresolved incoming values: StdSalesLine.Type
  - Incoming path 2: IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True -> IF (StdSalesLine."Variant Code" <> '') = True -> IF (StdSalesLine."Unit of Measure Code" <> '') = True
    - Unresolved incoming values: StdSalesLine.Type
  - Incoming path 3: IF (SalesHeader."Prices Including VAT") = False -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = False -> IF (NOT StdSalesLine.EmptyLine) = True -> IF (StdSalesLine."Variant Code" <> '') = True -> IF (StdSalesLine."Unit of Measure Code" <> '') = True
    - Unresolved incoming values: StdSalesLine.Type
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdSalesLine.InsertLine
- Source: Table172.txt:159
- Table field references:
  - StdSalesLine.InsertLine: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = True
    - Unresolved incoming values: StdSalesLine.InsertLine
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (SalesHeader."Prices Including VAT") = True -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = True
    - Unresolved incoming values: StdSalesLine.InsertLine
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (SalesHeader."Prices Including VAT") = False -> IF (StdSalesLine.FIND('-')) = True -> IF (StdSalesLine.Type = StdSalesLine.Type::" ") = True
    - Unresolved incoming values: StdSalesLine.InsertLine
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 3 | 0 |
| Table 110 — Sales Shipment Header | READ | 7 | 0 |
| Table 111 — Sales Shipment Line | READ | 8 | 0 |
| Table 112 — Sales Invoice Header | READ | 14 | 0 |
| Table 113 — Sales Invoice Line | READ | 9 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 9 | 0 |
| Table 115 — Sales Cr.Memo Line | READ | 9 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 2 | 0 |
| Table 122 — Purch. Inv. Header | READ | 7 | 0 |
| Table 123 — Purch. Inv. Line | READ | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | READ | 3 | 0 |
| Table 15 — G/L Account | READ | 3 | 1 |
| Table 170 — Standard Sales Code | READ | 2 | 0 |
| Table 171 — Standard Sales Line | READ | 3 | 0 |
| Table 172 — Standard Customer Sales Code | READ | 3 | 0 |
| Table 18 — Customer | READ | 10 | 1 |
| Table 19 — Cust. Invoice Disc. | READ | 2 | 0 |
| Table 2000000120 — User | READ | 2 | 0 |
| Table 206 — Res. Journal Template | READ | 2 | 0 |
| Table 207 — Res. Journal Line | READ | 2 | 0 |
| Table 209 — Job Journal Template | READ | 2 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 21 | 0 |
| Table 210 — Job Journal Line | READ | 2 | 0 |
| Table 23 — Vendor | READ | 3 | 0 |
| Table 232 — Gen. Journal Batch | READ | 1 | 0 |
| Table 233 — Item Journal Batch | READ | 1 | 0 |
| Table 236 — Res. Journal Batch | READ | 1 | 0 |
| Table 237 — Job Journal Batch | READ | 1 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 21 | 0 |
| Table 255 — VAT Statement Template | READ | 2 | 0 |
| Table 256 — VAT Statement Line | READ | 2 | 0 |
| Table 257 — VAT Statement Name | READ | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | READ | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | READ | 3 | 0 |
| Table 27 — Item | READ | 4 | 1 |
| Table 273 — Bank Acc. Reconciliation | READ | 1 | 0 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 308 — No. Series | READ | 5 | 0 |
| Table 310 — No. Series Relationship | READ | 2 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 12 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 4 | 0 |
| Table 313 — Inventory Setup | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 27 | 1 |
| Table 325 — VAT Posting Setup | READ | 3 | 1 |
| Table 337 — Reservation Entry | READ | 31 | 0 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 349 — Dimension Value | READ | 4 | 1 |
| Table 36 — Sales Header | READ | 34 | 1 |
| Table 37 — Sales Line | READ | 119 | 1 |
| Table 38 — Purchase Header | READ | 13 | 0 |
| Table 39 — Purchase Line | READ | 38 | 0 |
| Table 4 — Currency | READ | 3 | 0 |
| Table 452 — Approval Setup | READ | 15 | 0 |
| Table 453 — Approval Code | READ | 3 | 0 |
| Table 454 — Approval Entry | READ | 65 | 0 |
| Table 455 — Approval Comment Line | READ | 30 | 0 |
| Table 456 — Posted Approval Entry | READ | 3 | 0 |
| Table 457 — Posted Approval Comment Line | READ | 3 | 0 |
| Table 464 — Approval Templates | READ | 29 | 0 |
| Table 465 — Additional Approvers | READ | 7 | 0 |
| Table 480 — Dimension Set Entry | READ | 12 | 1 |
| Table 50004 — Proforma Inv. Line | READ | 10 | 1 |
| Table 50022 — KPC Zone | READ | 4 | 1 |
| Table 5619 — FA Journal Template | READ | 2 | 0 |
| Table 5620 — FA Journal Batch | READ | 1 | 0 |
| Table 5621 — FA Journal Line | READ | 2 | 0 |
| Table 5633 — Insurance Journal Template | READ | 2 | 0 |
| Table 5634 — Insurance Journal Batch | READ | 1 | 0 |
| Table 5635 — Insurance Journal Line | READ | 2 | 0 |
| Table 5714 — Responsibility Center | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 7 | 1 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 1 |
| Table 5747 — Transfer Receipt Line | READ | 7 | 1 |
| Table 5802 — Value Entry | READ | 8 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 6 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 6 | 0 |
| Table 5814 — Inventory Period | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 2 | 0 |
| Table 5902 — Service Line | READ | 3 | 0 |
| Table 5940 — Service Item | READ | 1 | 0 |
| Table 5964 — Service Contract Line | READ | 12 | 0 |
| Table 6650 — Return Shipment Header | READ | 2 | 0 |
| Table 6651 — Return Shipment Line | READ | 2 | 0 |
| Table 6660 — Return Receipt Header | READ | 7 | 0 |
| Table 6661 — Return Receipt Line | READ | 7 | 0 |
| Table 7301 — Warehouse Employee | READ | 3 | 1 |
| Table 7309 — Warehouse Journal Template | READ | 2 | 0 |
| Table 7310 — Warehouse Journal Batch | READ | 1 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 2 | 0 |
| Table 77 — Report Selections | READ | 6 | 0 |
| Table 79 — Company Information | READ | 4 | 1 |
| Table 80 — Gen. Journal Template | READ | 2 | 0 |
| Table 81 — Gen. Journal Line | READ | 2 | 0 |
| Table 82 — Item Journal Template | READ | 2 | 0 |
| Table 83 — Item Journal Line | READ | 2 | 0 |
| Table 900 — Assembly Header | READ | 1 | 0 |
| Table 901 — Assembly Line | READ | 8 | 0 |
| Table 91 — User Setup | READ | 66 | 1 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 92 — Customer Posting Group | READ | 2 | 1 |
| Table 93 — Vendor Posting Group | READ | 1 | 0 |
| Table 98 — General Ledger Setup | READ | 4 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 2 | 0 |
| Table 18 — Customer | REF | 1 | 0 |
| Table 23 — Vendor | REF | 1 | 0 |
| Table 36 — Sales Header | REF | 14 | 0 |
| Table 37 — Sales Line | REF | 1 | 0 |
| Table 38 — Purchase Header | REF | 8 | 0 |
| Table 5071 — Campaign | REF | 2 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 2 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | RELATION | 1 | 0 |
| Table 170 — Standard Sales Code | RELATION | 1 | 0 |
| Table 18 — Customer | RELATION | 3 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 1 | 0 |
| Table 172 — Standard Customer Sales Code | SOURCE | 1 | 0 |
| Table 311 — Sales & Receivables Setup | SOURCE | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 3 | 0 |
| Table 37 — Sales Line | SOURCE | 1 | 0 |
| Table 454 — Approval Entry | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 6 | 0 |
| Table 111 — Sales Shipment Line | VAR | 6 | 0 |
| Table 112 — Sales Invoice Header | VAR | 7 | 0 |
| Table 113 — Sales Invoice Line | VAR | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 6 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 3 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 3 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 4 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 3 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 2 | 0 |
| Table 15 — G/L Account | VAR | 3 | 0 |
| Table 170 — Standard Sales Code | VAR | 2 | 0 |
| Table 171 — Standard Sales Line | VAR | 2 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 4 | 0 |
| Table 18 — Customer | VAR | 6 | 0 |
| Table 19 — Cust. Invoice Disc. | VAR | 1 | 0 |
| Table 2000000120 — User | VAR | 1 | 0 |
| Table 206 — Res. Journal Template | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 2 | 0 |
| Table 209 — Job Journal Template | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 4 | 0 |
| Table 210 — Job Journal Line | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 232 — Gen. Journal Batch | VAR | 1 | 0 |
| Table 233 — Item Journal Batch | VAR | 1 | 0 |
| Table 236 — Res. Journal Batch | VAR | 1 | 0 |
| Table 237 — Job Journal Batch | VAR | 1 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 3 | 0 |
| Table 255 — VAT Statement Template | VAR | 1 | 0 |
| Table 256 — VAT Statement Line | VAR | 2 | 0 |
| Table 257 — VAT Statement Name | VAR | 1 | 0 |
| Table 261 — Intrastat Jnl. Template | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | VAR | 2 | 0 |
| Table 27 — Item | VAR | 4 | 0 |
| Table 273 — Bank Acc. Reconciliation | VAR | 2 | 0 |
| Table 3 — Payment Terms | VAR | 3 | 0 |
| Table 308 — No. Series | VAR | 3 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 12 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 4 | 0 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 20 | 0 |
| Table 325 — VAT Posting Setup | VAR | 3 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 3 | 0 |
| Table 336 — Tracking Specification | VAR | 2 | 0 |
| Table 337 — Reservation Entry | VAR | 1 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 111 | 0 |
| Table 37 — Sales Line | VAR | 94 | 1 |
| Table 38 — Purchase Header | VAR | 69 | 0 |
| Table 39 — Purchase Line | VAR | 51 | 0 |
| Table 4 — Currency | VAR | 3 | 0 |
| Table 452 — Approval Setup | VAR | 19 | 0 |
| Table 453 — Approval Code | VAR | 3 | 0 |
| Table 454 — Approval Entry | VAR | 38 | 0 |
| Table 455 — Approval Comment Line | VAR | 8 | 0 |
| Table 456 — Posted Approval Entry | VAR | 2 | 0 |
| Table 457 — Posted Approval Comment Line | VAR | 2 | 0 |
| Table 458 — Overdue Notification Entry | VAR | 1 | 0 |
| Table 464 — Approval Templates | VAR | 15 | 0 |
| Table 465 — Additional Approvers | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 4 | 1 |
| Table 50003 — Proforma Inv. Header | VAR | 9 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 6 | 1 |
| Table 50022 — KPC Zone | VAR | 1 | 1 |
| Table 5619 — FA Journal Template | VAR | 1 | 0 |
| Table 5620 — FA Journal Batch | VAR | 1 | 0 |
| Table 5621 — FA Journal Line | VAR | 2 | 0 |
| Table 5633 — Insurance Journal Template | VAR | 1 | 0 |
| Table 5634 — Insurance Journal Batch | VAR | 1 | 0 |
| Table 5635 — Insurance Journal Line | VAR | 2 | 0 |
| Table 5714 — Responsibility Center | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 5 | 1 |
| Table 5741 — Transfer Line | VAR | 3 | 1 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 1 |
| Table 5747 — Transfer Receipt Line | VAR | 1 | 1 |
| Table 5802 — Value Entry | VAR | 2 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 2 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 2 | 0 |
| Table 5814 — Inventory Period | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 2 | 0 |
| Table 5902 — Service Line | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 5964 — Service Contract Line | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 3 | 0 |
| Table 6650 — Return Shipment Header | VAR | 3 | 0 |
| Table 6651 — Return Shipment Line | VAR | 3 | 0 |
| Table 6660 — Return Receipt Header | VAR | 6 | 0 |
| Table 6661 — Return Receipt Line | VAR | 4 | 0 |
| Table 7301 — Warehouse Employee | VAR | 1 | 1 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7310 — Warehouse Journal Batch | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 2 | 0 |
| Table 77 — Report Selections | VAR | 2 | 0 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 80 — Gen. Journal Template | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 2 | 0 |
| Table 82 — Item Journal Template | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 2 | 0 |
| Table 900 — Assembly Header | VAR | 15 | 0 |
| Table 901 — Assembly Line | VAR | 6 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 3 | 0 |
| Table 91 — User Setup | VAR | 14 | 0 |
| Table 910 — Posted Assembly Header | VAR | 5 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 92 — Customer Posting Group | VAR | 2 | 0 |
| Table 93 — Vendor Posting Group | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 5 | 0 |
| Table 1003 — Job Planning Line | WRITE | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | WRITE | 1 | 0 |
| Table 337 — Reservation Entry | WRITE | 7 | 0 |
| Table 36 — Sales Header | WRITE | 3 | 0 |
| Table 37 — Sales Line | WRITE | 18 | 0 |
| Table 38 — Purchase Header | WRITE | 3 | 0 |
| Table 39 — Purchase Line | WRITE | 13 | 0 |
| Table 453 — Approval Code | WRITE | 1 | 0 |
| Table 454 — Approval Entry | WRITE | 9 | 0 |
| Table 455 — Approval Comment Line | WRITE | 2 | 0 |
| Table 456 — Posted Approval Entry | WRITE | 2 | 0 |
| Table 457 — Posted Approval Comment Line | WRITE | 2 | 0 |
| Table 458 — Overdue Notification Entry | WRITE | 1 | 0 |
| Table 464 — Approval Templates | WRITE | 14 | 0 |
| Table 50003 — Proforma Inv. Header | WRITE | 2 | 1 |
| Table 50004 — Proforma Inv. Line | WRITE | 2 | 1 |
| Table 5740 — Transfer Header | WRITE | 3 | 1 |
| Table 5741 — Transfer Line | WRITE | 3 | 1 |
| Table 5964 — Service Contract Line | WRITE | 1 | 0 |
| Table 901 — Assembly Line | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 228.PrintSalesHeader | MODIFIED_STANDARD | Codeunit 228.PrintReport | CHANGED |
| Codeunit 414.PerformManualRelease | CHANGED | Codeunit 414.CheckSO | ADDED |
| Codeunit 414.PerformManualRelease | CHANGED | Codeunit 414.TestApprovalLimit | MODIFIED_STANDARD |
| Codeunit 414.PerformManualRelease | CHANGED | Codeunit 439.TestSalesPayment | MODIFIED_STANDARD |
| Codeunit 414.PerformManualRelease | CHANGED | Codeunit 439.TestSalesPrepayment | MODIFIED_STANDARD |
| Codeunit 414.PerformManualReopen | MODIFIED_STANDARD | Codeunit 414.Reopen | CHANGED |
| Codeunit 414.PerformManualReopen | MODIFIED_STANDARD | Codeunit 439.CheckApprSalesDocument | CHANGED |
| Codeunit 439.CancelSalesApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendMail | STANDARD_UNCHANGED |
| Codeunit 439.CancelSalesApprovalRequest | MODIFIED_STANDARD | Codeunit 440.SendSalesCancellationsMail | STANDARD_UNCHANGED |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.FindApproverSales | MODIFIED_STANDARD |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.FinishApprovalEntrySales | MODIFIED_STANDARD |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.TestSalesPayment | MODIFIED_STANDARD |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.TestSalesPrepayment | MODIFIED_STANDARD |
| Codeunit 439.SendSalesApprovalRequest | CHANGED | Codeunit 439.TestSetup | MODIFIED_STANDARD |
| Codeunit 56.ApplyDefaultInvoiceDiscount | MODIFIED_STANDARD | Codeunit 45.AutoFormatTranslate | STANDARD_UNCHANGED |
| Page 44.SetDocNoVisible | MODIFIED_STANDARD | Codeunit 1400.SalesDocumentNoIsVisible | STANDARD_UNCHANGED |
| Report 6699.ShowDocument | STANDARD_UNCHANGED | Codeunit 6620.ShowSalesDoc | MODIFIED_STANDARD |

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

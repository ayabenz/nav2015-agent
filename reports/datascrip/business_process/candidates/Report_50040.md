# NAV Business Process: Report 50040

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50040`
- Maximum call depth: `5`
- Procedures discovered: `28`
- CALL edges: `28`
- Procedures with condition analysis: `28`
- Table metadata loaded: `104`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 28 |
| Call edges | 28 |
| Tables referenced | 91 |
| Unresolved call targets | 0 |
| Table usage DELETE | 1 |
| Table usage DELETEALL | 20 |
| Table usage INSERT | 28 |
| Table usage MODIFY | 17 |
| Table usage READ | 454 |
| Table usage REF | 64 |
| Table usage RELATION | 4 |
| Table usage SOURCE | 1 |
| Table usage VALIDATE | 143 |
| Table usage VAR | 467 |
| Table usage WRITE | 66 |
| Source effect commit | 2 |
| Source effect error | 6 |
| Source effect exit | 25 |
| Source effect record_calculation | 1 |
| Source effect record_filter | 31 |
| Source effect record_lookup | 10 |
| Source effect record_validation | 31 |
| Source effect record_write | 16 |

## 3. Procedure call paths

### Report 50040.LookupDocNo

- Depth: 0
- Call path: Report 50040.LookupDocNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5746 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — CASE (DocType) = DocType::"Posted Transfer Receipts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50040.txt:166` — `FromTransferRcptsHeader2.SETRANGE("Transfer Type",FromTransferRcptsHeader2."Transfer Type"::Loan);`
- **record_filter** — CASE (DocType) = DocType::"Posted Transfer Receipts" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50040.txt:167` — `FromTransferRcptsHeader2.SETRANGE("Completely Loan",FALSE);`

---

### Report 50040.SetTransferHeader

- Depth: 0
- Call path: Report 50040.SetTransferHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50040.ValidateDocNo

- Depth: 0
- Call path: Report 50040.ValidateDocNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50040.ValidateIncludeHeader

- Depth: 0
- Call path: Report 50040.ValidateIncludeHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.CopyTransDoc

- Depth: 1
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 56

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | DELETEALL | 1 |
| Table 5741 | INSERT | 1 |
| Table 5740 | MODIFY | 1 |
| Table 27 | READ | 1 |
| Table 32 | READ | 15 |
| Table 5741 | READ | 4 |
| Table 5746 | READ | 1 |
| Table 5747 | READ | 7 |
| Table 5740 | VALIDATE | 28 |
| Table 5740 | WRITE | 1 |
| Table 5741 | WRITE | 2 |

**Source-level effects by branch**

- **error** — IF (FromDocNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5017` — `ERROR(Text000);`
- **record_lookup** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5024` — `FromTrnfRcptHeader.GET(FromDocNo);`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5027` — `FromTrnfRcptLine.SETRANGE("Document No.", FromTrnfRcptHeader."No.");`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5028` — `FromTrnfRcptLine.SETFILTER("Item No.",'<>%1','');`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5050` — `ItemLedgEntry.RESET;`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5051` — `ItemLedgEntry.SETRANGE("Item No.", FromTrnfRcptLine."Item No.");`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5052` — `ItemLedgEntry.SETRANGE(Open, TRUE);`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5053` — `ItemLedgEntry.SETRANGE("Location Code", FromTrnfRcptLine."Transfer-to Code");`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5054` — `ItemLedgEntry.SETRANGE("Document No.", FromTrnfRcptLine."Document No.");`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5055` — `ItemLedgEntry.SETRANGE(Positive, TRUE);`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5056` — `ItemLedgEntry.SETRANGE("Entry Type", ItemLedgEntry."Entry Type"::Transfer);`
- **record_filter** — IF (CreateToHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5072` — `ToTrnfLine.SETRANGE("Document No.","No.");`
- **record_filter** — IF (CreateToHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5076` — `ToTrnfLine.SETRANGE("Document No.","No.");`
- **commit** — IF (CreateToHeader) ELSE → IF (ToTrnfLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5079` — `COMMIT;`
- **exit** — IF (CreateToHeader) ELSE → IF (ToTrnfLine.FIND('-')) THEN → IF (NOT CONFIRM(Text002 + Text003, TRUE, "No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5081` — `EXIT;`
- **record_write** — IF (CreateToHeader) ELSE → IF (ToTrnfLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5082` — `ToTrnfLine.DELETEALL(TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5091` — `ToTrnfHeader.VALIDATE("Applies-to Doc. No.",FromTrnfRcptHeader."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5095` — `ToTrnfHeader.VALIDATE("Transfer-from Code", FromTrnfRcptHeader."Transfer-to Code");`
- **record_validation** — IF (ToTrnfHeader."Transfer-to Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5098` — `ToTrnfHeader.VALIDATE("Transfer-to Code", FromTrnfRcptHeader."Transfer-from Code");`
- **record_validation** — IF (ToTrnfHeader."Transfer-to Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5099` — `ToTrnfHeader.VALIDATE("To Location Ownership", FromTrnfRcptHeader."From Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5101` — `ToTrnfHeader.VALIDATE("In-Transit Code", FromTrnfRcptHeader."In-Transit Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5102` — `ToTrnfHeader.VALIDATE("Loan Type", FromTrnfRcptHeader."Loan Type");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5105` — `ToTrnfHeader.VALIDATE("Shortcut Dimension 1 Code", FromTrnfRcptHeader."Shortcut Dimension 1 Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5106` — `ToTrnfHeader.VALIDATE("Shortcut Dimension 2 Code", FromTrnfRcptHeader."Shortcut Dimension 2 Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5107` — `ToTrnfHeader.VALIDATE("Shipment Method Code", FromTrnfRcptHeader."Shipment Method Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5108` — `ToTrnfHeader.VALIDATE("External Document No.", FromTrnfRcptHeader."External Document No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5109` — `ToTrnfHeader.VALIDATE("Shipping Agent Code", FromTrnfRcptHeader."Shipping Agent Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5110` — `ToTrnfHeader.VALIDATE("Shipping Agent Service Code", FromTrnfRcptHeader."Shipping Agent Service Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5111` — `ToTrnfHeader.VALIDATE("Transfer-from Name",FromTrnfRcptHeader."Transfer-to Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5112` — `ToTrnfHeader.VALIDATE("Transfer-from Name 2",FromTrnfRcptHeader."Transfer-to Name 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5113` — `ToTrnfHeader.VALIDATE("Transfer-from Address",FromTrnfRcptHeader."Transfer-to Address");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5114` — `ToTrnfHeader.VALIDATE("Transfer-from Address 2",FromTrnfRcptHeader."Transfer-to Address 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5116` — `ToTrnfHeader.VALIDATE("Transfer-from City", FromTrnfRcptHeader."Transfer-to City");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5117` — `ToTrnfHeader.VALIDATE("Transfer-from County", FromTrnfRcptHeader."Transfer-to County");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5118` — `ToTrnfHeader.VALIDATE("Trsf.-from Country/Region Code", FromTrnfRcptHeader."Trsf.-from Country/Region Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5119` — `ToTrnfHeader.VALIDATE("Transfer-from Contact", FromTrnfRcptHeader."Transfer-to Contact");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5120` — `ToTrnfHeader.VALIDATE("Transfer-to Name",FromTrnfRcptHeader."Transfer-from Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5121` — `ToTrnfHeader.VALIDATE("Transfer-to Name 2", FromTrnfRcptHeader."Transfer-from Name 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5122` — `ToTrnfHeader.VALIDATE("Transfer-to Address", FromTrnfRcptHeader."Transfer-from Address");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5123` — `ToTrnfHeader.VALIDATE("Transfer-to Address 2", FromTrnfRcptHeader."Transfer-from Address 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5125` — `ToTrnfHeader.VALIDATE("Transfer-to City", FromTrnfRcptHeader."Transfer-from City");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5126` — `ToTrnfHeader.VALIDATE("Transfer-to County", FromTrnfRcptHeader."Transfer-from County");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5127` — `ToTrnfHeader.VALIDATE("Trsf.-to Country/Region Code", FromTrnfRcptHeader."Trsf.-to Country/Region Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5128` — `ToTrnfHeader.VALIDATE("Transfer-to Contact", FromTrnfRcptHeader."Transfer-from Contact");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5134` — `ToTrnfHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5136` — `FromTrnfRcptLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5137` — `FromTrnfRcptLine.SETRANGE("Document No.",FromTrnfRcptHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5145` — `ItemLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5146` — `ItemLedgEntry.SETRANGE("Item No.",FromTrnfRcptLine."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5147` — `ItemLedgEntry.SETRANGE("Location Code",FromTrnfRcptLine."Transfer-to Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5148` — `ItemLedgEntry.SETRANGE("Document No.",FromTrnfRcptLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5149` — `ItemLedgEntry.SETRANGE(Positive,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5150` — `ItemLedgEntry.SETRANGE("Entry Type",ItemLedgEntry."Entry Type"::Transfer);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5151` — `ItemLedgEntry.SETRANGE("Document Line No.",FromTrnfRcptLine."Line No.");`
- **record_lookup** — IF (ItemLedgEntry.FIND('-')) THEN → IF ((ToTrnfLine."Item No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5156` — `ItemRec.GET(ToTrnfLine."Item No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5218` — `ToTrnfLine.INSERT;`

---

### Codeunit 6620.SetProperties

- Depth: 1
- Call path: Report 50040 → Codeunit 6620.SetProperties
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 379.ClearLineNumbers

- Depth: 2
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 379.ClearLineNumbers
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit379.txt:37` — `LineNoBuffer.DELETEALL;`

---

### Codeunit 6620.CheckItemAvailableTransfer

- Depth: 2
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.CheckItemAvailableTransfer
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | VALIDATE | 2 |

**Source-level effects by branch**

- **exit** — IF (HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5230` — `EXIT;`
- **record_validation** — IF (ToTransferLine."Shipment Date" = 0D) THEN → IF (ToTransferHeader."Shipment Date" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5234` — `ToTransferLine.VALIDATE("Shipment Date",ToTransferHeader."Shipment Date")`
- **record_validation** — IF (ToTransferLine."Shipment Date" = 0D) THEN → IF (ToTransferHeader."Shipment Date" <> 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5236` — `ToTransferLine.VALIDATE("Shipment Date",WORKDATE);`
- **error** — IF (ItemCheckAvail.TransferLineCheck(ToTransferLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5242` — `ERROR('Copy document cancelled');`

---

### Codeunit 6620.ValidateShrtcutDimCode

- Depth: 2
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.ValidateShrtcutDimCode
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5740 | MODIFY | 2 |
| Table 5740 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (OldDimSetID <> ToTrnfHeader."Dimension Set ID") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5261` — `ToTrnfHeader.MODIFY;`
- **record_write** — IF (OldDimSetID <> ToTrnfHeader."Dimension Set ID") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5270` — `ToTrnfHeader.MODIFY;`

---

### Codeunit 311.TransferLineCheck

- Depth: 3
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.CheckItemAvailableTransfer → Codeunit 311.TransferLineCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 408.ValidateShortcutDimValues

- Depth: 3
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.ValidateShrtcutDimCode → Codeunit 408.ValidateShortcutDimValues
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_lookup** — IF (ShortcutDimCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:792` — `DimVal.GET(DimVal."Dimension Code",ShortcutDimCode);`
- **error** — IF (ShortcutDimCode <> '') THEN → IF (NOT CheckDim(DimVal."Dimension Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:794` — `ERROR(GetDimErr);`
- **error** — IF (ShortcutDimCode <> '') THEN → IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:796` — `ERROR(GetDimErr);`
- **record_write** — IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) THEN → IF (TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:801` — `TempDimSetEntry.DELETE;`

---

### Codeunit 6620.UpdAllLineDim

- Depth: 3
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.ValidateShrtcutDimCode → Codeunit 6620.UpdAllLineDim
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | MODIFY | 1 |
| Table 5741 | READ | 3 |
| Table 5741 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5282` — `TransferLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5283` — `TransferLine.SETRANGE("Document No.", ToTrnfHeader."No.");`
- **record_write** — IF (TransferLine."Dimension Set ID" <> NewDimSetID) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5291` — `TransferLine.MODIFY;`

---

### Codeunit 311.ShowAndHandleAvailabilityPage

- Depth: 4
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.CheckItemAvailableTransfer → Codeunit 311.TransferLineCheck → Codeunit 311.ShowAndHandleAvailabilityPage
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

### Codeunit 311.TransferLineShowWarning

- Depth: 4
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.CheckItemAvailableTransfer → Codeunit 311.TransferLineCheck → Codeunit 311.TransferLineShowWarning
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT ShowWarningForThisItem(TransLine."Item No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:275` — `EXIT(FALSE);`
- **record_calculation** — IF (OldTransLine.FIND) THEN → IF ((OldTransLine."Item No." = TransLine."Item No.") AND
           (OldTransLine."Variant Code" = TransLine."Variant Code") AND
           (OldTransLine."Transfer-from Code" = TransLine."Transfer-from Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:286` — `OldTransLine.CALCFIELDS("Reserved Qty. Outbnd. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:290-301` — `EXIT(
        ShowWarning(
          TransLine."Item No.",
          TransLine."Variant Code",
          TransLine."Transfer-from Code",
          TransLine."Unit of Measure Code",
          TransLine."Qty. per Unit of Measure",
          -TransLine.Quantity,                  //T00.01
          //-TransLine."Outstanding Quantity",  //T00.01
          OldItemNetChange,
          TransLine."Shipment Date",
          OldTransLine."Shipment Date",TRUE));`

---

### Codeunit 408.CheckDim

- Depth: 4
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.ValidateShrtcutDimCode → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.CheckDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Dim.GET(DimCode)) THEN → IF (Dim.Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1074` — `EXIT(FALSE);`
- **exit** — IF (Dim.GET(DimCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1079` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1081` — `EXIT(TRUE);`

---

### Codeunit 408.CheckDimValue

- Depth: 4
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.ValidateShrtcutDimCode → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.CheckDimValue
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF ((DimCode <> '') AND (DimValCode <> '')) THEN → IF (DimVal.GET(DimCode,DimValCode)) THEN → IF (DimVal.Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1094` — `EXIT(FALSE);`
- **exit** — IF ((DimCode <> '') AND (DimValCode <> '')) THEN → IF (DimVal.GET(DimCode,DimValCode)) THEN → IF (NOT (DimVal."Dimension Value Type" IN
                  [DimVal."Dimension Value Type"::Standard,
                   DimVal."Dimension Value Type"::"Begin-Total"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1103` — `EXIT(FALSE);`
- **exit** — IF ((DimCode <> '') AND (DimValCode <> '')) THEN → IF (DimVal.GET(DimCode,DimValCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1109` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1112` — `EXIT(TRUE);`

---

### Codeunit 408.GetDeltaDimSetID

- Depth: 4
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.ValidateShrtcutDimCode → Codeunit 6620.UpdAllLineDim → Codeunit 408.GetDeltaDimSetID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Source-level effects by branch**

- **exit** — IF (NewParentDimSetID = OldParentDimSetID) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:203` — `EXIT(DimSetID);`
- **record_write** — IF (TempDimSetEntryDeleted.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:208-211` — `REPEAT
          IF TempDimSetEntryNew.GET(NewParentDimSetID,TempDimSetEntryDeleted."Dimension Code") THEN BEGIN
            IF TempDimSetEntryNew."Dimension Value Code" = TempDimSetEntryDeleted."Dimension Value Code" THEN
              TempDimSetEntryNew.DELETE;`
- **record_lookup** — IF (TempDimSetEntryDeleted.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:208-211` — `REPEAT
          IF TempDimSetEntryNew.GET(NewParentDimSetID,TempDimSetEntryDeleted."Dimension Code") THEN BEGIN
            IF TempDimSetEntryNew."Dimension Value Code" = TempDimSetEntryDeleted."Dimension Value Code" THEN
              TempDimSetEntryNew.DELETE;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:212` — `TempDimSetEntryDeleted.DELETE;`
- **record_write** — IF (TempDimSetEntryDeleted.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:217-219` — `REPEAT
          IF TempDimSetEntry.GET(DimSetID,TempDimSetEntryDeleted."Dimension Code") THEN
            TempDimSetEntry.DELETE;`
- **record_lookup** — IF (TempDimSetEntryDeleted.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:217-219` — `REPEAT
          IF TempDimSetEntry.GET(DimSetID,TempDimSetEntryDeleted."Dimension Code") THEN
            TempDimSetEntry.DELETE;`
- **record_lookup** — IF (TempDimSetEntryNew.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:223-226` — `REPEAT
          IF TempDimSetEntry.GET(DimSetID,TempDimSetEntryNew."Dimension Code") THEN BEGIN
            IF TempDimSetEntry."Dimension Value Code" <> TempDimSetEntryNew."Dimension Value Code" THEN BEGIN
              TempDimSetEntry."Dimension Value Code" := TempDimSetEntryNew."Dimension Value Code";`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:228` — `TempDimSetEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:233` — `TempDimSetEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:237` — `EXIT(GetDimensionSetID(TempDimSetEntry));`

---

### Codeunit 408.GetDimensionSet

- Depth: 4
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.ValidateShrtcutDimCode → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.GetDimensionSet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:70` — `TempDimSetEntry.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:76` — `TempDimSetEntry.INSERT;`

---

### Codeunit 408.GetDimensionSetID

- Depth: 4
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.ValidateShrtcutDimCode → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.GetDimensionSetID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:63` — `EXIT(DimSetEntry.GetDimensionSetID(DimSetEntry2));`

---

### Codeunit 408.GetDimErr

- Depth: 4
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.ValidateShrtcutDimCode → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.GetDimErr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1137` — `EXIT(DimErr);`

---

### Codeunit 408.UpdateGlobalDimFromDimSetID

- Depth: 4
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.ValidateShrtcutDimCode → Codeunit 6620.UpdAllLineDim → Codeunit 408.UpdateGlobalDimFromDimSetID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 2 |

---

### Codeunit 408.ValidateDimValueCode

- Depth: 4
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.ValidateShrtcutDimCode → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.ValidateDimValueCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **error** — IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:768` — `ERROR(Text002,GLSetup.TABLECAPTION);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:769` — `DimVal.SETRANGE("Dimension Code",GLSetupShortcutDimCode[FieldNumber]);`
- **record_filter** — IF (ShortcutDimCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:771` — `DimVal.SETRANGE(Code,ShortcutDimCode);`
- **record_filter** — IF (ShortcutDimCode <> '') THEN → IF (NOT DimVal.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:773` — `DimVal.SETFILTER(Code,STRSUBSTNO('%1*',ShortcutDimCode));`
- **error** — IF (ShortcutDimCode <> '') THEN → IF (NOT DimVal.FINDFIRST) THEN → IF (DimVal.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:777-779` — `ERROR(
              STRSUBSTNO(Text003,
                ShortcutDimCode,DimVal.FIELDCAPTION(Code)));`

---

### Codeunit 311.FetchCalculation

- Depth: 5
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.CheckItemAvailableTransfer → Codeunit 311.TransferLineCheck → Codeunit 311.ShowAndHandleAvailabilityPage → Codeunit 311.FetchCalculation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.ShowWarning

- Depth: 5
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.CheckItemAvailableTransfer → Codeunit 311.TransferLineCheck → Codeunit 311.TransferLineShowWarning → Codeunit 311.ShowWarning
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NewItemNetChange >= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:180` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:184` — `EXIT(InitialQtyAvailable + ItemNetChange - OldItemNetResChange < 0);`

---

### Codeunit 311.ShowWarningForThisItem

- Depth: 5
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.CheckItemAvailableTransfer → Codeunit 311.TransferLineCheck → Codeunit 311.TransferLineShowWarning → Codeunit 311.ShowWarningForThisItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT Item.GET(ItemNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:506` — `EXIT(FALSE);`
- **exit** — CASE (Item."Stockout Warning") = Item."Stockout Warning"::No (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:509` — `EXIT(FALSE);`
- **exit** — CASE (Item."Stockout Warning") = Item."Stockout Warning"::Yes (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:511` — `EXIT(TRUE);`
- **record_lookup** — CASE (Item."Stockout Warning") = Item."Stockout Warning"::Default (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:514` — `SalesSetup.GET;`
- **exit** — CASE (Item."Stockout Warning") = Item."Stockout Warning"::Default → IF (SalesSetup."Stockout Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:516` — `EXIT(TRUE);`
- **exit** — CASE (Item."Stockout Warning") = Item."Stockout Warning"::Default (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:517` — `EXIT(FALSE);`

---

### Codeunit 408.GetGLSetup

- Depth: 5
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.ValidateShrtcutDimCode → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.ValidateDimValueCode → Codeunit 408.GetGLSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotGLSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:245` — `GLSetup.GET;`

---

### Page 342.SetValues

- Depth: 5
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.CheckItemAvailableTransfer → Codeunit 311.TransferLineCheck → Codeunit 311.ShowAndHandleAvailabilityPage → Page 342.SetValues
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 480.GetDimensionSetID

- Depth: 5
- Call path: Report 50040 → Codeunit 6620.CopyTransDoc → Codeunit 6620.ValidateShrtcutDimCode → Codeunit 408.ValidateShortcutDimValues → Codeunit 408.GetDimensionSetID → Table 480.GetDimensionSetID
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 481 | INSERT | 1 |
| Table 481 | MODIFY | 1 |
| Table 480 | READ | 6 |
| Table 481 | READ | 3 |
| Table 481 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (DimSetEntry."Dimension Set ID" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table480.txt:90` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetEntry."Dimension Set ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table480.txt:92` — `DimSetEntry.SETCURRENTKEY("Dimension Value ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table480.txt:93` — `DimSetEntry.SETFILTER("Dimension Code",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table480.txt:94` — `DimSetEntry.SETFILTER("Dimension Value Code",'<>%1','');`
- **exit** — IF (NOT DimSetEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table480.txt:97` — `EXIT(0);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table480.txt:101-102` — `REPEAT
        DimSetEntry.TESTFIELD("Dimension Value ID");`
- **record_lookup** — IF (NOT Found) THEN → IF (NOT DimSetTreeNode.INSERT(TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table480.txt:114` — `DimSetTreeNode.GET(DimSetTreeNode."Parent Dimension Set ID",DimSetTreeNode."Dimension Value ID");`
- **record_lookup** — IF (NOT DimSetTreeNode."In Use") THEN → IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table480.txt:120` — `DimSetTreeNode.GET(DimSetTreeNode."Parent Dimension Set ID",DimSetTreeNode."Dimension Value ID");`
- **record_write** — IF (NOT DimSetTreeNode."In Use") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table480.txt:123` — `DimSetTreeNode.MODIFY;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table480.txt:129` — `EXIT(DimSetTreeNode."Dimension Set ID");`

---

## 4. Condition-to-data lineage

### Report 50040.LookupDocNo

CASE condition: DocType
- Source: Report50040.txt:162
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,FromTransferRcptsHeader2) = ACTION::LookupOK
- Source: Report50040.txt:168
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::"Posted Transfer Receipts")
    - Unresolved incoming values: FromTransferRcptsHeader2, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50040.ValidateDocNo

IF condition: DocNo = ''
- Source: Report50040.txt:151
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromTransferHeader."No." = ''
- Source: Report50040.txt:154
- Table field references:
  - FromTransferHeader -> Table 5740 (Transfer Header).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DocNo = '') = False
    - Unresolved incoming values: FromTransferHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyTransDoc

IF condition: FromDocNo = ''
- Source: Codeunit6620.txt:5016
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromDocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromDocType = TransferDocType::"Posted Transfer Receipts"
- Source: Codeunit6620.txt:5022
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True
    - Unresolved incoming values: FromDocType, TransferDocType
  - Incoming path 2: IF (FromDocNo = '') = False
    - Unresolved incoming values: FromDocType, TransferDocType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Transfer Type" = "Transfer Type"::"Return Loan"
- Source: Codeunit6620.txt:5025
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True
  - Incoming path 2: IF (FromDocNo = '') = False -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromTrnfRcptLine.FIND('-')
- Source: Codeunit6620.txt:5029
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True
  - Incoming path 2: IF (FromDocNo = '') = False -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTrnfHeader."Transfer-to Code" = ''
- Source: Codeunit6620.txt:5045
- Table field references:
  - ToTrnfHeader -> Table 5740 (Transfer Header).Transfer-to Code [Field 11, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True
    - Unresolved incoming values: ToTrnfHeader."Transfer-to Code"
  - Incoming path 2: IF (FromDocNo = '') = False -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True
    - Unresolved incoming values: ToTrnfHeader."Transfer-to Code"
  - Incoming path 3: IF (FromDocNo = '') = True -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = False
    - Unresolved incoming values: ToTrnfHeader."Transfer-to Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FINDFIRST
- Source: Codeunit6620.txt:5057
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True
    - Unresolved incoming values: ItemLedgEntry.FINDFIRST
  - Incoming path 2: IF (FromDocNo = '') = False -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True
    - Unresolved incoming values: ItemLedgEntry.FINDFIRST
  - Incoming path 3: IF (FromDocNo = '') = True -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = False -> IF (ToTrnfHeader."Transfer-to Code" = '') = True
    - Unresolved incoming values: ItemLedgEntry.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateToHeader
- Source: Codeunit6620.txt:5069
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: IF (FromDocNo = '') = False -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = False -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: CreateToHeader
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTrnfLine.FIND('-')
- Source: Codeunit6620.txt:5077
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = False
  - Incoming path 2: IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = False
  - Incoming path 3: IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = False -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = False
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text002 + Text003, TRUE, "No.")
- Source: Codeunit6620.txt:5080
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = False -> IF (ToTrnfLine.FIND('-')) = True
    - Unresolved incoming values: Text002, Text003
  - Incoming path 2: IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = False -> IF (ToTrnfLine.FIND('-')) = True
    - Unresolved incoming values: Text002, Text003
  - Incoming path 3: IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = False -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = False -> IF (ToTrnfLine.FIND('-')) = True
    - Unresolved incoming values: Text002, Text003
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTrnfLine.FIND('+')
- Source: Codeunit6620.txt:5086
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = True
  - Incoming path 2: IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = True
  - Incoming path 3: IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = False -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = True
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTrnfHeader."Transfer-to Code" = ''
- Source: Codeunit6620.txt:5096
- Table field references:
  - ToTrnfHeader -> Table 5740 (Transfer Header).Transfer-to Code [Field 11, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ToTrnfHeader."Transfer-to Code"
  - Incoming path 2: CASE 
    - Unresolved incoming values: ToTrnfHeader."Transfer-to Code"
  - Incoming path 3: CASE 
    - Unresolved incoming values: ToTrnfHeader."Transfer-to Code"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromTrnfRcptLine.FIND('-')
- Source: Codeunit6620.txt:5138
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE 
  - Incoming path 2: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE 
  - Incoming path 3: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE 
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FIND('-')
- Source: Codeunit6620.txt:5152
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE 
  - Incoming path 2: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE 
  - Incoming path 3: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE 
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToTrnfLine."Item No." <> '')
- Source: Codeunit6620.txt:5154
- Table field references:
  - ToTrnfLine -> Table 5741 (Transfer Line).Item No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE  -> IF (ItemLedgEntry.FIND('-')) = True
    - ToTrnfLine."Item No." := FromTrnfRcptLine."Item No." (source line 5142)
      - Upstream FromTrnfRcptLine."Item No." has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE  -> IF (ItemLedgEntry.FIND('-')) = True
    - ToTrnfLine."Item No." := FromTrnfRcptLine."Item No." (source line 5142)
      - Upstream FromTrnfRcptLine."Item No." has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE  -> IF (ItemLedgEntry.FIND('-')) = True
    - ToTrnfLine."Item No." := FromTrnfRcptLine."Item No." (source line 5142)
      - Upstream FromTrnfRcptLine."Item No." has no tracked assignment on this path
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemRec."Item Tracking Code" = '')
- Source: Codeunit6620.txt:5157
- Table field references:
  - ItemRec -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE  -> IF (ItemLedgEntry.FIND('-')) = True -> IF ((ToTrnfLine."Item No." <> '')) = True
    - Unresolved incoming values: ItemRec."Item Tracking Code"
  - Incoming path 2: IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE  -> IF (ItemLedgEntry.FIND('-')) = True -> IF ((ToTrnfLine."Item No." <> '')) = True
    - Unresolved incoming values: ItemRec."Item Tracking Code"
  - Incoming path 3: IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE  -> IF (ItemLedgEntry.FIND('-')) = True -> IF ((ToTrnfLine."Item No." <> '')) = True
    - Unresolved incoming values: ItemRec."Item Tracking Code"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsChangeLocation
- Source: Codeunit6620.txt:5210
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry.FIND('-')) = True -> IF ((ToTrnfLine."Item No." <> '')) = True -> IF ((ItemRec."Item Tracking Code" = '')) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: IsChangeLocation
  - Incoming path 2: IF (ItemLedgEntry.FIND('-')) = True -> IF ((ToTrnfLine."Item No." <> '')) = True -> IF ((ItemRec."Item Tracking Code" = '')) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: IsChangeLocation
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: IsChangeLocation
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckItemAvailableTransfer

IF condition: HideDialog
- Source: Codeunit6620.txt:5229
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTransferLine."Shipment Date" = 0D
- Source: Codeunit6620.txt:5232
- Table field references:
  - ToTransferLine -> Table 5741 (Transfer Line).Shipment Date [Field 38, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True
    - Unresolved incoming values: ToTransferLine."Shipment Date"
  - Incoming path 2: IF (HideDialog) = False
    - Unresolved incoming values: ToTransferLine."Shipment Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTransferHeader."Shipment Date" <> 0D
- Source: Codeunit6620.txt:5233
- Table field references:
  - ToTransferHeader -> Table 5740 (Transfer Header).Shipment Date [Field 21, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (ToTransferLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToTransferHeader."Shipment Date"
  - Incoming path 2: IF (HideDialog) = False -> IF (ToTransferLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToTransferHeader."Shipment Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCheckAvail.TransferLineCheck(ToTransferLine)
- Source: Codeunit6620.txt:5241
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (ToTransferLine."Shipment Date" = 0D) = True -> IF (ToTransferHeader."Shipment Date" <> 0D) = True
    - Unresolved incoming values: ToTransferLine
  - Incoming path 2: IF (HideDialog) = False -> IF (ToTransferLine."Shipment Date" = 0D) = True -> IF (ToTransferHeader."Shipment Date" <> 0D) = True
    - Unresolved incoming values: ToTransferLine
  - Incoming path 3: IF (HideDialog) = True -> IF (ToTransferLine."Shipment Date" = 0D) = True -> IF (ToTransferHeader."Shipment Date" <> 0D) = False
    - Unresolved incoming values: ToTransferLine
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.ValidateShrtcutDimCode

IF condition: OldDimSetID <> ToTrnfHeader."Dimension Set ID"
- Source: Codeunit6620.txt:5259
- Table field references:
  - ToTrnfHeader -> Table 5740 (Transfer Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldDimSetID, ToTrnfHeader."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldDimSetID <> ToTrnfHeader."Dimension Set ID"
- Source: Codeunit6620.txt:5268
- Table field references:
  - ToTrnfHeader -> Table 5740 (Transfer Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldDimSetID <> ToTrnfHeader."Dimension Set ID") = True
    - Unresolved incoming values: OldDimSetID, ToTrnfHeader."Dimension Set ID"
  - Incoming path 2: IF (OldDimSetID <> ToTrnfHeader."Dimension Set ID") = False
    - Unresolved incoming values: OldDimSetID, ToTrnfHeader."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.TransferLineCheck

IF condition: TransferLineShowWarning(TransLine)
- Source: Codeunit311.txt:61
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.ValidateShortcutDimValues

IF condition: ShortcutDimCode <> ''
- Source: Codeunit408.txt:791
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckDim(DimVal."Dimension Code")
- Source: Codeunit408.txt:793
- Table field references:
  - DimVal -> Table 349 (Dimension Value).Dimension Code [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True
    - DimVal."Dimension Code" := GLSetupShortcutDimCode[FieldNumber] (source line 790)
      - Upstream GLSetupShortcutDimCode has no tracked assignment on this path
      - Upstream FieldNumber has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)
- Source: Codeunit408.txt:795
- Table field references:
  - DimVal -> Table 349 (Dimension Value).Dimension Code [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True
    - Unresolved incoming values: DimVal."Dimension Code", ShortcutDimCode
  - Incoming path 2: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = False
    - DimVal."Dimension Code" := GLSetupShortcutDimCode[FieldNumber] (source line 790)
      - Upstream GLSetupShortcutDimCode has no tracked assignment on this path
      - Upstream FieldNumber has no tracked assignment on this path
    - Unresolved incoming values: ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")
- Source: Codeunit408.txt:799
- Table field references:
  - TempDimSetEntry -> Table 480 (Dimension Set Entry).Dimension Set ID [Field 1, Integer]
  - DimVal -> Table 349 (Dimension Value).Dimension Code [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = True
    - Unresolved incoming values: TempDimSetEntry."Dimension Set ID", DimVal."Dimension Code"
  - Incoming path 2: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = False -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = True
    - Unresolved incoming values: TempDimSetEntry."Dimension Set ID", DimVal."Dimension Code"
  - Incoming path 3: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = False
    - Unresolved incoming values: TempDimSetEntry."Dimension Set ID", DimVal."Dimension Code"
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode
- Source: Codeunit408.txt:800
- Table field references:
  - TempDimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = True -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True
    - Unresolved incoming values: TempDimSetEntry."Dimension Value Code", ShortcutDimCode
  - Incoming path 2: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = False -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = True -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True
    - Unresolved incoming values: TempDimSetEntry."Dimension Value Code", ShortcutDimCode
  - Incoming path 3: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = False -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True
    - Unresolved incoming values: TempDimSetEntry."Dimension Value Code", ShortcutDimCode
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShortcutDimCode <> ''
- Source: Codeunit408.txt:802
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = True -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True -> IF (TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode) = True
    - Unresolved incoming values: ShortcutDimCode
  - Incoming path 2: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = False -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = True -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True -> IF (TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode) = True
    - Unresolved incoming values: ShortcutDimCode
  - Incoming path 3: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = False -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True -> IF (TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode) = True
    - Unresolved incoming values: ShortcutDimCode
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntry.INSERT
- Source: Codeunit408.txt:806
- Table field references:
  - TempDimSetEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = True -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True -> IF (TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode) = True -> IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: TempDimSetEntry.INSERT
  - Incoming path 2: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = False -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = True -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True -> IF (TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode) = True -> IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: TempDimSetEntry.INSERT
  - Incoming path 3: IF (ShortcutDimCode <> '') = True -> IF (NOT CheckDim(DimVal."Dimension Code")) = True -> IF (NOT CheckDimValue(DimVal."Dimension Code",ShortcutDimCode)) = False -> IF (TempDimSetEntry.GET(TempDimSetEntry."Dimension Set ID",DimVal."Dimension Code")) = True -> IF (TempDimSetEntry."Dimension Value Code" <> ShortcutDimCode) = True -> IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: TempDimSetEntry.INSERT
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.UpdAllLineDim

IF condition: TransferLine.FIND('-')
- Source: Codeunit6620.txt:5285
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferLine."Dimension Set ID" <> NewDimSetID
- Source: Codeunit6620.txt:5288
- Table field references:
  - TransferLine -> Table 5741 (Transfer Line).Dimension Set ID [Field 480, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferLine.FIND('-')) = True
    - Unresolved incoming values: TransferLine."Dimension Set ID", NewDimSetID
  - Incoming path 2: IF (TransferLine.FIND('-')) = False
    - Unresolved incoming values: TransferLine."Dimension Set ID", NewDimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ShowAndHandleAvailabilityPage

IF condition: NOT GUIALLOWED
- Source: Codeunit311.txt:485
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.TransferLineShowWarning

IF condition: NOT ShowWarningForThisItem(TransLine."Item No.")
- Source: Codeunit311.txt:274
- Table field references:
  - TransLine -> Table 5741 (Transfer Line).Item No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransLine."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldTransLine.FIND
- Source: Codeunit311.txt:280
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShowWarningForThisItem(TransLine."Item No.")) = True
    - Unresolved incoming values: OldTransLine.FIND
  - Incoming path 2: IF (NOT ShowWarningForThisItem(TransLine."Item No.")) = False
    - Unresolved incoming values: OldTransLine.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldTransLine."Item No." = TransLine."Item No.") AND            (OldTransLine."Variant Code" = TransLine."Variant Code") AND            (OldTransLine."Transfer-from Code" = TransLine."Transfer-from Code")
- Source: Codeunit311.txt:281
- Table field references:
  - OldTransLine -> Table 5741 (Transfer Line).Item No. [Field 3, Code20]
  - TransLine -> Table 5741 (Transfer Line).Item No. [Field 3, Code20]
  - OldTransLine -> Table 5741 (Transfer Line).Variant Code [Field 30, Code10]
  - TransLine -> Table 5741 (Transfer Line).Variant Code [Field 30, Code10]
  - OldTransLine -> Table 5741 (Transfer Line).Transfer-from Code [Field 36, Code10]
  - TransLine -> Table 5741 (Transfer Line).Transfer-from Code [Field 36, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ShowWarningForThisItem(TransLine."Item No.")) = True -> IF (OldTransLine.FIND) = True
    - Unresolved incoming values: OldTransLine."Item No.", TransLine."Item No.", OldTransLine."Variant Code", TransLine."Variant Code", OldTransLine."Transfer-from Code", TransLine."Transfer-from Code"
  - Incoming path 2: IF (NOT ShowWarningForThisItem(TransLine."Item No.")) = False -> IF (OldTransLine.FIND) = True
    - Unresolved incoming values: OldTransLine."Item No.", TransLine."Item No.", OldTransLine."Variant Code", TransLine."Variant Code", OldTransLine."Transfer-from Code", TransLine."Transfer-from Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDim

IF condition: Dim.GET(DimCode)
- Source: Codeunit408.txt:1070
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim.Blocked
- Source: Codeunit408.txt:1071
- Table field references:
  - Dim -> Table 348 (Dimension).Blocked [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Dim.GET(DimCode)) = True
    - Unresolved incoming values: Dim.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimValue

IF condition: (DimCode <> '') AND (DimValCode <> '')
- Source: Codeunit408.txt:1088
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimCode, DimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.GET(DimCode,DimValCode)
- Source: Codeunit408.txt:1089
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((DimCode <> '') AND (DimValCode <> '')) = True
    - Unresolved incoming values: DimCode, DimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.Blocked
- Source: Codeunit408.txt:1090
- Table field references:
  - DimVal -> Table 349 (Dimension Value).Blocked [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((DimCode <> '') AND (DimValCode <> '')) = True -> IF (DimVal.GET(DimCode,DimValCode)) = True
    - Unresolved incoming values: DimVal.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (DimVal."Dimension Value Type" IN                   [DimVal."Dimension Value Type"::Standard,                    DimVal."Dimension Value Type"::"Begin-Total"])
- Source: Codeunit408.txt:1096
- Table field references:
  - DimVal -> Table 349 (Dimension Value).Dimension Value Type [Field 4, Option]
- Option member: Dimension Value Type::Standard - resolved; allowed values: Standard, Heading, Total, Begin-Total, End-Total
- Option member: Dimension Value Type::Begin-Total - resolved; allowed values: Standard, Heading, Total, Begin-Total, End-Total
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((DimCode <> '') AND (DimValCode <> '')) = True -> IF (DimVal.GET(DimCode,DimValCode)) = True -> IF (DimVal.Blocked) = True
    - Unresolved incoming values: DimVal."Dimension Value Type"
  - Incoming path 2: IF ((DimCode <> '') AND (DimValCode <> '')) = True -> IF (DimVal.GET(DimCode,DimValCode)) = True -> IF (DimVal.Blocked) = False
    - Unresolved incoming values: DimVal."Dimension Value Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetDeltaDimSetID

IF condition: NewParentDimSetID = OldParentDimSetID
- Source: Codeunit408.txt:202
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewParentDimSetID, OldParentDimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntryDeleted.FINDSET
- Source: Codeunit408.txt:207
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewParentDimSetID = OldParentDimSetID) = True
    - Unresolved incoming values: TempDimSetEntryDeleted.FINDSET
  - Incoming path 2: IF (NewParentDimSetID = OldParentDimSetID) = False
    - Unresolved incoming values: TempDimSetEntryDeleted.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntryDeleted.FINDSET
- Source: Codeunit408.txt:216
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewParentDimSetID = OldParentDimSetID) = True -> IF (TempDimSetEntryDeleted.FINDSET) = True
    - Unresolved incoming values: TempDimSetEntryDeleted.FINDSET
  - Incoming path 2: IF (NewParentDimSetID = OldParentDimSetID) = False -> IF (TempDimSetEntryDeleted.FINDSET) = True
    - Unresolved incoming values: TempDimSetEntryDeleted.FINDSET
  - Incoming path 3: IF (NewParentDimSetID = OldParentDimSetID) = True -> IF (TempDimSetEntryDeleted.FINDSET) = False
    - Unresolved incoming values: TempDimSetEntryDeleted.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntryNew.FINDSET
- Source: Codeunit408.txt:222
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewParentDimSetID = OldParentDimSetID) = True -> IF (TempDimSetEntryDeleted.FINDSET) = True -> IF (TempDimSetEntryDeleted.FINDSET) = True
    - Unresolved incoming values: TempDimSetEntryNew.FINDSET
  - Incoming path 2: IF (NewParentDimSetID = OldParentDimSetID) = False -> IF (TempDimSetEntryDeleted.FINDSET) = True -> IF (TempDimSetEntryDeleted.FINDSET) = True
    - Unresolved incoming values: TempDimSetEntryNew.FINDSET
  - Incoming path 3: IF (NewParentDimSetID = OldParentDimSetID) = True -> IF (TempDimSetEntryDeleted.FINDSET) = False -> IF (TempDimSetEntryDeleted.FINDSET) = True
    - Unresolved incoming values: TempDimSetEntryNew.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetDimensionSet

IF condition: FINDSET
- Source: Codeunit408.txt:73
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.UpdateGlobalDimFromDimSetID

IF condition: GLSetupShortcutDimCode[1] <> ''
- Source: Codeunit408.txt:159
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])
- Source: Codeunit408.txt:160
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[1] <> '') = True
    - Unresolved incoming values: DimSetID, GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[2] <> ''
- Source: Codeunit408.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[1] <> '') = True -> IF (DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])) = True
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (GLSetupShortcutDimCode[1] <> '') = True -> IF (DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])) = False
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 3: IF (GLSetupShortcutDimCode[1] <> '') = False
    - Unresolved incoming values: GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[2])
- Source: Codeunit408.txt:163
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLSetupShortcutDimCode[1] <> '') = True -> IF (DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])) = True -> IF (GLSetupShortcutDimCode[2] <> '') = True
    - Unresolved incoming values: DimSetID, GLSetupShortcutDimCode
  - Incoming path 2: IF (GLSetupShortcutDimCode[1] <> '') = True -> IF (DimSetEntry.GET(DimSetID,GLSetupShortcutDimCode[1])) = False -> IF (GLSetupShortcutDimCode[2] <> '') = True
    - Unresolved incoming values: DimSetID, GLSetupShortcutDimCode
  - Incoming path 3: IF (GLSetupShortcutDimCode[1] <> '') = False -> IF (GLSetupShortcutDimCode[2] <> '') = True
    - Unresolved incoming values: DimSetID, GLSetupShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.ValidateDimValueCode

IF condition: (GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')
- Source: Codeunit408.txt:767
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupShortcutDimCode, FieldNumber, ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShortcutDimCode <> ''
- Source: Codeunit408.txt:770
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = True
    - Unresolved incoming values: ShortcutDimCode
  - Incoming path 2: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = False
    - Unresolved incoming values: ShortcutDimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimVal.FINDFIRST
- Source: Codeunit408.txt:772
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = True -> IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 2: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = False -> IF (ShortcutDimCode <> '') = True
    - Unresolved incoming values: DimVal.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.FINDFIRST
- Source: Codeunit408.txt:774
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = True -> IF (ShortcutDimCode <> '') = True -> IF (NOT DimVal.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 2: IF ((GLSetupShortcutDimCode[FieldNumber] = '') AND (ShortcutDimCode <> '')) = False -> IF (ShortcutDimCode <> '') = True -> IF (NOT DimVal.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ShowWarning

IF condition: NewItemNetChange >= 0
- Source: Codeunit311.txt:179
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewItemNetChange
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ShowWarningForThisItem

IF condition: NOT Item.GET(ItemNo)
- Source: Codeunit311.txt:505
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Item."Stockout Warning"
- Source: Codeunit311.txt:507
- Table field references:
  - Item -> Table 27 (Item).Stockout Warning [Field 120, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Stockout Warning"
- Source: Codeunit311.txt:515
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Stockout Warning [Field 5, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Item.GET(ItemNo)) = False -> CASE Item."Stockout Warning" IN (Item."Stockout Warning"::Default)
    - Unresolved incoming values: SalesSetup."Stockout Warning"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetGLSetup

IF condition: NOT HasGotGLSetup
- Source: Codeunit408.txt:244
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotGLSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 480.GetDimensionSetID

IF condition: DimSetEntry."Dimension Set ID" > 0
- Source: Table480.txt:89
- Table field references:
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Set ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDSET
- Source: Table480.txt:96
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True
    - Unresolved incoming values: DimSetEntry.FINDSET
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: Table480.txt:103
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True
    - Found := TRUE (source line 99)
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True
    - Found := TRUE (source line 99)
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False
    - Found := TRUE (source line 99)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")
- Source: Table480.txt:104
- Table field references:
  - DimSetTreeNode -> Table 481 (Dimension Set Tree Node).Dimension Set ID [Field 3, Integer]
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value ID [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True
    - DimSetTreeNode."Dimension Set ID" := 0 (source line 100)
    - Unresolved incoming values: DimSetEntry."Dimension Value ID"
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True
    - DimSetTreeNode."Dimension Set ID" := 0 (source line 100)
    - Unresolved incoming values: DimSetEntry."Dimension Value ID"
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True
    - DimSetTreeNode."Dimension Set ID" := 0 (source line 100)
    - Unresolved incoming values: DimSetEntry."Dimension Value ID"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: Table480.txt:108
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True
    - Found := FALSE (source line 105)
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True
    - Found := FALSE (source line 105)
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True
    - Found := FALSE (source line 105)
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetTreeNode.INSERT(TRUE)
- Source: Table480.txt:113
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetTreeNode."In Use"
- Source: Table480.txt:117
- Table field references:
  - DimSetTreeNode -> Table 481 (Dimension Set Tree Node).In Use [Field 4, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True
    - DimSetTreeNode."In Use" := FALSE (source line 112)
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True
    - DimSetTreeNode."In Use" := FALSE (source line 112)
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True
    - DimSetTreeNode."In Use" := FALSE (source line 112)
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: Table480.txt:118
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True -> IF (NOT DimSetTreeNode."In Use") = True
    - Found := FALSE (source line 105)
  - Incoming path 2: IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True -> IF (NOT DimSetTreeNode."In Use") = True
    - Found := FALSE (source line 105)
  - Incoming path 3: IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True -> IF (NOT DimSetTreeNode."In Use") = True
    - Found := FALSE (source line 105)
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 352 — Default Dimension | DELETE | 1 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 6 | 0 |
| Table 352 — Default Dimension | DELETEALL | 1 | 0 |
| Table 37 — Sales Line | DELETEALL | 5 | 0 |
| Table 39 — Purchase Line | DELETEALL | 5 | 0 |
| Table 480 — Dimension Set Entry | DELETEALL | 1 | 0 |
| Table 50004 — Proforma Inv. Line | DELETEALL | 1 | 1 |
| Table 5741 — Transfer Line | DELETEALL | 1 | 1 |
| Table 1022 — Job Planning Line Invoice | INSERT | 1 | 0 |
| Table 337 — Reservation Entry | INSERT | 1 | 0 |
| Table 352 — Default Dimension | INSERT | 1 | 0 |
| Table 37 — Sales Line | INSERT | 8 | 0 |
| Table 38 — Purchase Header | INSERT | 1 | 0 |
| Table 39 — Purchase Line | INSERT | 8 | 0 |
| Table 480 — Dimension Set Entry | INSERT | 3 | 0 |
| Table 481 — Dimension Set Tree Node | INSERT | 1 | 0 |
| Table 50004 — Proforma Inv. Line | INSERT | 1 | 1 |
| Table 5741 — Transfer Line | INSERT | 1 | 1 |
| Table 5964 — Service Contract Line | INSERT | 1 | 0 |
| Table 901 — Assembly Line | INSERT | 1 | 0 |
| Table 1003 — Job Planning Line | MODIFY | 1 | 0 |
| Table 352 — Default Dimension | MODIFY | 1 | 0 |
| Table 37 — Sales Line | MODIFY | 3 | 0 |
| Table 38 — Purchase Header | MODIFY | 1 | 0 |
| Table 480 — Dimension Set Entry | MODIFY | 1 | 1 |
| Table 481 — Dimension Set Tree Node | MODIFY | 1 | 0 |
| Table 50003 — Proforma Inv. Header | MODIFY | 2 | 1 |
| Table 5740 — Transfer Header | MODIFY | 4 | 1 |
| Table 5741 — Transfer Line | MODIFY | 2 | 1 |
| Table 901 — Assembly Line | MODIFY | 1 | 0 |
| Table 1003 — Job Planning Line | READ | 5 | 0 |
| Table 110 — Sales Shipment Header | READ | 2 | 0 |
| Table 111 — Sales Shipment Line | READ | 8 | 0 |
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
| Table 14 — Location | READ | 1 | 1 |
| Table 15 — G/L Account | READ | 3 | 1 |
| Table 18 — Customer | READ | 6 | 1 |
| Table 21 — Cust. Ledger Entry | READ | 16 | 0 |
| Table 23 — Vendor | READ | 3 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 16 | 0 |
| Table 27 — Item | READ | 13 | 1 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 3 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 27 | 1 |
| Table 325 — VAT Posting Setup | READ | 3 | 1 |
| Table 337 — Reservation Entry | READ | 31 | 0 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 349 — Dimension Value | READ | 4 | 1 |
| Table 351 — Dimension Value Combination | READ | 1 | 0 |
| Table 352 — Default Dimension | READ | 25 | 0 |
| Table 36 — Sales Header | READ | 4 | 1 |
| Table 37 — Sales Line | READ | 53 | 1 |
| Table 38 — Purchase Header | READ | 1 | 0 |
| Table 39 — Purchase Line | READ | 30 | 0 |
| Table 4 — Currency | READ | 1 | 0 |
| Table 480 — Dimension Set Entry | READ | 50 | 1 |
| Table 481 — Dimension Set Tree Node | READ | 3 | 0 |
| Table 50004 — Proforma Inv. Line | READ | 6 | 1 |
| Table 5741 — Transfer Line | READ | 12 | 1 |
| Table 5746 — Transfer Receipt Header | READ | 3 | 1 |
| Table 5747 — Transfer Receipt Line | READ | 7 | 1 |
| Table 5802 — Value Entry | READ | 8 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 6 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 6 | 0 |
| Table 5902 — Service Line | READ | 2 | 0 |
| Table 5940 — Service Item | READ | 1 | 0 |
| Table 5964 — Service Contract Line | READ | 12 | 0 |
| Table 6650 — Return Shipment Header | READ | 2 | 0 |
| Table 6651 — Return Shipment Line | READ | 2 | 0 |
| Table 6660 — Return Receipt Header | READ | 2 | 0 |
| Table 6661 — Return Receipt Line | READ | 7 | 0 |
| Table 79 — Company Information | READ | 3 | 0 |
| Table 900 — Assembly Header | READ | 3 | 0 |
| Table 901 — Assembly Line | READ | 10 | 0 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 92 — Customer Posting Group | READ | 2 | 1 |
| Table 93 — Vendor Posting Group | READ | 1 | 0 |
| Table 98 — General Ledger Setup | READ | 2 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 3 | 0 |
| Table 15 — G/L Account | REF | 6 | 0 |
| Table 152 — Resource Group | REF | 1 | 0 |
| Table 156 — Resource | REF | 5 | 0 |
| Table 167 — Job | REF | 6 | 0 |
| Table 18 — Customer | REF | 3 | 0 |
| Table 23 — Vendor | REF | 3 | 0 |
| Table 27 — Item | REF | 5 | 0 |
| Table 270 — Bank Account | REF | 2 | 0 |
| Table 360 — Dimension Buffer | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 1 | 0 |
| Table 413 — IC Partner | REF | 2 | 0 |
| Table 5071 — Campaign | REF | 3 | 0 |
| Table 5105 — Customer Template | REF | 2 | 0 |
| Table 5200 — Employee | REF | 1 | 0 |
| Table 5600 — Fixed Asset | REF | 3 | 0 |
| Table 5628 — Insurance | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 3 | 0 |
| Table 5723 — Product Group | REF | 1 | 1 |
| Table 5800 — Item Charge | REF | 2 | 0 |
| Table 5903 — Service Order Type | REF | 1 | 0 |
| Table 5904 — Service Item Group | REF | 1 | 0 |
| Table 5905 — Service Cost | REF | 1 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5965 — Service Contract Header | REF | 1 | 0 |
| Table 5968 — Service Contract Template | REF | 1 | 0 |
| Table 849 — Cash Flow Manual Revenue | REF | 1 | 0 |
| Table 850 — Cash Flow Manual Expense | REF | 1 | 0 |
| Table 99000754 — Work Center | REF | 1 | 0 |
| Table 348 — Dimension | RELATION | 3 | 0 |
| Table 349 — Dimension Value | RELATION | 1 | 0 |
| Table 27 — Item | SOURCE | 1 | 0 |
| Table 352 — Default Dimension | VALIDATE | 5 | 0 |
| Table 37 — Sales Line | VALIDATE | 34 | 0 |
| Table 38 — Purchase Header | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 33 | 0 |
| Table 480 — Dimension Set Entry | VALIDATE | 1 | 1 |
| Table 50004 — Proforma Inv. Line | VALIDATE | 28 | 1 |
| Table 5740 — Transfer Header | VALIDATE | 29 | 1 |
| Table 5741 — Transfer Line | VALIDATE | 2 | 1 |
| Table 901 — Assembly Line | VALIDATE | 10 | 0 |
| Table 1003 — Job Planning Line | VAR | 4 | 0 |
| Table 1022 — Job Planning Line Invoice | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 5 | 1 |
| Table 111 — Sales Shipment Line | VAR | 6 | 0 |
| Table 112 — Sales Invoice Header | VAR | 5 | 1 |
| Table 113 — Sales Invoice Line | VAR | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 5 | 1 |
| Table 115 — Sales Cr.Memo Line | VAR | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 3 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 3 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 3 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 3 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 2 | 0 |
| Table 14 — Location | VAR | 1 | 1 |
| Table 15 — G/L Account | VAR | 3 | 0 |
| Table 18 — Customer | VAR | 4 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 3 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 2 | 0 |
| Table 27 — Item | VAR | 12 | 1 |
| Table 3 — Payment Terms | VAR | 3 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 4 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 20 | 0 |
| Table 325 — VAT Posting Setup | VAR | 3 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 2 | 0 |
| Table 336 — Tracking Specification | VAR | 2 | 0 |
| Table 337 — Reservation Entry | VAR | 1 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 349 — Dimension Value | VAR | 2 | 1 |
| Table 351 — Dimension Value Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 56 | 0 |
| Table 37 — Sales Line | VAR | 74 | 0 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 43 | 0 |
| Table 39 — Purchase Line | VAR | 46 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 10 | 1 |
| Table 481 — Dimension Set Tree Node | VAR | 1 | 0 |
| Table 50003 — Proforma Inv. Header | VAR | 7 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 4 | 1 |
| Table 5740 — Transfer Header | VAR | 8 | 1 |
| Table 5741 — Transfer Line | VAR | 7 | 1 |
| Table 5746 — Transfer Receipt Header | VAR | 4 | 1 |
| Table 5747 — Transfer Receipt Line | VAR | 2 | 1 |
| Table 5802 — Value Entry | VAR | 2 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 2 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 2 | 0 |
| Table 5902 — Service Line | VAR | 3 | 0 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 5964 — Service Contract Line | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 3 | 0 |
| Table 6650 — Return Shipment Header | VAR | 3 | 0 |
| Table 6651 — Return Shipment Line | VAR | 3 | 0 |
| Table 6660 — Return Receipt Header | VAR | 5 | 1 |
| Table 6661 — Return Receipt Line | VAR | 4 | 0 |
| Table 79 — Company Information | VAR | 5 | 0 |
| Table 83 — Item Journal Line | VAR | 2 | 0 |
| Table 900 — Assembly Header | VAR | 16 | 0 |
| Table 901 — Assembly Line | VAR | 10 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 4 | 0 |
| Table 910 — Posted Assembly Header | VAR | 5 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 92 — Customer Posting Group | VAR | 2 | 0 |
| Table 93 — Vendor Posting Group | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
| Table 1003 — Job Planning Line | WRITE | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | WRITE | 1 | 0 |
| Table 337 — Reservation Entry | WRITE | 7 | 0 |
| Table 352 — Default Dimension | WRITE | 4 | 0 |
| Table 37 — Sales Line | WRITE | 16 | 0 |
| Table 38 — Purchase Header | WRITE | 2 | 0 |
| Table 39 — Purchase Line | WRITE | 13 | 0 |
| Table 480 — Dimension Set Entry | WRITE | 5 | 1 |
| Table 481 — Dimension Set Tree Node | WRITE | 2 | 0 |
| Table 50003 — Proforma Inv. Header | WRITE | 2 | 1 |
| Table 50004 — Proforma Inv. Line | WRITE | 2 | 1 |
| Table 5740 — Transfer Header | WRITE | 4 | 1 |
| Table 5741 — Transfer Line | WRITE | 4 | 1 |
| Table 5964 — Service Contract Line | WRITE | 1 | 0 |
| Table 901 — Assembly Line | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 311.ShowAndHandleAvailabilityPage | CHANGED | Codeunit 311.FetchCalculation | MODIFIED_STANDARD |
| Codeunit 311.ShowAndHandleAvailabilityPage | CHANGED | Page 342.SetValues | STANDARD_UNCHANGED |
| Codeunit 311.TransferLineCheck | MODIFIED_STANDARD | Codeunit 311.ShowAndHandleAvailabilityPage | CHANGED |
| Codeunit 311.TransferLineCheck | MODIFIED_STANDARD | Codeunit 311.TransferLineShowWarning | CHANGED |
| Codeunit 311.TransferLineShowWarning | CHANGED | Codeunit 311.ShowWarning | MODIFIED_STANDARD |
| Codeunit 311.TransferLineShowWarning | CHANGED | Codeunit 311.ShowWarningForThisItem | MODIFIED_STANDARD |
| Codeunit 408.GetDimensionSetID | MODIFIED_STANDARD | Table 480.GetDimensionSetID | STANDARD_UNCHANGED |
| Codeunit 6620.CheckItemAvailableTransfer | ADDED | Codeunit 311.TransferLineCheck | MODIFIED_STANDARD |
| Codeunit 6620.CopyTransDoc | ADDED | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |
| Codeunit 6620.UpdAllLineDim | ADDED | Codeunit 408.GetDeltaDimSetID | MODIFIED_STANDARD |
| Codeunit 6620.UpdAllLineDim | ADDED | Codeunit 408.UpdateGlobalDimFromDimSetID | MODIFIED_STANDARD |
| Codeunit 6620.ValidateShrtcutDimCode | ADDED | Codeunit 408.ValidateShortcutDimValues | MODIFIED_STANDARD |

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

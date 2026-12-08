# NAV Business Process: Report 50040

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50040`
- Maximum call depth: `2`
- Procedures discovered: `9`
- CALL edges: `6`
- Procedures with condition analysis: `9`
- Table metadata loaded: `62`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 9 |
| Call edges | 6 |
| Tables referenced | 65 |
| Unresolved call targets | 0 |
| Table usage READ | 351 |
| Table usage REF | 10 |
| Table usage VAR | 420 |
| Table usage WRITE | 56 |
| Source effect commit | 1 |
| Source effect error | 2 |
| Source effect exit | 2 |
| Source effect record_filter | 22 |
| Source effect record_lookup | 2 |
| Source effect record_validation | 30 |
| Source effect record_write | 6 |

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
| Table 27 | READ | 1 |
| Table 32 | READ | 15 |
| Table 5741 | READ | 4 |
| Table 5746 | READ | 1 |
| Table 5747 | READ | 7 |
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
| Table 5740 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (OldDimSetID <> ToTrnfHeader."Dimension Set ID") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5261` — `ToTrnfHeader.MODIFY;`
- **record_write** — IF (OldDimSetID <> ToTrnfHeader."Dimension Set ID") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:5270` — `ToTrnfHeader.MODIFY;`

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
| Table 27 — Item | READ | 5 | 1 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 27 | 1 |
| Table 325 — VAT Posting Setup | READ | 3 | 1 |
| Table 337 — Reservation Entry | READ | 31 | 0 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 36 — Sales Header | READ | 4 | 1 |
| Table 37 — Sales Line | READ | 51 | 1 |
| Table 38 — Purchase Header | READ | 1 | 0 |
| Table 39 — Purchase Line | READ | 30 | 0 |
| Table 4 — Currency | READ | 1 | 0 |
| Table 480 — Dimension Set Entry | READ | 3 | 1 |
| Table 50004 — Proforma Inv. Line | READ | 6 | 1 |
| Table 5741 — Transfer Line | READ | 10 | 1 |
| Table 5746 — Transfer Receipt Header | READ | 3 | 1 |
| Table 5747 — Transfer Receipt Line | READ | 7 | 1 |
| Table 5802 — Value Entry | READ | 8 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 6 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 6 | 0 |
| Table 5940 — Service Item | READ | 1 | 0 |
| Table 5964 — Service Contract Line | READ | 12 | 0 |
| Table 6650 — Return Shipment Header | READ | 2 | 0 |
| Table 6651 — Return Shipment Line | READ | 2 | 0 |
| Table 6660 — Return Receipt Header | READ | 2 | 0 |
| Table 6661 — Return Receipt Line | READ | 7 | 0 |
| Table 900 — Assembly Header | READ | 1 | 0 |
| Table 901 — Assembly Line | READ | 8 | 0 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 92 — Customer Posting Group | READ | 2 | 1 |
| Table 93 — Vendor Posting Group | READ | 1 | 0 |
| Table 98 — General Ledger Setup | READ | 2 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 2 | 0 |
| Table 18 — Customer | REF | 1 | 0 |
| Table 23 — Vendor | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 1 | 0 |
| Table 5071 — Campaign | REF | 2 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 2 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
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
| Table 27 — Item | VAR | 5 | 1 |
| Table 3 — Payment Terms | VAR | 3 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 3 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 20 | 0 |
| Table 325 — VAT Posting Setup | VAR | 3 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 2 | 0 |
| Table 336 — Tracking Specification | VAR | 2 | 0 |
| Table 337 — Reservation Entry | VAR | 1 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 56 | 0 |
| Table 37 — Sales Line | VAR | 71 | 0 |
| Table 38 — Purchase Header | VAR | 43 | 0 |
| Table 39 — Purchase Line | VAR | 46 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 3 | 1 |
| Table 50003 — Proforma Inv. Header | VAR | 7 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 4 | 1 |
| Table 5740 — Transfer Header | VAR | 8 | 1 |
| Table 5741 — Transfer Line | VAR | 4 | 1 |
| Table 5746 — Transfer Receipt Header | VAR | 4 | 1 |
| Table 5747 — Transfer Receipt Line | VAR | 2 | 1 |
| Table 5802 — Value Entry | VAR | 2 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 2 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 2 | 0 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 5964 — Service Contract Line | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 3 | 0 |
| Table 6650 — Return Shipment Header | VAR | 3 | 0 |
| Table 6651 — Return Shipment Line | VAR | 3 | 0 |
| Table 6660 — Return Receipt Header | VAR | 5 | 1 |
| Table 6661 — Return Receipt Line | VAR | 4 | 0 |
| Table 900 — Assembly Header | VAR | 13 | 0 |
| Table 901 — Assembly Line | VAR | 6 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 3 | 0 |
| Table 910 — Posted Assembly Header | VAR | 5 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 92 — Customer Posting Group | VAR | 2 | 0 |
| Table 93 — Vendor Posting Group | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
| Table 1003 — Job Planning Line | WRITE | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | WRITE | 1 | 0 |
| Table 337 — Reservation Entry | WRITE | 7 | 0 |
| Table 37 — Sales Line | WRITE | 16 | 0 |
| Table 38 — Purchase Header | WRITE | 2 | 0 |
| Table 39 — Purchase Line | WRITE | 13 | 0 |
| Table 480 — Dimension Set Entry | WRITE | 1 | 1 |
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
| Codeunit 6620.CopyTransDoc | ADDED | Codeunit 379.ClearLineNumbers | STANDARD_UNCHANGED |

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

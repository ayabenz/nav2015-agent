# NAV Business Process: Codeunit 2

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 2`
- Maximum call depth: `5`
- Procedures discovered: `34`
- CALL edges: `35`
- Procedures with condition analysis: `34`
- Table metadata loaded: `63`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 34 |
| Call edges | 35 |
| Tables referenced | 63 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 4 |
| Table usage INSERT | 28 |
| Table usage MODIFY | 11 |
| Table usage READ | 250 |
| Table usage REF | 20 |
| Table usage SOURCE | 1 |
| Table usage VALIDATE | 2 |
| Table usage VAR | 195 |
| Table usage WRITE | 43 |
| Source effect exit | 7 |
| Source effect message | 2 |
| Source effect record_filter | 3 |
| Source effect record_write | 24 |

## 3. Procedure call paths

### Codeunit 2.InitApprovalSetup

- Depth: 0
- Call path: Codeunit 2.InitApprovalSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 453 | READ | 1 |
| Table 464 | READ | 1 |

---

### Codeunit 2.InitBankClearingStandard

- Depth: 0
- Call path: Codeunit 2.InitBankClearingStandard
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1280 | READ | 1 |

---

### Codeunit 2.InitBankDataConversionPmtType

- Depth: 0
- Call path: Codeunit 2.InitBankDataConversionPmtType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1281 | READ | 1 |

---

### Codeunit 2.InitBankDataConvServiceSetup

- Depth: 0
- Call path: Codeunit 2.InitBankDataConvServiceSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1260 | INSERT | 1 |
| Table 1260 | READ | 1 |
| Table 1260 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (NOT BankDataConvServiceSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit2.txt:597` — `BankDataConvServiceSetup.INSERT;`

---

### Codeunit 2.InitBankExportImportSetup

- Depth: 0
- Call path: Codeunit 2.InitBankExportImportSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1200 | READ | 1 |

---

### Codeunit 2.InitJobWIPMethods

- Depth: 0
- Call path: Codeunit 2.InitJobWIPMethods
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1006 | READ | 1 |

---

### Codeunit 2.InitReportSelection

- Depth: 0
- Call path: Codeunit 2.InitReportSelection
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 2.InitSetupTables

- Depth: 0
- Call path: Codeunit 2.InitSetupTables
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 2.InitSourceCodeSetup

- Depth: 0
- Call path: Codeunit 2.InitSourceCodeSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 230 | READ | 1 |
| Table 242 | READ | 1 |

---

### Codeunit 2.InitStandardTexts

- Depth: 0
- Call path: Codeunit 2.InitStandardTexts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7 | READ | 1 |

---

### Codeunit 2.InitVATRegNrValidationSetup

- Depth: 0
- Call path: Codeunit 2.InitVATRegNrValidationSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | MODIFY | 1 |
| Table 98 | READ | 1 |
| Table 98 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (GeneralLedgerSetup.GET) THEN → IF (GeneralLedgerSetup."VAT Reg. No. Validation URL" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit2.txt:627` — `GeneralLedgerSetup.MODIFY;`

---

### Codeunit 2.InsertBankClearingStandard

- Depth: 0
- Call path: Codeunit 2.InsertBankClearingStandard
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 2.InsertBankDataConversionPmtType

- Depth: 0
- Call path: Codeunit 2.InsertBankDataConversionPmtType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 2.InsertBankExportImportSetup

- Depth: 0
- Call path: Codeunit 2.InsertBankExportImportSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 2.InsertClientAddIn

- Depth: 0
- Call path: Codeunit 2.InsertClientAddIn
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 2000000069 | INSERT | 1 |
| Table 2000000069 | READ | 1 |
| Table 2000000069 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (NOT ClientAddIn.GET(ControlAddInName,PublicKeyToken)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit2.txt:718` — `ClientAddIn.INSERT;`

---

### Codeunit 2.InsertClientAddIns

- Depth: 0
- Call path: Codeunit 2.InsertClientAddIns
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 2.InsertJobWIPMethod

- Depth: 0
- Call path: Codeunit 2.InsertJobWIPMethod
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1006 | INSERT | 1 |
| Table 1006 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit2.txt:736` — `JobWIPMethod.INSERT;`

---

### Codeunit 2.InsertRepSelection

- Depth: 0
- Call path: Codeunit 2.InsertRepSelection
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 77 | INSERT | 1 |
| Table 77 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit2.txt:660` — `ReportSelections.INSERT;`

---

### Codeunit 2.InsertSourceCode

- Depth: 0
- Call path: Codeunit 2.InsertSourceCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 230 | INSERT | 1 |
| Table 230 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit2.txt:639` — `SourceCode.INSERT;`

---

### Codeunit 2.InsertStandardText

- Depth: 0
- Call path: Codeunit 2.InsertStandardText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7 | INSERT | 1 |
| Table 7 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit2.txt:649` — `StandardText.INSERT;`

---

### Codeunit 2.PageName

- Depth: 0
- Call path: Codeunit 2.PageName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit2.txt:667` — `EXIT(COPYSTR(ObjectTranslation.TranslateObject(ObjectTranslation."Object Type"::Page,PageID),1,30));`

---

### Codeunit 2.ReportName

- Depth: 0
- Call path: Codeunit 2.ReportName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit2.txt:674` — `EXIT(COPYSTR(ObjectTranslation.TranslateObject(ObjectTranslation."Object Type"::Report,ReportID),1,30));`

---

### Codeunit 1265.SetURLsToDefault

- Depth: 1
- Call path: Codeunit 2.InitBankDataConvServiceSetup → Codeunit 1265.SetURLsToDefault
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1260 | MODIFY | 1 |
| Table 1260 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1265.txt:32` — `BankDataConvServiceSetup.MODIFY;`

---

### Codeunit 248.GetVATRegNrValidationWebServiceURL

- Depth: 1
- Call path: Codeunit 2.InitVATRegNrValidationSetup → Codeunit 248.GetVATRegNrValidationWebServiceURL
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit248.txt:108` — `EXIT(VatRegNrValidationWebServiceURLTxt);`

---

### Codeunit 403.InsertStyleSheets

- Depth: 1
- Call path: Codeunit 2 → Codeunit 403.InsertStyleSheets
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 439.SetupDefualtApprovals

- Depth: 1
- Call path: Codeunit 2.InitApprovalSetup → Codeunit 439.SetupDefualtApprovals
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 453 | READ | 3 |
| Table 464 | READ | 1 |
| Table 36 | REF | 1 |
| Table 38 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — IF (NOT ApprovalCode.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1329` — `Object.SETRANGE(Type,Object.Type::Table);`
- **record_filter** — IF (NOT ApprovalCode.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1330` — `Object.SETRANGE(ID,DATABASE::"Sales Header");`
- **record_filter** — IF (NOT ApprovalCode.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1341` — `Object.SETRANGE(ID,DATABASE::"Purchase Header");`

---

### Codeunit 5403.InitMfgSetup

- Depth: 1
- Call path: Codeunit 2 → Codeunit 5403.InitMfgSetup
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 1252.InsertDefaultMatchingRules

- Depth: 1
- Call path: Codeunit 2 → Table 1252.InsertDefaultMatchingRules
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1252 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT BankPmtApplRule.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table1252.txt:177` — `EXIT;`

---

### Table 377.TranslateObject

- Depth: 1
- Call path: Codeunit 2.PageName → Table 377.TranslateObject
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (Object.GET(ObjectType,ObjectID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table377.txt:56` — `EXIT(Object."Object Caption");`

---

### Codeunit 403.InsertPageStyleSheet

- Depth: 2
- Call path: Codeunit 2 → Codeunit 403.InsertStyleSheets → Codeunit 403.InsertPageStyleSheet
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 2000000066 | INSERT | 1 |
| Table 2000000066 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit403.txt:75` — `EXIT;`
- **message** — IF (EXISTS(FileName)) THEN → IF (NOT StyleSheet.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit403.txt:92` — `MESSAGE(InsertStyleSheetFailedMsg,FileName,GETLASTERRORTEXT);`

---

### Codeunit 403.InsertSendToProgram

- Depth: 2
- Call path: Codeunit 2 → Codeunit 403.InsertStyleSheets → Codeunit 403.InsertSendToProgram
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 2000000065 | INSERT | 1 |
| Table 2000000065 | READ | 1 |
| Table 2000000065 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (SendToProgram.GET(ProgID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit403.txt:53` — `EXIT;`
- **message** — IF (NOT SendToProgram.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit403.txt:61` — `MESSAGE(InsertProgramFailedMsg,ExeName,GETLASTERRORTEXT);`

---

### Codeunit 439.InsertDefaultApprovalCode

- Depth: 2
- Call path: Codeunit 2.InitApprovalSetup → Codeunit 439.SetupDefualtApprovals → Codeunit 439.InsertDefaultApprovalCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 453 | INSERT | 1 |
| Table 453 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1364` — `ApprovalCodeRec.INSERT;`

---

### Codeunit 439.InsertDefaultApprovalTemplate

- Depth: 2
- Call path: Codeunit 2.InitApprovalSetup → Codeunit 439.SetupDefualtApprovals → Codeunit 439.InsertDefaultApprovalTemplate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 464 | INSERT | 14 |
| Table 464 | WRITE | 14 |

**Source-level effects by branch**

- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text100 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1378` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text102 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1388` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text104 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1398` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text106 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1408` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text108 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1418` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text110 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1428` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text112 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1438` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text114 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1448` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text116 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1458` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text118 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1468` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text120 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1478` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text122 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1488` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text124 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1498` — `ApprovalTemplate.INSERT;`
- **record_write** — CASE (TRUE) = ApprovalCode.Code = Text126 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit439.txt:1508` — `ApprovalTemplate.INSERT;`

---

### Table 1252.InsertBankPaymentApplicationRule

- Depth: 2
- Call path: Codeunit 2 → Table 1252.InsertDefaultMatchingRules → Table 1252.InsertBankPaymentApplicationRule
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1252 | INSERT | 1 |
| Table 1252 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table1252.txt:340` — `BankPmtApplRule.INSERT(TRUE);`

---

## 4. Condition-to-data lineage

### Codeunit 2.InitApprovalSetup

IF condition: NOT (ApprovalCode.FINDFIRST AND ApprovalTemplates.FINDFIRST)
- Source: Codeunit2.txt:456
- Table field references:
  - ApprovalCode.FINDFIRST AND ApprovalTemplates: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalCode.FINDFIRST AND ApprovalTemplates
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 2.InitBankClearingStandard

IF condition: NOT BankClearingStandard.FINDFIRST
- Source: Codeunit2.txt:568
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BankClearingStandard.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 2.InitBankDataConversionPmtType

IF condition: NOT BankDataConversionPmtType.FINDFIRST
- Source: Codeunit2.txt:606
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BankDataConversionPmtType.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 2.InitBankDataConvServiceSetup

IF condition: NOT BankDataConvServiceSetup.GET
- Source: Codeunit2.txt:595
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BankDataConvServiceSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 2.InitBankExportImportSetup

IF condition: NOT BankExportImportSetup.FINDFIRST
- Source: Codeunit2.txt:556
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BankExportImportSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 2.InitJobWIPMethods

IF condition: NOT JobWIPMethod.FINDFIRST
- Source: Codeunit2.txt:538
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: JobWIPMethod.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 2.InitSourceCodeSetup

IF condition: NOT (SourceCodeSetup.FINDFIRST OR SourceCode.FINDFIRST)
- Source: Codeunit2.txt:374
- Table field references:
  - SourceCodeSetup.FINDFIRST OR SourceCode: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceCodeSetup.FINDFIRST OR SourceCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 2.InitStandardTexts

IF condition: NOT StandardText.FINDFIRST
- Source: Codeunit2.txt:464
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StandardText.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 2.InitVATRegNrValidationSetup

IF condition: GeneralLedgerSetup.GET
- Source: Codeunit2.txt:624
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GeneralLedgerSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GeneralLedgerSetup."VAT Reg. No. Validation URL" = ''
- Source: Codeunit2.txt:625
- Table field references:
  - GeneralLedgerSetup -> Table 98 (General Ledger Setup).VAT Reg. No. Validation URL [Field 161, Text250]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GeneralLedgerSetup.GET) = True
    - Unresolved incoming values: GeneralLedgerSetup."VAT Reg. No. Validation URL"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 2.InsertClientAddIn

IF condition: NOT ClientAddIn.GET(ControlAddInName,PublicKeyToken)
- Source: Codeunit2.txt:710
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ControlAddInName, PublicKeyToken
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EXISTS(ResourceFilePath)
- Source: Codeunit2.txt:716
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ClientAddIn.GET(ControlAddInName,PublicKeyToken)) = True
    - Unresolved incoming values: ResourceFilePath
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.SetupDefualtApprovals

IF condition: NOT ApprovalCode.FIND('-')
- Source: Codeunit439.txt:1328
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Object.FINDFIRST
- Source: Codeunit439.txt:1331
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalCode.FIND('-')) = True
    - Unresolved incoming values: Object.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Object.FINDFIRST
- Source: Codeunit439.txt:1342
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalCode.FIND('-')) = True -> IF (Object.FINDFIRST) = True
    - Unresolved incoming values: Object.FINDFIRST
  - Incoming path 2: IF (NOT ApprovalCode.FIND('-')) = True -> IF (Object.FINDFIRST) = False
    - Unresolved incoming values: Object.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApprovalTemplate.FINDFIRST AND ApprovalCode.FIND('-')
- Source: Codeunit439.txt:1351
- Table field references:
  - ApprovalTemplate.FINDFIRST AND ApprovalCode: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ApprovalCode.FIND('-')) = True -> IF (Object.FINDFIRST) = True -> IF (Object.FINDFIRST) = True
    - Unresolved incoming values: ApprovalTemplate.FINDFIRST AND ApprovalCode
  - Incoming path 2: IF (NOT ApprovalCode.FIND('-')) = True -> IF (Object.FINDFIRST) = False -> IF (Object.FINDFIRST) = True
    - Unresolved incoming values: ApprovalTemplate.FINDFIRST AND ApprovalCode
  - Incoming path 3: IF (NOT ApprovalCode.FIND('-')) = True -> IF (Object.FINDFIRST) = True -> IF (Object.FINDFIRST) = False
    - Unresolved incoming values: ApprovalTemplate.FINDFIRST AND ApprovalCode
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 1252.InsertDefaultMatchingRules

IF condition: NOT BankPmtApplRule.ISEMPTY
- Source: Table1252.txt:176
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BankPmtApplRule.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 377.TranslateObject

IF condition: Object.GET(ObjectType,ObjectID)
- Source: Table377.txt:55
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ObjectType, ObjectID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 403.InsertPageStyleSheet

IF condition: FINDFIRST
- Source: Codeunit403.txt:74
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StyleSheetDirectory = ''
- Source: Codeunit403.txt:78
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDFIRST) = True
    - Unresolved incoming values: StyleSheetDirectory
  - Incoming path 2: IF (FINDFIRST) = False
    - Unresolved incoming values: StyleSheetDirectory
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EXISTS(FileName)
- Source: Codeunit403.txt:82
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDFIRST) = True -> IF (StyleSheetDirectory = '') = True
    - FileName := COPYSTR(StyleSheetDirectory + FileName2,1,MAXSTRLEN(FileName)) (source line 80)
      - Upstream StyleSheetDirectory has no tracked assignment on this path
      - Upstream FileName2 has no tracked assignment on this path
  - Incoming path 2: IF (FINDFIRST) = False -> IF (StyleSheetDirectory = '') = True
    - FileName := COPYSTR(StyleSheetDirectory + FileName2,1,MAXSTRLEN(FileName)) (source line 80)
      - Upstream StyleSheetDirectory has no tracked assignment on this path
      - Upstream FileName2 has no tracked assignment on this path
  - Incoming path 3: IF (FINDFIRST) = True -> IF (StyleSheetDirectory = '') = False
    - FileName := COPYSTR(StyleSheetDirectory + FileName2,1,MAXSTRLEN(FileName)) (source line 80)
      - Upstream StyleSheetDirectory has no tracked assignment on this path
      - Upstream FileName2 has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT StyleSheet.INSERT
- Source: Codeunit403.txt:91
- Table field references:
  - StyleSheet.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDFIRST) = True -> IF (StyleSheetDirectory = '') = True -> IF (EXISTS(FileName)) = True
    - Unresolved incoming values: StyleSheet.INSERT
  - Incoming path 2: IF (FINDFIRST) = False -> IF (StyleSheetDirectory = '') = True -> IF (EXISTS(FileName)) = True
    - Unresolved incoming values: StyleSheet.INSERT
  - Incoming path 3: IF (FINDFIRST) = True -> IF (StyleSheetDirectory = '') = False -> IF (EXISTS(FileName)) = True
    - Unresolved incoming values: StyleSheet.INSERT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 403.InsertSendToProgram

IF condition: SendToProgram.GET(ProgID)
- Source: Codeunit403.txt:52
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProgID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SendToProgram.INSERT
- Source: Codeunit403.txt:60
- Table field references:
  - SendToProgram.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SendToProgram.GET(ProgID)) = True
    - Unresolved incoming values: SendToProgram.INSERT
  - Incoming path 2: IF (SendToProgram.GET(ProgID)) = False
    - Unresolved incoming values: SendToProgram.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 439.InsertDefaultApprovalTemplate

CASE condition: TRUE
- Source: Codeunit439.txt:1369
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 454 — Approval Entry | DELETEALL | 1 | 0 |
| Table 455 — Approval Comment Line | DELETEALL | 1 | 0 |
| Table 456 — Posted Approval Entry | DELETEALL | 1 | 0 |
| Table 457 — Posted Approval Comment Line | DELETEALL | 1 | 0 |
| Table 1006 — Job WIP Method | INSERT | 1 | 0 |
| Table 1252 — Bank Pmt. Appl. Rule | INSERT | 1 | 0 |
| Table 1260 — Bank Data Conv. Service Setup | INSERT | 1 | 0 |
| Table 2000000065 — Send-To Program | INSERT | 1 | 0 |
| Table 2000000066 — Style Sheet | INSERT | 1 | 0 |
| Table 2000000069 — Client Add-in | INSERT | 1 | 0 |
| Table 230 — Source Code | INSERT | 1 | 0 |
| Table 453 — Approval Code | INSERT | 1 | 0 |
| Table 454 — Approval Entry | INSERT | 1 | 0 |
| Table 455 — Approval Comment Line | INSERT | 1 | 0 |
| Table 456 — Posted Approval Entry | INSERT | 1 | 0 |
| Table 457 — Posted Approval Comment Line | INSERT | 1 | 0 |
| Table 464 — Approval Templates | INSERT | 14 | 0 |
| Table 7 — Standard Text | INSERT | 1 | 0 |
| Table 77 — Report Selections | INSERT | 1 | 0 |
| Table 1260 — Bank Data Conv. Service Setup | MODIFY | 1 | 0 |
| Table 36 — Sales Header | MODIFY | 1 | 0 |
| Table 38 — Purchase Header | MODIFY | 1 | 0 |
| Table 454 — Approval Entry | MODIFY | 7 | 0 |
| Table 98 — General Ledger Setup | MODIFY | 1 | 0 |
| Table 1006 — Job WIP Method | READ | 1 | 0 |
| Table 112 — Sales Invoice Header | READ | 5 | 0 |
| Table 1200 — Bank Export/Import Setup | READ | 1 | 0 |
| Table 122 — Purch. Inv. Header | READ | 5 | 0 |
| Table 1252 — Bank Pmt. Appl. Rule | READ | 3 | 0 |
| Table 1260 — Bank Data Conv. Service Setup | READ | 4 | 0 |
| Table 1280 — Bank Clearing Standard | READ | 1 | 0 |
| Table 1281 — Bank Data Conversion Pmt. Type | READ | 1 | 0 |
| Table 18 — Customer | READ | 4 | 0 |
| Table 2000000065 — Send-To Program | READ | 1 | 0 |
| Table 2000000066 — Style Sheet | READ | 1 | 0 |
| Table 2000000069 — Client Add-in | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 5 | 0 |
| Table 230 — Source Code | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 5 | 0 |
| Table 27 — Item | READ | 2 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 1 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 36 — Sales Header | READ | 10 | 0 |
| Table 37 — Sales Line | READ | 10 | 0 |
| Table 38 — Purchase Header | READ | 9 | 0 |
| Table 39 — Purchase Line | READ | 5 | 0 |
| Table 452 — Approval Setup | READ | 8 | 0 |
| Table 453 — Approval Code | READ | 4 | 0 |
| Table 454 — Approval Entry | READ | 36 | 0 |
| Table 455 — Approval Comment Line | READ | 15 | 0 |
| Table 456 — Posted Approval Entry | READ | 3 | 0 |
| Table 457 — Posted Approval Comment Line | READ | 3 | 0 |
| Table 464 — Approval Templates | READ | 30 | 0 |
| Table 465 — Additional Approvers | READ | 7 | 0 |
| Table 5405 — Production Order | READ | 2 | 0 |
| Table 5406 — Prod. Order Line | READ | 8 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 91 — User Setup | READ | 50 | 0 |
| Table 98 — General Ledger Setup | READ | 2 | 0 |
| Table 99000754 — Work Center | READ | 1 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 1 | 0 |
| Table 36 — Sales Header | REF | 12 | 0 |
| Table 38 — Purchase Header | REF | 8 | 0 |
| Table 249 — VAT Registration Log | SOURCE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 2 | 0 |
| Table 1006 — Job WIP Method | VAR | 2 | 0 |
| Table 1108 — Cost Accounting Setup | VAR | 1 | 0 |
| Table 112 — Sales Invoice Header | VAR | 1 | 0 |
| Table 1200 — Bank Export/Import Setup | VAR | 2 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 1 | 0 |
| Table 1252 — Bank Pmt. Appl. Rule | VAR | 6 | 0 |
| Table 1260 — Bank Data Conv. Service Setup | VAR | 4 | 0 |
| Table 1280 — Bank Clearing Standard | VAR | 2 | 0 |
| Table 1281 — Bank Data Conversion Pmt. Type | VAR | 2 | 0 |
| Table 18 — Customer | VAR | 2 | 0 |
| Table 2000000065 — Send-To Program | VAR | 1 | 0 |
| Table 2000000066 — Style Sheet | VAR | 2 | 0 |
| Table 2000000069 — Client Add-in | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 1 | 0 |
| Table 230 — Source Code | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 3 | 0 |
| Table 249 — VAT Registration Log | VAR | 1 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 1 | 0 |
| Table 27 — Item | VAR | 2 | 0 |
| Table 274 — Bank Acc. Reconciliation Line | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 2 | 0 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 314 — Resources Setup | VAR | 1 | 0 |
| Table 315 — Jobs Setup | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 18 | 0 |
| Table 37 — Sales Line | VAR | 5 | 0 |
| Table 377 — Object Translation | VAR | 2 | 0 |
| Table 38 — Purchase Header | VAR | 18 | 0 |
| Table 39 — Purchase Line | VAR | 6 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 452 — Approval Setup | VAR | 16 | 0 |
| Table 453 — Approval Code | VAR | 4 | 0 |
| Table 454 — Approval Entry | VAR | 14 | 0 |
| Table 455 — Approval Comment Line | VAR | 4 | 0 |
| Table 456 — Posted Approval Entry | VAR | 2 | 0 |
| Table 457 — Posted Approval Comment Line | VAR | 2 | 0 |
| Table 464 — Approval Templates | VAR | 16 | 0 |
| Table 465 — Additional Approvers | VAR | 1 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5122 — Interaction Template Setup | VAR | 1 | 0 |
| Table 5218 — Human Resources Setup | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 2 | 0 |
| Table 5406 — Prod. Order Line | VAR | 2 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5719 — Nonstock Item Setup | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 0 |
| Table 7 — Standard Text | VAR | 2 | 0 |
| Table 743 — VAT Report Setup | VAR | 1 | 0 |
| Table 77 — Report Selections | VAR | 2 | 0 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 843 — Cash Flow Setup | VAR | 1 | 0 |
| Table 8627 — Config. Setup | VAR | 1 | 0 |
| Table 870 — Social Listening Setup | VAR | 1 | 0 |
| Table 905 — Assembly Setup | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 6 | 0 |
| Table 98 — General Ledger Setup | VAR | 4 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 2 | 0 |
| Table 99008535 — TempBlob | VAR | 5 | 0 |
| Table 1006 — Job WIP Method | WRITE | 1 | 0 |
| Table 1252 — Bank Pmt. Appl. Rule | WRITE | 1 | 0 |
| Table 1260 — Bank Data Conv. Service Setup | WRITE | 2 | 0 |
| Table 2000000065 — Send-To Program | WRITE | 1 | 0 |
| Table 2000000066 — Style Sheet | WRITE | 1 | 0 |
| Table 2000000069 — Client Add-in | WRITE | 1 | 0 |
| Table 230 — Source Code | WRITE | 1 | 0 |
| Table 36 — Sales Header | WRITE | 1 | 0 |
| Table 38 — Purchase Header | WRITE | 1 | 0 |
| Table 453 — Approval Code | WRITE | 1 | 0 |
| Table 454 — Approval Entry | WRITE | 9 | 0 |
| Table 455 — Approval Comment Line | WRITE | 2 | 0 |
| Table 456 — Posted Approval Entry | WRITE | 2 | 0 |
| Table 457 — Posted Approval Comment Line | WRITE | 2 | 0 |
| Table 464 — Approval Templates | WRITE | 14 | 0 |
| Table 7 — Standard Text | WRITE | 1 | 0 |
| Table 77 — Report Selections | WRITE | 1 | 0 |
| Table 98 — General Ledger Setup | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 2.InitBankDataConvServiceSetup | MODIFIED_STANDARD | Codeunit 1265.SetURLsToDefault | STANDARD_UNCHANGED |
| Codeunit 2.InitReportSelection | CHANGED | Codeunit 2.InsertRepSelection | MODIFIED_STANDARD |
| Codeunit 2.InitVATRegNrValidationSetup | MODIFIED_STANDARD | Codeunit 248.GetVATRegNrValidationWebServiceURL | STANDARD_UNCHANGED |
| Codeunit 2.PageName | MODIFIED_STANDARD | Table 377.TranslateObject | STANDARD_UNCHANGED |
| Codeunit 2.ReportName | MODIFIED_STANDARD | Table 377.TranslateObject | STANDARD_UNCHANGED |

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

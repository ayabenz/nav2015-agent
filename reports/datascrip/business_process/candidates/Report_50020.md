# NAV Object Structure Inventory: Report 50020

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50020.txt
- Evidence class: structural_source_evidence
- Object name: Purchase Status

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 10 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 6 |
| Variable Count | 22 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table2000000026', 'line': 204}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 205}
- OnPreDataItem: {'value': 'BEGIN', 'line': 157}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 165}
- ReqFilterFields: {'value': 'No.,Shortcut Dimension 1 Code,Order Date,Status }', 'line': 88}
- SourceExpr: {'value': 'CurrencyTotalBuffer4."Total Amount (LCY)" }', 'line': 218}
- WHERE(Number: {'value': 'CONST(1)) }', 'line': 206}
- IF Number: {'value': '1 THEN', 'line': 167}
- OnPostDataItem: {'value': 'BEGIN', 'line': 179}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 12, "name": "OnPreReport", "raw": "OnPreReport=BEGIN", "section": "PROPERTIES"}
- {"line": 24, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 40, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 157, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 165, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 179, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Decimal", "line": 236, "name": "dcVAT", "nav_id": 1015, "raw": "dcVAT@1015 : Decimal;"}
- {"data_type": "Decimal", "line": 237, "name": "dcInvDValue", "nav_id": 1014, "raw": "dcInvDValue@1014 : Decimal;"}
- {"data_type": "Decimal", "line": 238, "name": "dcDcVat", "nav_id": 1013, "raw": "dcDcVat@1013 : Decimal;"}
- {"data_type": "Decimal", "line": 239, "name": "dsAmount", "nav_id": 1012, "raw": "dsAmount@1012 : Decimal;"}
- {"data_type": "Decimal", "line": 240, "name": "decAmtIVAT", "nav_id": 1011, "raw": "decAmtIVAT@1011 : Decimal;"}
- {"data_type": "TEMPORARY Record 332", "line": 241, "name": "CurrencyTotalBuffer", "nav_id": 1010, "raw": "CurrencyTotalBuffer@1010 : TEMPORARY Record 332;"}
- {"data_type": "TEMPORARY Record 332", "line": 242, "name": "CurrencyTotalBuffer2", "nav_id": 1009, "raw": "CurrencyTotalBuffer2@1009 : TEMPORARY Record 332;"}
- {"data_type": "TEMPORARY Record 332", "line": 243, "name": "CurrencyTotalBuffer3", "nav_id": 1008, "raw": "CurrencyTotalBuffer3@1008 : TEMPORARY Record 332;"}
- {"data_type": "TEMPORARY Record 332", "line": 244, "name": "CurrencyTotalBuffer4", "nav_id": 1007, "raw": "CurrencyTotalBuffer4@1007 : TEMPORARY Record 332;"}
- {"data_type": "Boolean", "line": 245, "name": "Ok", "nav_id": 1006, "raw": "Ok@1006 : Boolean;"}
- {"data_type": "Integer", "line": 246, "name": "Counter1", "nav_id": 1005, "raw": "Counter1@1005 : Integer;"}
- {"data_type": "Decimal", "line": 247, "name": "CurrFact", "nav_id": 1004, "raw": "CurrFact@1004 : Decimal;"}
- {"data_type": "Decimal", "line": 248, "name": "VATCurrFact", "nav_id": 1003, "raw": "VATCurrFact@1003 : Decimal;"}
- {"data_type": "Text[150]", "line": 249, "name": "PurchFilter", "nav_id": 1002, "raw": "PurchFilter@1002 : Text[150];"}
- {"data_type": "Integer", "line": 250, "name": "Counter2", "nav_id": 1001, "raw": "Counter2@1001 : Integer;"}
- {"data_type": "Record 91", "line": 251, "name": "UserSetup", "nav_id": 1000, "raw": "UserSetup@1000 : Record 91;"}
- {"data_type": "TextConst 'ENU=Purchase Order Status'", "line": 252, "name": "Purchase_StatusCaptionLbl", "nav_id": 1016, "raw": "Purchase_StatusCaptionLbl@1016 : TextConst 'ENU=Purchase Order Status';"}
- {"data_type": "TextConst 'ENU=Page'", "line": 253, "name": "CurrReport_PAGENOCaptionLbl", "nav_id": 1017, "raw": "CurrReport_PAGENOCaptionLbl@1017 : TextConst 'ENU=Page';"}
- {"data_type": "Decimal", "line": 254, "name": "LCYAmount", "nav_id": 1018, "raw": "LCYAmount@1018 : Decimal;"}
- {"data_type": "Decimal", "line": 255, "name": "LCYInvDiscAmt", "nav_id": 1019, "raw": "LCYInvDiscAmt@1019 : Decimal;"}
- {"data_type": "Decimal", "line": 256, "name": "LCYVATAmnt", "nav_id": 1020, "raw": "LCYVATAmnt@1020 : Decimal;"}
- {"data_type": "Decimal", "line": 257, "name": "LCYAmntIncVAT", "nav_id": 1021, "raw": "LCYAmntIncVAT@1021 : Decimal;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [251], "evidence_kind": ["variable_declaration"], "object_id": 91, "object_type": "Table"}
- {"confidence": "static", "evidence": [241, 242, 243, 244], "evidence_kind": ["variable_declaration"], "object_id": 332, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


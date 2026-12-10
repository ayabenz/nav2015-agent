# NAV Object Structure Inventory: Report 50025

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50025.txt
- Evidence class: structural_source_evidence
- Object name: Posted Purchase Receipt

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 12 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 5 |
| Variable Count | 12 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table121', 'line': 91}
- PrintOnlyIfDetail: {'value': 'Yes', 'line': 21}
- OnPreDataItem: {'value': 'BEGIN', 'line': 93}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 98}
- ReqFilterFields: {'value': 'Type,No.', 'line': 110}
- SourceExpr: {'value': '"Location Code" }', 'line': 129}
- IncludeCaption: {'value': 'Yes', 'line': 87}
- DataItemTableView: {'value': 'SORTING(Document No.,Line No.)', 'line': 92}
- IF ShowLineNonItem: {'value': 'FALSE THEN', 'line': 94}
- UNTIL (NEXT: {'value': '0) OR (Type <> 0)', 'line': 105}
- DataItemLink: {'value': 'Document No.=FIELD(No.) }', 'line': 111}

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
- {"line": 22, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 33, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 93, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 98, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Text[1000]", "line": 164, "name": "PurchaseReceiptFilter", "nav_id": 1000, "raw": "PurchaseReceiptFilter@1000 : Text[1000];"}
- {"data_type": "Record 91", "line": 165, "name": "UserSetup", "nav_id": 1001, "raw": "UserSetup@1001 : Record 91;"}
- {"data_type": "Boolean", "line": 166, "name": "IsBlank", "nav_id": 1002, "raw": "IsBlank@1002 : Boolean;"}
- {"data_type": "Decimal", "line": 167, "name": "TotalAmount", "nav_id": 1007, "raw": "TotalAmount@1007 : Decimal;"}
- {"data_type": "Integer", "line": 168, "name": "i", "nav_id": 1006, "raw": "i@1006 : Integer;"}
- {"data_type": "Decimal", "line": 169, "name": "TotalDiscAmount", "nav_id": 1005, "raw": "TotalDiscAmount@1005 : Decimal;"}
- {"data_type": "Decimal", "line": 170, "name": "TotalNetAmount", "nav_id": 1004, "raw": "TotalNetAmount@1004 : Decimal;"}
- {"data_type": "Decimal", "line": 171, "name": "TotalQty", "nav_id": 1003, "raw": "TotalQty@1003 : Decimal;"}
- {"data_type": "Text[100]", "line": 172, "name": "CustName", "nav_id": 1009, "raw": "CustName@1009 : Text[100];"}
- {"data_type": "Record 18", "line": 173, "name": "Customer", "nav_id": 1008, "raw": "Customer@1008 : Record 18;"}
- {"data_type": "Boolean", "line": 174, "name": "ShowLineNonItem", "nav_id": 1010, "raw": "ShowLineNonItem@1010 : Boolean;"}
- {"data_type": "TextConst 'ENU=Posted Purchase Receipt (ms. 51-260499-CR)'", "line": 175, "name": "JudulRpt", "nav_id": 1011, "raw": "JudulRpt@1011 : TextConst 'ENU=Posted Purchase Receipt (ms. 51-260499-CR)';"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [173], "evidence_kind": ["variable_declaration"], "object_id": 18, "object_type": "Table"}
- {"confidence": "static", "evidence": [165], "evidence_kind": ["variable_declaration"], "object_id": 91, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


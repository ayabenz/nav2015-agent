# NAV Object Structure Inventory: Report 50024

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50024.txt
- Evidence class: structural_source_evidence
- Object name: Posted Sales Shipment

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 11 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 4 |
| Variable Count | 19 |
| Procedure Count | 0 |
| Dependency Count | 5 |
| Section Count | 4 |

## Properties

- DataItemTable: {'value': 'Table111', 'line': 111}
- DataItemTableView: {'value': 'WHERE(Type=FILTER(<>G/L Account),', 'line': 112}
- PrintOnlyIfDetail: {'value': 'Yes', 'line': 19}
- OnPreDataItem: {'value': 'BEGIN', 'line': 114}
- OnAfterGetRecord: {'value': 'VAR', 'line': 118}
- ReqFilterFields: {'value': 'Location Code', 'line': 143}
- SourceExpr: {'value': 'Info }', 'line': 171}
- IncludeCaption: {'value': 'Yes', 'line': 167}
- Quantity: {'value': 'FILTER(<>0))', 'line': 113}
- IF Info: {'value': "'' THEN", 'line': 133}
- DataItemLink: {'value': 'Document No.=FIELD(No.) }', 'line': 144}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 20, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 32, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 114, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 118, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=VAR", "section": "PROPERTIES"}

## Variables

- {"data_type": "Decimal", "line": 201, "name": "MyAmount", "nav_id": 1016, "raw": "MyAmount@1016 : Decimal;"}
- {"data_type": "Decimal", "line": 202, "name": "TotalAmount", "nav_id": 1015, "raw": "TotalAmount@1015 : Decimal;"}
- {"data_type": "Record 112", "line": 203, "name": "SalesInvHeader", "nav_id": 1014, "raw": "SalesInvHeader@1014 : Record 112;"}
- {"data_type": "Record 36", "line": 204, "name": "SalesHeader", "nav_id": 1013, "raw": "SalesHeader@1013 : Record 36;"}
- {"data_type": "Decimal", "line": 205, "name": "LineAmount", "nav_id": 1012, "raw": "LineAmount@1012 : Decimal;"}
- {"data_type": "Boolean", "line": 206, "name": "Invoiced", "nav_id": 1011, "raw": "Invoiced@1011 : Boolean;"}
- {"data_type": "Code[20]", "line": 207, "name": "AmountDocNo", "nav_id": 1010, "raw": "AmountDocNo@1010 : Code[20];"}
- {"data_type": "Integer", "line": 208, "name": "i", "nav_id": 1009, "raw": "i@1009 : Integer;"}
- {"data_type": "Decimal", "line": 209, "name": "GrandTotal", "nav_id": 1008, "raw": "GrandTotal@1008 : Decimal;"}
- {"data_type": "Decimal", "line": 210, "name": "LineDiscAmount", "nav_id": 1007, "raw": "LineDiscAmount@1007 : Decimal;"}
- {"data_type": "Decimal", "line": 211, "name": "LineNetAmount", "nav_id": 1006, "raw": "LineNetAmount@1006 : Decimal;"}
- {"data_type": "Decimal", "line": 212, "name": "TotalDiscAmount", "nav_id": 1005, "raw": "TotalDiscAmount@1005 : Decimal;"}
- {"data_type": "Decimal", "line": 213, "name": "TotalNetAmount", "nav_id": 1004, "raw": "TotalNetAmount@1004 : Decimal;"}
- {"data_type": "Text[30]", "line": 214, "name": "LocationFilter", "nav_id": 1003, "raw": "LocationFilter@1003 : Text[30];"}
- {"data_type": "Boolean", "line": 215, "name": "Detail", "nav_id": 1002, "raw": "Detail@1002 : Boolean;"}
- {"data_type": "Record 91", "line": 216, "name": "UserSetup", "nav_id": 1001, "raw": "UserSetup@1001 : Record 91;"}
- {"data_type": "Text[150]", "line": 217, "name": "Info", "nav_id": 1000, "raw": "Info@1000 : Text[150];"}
- {"data_type": "TextConst 'ENU=Posted Sales Shipment'", "line": 218, "name": "Posted_Sales_ShipmentLbl", "nav_id": 1018, "raw": "Posted_Sales_ShipmentLbl@1018 : TextConst 'ENU=Posted Sales Shipment';"}
- {"data_type": "TextConst 'ENU=Page'", "line": 219, "name": "CurrReport_PAGENOCaptionLbl", "nav_id": 1017, "raw": "CurrReport_PAGENOCaptionLbl@1017 : TextConst 'ENU=Page';"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [204], "evidence_kind": ["variable_declaration"], "object_id": 36, "object_type": "Table"}
- {"confidence": "static", "evidence": [120], "evidence_kind": ["variable_declaration"], "object_id": 37, "object_type": "Table"}
- {"confidence": "static", "evidence": [216], "evidence_kind": ["variable_declaration"], "object_id": 91, "object_type": "Table"}
- {"confidence": "static", "evidence": [203], "evidence_kind": ["variable_declaration"], "object_id": 112, "object_type": "Table"}
- {"confidence": "static", "evidence": [119], "evidence_kind": ["variable_declaration"], "object_id": 113, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


# NAV Object Structure Inventory: Report 50001

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50001.txt
- Evidence class: structural_source_evidence
- Object name: DO Register

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 10 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 5 |
| Variable Count | 28 |
| Procedure Count | 0 |
| Dependency Count | 11 |
| Section Count | 4 |

## Properties

- OnInitReport: {'value': 'BEGIN', 'line': 12}
- OnPostReport: {'value': 'BEGIN', 'line': 16}
- DataItemTable: {'value': 'Table111', 'line': 161}
- DataItemTableView: {'value': 'WHERE(Type=FILTER(<>G/L Account))', 'line': 162}
- PrintOnlyIfDetail: {'value': 'Yes', 'line': 28}
- OnPreDataItem: {'value': 'BEGIN', 'line': 29}
- OnAfterGetRecord: {'value': 'VAR', 'line': 163}
- ReqFilterFields: {'value': 'Return Reason Code', 'line': 227}
- SourceExpr: {'value': 'PG.Description }', 'line': 282}
- DataItemLink: {'value': 'Document No.=FIELD(No.) }', 'line': 228}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 12, "name": "OnInitReport", "raw": "OnInitReport=BEGIN", "section": "PROPERTIES"}
- {"line": 16, "name": "OnPostReport", "raw": "OnPostReport=BEGIN", "section": "PROPERTIES"}
- {"line": 29, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 85, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 163, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=VAR", "section": "PROPERTIES"}

## Variables

- {"data_type": "Decimal", "line": 347, "name": "MyAmount", "nav_id": 1015, "raw": "MyAmount@1015 : Decimal;"}
- {"data_type": "Decimal", "line": 348, "name": "TotalAmount", "nav_id": 1014, "raw": "TotalAmount@1014 : Decimal;"}
- {"data_type": "Record 112", "line": 349, "name": "SalesInvHeader", "nav_id": 1013, "raw": "SalesInvHeader@1013 : Record 112;"}
- {"data_type": "Record 36", "line": 350, "name": "SalesHeader", "nav_id": 1012, "raw": "SalesHeader@1012 : Record 36;"}
- {"data_type": "Decimal", "line": 351, "name": "LineAmount", "nav_id": 1011, "raw": "LineAmount@1011 : Decimal;"}
- {"data_type": "Boolean", "line": 352, "name": "Invoiced", "nav_id": 1010, "raw": "Invoiced@1010 : Boolean;"}
- {"data_type": "Code[20]", "line": 353, "name": "AmountDocNo", "nav_id": 1009, "raw": "AmountDocNo@1009 : Code[20];"}
- {"data_type": "Integer", "line": 354, "name": "i", "nav_id": 1008, "raw": "i@1008 : Integer;"}
- {"data_type": "Decimal", "line": 355, "name": "GrandTotal", "nav_id": 1007, "raw": "GrandTotal@1007 : Decimal;"}
- {"data_type": "Decimal", "line": 356, "name": "LineDiscAmount", "nav_id": 1006, "raw": "LineDiscAmount@1006 : Decimal;"}
- {"data_type": "Decimal", "line": 357, "name": "LineNetAmount", "nav_id": 1005, "raw": "LineNetAmount@1005 : Decimal;"}
- {"data_type": "Decimal", "line": 358, "name": "TotalDiscAmount", "nav_id": 1004, "raw": "TotalDiscAmount@1004 : Decimal;"}
- {"data_type": "Decimal", "line": 359, "name": "TotalNetAmount", "nav_id": 1003, "raw": "TotalNetAmount@1003 : Decimal;"}
- {"data_type": "Record 91", "line": 360, "name": "UserSetup", "nav_id": 1002, "raw": "UserSetup@1002 : Record 91;"}
- {"data_type": "Text[250]", "line": 361, "name": "ExternalDocumentText", "nav_id": 1001, "raw": "ExternalDocumentText@1001 : Text[250];"}
- {"data_type": "Record 50010", "line": 362, "name": "ExternalDocumentLine", "nav_id": 1000, "raw": "ExternalDocumentLine@1000 : Record 50010;"}
- {"data_type": "TEMPORARY Record 370", "line": 363, "name": "ExcelBuffer", "nav_id": 1017, "raw": "ExcelBuffer@1017 : TEMPORARY Record 370;"}
- {"data_type": "Boolean", "line": 364, "name": "PrintToExcel", "nav_id": 1016, "raw": "PrintToExcel@1016 : Boolean;"}
- {"data_type": "Record 27", "line": 365, "name": "Item", "nav_id": 1018, "raw": "Item@1018 : Record 27;"}
- {"data_type": "Integer", "line": 366, "name": "count", "nav_id": 1019, "raw": "count@1019 : Integer;"}
- {"data_type": "Char", "line": 367, "name": "Char002", "nav_id": 1020, "raw": "Char002@1020 : Char;"}
- {"data_type": "Record 225", "line": 368, "name": "PostCodes", "nav_id": 1021, "raw": "PostCodes@1021 : Record 225;"}
- {"data_type": "Text[20]", "line": 369, "name": "TipeKotaPengiriman", "nav_id": 1022, "raw": "TipeKotaPengiriman@1022 : Text[20];"}
- {"data_type": "Record 5723", "line": 370, "name": "PG", "nav_id": 1023, "raw": "PG@1023 : Record 5723;"}
- {"data_type": "Text[30]", "line": 371, "name": "ShipToCounty", "nav_id": 1027, "raw": "ShipToCounty@1027 : Text[30];"}
- {"data_type": "Record 225", "line": 372, "name": "PostCode", "nav_id": 1026, "raw": "PostCode@1026 : Record 225;"}
- {"data_type": "TEMPORARY Record 7", "line": 373, "name": "LookupTable", "nav_id": 1025, "raw": "LookupTable@1025 : TEMPORARY Record 7;"}
- {"data_type": "Integer", "line": 374, "name": "MaxLength", "nav_id": 1024, "raw": "MaxLength@1024 : Integer;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [373], "evidence_kind": ["variable_declaration"], "object_id": 7, "object_type": "Table"}
- {"confidence": "static", "evidence": [365], "evidence_kind": ["variable_declaration"], "object_id": 27, "object_type": "Table"}
- {"confidence": "static", "evidence": [350], "evidence_kind": ["variable_declaration"], "object_id": 36, "object_type": "Table"}
- {"confidence": "static", "evidence": [165], "evidence_kind": ["variable_declaration"], "object_id": 37, "object_type": "Table"}
- {"confidence": "static", "evidence": [360], "evidence_kind": ["variable_declaration"], "object_id": 91, "object_type": "Table"}
- {"confidence": "static", "evidence": [349], "evidence_kind": ["variable_declaration"], "object_id": 112, "object_type": "Table"}
- {"confidence": "static", "evidence": [164], "evidence_kind": ["variable_declaration"], "object_id": 113, "object_type": "Table"}
- {"confidence": "static", "evidence": [368, 372], "evidence_kind": ["variable_declaration"], "object_id": 225, "object_type": "Table"}
- {"confidence": "static", "evidence": [363], "evidence_kind": ["variable_declaration"], "object_id": 370, "object_type": "Table"}
- {"confidence": "static", "evidence": [370], "evidence_kind": ["variable_declaration"], "object_id": 5723, "object_type": "Table"}
- {"confidence": "static", "evidence": [362], "evidence_kind": ["variable_declaration"], "object_id": 50010, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


# NAV Object Structure Inventory: Report 50014

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50014.txt
- Evidence class: structural_source_evidence
- Object name: Extra Discount

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 6 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 15 |
| Procedure Count | 0 |
| Dependency Count | 7 |
| Section Count | 4 |

## Properties

- DataItemTable: {'value': 'Table17', 'line': 16}
- DataItemTableView: {'value': 'SORTING(Document No.,Posting Date,G/L Account No.)', 'line': 17}
- OnPreDataItem: {'value': 'BEGIN', 'line': 18}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 29}
- ReqFilterFields: {'value': 'Posting Date,Document No. }', 'line': 62}
- SourceExpr: {'value': 'SalesPersonCode }', 'line': 92}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 18, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 29, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Integer", "line": 110, "name": "LastFieldNo", "nav_id": 1013, "raw": "LastFieldNo@1013 : Integer;"}
- {"data_type": "Boolean", "line": 111, "name": "FooterPrinted", "nav_id": 1012, "raw": "FooterPrinted@1012 : Boolean;"}
- {"data_type": "Code[10]", "line": 112, "name": "RespCenter", "nav_id": 1011, "raw": "RespCenter@1011 : Code[10];"}
- {"data_type": "Code[10]", "line": 113, "name": "SalesPersonCode", "nav_id": 1010, "raw": "SalesPersonCode@1010 : Code[10];"}
- {"data_type": "Code[20]", "line": 114, "name": "CustNo", "nav_id": 1009, "raw": "CustNo@1009 : Code[20];"}
- {"data_type": "Record 18", "line": 115, "name": "Customer", "nav_id": 1008, "raw": "Customer@1008 : Record 18;"}
- {"data_type": "Record 112", "line": 116, "name": "SalesInvH", "nav_id": 1007, "raw": "SalesInvH@1007 : Record 112;"}
- {"data_type": "Record 114", "line": 117, "name": "SalesCMH", "nav_id": 1006, "raw": "SalesCMH@1006 : Record 114;"}
- {"data_type": "Record 311", "line": 118, "name": "SalesRecSetup", "nav_id": 1005, "raw": "SalesRecSetup@1005 : Record 311;"}
- {"data_type": "Record 98", "line": 119, "name": "GLSetup", "nav_id": 1004, "raw": "GLSetup@1004 : Record 98;"}
- {"data_type": "Record 15", "line": 120, "name": "GLAcc", "nav_id": 1003, "raw": "GLAcc@1003 : Record 15;"}
- {"data_type": "Record 349", "line": 121, "name": "DimVal", "nav_id": 1001, "raw": "DimVal@1001 : Record 349;"}
- {"data_type": "Text[150]", "line": 122, "name": "GLFilter", "nav_id": 1002, "raw": "GLFilter@1002 : Text[150];"}
- {"data_type": "Text[30]", "line": 123, "name": "AreaName", "nav_id": 1000, "raw": "AreaName@1000 : Text[30];"}
- {"data_type": "TextConst 'ENU=\"Total for \"'", "line": 124, "name": "TotalFor", "nav_id": 1014, "raw": "TotalFor@1014 : TextConst 'ENU=\"Total for \"';"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [120], "evidence_kind": ["variable_declaration"], "object_id": 15, "object_type": "Table"}
- {"confidence": "static", "evidence": [115], "evidence_kind": ["variable_declaration"], "object_id": 18, "object_type": "Table"}
- {"confidence": "static", "evidence": [119], "evidence_kind": ["variable_declaration"], "object_id": 98, "object_type": "Table"}
- {"confidence": "static", "evidence": [116], "evidence_kind": ["variable_declaration"], "object_id": 112, "object_type": "Table"}
- {"confidence": "static", "evidence": [117], "evidence_kind": ["variable_declaration"], "object_id": 114, "object_type": "Table"}
- {"confidence": "static", "evidence": [118], "evidence_kind": ["variable_declaration"], "object_id": 311, "object_type": "Table"}
- {"confidence": "static", "evidence": [121], "evidence_kind": ["variable_declaration"], "object_id": 349, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


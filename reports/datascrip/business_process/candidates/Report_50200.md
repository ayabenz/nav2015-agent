# NAV Object Structure Inventory: Report 50200

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50200.txt
- Evidence class: structural_source_evidence
- Object name: Report Empty TTF

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 11 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 3 |
| Variable Count | 6 |
| Procedure Count | 0 |
| Dependency Count | 3 |
| Section Count | 4 |

## Properties

- OnPostReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table21', 'line': 53}
- DataItemTableView: {'value': 'SORTING(Document Type,Document No.,Customer No.,Posting Date)', 'line': 54}
- WHERE(TTF Date: {'value': "FILTER(''))", 'line': 22}
- OnPreDataItem: {'value': 'BEGIN', 'line': 23}
- ReqFilterFields: {'value': 'Remaining Amount', 'line': 82}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 55}
- IF no: {'value': '0 THEN', 'line': 62}
- UNTIL recDetailCustLedger.NEXT: {'value': '0', 'line': 68}
- DataItemLink: {'value': 'Document No.=FIELD(No.) }', 'line': 83}
- SourceExpr: {'value': 'ApplyCN }', 'line': 119}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 12, "name": "OnPostReport", "raw": "OnPostReport=BEGIN", "section": "PROPERTIES"}
- {"line": 23, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 55, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Code[100]", "line": 137, "name": "CustName", "nav_id": 1000, "raw": "CustName@1000 : Code[100];"}
- {"data_type": "Code[1024]", "line": 138, "name": "ApplyCN", "nav_id": 1001, "raw": "ApplyCN@1001 : Code[1024];"}
- {"data_type": "Record 18", "line": 139, "name": "recCust", "nav_id": 1002, "raw": "recCust@1002 : Record 18;"}
- {"data_type": "Record 379", "line": 140, "name": "recDetailCustLedger", "nav_id": 1003, "raw": "recDetailCustLedger@1003 : Record 379;"}
- {"data_type": "Integer", "line": 141, "name": "no", "nav_id": 1004, "raw": "no@1004 : Integer;"}
- {"data_type": "TEMPORARY Record 370", "line": 142, "name": "ExcelBuffer", "nav_id": 1005, "raw": "ExcelBuffer@1005 : TEMPORARY Record 370;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [139], "evidence_kind": ["variable_declaration"], "object_id": 18, "object_type": "Table"}
- {"confidence": "static", "evidence": [142], "evidence_kind": ["variable_declaration"], "object_id": 370, "object_type": "Table"}
- {"confidence": "static", "evidence": [140], "evidence_kind": ["variable_declaration"], "object_id": 379, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


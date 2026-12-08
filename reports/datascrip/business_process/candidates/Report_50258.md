# NAV Object Structure Inventory: Report 50258

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50258.txt
- Evidence class: structural_source_evidence
- Object name: Inv.w/ GCS&Serial No.List OLD

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 8 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 3 |
| Variable Count | 11 |
| Procedure Count | 0 |
| Dependency Count | 3 |
| Section Count | 4 |

## Properties

- OnPostReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table50039', 'line': 58}
- DataItemTableView: {'value': 'SORTING(Invoice No.,Invoice Line No.,Serial No. 1)', 'line': 59}
- OnPreDataItem: {'value': 'BEGIN', 'line': 22}
- ReqFilterFields: {'value': 'Item No.,Serial No. 1,Reff. No.,Product Group Code,Sub Group Code', 'line': 79}
- SourceExpr: {'value': 'CustName }', 'line': 113}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 60}
- DataItemLink: {'value': 'Invoice No.=FIELD(No.) }', 'line': 80}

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
- {"line": 22, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 60, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Decimal", "line": 131, "name": "OrigmyCount", "nav_id": 1013, "raw": "OrigmyCount@1013 : Decimal;"}
- {"data_type": "Dialog", "line": 132, "name": "WinProgress", "nav_id": 1012, "raw": "WinProgress@1012 : Dialog;"}
- {"data_type": "Decimal", "line": 133, "name": "MyCount", "nav_id": 1011, "raw": "MyCount@1011 : Decimal;"}
- {"data_type": "Record 91", "line": 134, "name": "UserSetup", "nav_id": 1010, "raw": "UserSetup@1010 : Record 91;"}
- {"data_type": "Integer", "line": 135, "name": "ExcelRowNo", "nav_id": 1005, "raw": "ExcelRowNo@1005 : Integer;"}
- {"data_type": "Integer", "line": 136, "name": "intIndex", "nav_id": 1004, "raw": "intIndex@1004 : Integer;"}
- {"data_type": "Text[100]", "line": 137, "name": "TempText", "nav_id": 1003, "raw": "TempText@1003 : Text[100];"}
- {"data_type": "Integer", "line": 138, "name": "EndFormat", "nav_id": 1002, "raw": "EndFormat@1002 : Integer;"}
- {"data_type": "Text[50]", "line": 139, "name": "CustName", "nav_id": 1001, "raw": "CustName@1001 : Text[50];"}
- {"data_type": "Record 18", "line": 140, "name": "recCust", "nav_id": 1000, "raw": "recCust@1000 : Record 18;"}
- {"data_type": "TEMPORARY Record 370", "line": 141, "name": "ExcelBuffer", "nav_id": 1006, "raw": "ExcelBuffer@1006 : TEMPORARY Record 370;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [140], "evidence_kind": ["variable_declaration"], "object_id": 18, "object_type": "Table"}
- {"confidence": "static", "evidence": [134], "evidence_kind": ["variable_declaration"], "object_id": 91, "object_type": "Table"}
- {"confidence": "static", "evidence": [141], "evidence_kind": ["variable_declaration"], "object_id": 370, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


# NAV Object Structure Inventory: Report 50241

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50241.txt
- Evidence class: structural_source_evidence
- Object name: Cust. list transaction by Div

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 9 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 10 |
| Procedure Count | 0 |
| Dependency Count | 5 |
| Section Count | 4 |

## Properties

- DataItemTable: {'value': 'Table2000000026', 'line': 16}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 17}
- OnPreDataItem: {'value': 'VAR', 'line': 19}
- IF LastPostDate: {'value': '0D THEN', 'line': 23}
- UNTIL tCLE.NEXT: {'value': '0', 'line': 71}
- IF tempAPT.COUNT: {'value': '0 THEN', 'line': 77}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 83}
- IF Number: {'value': '1 THEN', 'line': 85}
- SourceExpr: {'value': 'tempAPT.Decimal_1 }', 'line': 144}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 19, "name": "OnPreDataItem", "raw": "OnPreDataItem=VAR", "section": "PROPERTIES"}
- {"line": 83, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 21", "line": 185, "name": "tCLE", "nav_id": 1008, "raw": "tCLE@1008 : Record 21;"}
- {"data_type": "Record 18", "line": 186, "name": "tCust", "nav_id": 1007, "raw": "tCust@1007 : Record 18;"}
- {"data_type": "Record 349", "line": 187, "name": "tDV", "nav_id": 1006, "raw": "tDV@1006 : Record 349;"}
- {"data_type": "TEMPORARY Record 50023", "line": 188, "name": "tempAPT", "nav_id": 1005, "raw": "tempAPT@1005 : TEMPORARY Record 50023;"}
- {"data_type": "Text[30]", "line": 189, "name": "DeptFilter", "nav_id": 1004, "raw": "DeptFilter@1004 : Text[30];"}
- {"data_type": "Date", "line": 190, "name": "LastPostDate", "nav_id": 1003, "raw": "LastPostDate@1003 : Date;"}
- {"data_type": "Boolean", "line": 191, "name": "PrintToExcel", "nav_id": 1002, "raw": "PrintToExcel@1002 : Boolean;"}
- {"data_type": "TEMPORARY Record 370", "line": 192, "name": "ExcelBuf", "nav_id": 1001, "raw": "ExcelBuf@1001 : TEMPORARY Record 370;"}
- {"data_type": "ARRAY [2] OF Text[30]", "line": 193, "name": "GroupFlag", "nav_id": 1000, "raw": "GroupFlag@1000 : ARRAY [2] OF Text[30];"}
- {"data_type": "TextConst 'ENU=Data'", "line": 194, "name": "Text001", "nav_id": 1009, "raw": "Text001@1009 : TextConst 'ENU=Data';"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [186], "evidence_kind": ["variable_declaration"], "object_id": 18, "object_type": "Table"}
- {"confidence": "static", "evidence": [185], "evidence_kind": ["variable_declaration"], "object_id": 21, "object_type": "Table"}
- {"confidence": "static", "evidence": [187], "evidence_kind": ["variable_declaration"], "object_id": 349, "object_type": "Table"}
- {"confidence": "static", "evidence": [192], "evidence_kind": ["variable_declaration"], "object_id": 370, "object_type": "Table"}
- {"confidence": "static", "evidence": [188], "evidence_kind": ["variable_declaration"], "object_id": 50023, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


# NAV Object Structure Inventory: Report 50106

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50106.txt
- Evidence class: structural_source_evidence
- Object name: Report COS Aging Outstanding

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 12 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 4 |
| Variable Count | 28 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- IF PeriodeStr: {'value': "'' THEN", 'line': 13}
- DataItemTable: {'value': 'Table44', 'line': 192}
- DataItemTableView: {'value': 'SORTING(Document Type,No.,Line No.)', 'line': 193}
- WHERE(Document Type: {'value': 'FILTER(Order))', 'line': 194}
- Outstanding Quantity: {'value': 'FILTER(>0),', 'line': 59}
- Type: {'value': 'FILTER(Item))', 'line': 60}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 206}
- IF StatRange: {'value': '4 THEN', 'line': 99}
- ReqFilterFields: {'value': 'Document No.,Sell-to Customer No.,Item Category Code,Product Group Code }', 'line': 129}
- SourceExpr: {'value': 'salesline_num }', 'line': 233}
- OnPreDataItem: {'value': 'BEGIN', 'line': 195}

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
- {"line": 61, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 195, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 206, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "DateFormula", "line": 262, "name": "Periode", "nav_id": 1025, "raw": "Periode@1025 : DateFormula;"}
- {"data_type": "Code[10]", "line": 263, "name": "PeriodeStr", "nav_id": 1024, "raw": "PeriodeStr@1024 : Code[10];"}
- {"data_type": "Integer", "line": 264, "name": "DayFactor", "nav_id": 1023, "raw": "DayFactor@1023 : Integer;"}
- {"data_type": "Integer", "line": 265, "name": "NumberFactor", "nav_id": 1022, "raw": "NumberFactor@1022 : Integer;"}
- {"data_type": "Date", "line": 266, "name": "FromRangeDate1", "nav_id": 1021, "raw": "FromRangeDate1@1021 : Date;"}
- {"data_type": "Date", "line": 267, "name": "FromRangeDate2", "nav_id": 1020, "raw": "FromRangeDate2@1020 : Date;"}
- {"data_type": "Date", "line": 268, "name": "FromRangeDate3", "nav_id": 1019, "raw": "FromRangeDate3@1019 : Date;"}
- {"data_type": "Date", "line": 269, "name": "FromRangeDate4", "nav_id": 1018, "raw": "FromRangeDate4@1018 : Date;"}
- {"data_type": "Date", "line": 270, "name": "ToRangeDate1", "nav_id": 1017, "raw": "ToRangeDate1@1017 : Date;"}
- {"data_type": "Date", "line": 271, "name": "ToRangeDate2", "nav_id": 1016, "raw": "ToRangeDate2@1016 : Date;"}
- {"data_type": "Date", "line": 272, "name": "ToRangeDate3", "nav_id": 1015, "raw": "ToRangeDate3@1015 : Date;"}
- {"data_type": "Date", "line": 273, "name": "ToRangeDate4", "nav_id": 1014, "raw": "ToRangeDate4@1014 : Date;"}
- {"data_type": "Record 36", "line": 274, "name": "SalesHeader", "nav_id": 1013, "raw": "SalesHeader@1013 : Record 36;"}
- {"data_type": "Integer", "line": 275, "name": "StatRange", "nav_id": 1012, "raw": "StatRange@1012 : Integer;"}
- {"data_type": "Integer", "line": 276, "name": "StatCurrent", "nav_id": 1011, "raw": "StatCurrent@1011 : Integer;"}
- {"data_type": "Text[30]", "line": 277, "name": "RangeDesc1", "nav_id": 1010, "raw": "RangeDesc1@1010 : Text[30];"}
- {"data_type": "Text[30]", "line": 278, "name": "RangeDesc2", "nav_id": 1009, "raw": "RangeDesc2@1009 : Text[30];"}
- {"data_type": "Text[30]", "line": 279, "name": "RangeDesc3", "nav_id": 1008, "raw": "RangeDesc3@1008 : Text[30];"}
- {"data_type": "Text[30]", "line": 280, "name": "RangeDesc4", "nav_id": 1007, "raw": "RangeDesc4@1007 : Text[30];"}
- {"data_type": "Text[30]", "line": 281, "name": "RangeDesc", "nav_id": 1006, "raw": "RangeDesc@1006 : Text[30];"}
- {"data_type": "Date", "line": 282, "name": "DueDate", "nav_id": 1005, "raw": "DueDate@1005 : Date;"}
- {"data_type": "Text[30]", "line": 283, "name": "DueDuration", "nav_id": 1004, "raw": "DueDuration@1004 : Text[30];"}
- {"data_type": "Code[20]", "line": 284, "name": "OrderNo", "nav_id": 1003, "raw": "OrderNo@1003 : Code[20];"}
- {"data_type": "Integer", "line": 285, "name": "recno", "nav_id": 1002, "raw": "recno@1002 : Integer;"}
- {"data_type": "Integer", "line": 286, "name": "salesline_num", "nav_id": 1001, "raw": "salesline_num@1001 : Integer;"}
- {"data_type": "Record 37", "line": 287, "name": "SalesLine", "nav_id": 1000, "raw": "SalesLine@1000 : Record 37;"}
- {"data_type": "Integer", "line": 288, "name": "CommentNo", "nav_id": 1026, "raw": "CommentNo@1026 : Integer;"}
- {"data_type": "Text[30]", "line": 289, "name": "CommentHeader", "nav_id": 1027, "raw": "CommentHeader@1027 : Text[30];"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [274], "evidence_kind": ["variable_declaration"], "object_id": 36, "object_type": "Table"}
- {"confidence": "static", "evidence": [287], "evidence_kind": ["variable_declaration"], "object_id": 37, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


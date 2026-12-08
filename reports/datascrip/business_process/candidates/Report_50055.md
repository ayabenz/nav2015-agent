# NAV Object Structure Inventory: Report 50055

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50055.txt
- Evidence class: structural_source_evidence
- Object name: DO Non Barcode Format Lama

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 13 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 8 |
| Variable Count | 26 |
| Procedure Count | 0 |
| Dependency Count | 7 |
| Section Count | 4 |

## Properties

- CaptionML: {'value': 'ENU=Report DO Non Barcode', 'line': 12}
- DataItemTable: {'value': 'Table2000000026', 'line': 324}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 333}
- UNTIL SlsCommentLine.NEXT: {'value': '0', 'line': 208}
- OnPostDataItem: {'value': 'BEGIN', 'line': 61}
- SourceExpr: {'value': 'ExtDocNo }', 'line': 362}
- OnPreDataItem: {'value': 'BEGIN', 'line': 326}
- IF LineNo2: {'value': '1 THEN', 'line': 214}
- UNTIL SlsShptLine.NEXT: {'value': '0', 'line': 188}
- IF RowNo: {'value': '1 THEN', 'line': 292}
- IF LastPageNo: {'value': 'PageNo THEN', 'line': 351}
- DataItemLink: {'value': 'No.=FIELD(No.) }', 'line': 315}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 325}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 18, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 61, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 153, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 227, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 281, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 285, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 326, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 333, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Integer", "line": 387, "name": "CountLine", "nav_id": 1000, "raw": "CountLine@1000 : Integer;"}
- {"data_type": "Integer", "line": 388, "name": "MaxLine", "nav_id": 1001, "raw": "MaxLine@1001 : Integer;"}
- {"data_type": "Integer", "line": 389, "name": "PageNo", "nav_id": 1002, "raw": "PageNo@1002 : Integer;"}
- {"data_type": "Integer", "line": 390, "name": "LastPageNo", "nav_id": 1003, "raw": "LastPageNo@1003 : Integer;"}
- {"data_type": "Text", "line": 391, "name": "EmptyLine", "nav_id": 1004, "raw": "EmptyLine@1004 : Text;"}
- {"data_type": "Integer", "line": 392, "name": "RowNo", "nav_id": 1005, "raw": "RowNo@1005 : Integer;"}
- {"data_type": "Record 91", "line": 393, "name": "UserSetup", "nav_id": 1006, "raw": "UserSetup@1006 : Record 91;"}
- {"data_type": "Record 311", "line": 394, "name": "SalesSetup", "nav_id": 1007, "raw": "SalesSetup@1007 : Record 311;"}
- {"data_type": "Text[50]", "line": 395, "name": "CustType", "nav_id": 1008, "raw": "CustType@1008 : Text[50];"}
- {"data_type": "Record 98", "line": 396, "name": "GLSetup", "nav_id": 1009, "raw": "GLSetup@1009 : Record 98;"}
- {"data_type": "Record 349", "line": 397, "name": "DimValue", "nav_id": 1010, "raw": "DimValue@1010 : Record 349;"}
- {"data_type": "Boolean", "line": 398, "name": "PaperOnly", "nav_id": 1011, "raw": "PaperOnly@1011 : Boolean;"}
- {"data_type": "Record 44", "line": 399, "name": "SlsCommentLine", "nav_id": 1012, "raw": "SlsCommentLine@1012 : Record 44;"}
- {"data_type": "Text", "line": 400, "name": "CommentText", "nav_id": 1013, "raw": "CommentText@1013 : Text;"}
- {"data_type": "Text", "line": 401, "name": "txtExtDocNo", "nav_id": 1014, "raw": "txtExtDocNo@1014 : Text;"}
- {"data_type": "Text", "line": 402, "name": "txtBersambung", "nav_id": 1015, "raw": "txtBersambung@1015 : Text;"}
- {"data_type": "Record 111", "line": 403, "name": "SlsShptLine", "nav_id": 1016, "raw": "SlsShptLine@1016 : Record 111;"}
- {"data_type": "Integer", "line": 404, "name": "LineNo", "nav_id": 1017, "raw": "LineNo@1017 : Integer;"}
- {"data_type": "Integer", "line": 405, "name": "LineNo2", "nav_id": 1018, "raw": "LineNo2@1018 : Integer;"}
- {"data_type": "Codeunit 314", "line": 406, "name": "ShptCountPrinted", "nav_id": 1019, "raw": "ShptCountPrinted@1019 : Codeunit 314;"}
- {"data_type": "Boolean", "line": 407, "name": "LineShpt", "nav_id": 1021, "raw": "LineShpt@1021 : Boolean;"}
- {"data_type": "Boolean", "line": 408, "name": "LineComment", "nav_id": 1020, "raw": "LineComment@1020 : Boolean;"}
- {"data_type": "Text[87]", "line": 409, "name": "SalesComment", "nav_id": 1022, "raw": "SalesComment@1022 : Text[87];"}
- {"data_type": "Code[55]", "line": 410, "name": "ExtDocNo", "nav_id": 1023, "raw": "ExtDocNo@1023 : Code[55];"}
- {"data_type": "Integer", "line": 411, "name": "LineNoExtDocNo", "nav_id": 1024, "raw": "LineNoExtDocNo@1024 : Integer;"}
- {"data_type": "Boolean", "line": 412, "name": "LineExtDocNo", "nav_id": 1025, "raw": "LineExtDocNo@1025 : Boolean;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [406], "evidence_kind": ["variable_declaration"], "object_id": 314, "object_type": "Codeunit"}
- {"confidence": "static", "evidence": [399], "evidence_kind": ["variable_declaration"], "object_id": 44, "object_type": "Table"}
- {"confidence": "static", "evidence": [393], "evidence_kind": ["variable_declaration"], "object_id": 91, "object_type": "Table"}
- {"confidence": "static", "evidence": [396], "evidence_kind": ["variable_declaration"], "object_id": 98, "object_type": "Table"}
- {"confidence": "static", "evidence": [403], "evidence_kind": ["variable_declaration"], "object_id": 111, "object_type": "Table"}
- {"confidence": "static", "evidence": [394], "evidence_kind": ["variable_declaration"], "object_id": 311, "object_type": "Table"}
- {"confidence": "static", "evidence": [397], "evidence_kind": ["variable_declaration"], "object_id": 349, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


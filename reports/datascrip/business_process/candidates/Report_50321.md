# NAV Object Structure Inventory: Report 50321

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50321.txt
- Evidence class: structural_source_evidence
- Object name: Report Delivery Order PrintMod

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 14 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 8 |
| Variable Count | 30 |
| Procedure Count | 0 |
| Dependency Count | 7 |
| Section Count | 4 |

## Properties

- CaptionML: {'value': 'ENU=Report Delivery Order', 'line': 12}
- PreviewMode: {'value': 'PrintLayout', 'line': 13}
- DataItemTable: {'value': 'Table2000000026', 'line': 384}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 393}
- UNTIL SlsCommentLine.NEXT: {'value': '0', 'line': 268}
- OnPostDataItem: {'value': 'BEGIN', 'line': 82}
- SourceExpr: {'value': 'ExtDocNo }', 'line': 422}
- OnPreDataItem: {'value': 'BEGIN', 'line': 386}
- IF LineNo2: {'value': '1 THEN', 'line': 274}
- UNTIL SlsShptLine.NEXT: {'value': '0', 'line': 248}
- IF RowNo: {'value': '1 THEN', 'line': 352}
- IF LastPageNo: {'value': 'PageNo THEN', 'line': 411}
- DataItemLink: {'value': 'No.=FIELD(No.) }', 'line': 375}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 385}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 19, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 82, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 213, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 287, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 341, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 345, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 386, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 393, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Integer", "line": 447, "name": "CountLine", "nav_id": 1000, "raw": "CountLine@1000 : Integer;"}
- {"data_type": "Integer", "line": 448, "name": "MaxLine", "nav_id": 1001, "raw": "MaxLine@1001 : Integer;"}
- {"data_type": "Integer", "line": 449, "name": "PageNo", "nav_id": 1002, "raw": "PageNo@1002 : Integer;"}
- {"data_type": "Integer", "line": 450, "name": "LastPageNo", "nav_id": 1003, "raw": "LastPageNo@1003 : Integer;"}
- {"data_type": "Text", "line": 451, "name": "EmptyLine", "nav_id": 1004, "raw": "EmptyLine@1004 : Text;"}
- {"data_type": "Integer", "line": 452, "name": "RowNo", "nav_id": 1005, "raw": "RowNo@1005 : Integer;"}
- {"data_type": "Record 91", "line": 453, "name": "UserSetup", "nav_id": 1006, "raw": "UserSetup@1006 : Record 91;"}
- {"data_type": "Record 311", "line": 454, "name": "SalesSetup", "nav_id": 1007, "raw": "SalesSetup@1007 : Record 311;"}
- {"data_type": "Text[50]", "line": 455, "name": "CustType", "nav_id": 1008, "raw": "CustType@1008 : Text[50];"}
- {"data_type": "Record 98", "line": 456, "name": "GLSetup", "nav_id": 1009, "raw": "GLSetup@1009 : Record 98;"}
- {"data_type": "Record 349", "line": 457, "name": "DimValue", "nav_id": 1010, "raw": "DimValue@1010 : Record 349;"}
- {"data_type": "Boolean", "line": 458, "name": "PaperOnly", "nav_id": 1011, "raw": "PaperOnly@1011 : Boolean;"}
- {"data_type": "Record 44", "line": 459, "name": "SlsCommentLine", "nav_id": 1012, "raw": "SlsCommentLine@1012 : Record 44;"}
- {"data_type": "Text", "line": 460, "name": "CommentText", "nav_id": 1013, "raw": "CommentText@1013 : Text;"}
- {"data_type": "Text", "line": 461, "name": "txtExtDocNo", "nav_id": 1014, "raw": "txtExtDocNo@1014 : Text;"}
- {"data_type": "Text", "line": 462, "name": "txtBersambung", "nav_id": 1015, "raw": "txtBersambung@1015 : Text;"}
- {"data_type": "Record 111", "line": 463, "name": "SlsShptLine", "nav_id": 1016, "raw": "SlsShptLine@1016 : Record 111;"}
- {"data_type": "Integer", "line": 464, "name": "LineNo", "nav_id": 1017, "raw": "LineNo@1017 : Integer;"}
- {"data_type": "Integer", "line": 465, "name": "LineNo2", "nav_id": 1018, "raw": "LineNo2@1018 : Integer;"}
- {"data_type": "Codeunit 314", "line": 466, "name": "ShptCountPrinted", "nav_id": 1019, "raw": "ShptCountPrinted@1019 : Codeunit 314;"}
- {"data_type": "Boolean", "line": 467, "name": "LineShpt", "nav_id": 1021, "raw": "LineShpt@1021 : Boolean;"}
- {"data_type": "Boolean", "line": 468, "name": "LineComment", "nav_id": 1020, "raw": "LineComment@1020 : Boolean;"}
- {"data_type": "Text[87]", "line": 469, "name": "SalesComment", "nav_id": 1022, "raw": "SalesComment@1022 : Text[87];"}
- {"data_type": "Code[55]", "line": 470, "name": "ExtDocNo", "nav_id": 1023, "raw": "ExtDocNo@1023 : Code[55];"}
- {"data_type": "Integer", "line": 471, "name": "LineNoExtDocNo", "nav_id": 1024, "raw": "LineNoExtDocNo@1024 : Integer;"}
- {"data_type": "Boolean", "line": 472, "name": "LineExtDocNo", "nav_id": 1025, "raw": "LineExtDocNo@1025 : Boolean;"}
- {"data_type": "Text[1024]", "line": 473, "name": "barcode_do", "nav_id": 1026, "raw": "barcode_do@1026 : Text[1024];"}
- {"data_type": "Automation \"{F638BFF0-B4A5-4521-B96C-0E630421942B} 1.0:{F99B2CE2-1E12-4349-82DF-A87A7310FC4A}:'cruflBCS 4.0 Type Library'.CLinear\"", "line": 474, "name": "LinearCode", "nav_id": 1027, "raw": "LinearCode@1027 : Automation \"{F638BFF0-B4A5-4521-B96C-0E630421942B} 1.0:{F99B2CE2-1E12-4349-82DF-A87A7310FC4A}:'cruflBCS 4.0 Type Library'.CLinear\";"}
- {"data_type": "Text[1024]", "line": 475, "name": "barcode_whs_no", "nav_id": 1028, "raw": "barcode_whs_no@1028 : Text[1024];"}
- {"data_type": "Text[15]", "line": 476, "name": "PrintMode", "nav_id": 1029, "raw": "PrintMode@1029 : Text[15];"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [466], "evidence_kind": ["variable_declaration"], "object_id": 314, "object_type": "Codeunit"}
- {"confidence": "static", "evidence": [459], "evidence_kind": ["variable_declaration"], "object_id": 44, "object_type": "Table"}
- {"confidence": "static", "evidence": [453], "evidence_kind": ["variable_declaration"], "object_id": 91, "object_type": "Table"}
- {"confidence": "static", "evidence": [456], "evidence_kind": ["variable_declaration"], "object_id": 98, "object_type": "Table"}
- {"confidence": "static", "evidence": [463], "evidence_kind": ["variable_declaration"], "object_id": 111, "object_type": "Table"}
- {"confidence": "static", "evidence": [454], "evidence_kind": ["variable_declaration"], "object_id": 311, "object_type": "Table"}
- {"confidence": "static", "evidence": [457], "evidence_kind": ["variable_declaration"], "object_id": 349, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


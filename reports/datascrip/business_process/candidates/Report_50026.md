# NAV Object Structure Inventory: Report 50026

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50026.txt
- Evidence class: structural_source_evidence
- Object name: Bukti Barang Keluar

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 8 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 21 |
| Procedure Count | 0 |
| Dependency Count | 10 |
| Section Count | 4 |

## Properties

- DataItemTable: {'value': 'Table32', 'line': 16}
- DataItemTableView: {'value': 'SORTING(Document No.,Posting Date)', 'line': 17}
- OnPreDataItem: {'value': 'BEGIN', 'line': 19}
- OnAfterGetRecord: {'value': 'VAR', 'line': 24}
- IF ItemDescription: {'value': "'' THEN BEGIN", 'line': 59}
- UNTIL recComment.NEXT: {'value': '0', 'line': 97}
- ReqFilterFields: {'value': 'Document Type,Document No.,Posting Date }', 'line': 141}
- SourceExpr: {'value': 'ShowPOInterdivision }', 'line': 198}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 19, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 24, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=VAR", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 27", "line": 216, "name": "Item", "nav_id": 1012, "raw": "Item@1012 : Record 27;"}
- {"data_type": "Text[250]", "line": 217, "name": "ItemRegFilter", "nav_id": 1011, "raw": "ItemRegFilter@1011 : Text[250];"}
- {"data_type": "Text[50]", "line": 218, "name": "ItemDescription", "nav_id": 1010, "raw": "ItemDescription@1010 : Text[50];"}
- {"data_type": "Record 97", "line": 219, "name": "recComment", "nav_id": 1009, "raw": "recComment@1009 : Record 97;"}
- {"data_type": "Integer", "line": 220, "name": "NoUrut", "nav_id": 1007, "raw": "NoUrut@1007 : Integer;"}
- {"data_type": "Record 204", "line": 221, "name": "UnitOfMeasure", "nav_id": 1006, "raw": "UnitOfMeasure@1006 : Record 204;"}
- {"data_type": "Record 349", "line": 222, "name": "DimensionValue", "nav_id": 1005, "raw": "DimensionValue@1005 : Record 349;"}
- {"data_type": "Record 5802", "line": 223, "name": "ValueEntry", "nav_id": 1004, "raw": "ValueEntry@1004 : Record 5802;"}
- {"data_type": "Text[30]", "line": 224, "name": "SalesP", "nav_id": 1003, "raw": "SalesP@1003 : Text[30];"}
- {"data_type": "Record 32", "line": 225, "name": "ItemLedgEntry", "nav_id": 1002, "raw": "ItemLedgEntry@1002 : Record 32;"}
- {"data_type": "Boolean", "line": 226, "name": "PrintSignFooter", "nav_id": 1001, "raw": "PrintSignFooter@1001 : Boolean;"}
- {"data_type": "Text[50]", "line": 227, "name": "LocationText", "nav_id": 1000, "raw": "LocationText@1000 : Text[50];"}
- {"data_type": "Text[80]", "line": 228, "name": "DeptName", "nav_id": 1013, "raw": "DeptName@1013 : Text[80];"}
- {"data_type": "Code[50]", "line": 229, "name": "BPBNo", "nav_id": 1014, "raw": "BPBNo@1014 : Code[50];"}
- {"data_type": "Code[30]", "line": 230, "name": "NoDoc", "nav_id": 1015, "raw": "NoDoc@1015 : Code[30];"}
- {"data_type": "Text[1024]", "line": 231, "name": "CommentText", "nav_id": 1008, "raw": "CommentText@1008 : Text[1024];"}
- {"data_type": "Text[1024]", "line": 232, "name": "CommentText2", "nav_id": 1016, "raw": "CommentText2@1016 : Text[1024];"}
- {"data_type": "Text[1024]", "line": 233, "name": "CommentText3", "nav_id": 1020, "raw": "CommentText3@1020 : Text[1024];"}
- {"data_type": "Boolean", "line": 234, "name": "IsPOInterdivision", "nav_id": 1017, "raw": "IsPOInterdivision@1017 : Boolean;"}
- {"data_type": "Text[50]", "line": 235, "name": "NoPOInterdivision", "nav_id": 1018, "raw": "NoPOInterdivision@1018 : Text[50];"}
- {"data_type": "Boolean", "line": 236, "name": "ShowPOInterdivision", "nav_id": 1019, "raw": "ShowPOInterdivision@1019 : Boolean;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [216], "evidence_kind": ["variable_declaration"], "object_id": 27, "object_type": "Table"}
- {"confidence": "static", "evidence": [27, 225], "evidence_kind": ["variable_declaration"], "object_id": 32, "object_type": "Table"}
- {"confidence": "static", "evidence": [26], "evidence_kind": ["variable_declaration"], "object_id": 46, "object_type": "Table"}
- {"confidence": "static", "evidence": [219], "evidence_kind": ["variable_declaration"], "object_id": 97, "object_type": "Table"}
- {"confidence": "static", "evidence": [221], "evidence_kind": ["variable_declaration"], "object_id": 204, "object_type": "Table"}
- {"confidence": "static", "evidence": [222], "evidence_kind": ["variable_declaration"], "object_id": 349, "object_type": "Table"}
- {"confidence": "static", "evidence": [29], "evidence_kind": ["variable_declaration"], "object_id": 5744, "object_type": "Table"}
- {"confidence": "static", "evidence": [30], "evidence_kind": ["variable_declaration"], "object_id": 5746, "object_type": "Table"}
- {"confidence": "static", "evidence": [223], "evidence_kind": ["variable_declaration"], "object_id": 5802, "object_type": "Table"}
- {"confidence": "static", "evidence": [25], "evidence_kind": ["variable_declaration"], "object_id": 50035, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


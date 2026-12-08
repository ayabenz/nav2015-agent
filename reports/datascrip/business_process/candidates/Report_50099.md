# NAV Object Structure Inventory: Report 50099

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50099.txt
- Evidence class: structural_source_evidence
- Object name: Bukti Barang Keluar 2

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 8 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 16 |
| Procedure Count | 0 |
| Dependency Count | 8 |
| Section Count | 4 |

## Properties

- DataItemTable: {'value': 'Table32', 'line': 24}
- DataItemTableView: {'value': 'SORTING(Document No.,Posting Date)', 'line': 25}
- ReqFilterFields: {'value': 'No. }', 'line': 18}
- SourceExpr: {'value': 'NoUrut }', 'line': 115}
- OnPreDataItem: {'value': 'BEGIN', 'line': 27}
- OnAfterGetRecord: {'value': 'VAR', 'line': 32}
- IF ItemDescription: {'value': "'' THEN BEGIN", 'line': 47}
- UNTIL recComment.NEXT: {'value': '0', 'line': 61}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 27, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 32, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=VAR", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 27", "line": 133, "name": "Item", "nav_id": 1012, "raw": "Item@1012 : Record 27;"}
- {"data_type": "Text[250]", "line": 134, "name": "ItemRegFilter", "nav_id": 1011, "raw": "ItemRegFilter@1011 : Text[250];"}
- {"data_type": "Text[50]", "line": 135, "name": "ItemDescription", "nav_id": 1010, "raw": "ItemDescription@1010 : Text[50];"}
- {"data_type": "Record 97", "line": 136, "name": "recComment", "nav_id": 1009, "raw": "recComment@1009 : Record 97;"}
- {"data_type": "Text[1024]", "line": 137, "name": "CommentText", "nav_id": 1008, "raw": "CommentText@1008 : Text[1024];"}
- {"data_type": "Integer", "line": 138, "name": "NoUrut", "nav_id": 1007, "raw": "NoUrut@1007 : Integer;"}
- {"data_type": "Record 204", "line": 139, "name": "UnitOfMeasure", "nav_id": 1006, "raw": "UnitOfMeasure@1006 : Record 204;"}
- {"data_type": "Record 349", "line": 140, "name": "DimensionValue", "nav_id": 1005, "raw": "DimensionValue@1005 : Record 349;"}
- {"data_type": "Record 5802", "line": 141, "name": "ValueEntry", "nav_id": 1004, "raw": "ValueEntry@1004 : Record 5802;"}
- {"data_type": "Text[30]", "line": 142, "name": "SalesP", "nav_id": 1003, "raw": "SalesP@1003 : Text[30];"}
- {"data_type": "Record 32", "line": 143, "name": "ItemLedgEntry", "nav_id": 1002, "raw": "ItemLedgEntry@1002 : Record 32;"}
- {"data_type": "Boolean", "line": 144, "name": "PrintSignFooter", "nav_id": 1001, "raw": "PrintSignFooter@1001 : Boolean;"}
- {"data_type": "Text[50]", "line": 145, "name": "LocationText", "nav_id": 1000, "raw": "LocationText@1000 : Text[50];"}
- {"data_type": "Text[80]", "line": 146, "name": "DeptName", "nav_id": 1013, "raw": "DeptName@1013 : Text[80];"}
- {"data_type": "Code[50]", "line": 147, "name": "BPBNo", "nav_id": 1014, "raw": "BPBNo@1014 : Code[50];"}
- {"data_type": "Code[30]", "line": 148, "name": "NoDoc", "nav_id": 1015, "raw": "NoDoc@1015 : Code[30];"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [133], "evidence_kind": ["variable_declaration"], "object_id": 27, "object_type": "Table"}
- {"confidence": "static", "evidence": [35, 143], "evidence_kind": ["variable_declaration"], "object_id": 32, "object_type": "Table"}
- {"confidence": "static", "evidence": [34], "evidence_kind": ["variable_declaration"], "object_id": 46, "object_type": "Table"}
- {"confidence": "static", "evidence": [136], "evidence_kind": ["variable_declaration"], "object_id": 97, "object_type": "Table"}
- {"confidence": "static", "evidence": [139], "evidence_kind": ["variable_declaration"], "object_id": 204, "object_type": "Table"}
- {"confidence": "static", "evidence": [140], "evidence_kind": ["variable_declaration"], "object_id": 349, "object_type": "Table"}
- {"confidence": "static", "evidence": [141], "evidence_kind": ["variable_declaration"], "object_id": 5802, "object_type": "Table"}
- {"confidence": "static", "evidence": [33], "evidence_kind": ["variable_declaration"], "object_id": 50035, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


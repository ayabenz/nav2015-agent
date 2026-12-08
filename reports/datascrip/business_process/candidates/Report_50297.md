# NAV Object Structure Inventory: Report 50297

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50297.txt
- Evidence class: structural_source_evidence
- Object name: Cek Item UOM dobel

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 8 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 4 |
| Variable Count | 11 |
| Procedure Count | 0 |
| Dependency Count | 4 |
| Section Count | 4 |

## Properties

- ProcessingOnly: {'value': 'Yes', 'line': 12}
- OnInitReport: {'value': 'BEGIN', 'line': 13}
- DataItemTable: {'value': 'Table2000000026', 'line': 21}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 22}
- WHERE(Number: {'value': 'CONST(1))', 'line': 23}
- OnPreDataItem: {'value': 'BEGIN', 'line': 24}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 50}
- OnPostDataItem: {'value': 'BEGIN', 'line': 76}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 13, "name": "OnInitReport", "raw": "OnInitReport=BEGIN", "section": "PROPERTIES"}
- {"line": 24, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 50, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 76, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Decimal", "line": 97, "name": "gDec_UnitAmount", "nav_id": 1000, "raw": "gDec_UnitAmount@1000 : Decimal;"}
- {"data_type": "Decimal", "line": 98, "name": "gDec_UnitCost", "nav_id": 1001, "raw": "gDec_UnitCost@1001 : Decimal;"}
- {"data_type": "Code[20]", "line": 99, "name": "gCod_Dim1", "nav_id": 1002, "raw": "gCod_Dim1@1002 : Code[20];"}
- {"data_type": "Code[20]", "line": 100, "name": "gCod_Dim2", "nav_id": 1003, "raw": "gCod_Dim2@1003 : Code[20];"}
- {"data_type": "Record 83", "line": 101, "name": "gRec_IJL", "nav_id": 1004, "raw": "gRec_IJL@1004 : Record 83;"}
- {"data_type": "Code[50]", "line": 102, "name": "gCod_Template", "nav_id": 1005, "raw": "gCod_Template@1005 : Code[50];"}
- {"data_type": "Code[50]", "line": 103, "name": "gCod_Batch", "nav_id": 1006, "raw": "gCod_Batch@1006 : Code[50];"}
- {"data_type": "Record 5404", "line": 104, "name": "gRec_ItemUOM", "nav_id": 1007, "raw": "gRec_ItemUOM@1007 : Record 5404;"}
- {"data_type": "Record 50007", "line": 105, "name": "gRec_ItemUOMDobel", "nav_id": 1009, "raw": "gRec_ItemUOMDobel@1009 : Record 50007;"}
- {"data_type": "Record 27", "line": 106, "name": "gRec_Item", "nav_id": 1008, "raw": "gRec_Item@1008 : Record 27;"}
- {"data_type": "Integer", "line": 107, "name": "gInt_Ctr", "nav_id": 1010, "raw": "gInt_Ctr@1010 : Integer;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [106], "evidence_kind": ["variable_declaration"], "object_id": 27, "object_type": "Table"}
- {"confidence": "static", "evidence": [101], "evidence_kind": ["variable_declaration"], "object_id": 83, "object_type": "Table"}
- {"confidence": "static", "evidence": [104], "evidence_kind": ["variable_declaration"], "object_id": 5404, "object_type": "Table"}
- {"confidence": "static", "evidence": [105], "evidence_kind": ["variable_declaration"], "object_id": 50007, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


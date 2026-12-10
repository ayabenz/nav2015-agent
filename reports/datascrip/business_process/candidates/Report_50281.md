# NAV Object Structure Inventory: Report 50281

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50281.txt
- Evidence class: structural_source_evidence
- Object name: update Table50030

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 8 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 4 |
| Variable Count | 10 |
| Procedure Count | 0 |
| Dependency Count | 8 |
| Section Count | 4 |

## Properties

- ProcessingOnly: {'value': 'Yes', 'line': 12}
- OnInitReport: {'value': 'BEGIN', 'line': 13}
- DataItemTable: {'value': 'Table2000000026', 'line': 21}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 22}
- WHERE(Number: {'value': 'CONST(1))', 'line': 23}
- OnPreDataItem: {'value': 'BEGIN', 'line': 24}
- OnAfterGetRecord: {'value': 'VAR', 'line': 29}
- OnPostDataItem: {'value': 'BEGIN', 'line': 244}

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
- {"line": 29, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=VAR", "section": "PROPERTIES"}
- {"line": 244, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 50030", "line": 265, "name": "gRec_Table", "nav_id": 1000, "raw": "gRec_Table@1000 : Record 50030;"}
- {"data_type": "Record 112", "line": 266, "name": "gRec_SIH", "nav_id": 1003, "raw": "gRec_SIH@1003 : Record 112;"}
- {"data_type": "Record 113", "line": 267, "name": "gRec_SIL", "nav_id": 1001, "raw": "gRec_SIL@1001 : Record 113;"}
- {"data_type": "Record 114", "line": 268, "name": "gRec_SCMH", "nav_id": 1004, "raw": "gRec_SCMH@1004 : Record 114;"}
- {"data_type": "Record 115", "line": 269, "name": "gRec_SCML", "nav_id": 1005, "raw": "gRec_SCML@1005 : Record 115;"}
- {"data_type": "Record 17", "line": 270, "name": "gRec_GLE", "nav_id": 1002, "raw": "gRec_GLE@1002 : Record 17;"}
- {"data_type": "Code[20]", "line": 271, "name": "gCod_DocNo", "nav_id": 1006, "raw": "gCod_DocNo@1006 : Code[20];"}
- {"data_type": "Integer", "line": 272, "name": "gInt_Ctr", "nav_id": 1007, "raw": "gInt_Ctr@1007 : Integer;"}
- {"data_type": "Record 81", "line": 273, "name": "gRec_GenJnlLine", "nav_id": 1008, "raw": "gRec_GenJnlLine@1008 : Record 81;"}
- {"data_type": "Record 50029", "line": 274, "name": "gRec_InsertJnl", "nav_id": 1009, "raw": "gRec_InsertJnl@1009 : Record 50029;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [270], "evidence_kind": ["variable_declaration"], "object_id": 17, "object_type": "Table"}
- {"confidence": "static", "evidence": [273], "evidence_kind": ["variable_declaration"], "object_id": 81, "object_type": "Table"}
- {"confidence": "static", "evidence": [266], "evidence_kind": ["variable_declaration"], "object_id": 112, "object_type": "Table"}
- {"confidence": "static", "evidence": [35, 267], "evidence_kind": ["variable_declaration"], "object_id": 113, "object_type": "Table"}
- {"confidence": "static", "evidence": [268], "evidence_kind": ["variable_declaration"], "object_id": 114, "object_type": "Table"}
- {"confidence": "static", "evidence": [36, 269], "evidence_kind": ["variable_declaration"], "object_id": 115, "object_type": "Table"}
- {"confidence": "static", "evidence": [274], "evidence_kind": ["variable_declaration"], "object_id": 50029, "object_type": "Table"}
- {"confidence": "static", "evidence": [265], "evidence_kind": ["variable_declaration"], "object_id": 50030, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


# NAV Object Structure Inventory: Report 50355

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50355.txt
- Evidence class: structural_source_evidence
- Object name: P2B List Detail to Excel

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 8 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 4 |
| Variable Count | 9 |
| Procedure Count | 0 |
| Dependency Count | 5 |
| Section Count | 4 |

## Properties

- OnPreReport: {'value': 'BEGIN', 'line': 12}
- OnPostReport: {'value': 'BEGIN', 'line': 16}
- DataItemTable: {'value': 'Table50014', 'line': 75}
- DataItemTableView: {'value': 'SORTING(Document No.,Line No.)', 'line': 76}
- OnPreDataItem: {'value': 'BEGIN', 'line': 26}
- ReqFilterFields: {'value': 'Item No.,Item Category Code,Product Group Code', 'line': 139}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 78}
- DataItemLink: {'value': 'Document No.=FIELD(No.) }', 'line': 140}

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
- {"line": 16, "name": "OnPostReport", "raw": "OnPostReport=BEGIN", "section": "PROPERTIES"}
- {"line": 26, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 78, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Boolean", "line": 158, "name": "PrintExcel", "nav_id": 1000, "raw": "PrintExcel@1000 : Boolean;"}
- {"data_type": "TEMPORARY Record 370", "line": 159, "name": "ExcelBuffer", "nav_id": 1001, "raw": "ExcelBuffer@1001 : TEMPORARY Record 370;"}
- {"data_type": "Text[250]", "line": 160, "name": "WhseShipmentNo", "nav_id": 1005, "raw": "WhseShipmentNo@1005 : Text[250];"}
- {"data_type": "Text[250]", "line": 161, "name": "ItemJournalNo", "nav_id": 1002, "raw": "ItemJournalNo@1002 : Text[250];"}
- {"data_type": "Record 5744", "line": 162, "name": "TransferShipmentHeader", "nav_id": 1003, "raw": "TransferShipmentHeader@1003 : Record 5744;"}
- {"data_type": "Record 32", "line": 163, "name": "ItemLedgerEntry", "nav_id": 1004, "raw": "ItemLedgerEntry@1004 : Record 32;"}
- {"data_type": "Text[350]", "line": 164, "name": "P2BHeaderFilter", "nav_id": 1006, "raw": "P2BHeaderFilter@1006 : Text[350];"}
- {"data_type": "Record 50013", "line": 165, "name": "P2BHeader", "nav_id": 1007, "raw": "P2BHeader@1007 : Record 50013;"}
- {"data_type": "Record 91", "line": 166, "name": "UserSetup", "nav_id": 1008, "raw": "UserSetup@1008 : Record 91;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [163], "evidence_kind": ["variable_declaration"], "object_id": 32, "object_type": "Table"}
- {"confidence": "static", "evidence": [166], "evidence_kind": ["variable_declaration"], "object_id": 91, "object_type": "Table"}
- {"confidence": "static", "evidence": [159], "evidence_kind": ["variable_declaration"], "object_id": 370, "object_type": "Table"}
- {"confidence": "static", "evidence": [162], "evidence_kind": ["variable_declaration"], "object_id": 5744, "object_type": "Table"}
- {"confidence": "static", "evidence": [165], "evidence_kind": ["variable_declaration"], "object_id": 50013, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


# NAV Object Structure Inventory: Report 50343

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50343.txt
- Evidence class: structural_source_evidence
- Object name: script update transfer line

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 8 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 5 |
| Procedure Count | 0 |
| Dependency Count | 5 |
| Section Count | 4 |

## Properties

- ProcessingOnly: {'value': 'Yes', 'line': 12}
- DataItemTable: {'value': 'Table2000000026', 'line': 17}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 18}
- WHERE(Number: {'value': 'CONST(1))', 'line': 19}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 20}
- UNTIL TransfLine.NEXT: {'value': '0', 'line': 41}
- UNTIL BinContent.NEXT: {'value': '0', 'line': 54}
- OnPostDataItem: {'value': 'BEGIN', 'line': 57}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 20, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 57, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 5741", "line": 78, "name": "TransfLine", "nav_id": 1000, "raw": "TransfLine@1000 : Record 5741;"}
- {"data_type": "Record 14", "line": 79, "name": "tLoc", "nav_id": 1001, "raw": "tLoc@1001 : Record 14;"}
- {"data_type": "Record 5740", "line": 80, "name": "TransHdr", "nav_id": 1002, "raw": "TransHdr@1002 : Record 5740;"}
- {"data_type": "Record 7302", "line": 81, "name": "BinContent", "nav_id": 1003, "raw": "BinContent@1003 : Record 7302;"}
- {"data_type": "Record 27", "line": 82, "name": "Item", "nav_id": 1004, "raw": "Item@1004 : Record 27;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [79], "evidence_kind": ["variable_declaration"], "object_id": 14, "object_type": "Table"}
- {"confidence": "static", "evidence": [82], "evidence_kind": ["variable_declaration"], "object_id": 27, "object_type": "Table"}
- {"confidence": "static", "evidence": [80], "evidence_kind": ["variable_declaration"], "object_id": 5740, "object_type": "Table"}
- {"confidence": "static", "evidence": [78], "evidence_kind": ["variable_declaration"], "object_id": 5741, "object_type": "Table"}
- {"confidence": "static", "evidence": [81], "evidence_kind": ["variable_declaration"], "object_id": 7302, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


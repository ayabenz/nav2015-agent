# NAV Object Structure Inventory: Report 50295

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50295.txt
- Evidence class: structural_source_evidence
- Object name: PUrchase Script

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 7 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 3 |
| Variable Count | 4 |
| Procedure Count | 0 |
| Dependency Count | 3 |
| Section Count | 4 |

## Properties

- ProcessingOnly: {'value': 'Yes', 'line': 12}
- DataItemTable: {'value': 'Table2000000026', 'line': 17}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 18}
- WHERE(Number: {'value': 'CONST(1))', 'line': 19}
- OnPreDataItem: {'value': 'BEGIN', 'line': 20}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 43}
- OnPostDataItem: {'value': 'BEGIN', 'line': 77}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 20, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 43, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 77, "name": "OnPostDataItem", "raw": "OnPostDataItem=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 38", "line": 98, "name": "gRec_PH", "nav_id": 1000, "raw": "gRec_PH@1000 : Record 38;"}
- {"data_type": "Record 39", "line": 99, "name": "gRec_PL", "nav_id": 1001, "raw": "gRec_PL@1001 : Record 39;"}
- {"data_type": "Record 50046", "line": 100, "name": "gRec_PHCopy", "nav_id": 1002, "raw": "gRec_PHCopy@1002 : Record 50046;"}
- {"data_type": "Integer", "line": 101, "name": "gInt_CTR", "nav_id": 1004, "raw": "gInt_CTR@1004 : Integer;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [98], "evidence_kind": ["variable_declaration"], "object_id": 38, "object_type": "Table"}
- {"confidence": "static", "evidence": [99], "evidence_kind": ["variable_declaration"], "object_id": 39, "object_type": "Table"}
- {"confidence": "static", "evidence": [100], "evidence_kind": ["variable_declaration"], "object_id": 50046, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


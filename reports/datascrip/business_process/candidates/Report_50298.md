# NAV Object Structure Inventory: Report 50298

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50298.txt
- Evidence class: structural_source_evidence
- Object name: Update Sales Journal

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 7 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 3 |
| Variable Count | 3 |
| Procedure Count | 0 |
| Dependency Count | 1 |
| Section Count | 4 |

## Properties

- ProcessingOnly: {'value': 'Yes', 'line': 12}
- OnInitReport: {'value': 'BEGIN', 'line': 13}
- DataItemTable: {'value': 'Table2000000026', 'line': 21}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 22}
- WHERE(Number: {'value': 'CONST(1))', 'line': 23}
- OnPreDataItem: {'value': 'BEGIN', 'line': 24}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 30}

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
- {"line": 30, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 81", "line": 58, "name": "gRec_GenJnlLine", "nav_id": 1000, "raw": "gRec_GenJnlLine@1000 : Record 81;"}
- {"data_type": "Code[50]", "line": 59, "name": "gCod_Template", "nav_id": 1002, "raw": "gCod_Template@1002 : Code[50];"}
- {"data_type": "Code[50]", "line": 60, "name": "gCod_Batch", "nav_id": 1001, "raw": "gCod_Batch@1001 : Code[50];"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [58], "evidence_kind": ["variable_declaration"], "object_id": 81, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


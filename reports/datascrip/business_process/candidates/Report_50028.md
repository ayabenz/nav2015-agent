# NAV Object Structure Inventory: Report 50028

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50028.txt
- Evidence class: structural_source_evidence
- Object name: Carton Pack-Usage

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 7 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 1 |
| Procedure Count | 0 |
| Dependency Count | 1 |
| Section Count | 4 |

## Properties

- OnPostReport: {'value': 'BEGIN', 'line': 12}
- DataItemTable: {'value': 'Table97', 'line': 107}
- OnPreDataItem: {'value': 'BEGIN', 'line': 21}
- ReqFilterFields: {'value': 'Document Date }', 'line': 41}
- SourceExpr: {'value': '"Comment Line"."Jumlah Karton" }', 'line': 119}
- DataItemTableView: {'value': 'SORTING(Table Name,No.,Line No.)', 'line': 108}
- DataItemLink: {'value': 'No.=FIELD(No.) }', 'line': 110}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 12, "name": "OnPostReport", "raw": "OnPostReport=BEGIN", "section": "PROPERTIES"}
- {"line": 21, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "TEMPORARY Record 370", "line": 137, "name": "ExcelBuffer", "nav_id": 1000, "raw": "ExcelBuffer@1000 : TEMPORARY Record 370;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [137], "evidence_kind": ["variable_declaration"], "object_id": 370, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


# NAV Object Structure Inventory: Report 50027

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50027.txt
- Evidence class: structural_source_evidence
- Object name: Label Packing List

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 6 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 3 |
| Variable Count | 2 |
| Procedure Count | 0 |
| Dependency Count | 0 |
| Section Count | 4 |

## Properties

- DataItemTable: {'value': 'Table2000000026', 'line': 25}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 32}
- ReqFilterFields: {'value': 'No. }', 'line': 22}
- DataItemTableView: {'value': 'SORTING(Number)', 'line': 26}
- OnPreDataItem: {'value': 'BEGIN', 'line': 28}
- SourceExpr: {'value': '"Packing List Header"."Ship-to City" }', 'line': 59}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 17, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}
- {"line": 28, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 32, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Integer", "line": 77, "name": "LastNoKarton", "nav_id": 1000, "raw": "LastNoKarton@1000 : Integer;"}
- {"data_type": "Code[20]", "line": 78, "name": "NomorWHS", "nav_id": 1001, "raw": "NomorWHS@1001 : Code[20];"}

## Procedures

- None extracted

## Object dependencies

- None extracted

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


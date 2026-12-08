# NAV Object Structure Inventory: Report 50009

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50009.txt
- Evidence class: structural_source_evidence
- Object name: Credit Note Register

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 5 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 3 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- DataItemTable: {'value': 'Table114', 'line': 16}
- OnPreDataItem: {'value': 'BEGIN', 'line': 17}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 29}
- ReqFilterFields: {'value': 'Posting Date,No. }', 'line': 38}
- SourceExpr: {'value': '"Sales Cr.Memo Header"."Amount Including VAT" }', 'line': 62}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 17, "name": "OnPreDataItem", "raw": "OnPreDataItem=BEGIN", "section": "PROPERTIES"}
- {"line": 29, "name": "OnAfterGetRecord", "raw": "OnAfterGetRecord=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Integer", "line": 80, "name": "NoUrut", "nav_id": 1002, "raw": "NoUrut@1002 : Integer;"}
- {"data_type": "Record 115", "line": 81, "name": "SalesCrMemoLine", "nav_id": 1001, "raw": "SalesCrMemoLine@1001 : Record 115;"}
- {"data_type": "Record 91", "line": 82, "name": "UserSetup", "nav_id": 1000, "raw": "UserSetup@1000 : Record 91;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [82], "evidence_kind": ["variable_declaration"], "object_id": 91, "object_type": "Table"}
- {"confidence": "static", "evidence": [81], "evidence_kind": ["variable_declaration"], "object_id": 115, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


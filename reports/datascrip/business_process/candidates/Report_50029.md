# NAV Object Structure Inventory: Report 50029

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50029.txt
- Evidence class: structural_source_evidence
- Object name: Cbg Wght Summary

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 5 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 1 |
| Variable Count | 4 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- DataItemTable: {'value': 'Table110', 'line': 16}
- OnAfterGetRecord: {'value': 'BEGIN', 'line': 17}
- UNTIL SSL.NEXT: {'value': '0', 'line': 36}
- ReqFilterFields: {'value': 'Posting Date,Sell-to Customer No.,Shortcut Dimension 1 Code,Shortcut Dimension 2 Code,Location Code,Truck Status,No. }', 'line': 41}
- SourceExpr: {'value': 'TotalWght }', 'line': 59}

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

## Variables

- {"data_type": "Decimal", "line": 77, "name": "TotalCbg", "nav_id": 1000, "raw": "TotalCbg@1000 : Decimal;"}
- {"data_type": "Decimal", "line": 78, "name": "TotalWght", "nav_id": 1001, "raw": "TotalWght@1001 : Decimal;"}
- {"data_type": "Record 111", "line": 79, "name": "SSL", "nav_id": 1002, "raw": "SSL@1002 : Record 111;"}
- {"data_type": "Record 5404", "line": 80, "name": "ItemUoM", "nav_id": 1003, "raw": "ItemUoM@1003 : Record 5404;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [79], "evidence_kind": ["variable_declaration"], "object_id": 111, "object_type": "Table"}
- {"confidence": "static", "evidence": [80], "evidence_kind": ["variable_declaration"], "object_id": 5404, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


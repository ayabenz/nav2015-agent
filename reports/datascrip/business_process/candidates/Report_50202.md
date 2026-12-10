# NAV Object Structure Inventory: Report 50202

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50202.txt
- Evidence class: metadata_only
- Object name: Report Kunjungan Kolektor

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 4 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 0 |
| Variable Count | 1 |
| Procedure Count | 0 |
| Dependency Count | 1 |
| Section Count | 4 |

## Properties

- DataItemTable: {'value': 'Table50021', 'line': 16}
- DataItemTableView: {'value': 'SORTING(Rencana Tagih Date,Coordinator,Collector)', 'line': 17}
- ReqFilterFields: {'value': 'Rencana Tagih Date,Coordinator,Collector }', 'line': 18}
- SourceExpr: {'value': '"Kunjungan Kolektor".total_giro }', 'line': 51}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- None extracted

## Variables

- {"data_type": "Record 370", "line": 70, "name": "ExcelBuffer", "nav_id": 1000, "raw": "ExcelBuffer@1000 : Record 370;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [70], "evidence_kind": ["variable_declaration"], "object_id": 370, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


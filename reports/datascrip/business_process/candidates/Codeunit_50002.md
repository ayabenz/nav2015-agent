# NAV Object Structure Inventory: Codeunit 50002

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Codeunit50002.txt
- Evidence class: structural_source_evidence
- Object name: Undo Feedback Sales Delivery

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 5 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 1 |
| Variable Count | 3 |
| Procedure Count | 0 |
| Dependency Count | 3 |
| Section Count | 3 |

## Properties

- TableNo: {'value': '110', 'line': 12}
- Permissions: {'value': 'TableData 110=rimd,', 'line': 13}
- TableData 111: {'value': 'rimd', 'line': 14}
- OnRun: {'value': 'BEGIN', 'line': 15}
- UNTIL SalesShptLine.NEXT: {'value': '0', 'line': 38}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 15, "name": "OnRun", "raw": "OnRun=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 110", "line": 55, "name": "SalesShptHeader", "nav_id": 1002, "raw": "SalesShptHeader@1002 : Record 110;"}
- {"data_type": "Record 111", "line": 56, "name": "SalesShptLine", "nav_id": 1001, "raw": "SalesShptLine@1001 : Record 111;"}
- {"data_type": "Record 37", "line": 57, "name": "SalesLine", "nav_id": 1000, "raw": "SalesLine@1000 : Record 37;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [57], "evidence_kind": ["variable_declaration"], "object_id": 37, "object_type": "Table"}
- {"confidence": "static", "evidence": [12, 55], "evidence_kind": ["object_property", "variable_declaration"], "object_id": 110, "object_type": "Table"}
- {"confidence": "static", "evidence": [56], "evidence_kind": ["variable_declaration"], "object_id": 111, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


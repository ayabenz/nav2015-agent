# NAV Object Structure Inventory: Codeunit 50004

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Codeunit50004.txt
- Evidence class: structural_source_evidence
- Object name: Update GL Setup

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 1 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 1 |
| Variable Count | 3 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 3 |

## Properties

- OnRun: {'value': 'BEGIN', 'line': 12}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 12, "name": "OnRun", "raw": "OnRun=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 98", "line": 58, "name": "GLSetup2", "nav_id": 1000, "raw": "GLSetup2@1000 : Record 98;"}
- {"data_type": "Record 50023", "line": 59, "name": "APTable", "nav_id": 1001, "raw": "APTable@1001 : Record 50023;"}
- {"data_type": "Record 50023", "line": 60, "name": "APTable2", "nav_id": 1002, "raw": "APTable2@1002 : Record 50023;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [58], "evidence_kind": ["variable_declaration"], "object_id": 98, "object_type": "Table"}
- {"confidence": "static", "evidence": [59, 60], "evidence_kind": ["variable_declaration"], "object_id": 50023, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


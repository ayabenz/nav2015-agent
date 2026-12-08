# NAV Object Structure Inventory: Codeunit 50006

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Codeunit50006.txt
- Evidence class: structural_source_evidence
- Object name: Delete Empty DefDim

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 1 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 1 |
| Variable Count | 1 |
| Procedure Count | 0 |
| Dependency Count | 1 |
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

- {"data_type": "Record 352", "line": 27, "name": "DefDimTable", "nav_id": 1000, "raw": "DefDimTable@1000 : Record 352;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [27], "evidence_kind": ["variable_declaration"], "object_id": 352, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


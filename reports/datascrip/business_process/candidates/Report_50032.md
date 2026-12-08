# NAV Object Structure Inventory: Report 50032

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: Report50032.txt
- Evidence class: structural_source_evidence
- Object name: Import/Export All Dimensions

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
| Dependency Count | 2 |
| Section Count | 4 |

## Properties

- ProcessingOnly: {'value': 'Yes', 'line': 12}
- OnPostReport: {'value': 'BEGIN', 'line': 13}
- IF EximOption: {'value': 'EximOption::Import THEN BEGIN', 'line': 35}
- UNTIL DimValue.NEXT: {'value': '0', 'line': 28}
- UNTIL TempDim.NEXT: {'value': '0', 'line': 49}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 13, "name": "OnPostReport", "raw": "OnPostReport=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "'Import,Export'", "line": 82, "name": "EximOption", "nav_id": 1000, "raw": "EximOption@1000 : 'Import,Export';"}
- {"data_type": "Record 50024", "line": 83, "name": "TempDim", "nav_id": 1001, "raw": "TempDim@1001 : Record 50024;"}
- {"data_type": "Record 349", "line": 84, "name": "DimValue", "nav_id": 1002, "raw": "DimValue@1002 : Record 349;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [84], "evidence_kind": ["variable_declaration"], "object_id": 349, "object_type": "Table"}
- {"confidence": "static", "evidence": [83], "evidence_kind": ["variable_declaration"], "object_id": 50024, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


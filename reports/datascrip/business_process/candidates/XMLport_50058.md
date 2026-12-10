# NAV Object Structure Inventory: XMLport 50058

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: XMLPort50058.txt
- Evidence class: structural_source_evidence
- Object name: Import TWS

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 4 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 3 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 5 |

## Properties

- Direction: {'value': 'Import', 'line': 12}
- OnPreXMLport: {'value': 'BEGIN', 'line': 13}
- OnPostXMLport: {'value': 'BEGIN', 'line': 17}
- Format: {'value': 'Variable Text', 'line': 21}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 13, "name": "OnPreXMLport", "raw": "OnPreXMLport=BEGIN", "section": "PROPERTIES"}
- {"line": 17, "name": "OnPostXMLport", "raw": "OnPostXMLport=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 50039", "line": 88, "name": "GSN", "nav_id": 1000, "raw": "GSN@1000 : Record 50039;"}
- {"data_type": "Record 110", "line": 89, "name": "SSH", "nav_id": 1001, "raw": "SSH@1001 : Record 110;"}
- {"data_type": "Boolean", "line": 90, "name": "First", "nav_id": 1002, "raw": "First@1002 : Boolean;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [89], "evidence_kind": ["variable_declaration"], "object_id": 110, "object_type": "Table"}
- {"confidence": "static", "evidence": [59, 88], "evidence_kind": ["variable_declaration"], "object_id": 50039, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.


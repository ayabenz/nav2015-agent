# NAV Object Structure Inventory: XMLport 50002

> Exact-source structural inventory. This is not a confirmed business-process trace.

## Source provenance

- Source: XMLPort50002.txt
- Evidence class: structural_source_evidence
- Object name: Import Mapping Reffcode Resrc

## Structural summary

| Element | Count |
|---|---:|
| Property Count | 5 |
| Field Count | 0 |
| Key Count | 0 |
| Control Count | 0 |
| Action Count | 0 |
| Trigger Declaration Count | 2 |
| Variable Count | 2 |
| Procedure Count | 0 |
| Dependency Count | 2 |
| Section Count | 5 |

## Properties

- Direction: {'value': 'Import', 'line': 12}
- PreserveWhiteSpace: {'value': 'Yes', 'line': 13}
- OnPreXMLport: {'value': 'BEGIN', 'line': 14}
- OnPostXMLport: {'value': 'BEGIN', 'line': 18}
- Format: {'value': 'Variable Text', 'line': 22}

## Fields

- None extracted

## Keys

- None extracted

## Controls

- None extracted

## Actions

- None extracted

## Trigger declarations

- {"line": 14, "name": "OnPreXMLport", "raw": "OnPreXMLport=BEGIN", "section": "PROPERTIES"}
- {"line": 18, "name": "OnPostXMLport", "raw": "OnPostXMLport=BEGIN", "section": "PROPERTIES"}

## Variables

- {"data_type": "Record 50073", "line": 74, "name": "djptable", "nav_id": 1000, "raw": "djptable@1000 : Record 50073;"}
- {"data_type": "Integer", "line": 75, "name": "countrows", "nav_id": 1001, "raw": "countrows@1001 : Integer;"}

## Procedures

- None extracted

## Object dependencies

- {"confidence": "static", "evidence": [32], "evidence_kind": ["variable_declaration"], "object_id": 27, "object_type": "Table"}
- {"confidence": "static", "evidence": [74], "evidence_kind": ["variable_declaration"], "object_id": 50073, "object_type": "Table"}

## Interpretation limits

- Static declarations do not prove invocation or runtime execution.
- No business-process sequence is asserted from object structure alone.
- Branch outcomes and field values are not evaluated.

